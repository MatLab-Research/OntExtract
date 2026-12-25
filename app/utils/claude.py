"""Requests to Claude through the Anthropic API."""

import os

DEFAULT_MODEL = 'claude-sonnet-5-6'

# Thinking counts toward max_tokens, so each request adds this to the tokens for the answer.
THINKING_TOKENS = 8000
MAX_OUTPUT_TOKENS = 128000


class IncompleteResponseError(RuntimeError):
    """Raised when a response ends before the answer is complete."""


def default_model():
    """Return the model set in CLAUDE_DEFAULT_MODEL, or DEFAULT_MODEL."""
    return os.environ.get('CLAUDE_DEFAULT_MODEL') or DEFAULT_MODEL


def complete(client, prompt, answer_tokens, model=None):
    """
    Send one prompt and return the text of the answer with the token usage.

    Args:
        client: anthropic.Anthropic instance
        prompt: User message
        answer_tokens: Tokens allowed for the answer, without thinking
        model: Model ID, default_model() when omitted

    Returns:
        Tuple of (text, usage)

    Raises:
        IncompleteResponseError: The response was refused or reached max_tokens
    """
    with client.messages.stream(
        model=model or default_model(),
        max_tokens=min(answer_tokens + THINKING_TOKENS, MAX_OUTPUT_TOKENS),
        messages=[{'role': 'user', 'content': prompt}],
    ) as stream:
        message = stream.get_final_message()

    if message.stop_reason != 'end_turn':
        raise IncompleteResponseError(
            f'Incomplete response from {message.model} (stop reason {message.stop_reason})'
        )
    text = ''.join(block.text for block in message.content if block.type == 'text')
    return text.strip(), message.usage
