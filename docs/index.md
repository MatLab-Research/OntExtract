# OntExtract Documentation

OntExtract is a web application for studying how the meaning of terms changes across historical documents. It extracts text segments, entities, definitions, dates, and embeddings from uploaded documents, and it records each operation as W3C PROV-O provenance.

![OntExtract home page](assets/images/screenshots/home.png)

## Operating Modes

| Mode | Processing | Requires |
|------|------------|----------|
| **Standalone** | spaCy, NLTK, and sentence-transformers on the server | No API key |
| **API-enhanced** | Adds tool recommendations, text cleanup, and synthesis by a language model | Anthropic API key |

Different processing strategies can be applied to the same documents, and the results of each strategy are stored separately.

## Research Workflow

| Step | Task | Guide |
|------|------|-------|
| 1 | **Define Terms**: create the anchor terms to track | [Create Anchor Terms](how-to/create-anchor-terms.md) |
| 2 | **Upload Sources**: add documents from different periods | [Upload Documents](how-to/upload-documents.md) |
| 3 | **Create Experiment**: link a term to a set of documents | [Create Temporal Experiment](how-to/create-temporal-experiment.md) |
| 4 | **LLM Orchestration**: request recommended tools for each document | [LLM Orchestration](how-to/llm-orchestration.md) |
| 5 | **Execute Pipeline**: process the documents | [Process Documents](how-to/document-processing.md) |
| 6 | **View Results**: inspect the extracted data and its provenance | [View Results](how-to/view-results.md) |

Step 4 is optional. Documents can be processed manually without an API key.

## Features

### Document Library

Uploaded PDF documents are stored with bibliographic metadata retrieved from Semantic Scholar and CrossRef. Processing creates a new version of a document and leaves the original unchanged.

### Anchor Terms

An anchor term is a word or phrase with a reference definition and a citation. Definitions can be retrieved from Merriam-Webster, the Oxford English Dictionary, and WordNet, or entered by hand.

### Temporal Evolution

Experiments place documents, named periods, and semantic change events on a timeline. The event types come from a semantic change ontology with 34 classes based on terminology in the literature.

### Document Processing

- **Segmentation** splits documents into paragraphs or sentences
- **Embeddings** are vector representations of documents and segments
- **Entity extraction** finds named entities and noun phrases
- **Definition extraction** finds definitions and acronyms by pattern matching
- **Temporal extraction** finds dates, periods, and relative expressions
- **LLM text cleanup** proposes corrections of OCR and formatting errors

### Provenance

Each operation is recorded with its inputs, its outputs, and the person or tool responsible for it. The records can be viewed as a timeline or a graph.

## Getting Started

- [Installation](getting-started/installation.md)
- [First Login](getting-started/first-login.md)
- [Frequently Asked Questions](faq.md)

Problems can be reported on [GitHub](https://github.com/MatLab-Research/OntExtract/issues).
