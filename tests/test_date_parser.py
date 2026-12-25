"""Tests for the normalization of date expressions."""

import pytest

from app.utils.date_parser import normalize_date_expression


@pytest.mark.parametrize(('text', 'expected'), [
    ('1995', '1995'),
    ('the year 1857', '1857'),
    ('the summer of 1914', '1914'),
    ('12 months of 1995', '1995'),
    ('March 1890', '1890-03'),
    ('1910-03', '1910-03'),
    ('12 May 1957', '1957-05-12'),
    ('the 14th of July 1789', '1789-07-14'),
    ('1910-03-15', '1910-03-15'),
])
def test_normalizes_to_the_stated_parts(text, expected):
    assert normalize_date_expression(text) == expected


@pytest.mark.parametrize('text', [
    'the 20th century',
    '10 years',
    '1,500 years',
    '19 May',
    'May 57',
    'Monday',
    'the 1950s',
    "the 1960's",
    'between 1993 and 1996',
    '1910-2020',
])
def test_keeps_text_without_a_single_year(text):
    assert normalize_date_expression(text) == text
