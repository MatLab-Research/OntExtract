"""Tests for the NLTK data packages and the entity extraction that uses them."""

import nltk
import pytest

from app.services.pipeline.entities import PipelineEntityMixin
from app.utils.nltk_data import SENTENCE_PACKAGES, require_nltk_data


def _missing(path):
    raise LookupError(path)


def test_missing_package_is_downloaded(monkeypatch):
    downloads = []
    monkeypatch.setattr(nltk.data, 'find', _missing)
    monkeypatch.setattr(
        nltk, 'download', lambda name, quiet: downloads.append(name) or True
    )

    require_nltk_data(SENTENCE_PACKAGES)

    assert downloads == ['punkt_tab']


def test_failed_download_names_package(monkeypatch):
    monkeypatch.setattr(nltk.data, 'find', _missing)
    monkeypatch.setattr(nltk, 'download', lambda name, quiet: False)

    with pytest.raises(RuntimeError, match='punkt_tab'):
        require_nltk_data(SENTENCE_PACKAGES)


def test_nltk_entity_extraction():
    entities = PipelineEntityMixin()._extract_entities_nltk(
        'Barack Obama visited Paris. Google opened an office in London.'
    )

    assert {'Paris', 'London'} <= {entity['entity'] for entity in entities}
