"""Coverage for the word filter applied to language model output."""

from app.orchestration.prompts import filter_llm_output


def test_filter_replaces_whole_words():
    assert filter_llm_output('Key finding. A ROBUST result.') == (
        'Main finding. A RELIABLE result.'
    )


def test_filter_keeps_words_that_contain_a_listed_word():
    text = 'The keyword monkey is significantly uncritical in a key-value store.'

    assert filter_llm_output(text) == text


def test_filter_accepts_empty_text():
    assert filter_llm_output(None) is None
    assert filter_llm_output('') == ''
