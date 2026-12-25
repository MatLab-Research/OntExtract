# Frequently Asked Questions

## General

### What is OntExtract?

OntExtract is a web application that processes documents and records the provenance of each result. It is designed for research on semantic change in historical texts.

### Is an API key required?

No. These functions run without an API key:

- Document upload and management
- Paragraph and sentence segmentation
- Entity, temporal, and definition extraction
- Embeddings from local sentence-transformers models
- Provenance tracking

An Anthropic API key is required for LLM text cleanup, LLM orchestration, and the synthesis of results across documents. An OpenAI API key is required for OpenAI embeddings. Merriam-Webster and the Oxford English Dictionary have their own keys.

### Where is the API key entered?

The key is set as the `ANTHROPIC_API_KEY` environment variable on the server. The **Settings** page shows whether a key was found and has a **Test Connection** button.

### What are the two operating modes?

In standalone mode, all processing uses local NLP libraries. In API-enhanced mode, a language model can also recommend tools for each document and summarize the results. See [LLM Orchestration](how-to/llm-orchestration.md) for the stages of this workflow.

## Document Processing

### Which processing operations are available?

| Operation | Result | Requires |
|-----------|--------|----------|
| Segmentation | Paragraphs or sentences | Nothing |
| Embeddings | Vectors for documents and segments | OpenAI API key for the OpenAI method only |
| Entity extraction | Named entities and noun phrases | Nothing |
| Temporal extraction | Dates and periods | Nothing |
| Definition extraction | Definitions and acronyms | Nothing |
| LLM text cleanup | Corrected text | Anthropic API key |

### Does processing modify the original document?

No. Processing in an experiment creates a new version of the document, and the results are linked to that version. The original version keeps its text.

### What is PROV-O?

PROV-O is the W3C ontology for provenance information. OntExtract uses its concepts to record which tool processed a document, which inputs the tool used, and which outputs it generated. See [Provenance Tracking](how-to/provenance-tracking.md).

## Experiments

### What is a temporal evolution experiment?

A temporal evolution experiment links one focus term to a set of dated documents. The documents are placed on a timeline, where named periods and semantic change events can be added.

### How are documents assigned to years?

Documents are placed by their publication date. A document without a publication date does not appear on a timeline generated from document dates.

## Troubleshooting

### Orchestration does not proceed

1. Confirm that the Celery worker is running.
2. Confirm that Redis accepts connections.
3. Inspect the logs of the application and the worker.

### Processing returns no results

- Confirm that the document has text. A scanned PDF without a text layer has none.
- Open the **Process Document** page and check that the operation is marked as applied.
- Definition extraction returns few results for texts that use terms without defining them.

### LLM features are unavailable

- Confirm that `ANTHROPIC_API_KEY` is set and restart the application after a change.
- Select **Test Connection** on the **Settings** page.
- Check the quota of the API key.
