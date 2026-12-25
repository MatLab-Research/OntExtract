"""Data packages used by the NLTK tokenizer, tagger and entity chunker."""

import nltk

SENTENCE_PACKAGES = ('punkt_tab',)
ENTITY_PACKAGES = (
    'punkt_tab',
    'averaged_perceptron_tagger_eng',
    'maxent_ne_chunker_tab',
    'words',
)

_PATHS = {
    'punkt_tab': 'tokenizers/punkt_tab',
    'averaged_perceptron_tagger_eng': 'taggers/averaged_perceptron_tagger_eng',
    'maxent_ne_chunker_tab': 'chunkers/maxent_ne_chunker_tab',
    'words': 'corpora/words',
}


def require_nltk_data(packages):
    """Download the packages that are missing.

    Raises:
        RuntimeError: If a package is missing and cannot be downloaded
    """
    for package in packages:
        try:
            nltk.data.find(_PATHS[package])
        except LookupError:
            if not nltk.download(package, quiet=True):
                raise RuntimeError(
                    f"NLTK data package '{package}' could not be downloaded. "
                    f"Run: python -m nltk.downloader {package}"
                ) from None
