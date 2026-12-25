"""Coverage for Markdown rendering of untrusted text."""

import pytest
from flask import render_template_string

from app.utils.safe_markdown import render_safe_markdown


@pytest.mark.parametrize('value', [
    '<img src=x onerror=alert(1)>',
    '<script>alert(1)</script>',
    '[link](javascript:alert(1))',
    '![image](x" onerror="alert(1))',
])
def test_template_filter_removes_active_html(app, value):
    with app.test_request_context():
        html = render_template_string('{{ value | markdown }}', value=value)

    for tag in ('<img', '<script', '<a'):
        assert tag not in html


def test_formatting_is_kept():
    html = render_safe_markdown('**bold**\n\n- item')

    assert '<strong>bold</strong>' in html
    assert '<li>item</li>' in html


def test_template_filter_accepts_empty_text(app):
    with app.test_request_context():
        assert render_template_string('{{ value | markdown }}', value=None) == ''
