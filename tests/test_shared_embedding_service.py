"""Coverage for provider selection in the shared embedding service."""

import pytest

from shared_services.embedding.embedding_service import (
    ClaudeEmbeddingProvider,
    EmbeddingService,
)


class StandInProvider:
    dimension = 3

    def __init__(self, name, available=True, fails=False):
        self.model = self.model_name = name
        self.available = available
        self.fails = fails

    def is_available(self):
        return self.available

    def get_embedding(self, text):
        if self.fails:
            raise RuntimeError('Provider failed')
        return [0.1, 0.2, 0.3]


def _service(**providers):
    service = EmbeddingService(provider_priority=[])
    service.provider_priority = list(providers)
    service.providers = providers
    return service


def test_error_when_no_provider_is_available():
    service = _service(local=StandInProvider('local', available=False))

    assert service.is_available() is False
    with pytest.raises(RuntimeError, match='No embedding provider'):
        service.get_embedding('text')
    with pytest.raises(RuntimeError, match='No embedding provider'):
        service.embed_documents(['text'])


def test_model_name_matches_provider_that_computed_embedding():
    service = _service(
        claude=StandInProvider('claude-model', fails=True),
        local=StandInProvider('local-model'),
    )

    assert service.is_available() is True
    assert service.get_embedding('text') == [0.1, 0.2, 0.3]
    assert service.get_model_name() == 'local:local-model'
    assert service.get_dimension() == 3


def test_claude_provider_does_not_return_random_vector(monkeypatch):
    def unavailable(*args, **kwargs):
        raise ConnectionError('Endpoint not available')

    monkeypatch.setattr(
        'shared_services.embedding.embedding_service.requests.post', unavailable
    )
    provider = ClaudeEmbeddingProvider(api_key='x' * 30)

    with pytest.raises(RuntimeError, match='Claude embeddings not available'):
        provider.get_embedding('text')
