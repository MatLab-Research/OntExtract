"""Tests for requests to Claude, with the HTTP layer of the Anthropic client replaced."""

import json

import anthropic
import httpx
import pytest

from app.utils import claude


def _client(blocks, stop_reason='end_turn', requests=None):
    """Return an Anthropic client that streams the given content blocks."""
    def event(name, **data):
        return f'event: {name}\ndata: {json.dumps({"type": name, **data})}\n\n'

    def handler(request):
        body = json.loads(request.content)
        if requests is not None:
            requests.append(body)
        events = [event('message_start', message={
            'id': 'msg_1', 'type': 'message', 'role': 'assistant', 'content': [],
            'model': body['model'], 'stop_reason': None, 'stop_sequence': None,
            'usage': {'input_tokens': 12, 'output_tokens': 1},
        })]
        for index, block in enumerate(blocks):
            events.append(event('content_block_start', index=index, content_block=block))
            events.append(event('content_block_stop', index=index))
        events.append(event(
            'message_delta',
            delta={'stop_reason': stop_reason, 'stop_sequence': None},
            usage={'output_tokens': 34},
        ))
        events.append(event('message_stop'))
        return httpx.Response(
            200, headers={'content-type': 'text/event-stream'}, text=''.join(events)
        )

    return anthropic.Anthropic(
        api_key='test',
        http_client=httpx.Client(transport=httpx.MockTransport(handler)),
    )


THINKING = {'type': 'thinking', 'thinking': '', 'signature': 'signature'}
ANSWER = {'type': 'text', 'text': ' The answer. '}


def test_complete_returns_text_after_thinking(monkeypatch):
    monkeypatch.delenv('CLAUDE_DEFAULT_MODEL', raising=False)
    requests = []

    text, usage = claude.complete(
        _client([THINKING, ANSWER], requests=requests), 'Question', answer_tokens=200
    )

    assert text == 'The answer.'
    assert (usage.input_tokens, usage.output_tokens) == (12, 34)
    assert requests == [{
        'model': claude.DEFAULT_MODEL,
        'max_tokens': 200 + claude.THINKING_TOKENS,
        'messages': [{'role': 'user', 'content': 'Question'}],
        'stream': True,
    }]


@pytest.mark.parametrize('stop_reason', ['max_tokens', 'refusal'])
def test_complete_rejects_incomplete_response(stop_reason):
    with pytest.raises(claude.IncompleteResponseError, match=stop_reason):
        claude.complete(_client([ANSWER], stop_reason), 'Question', answer_tokens=200)


def test_default_model_comes_from_environment(monkeypatch):
    monkeypatch.setenv('CLAUDE_DEFAULT_MODEL', 'configured-model')
    assert claude.default_model() == 'configured-model'

    monkeypatch.setenv('CLAUDE_DEFAULT_MODEL', '')
    assert claude.default_model() == claude.DEFAULT_MODEL


def test_text_cleanup_records_model_and_usage(monkeypatch):
    from app.services.text_cleanup_service import TextCleanupService

    monkeypatch.setenv('CLAUDE_DEFAULT_MODEL', 'configured-model')
    service = TextCleanupService()
    service._client = _client([THINKING, ANSWER])

    text, metadata = service.clean_text('Teh answer.')

    assert text == 'The answer.'
    assert metadata['model'] == 'configured-model'
    assert metadata['output_tokens'] == 34


def test_orchestration_client_sends_no_temperature(monkeypatch):
    from app.orchestration import experiment_nodes

    monkeypatch.setenv('ANTHROPIC_API_KEY', 'test')
    monkeypatch.setenv('CLAUDE_DEFAULT_MODEL', 'configured-model')
    monkeypatch.setattr(experiment_nodes, '_claude_client', None)

    payload = experiment_nodes.get_claude_client()._get_request_payload('Question')

    assert payload['model'] == 'configured-model'
    assert payload['max_tokens'] > claude.THINKING_TOKENS
    assert 'temperature' not in payload


def test_orchestrator_agent_is_recorded_per_model(db_session):
    from app.models.prov_o_models import ProvAgent

    first = ProvAgent.get_or_create_orchestrator_agent('anthropic', 'model-a')
    second = ProvAgent.get_or_create_orchestrator_agent('anthropic', 'model-b')

    assert first.agent_id != second.agent_id
    assert second.agent_metadata['model_id'] == 'model-b'
    assert ProvAgent.get_or_create_orchestrator_agent('anthropic', 'model-a') is first
