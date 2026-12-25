"""Markdown rendering for text supplied by users or language models."""

from html import escape
from html.parser import HTMLParser

import markdown


class _SafeMarkdownHTMLParser(HTMLParser):
    """Keep formatting tags while discarding links, attributes, and active HTML."""

    ALLOWED_TAGS = {
        'p', 'br', 'strong', 'em', 'code', 'pre', 'blockquote',
        'ul', 'ol', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
        'table', 'thead', 'tbody', 'tr', 'th', 'td', 'hr',
    }
    VOID_TAGS = {'br', 'hr'}

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.output = []

    def handle_starttag(self, tag, attrs):
        if tag in self.ALLOWED_TAGS:
            self.output.append(f'<{tag}>')

    def handle_startendtag(self, tag, attrs):
        if tag in self.VOID_TAGS:
            self.output.append(f'<{tag}>')

    def handle_endtag(self, tag):
        if tag in self.ALLOWED_TAGS and tag not in self.VOID_TAGS:
            self.output.append(f'</{tag}>')

    def handle_data(self, data):
        self.output.append(escape(data))

    def handle_entityref(self, name):
        self.output.append(f'&{name};')

    def handle_charref(self, name):
        self.output.append(f'&#{name};')


def render_safe_markdown(value):
    """Return HTML that contains only basic formatting tags."""
    if not isinstance(value, str) or not value.strip():
        return None
    generated = markdown.markdown(
        escape(value.strip()),
        extensions=['fenced_code', 'tables', 'nl2br'],
    )
    sanitizer = _SafeMarkdownHTMLParser()
    sanitizer.feed(generated)
    sanitizer.close()
    return ''.join(sanitizer.output)
