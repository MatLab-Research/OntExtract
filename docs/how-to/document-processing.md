# Process Documents

Documents are processed within an experiment. The first operation creates an experimental version of the document, and the results are linked to that version. The original remains unchanged.

## Operations

| Operation | Result | Method |
|-----------|--------|--------|
| **Paragraph Segmentation** | Paragraphs | NLTK |
| **Sentence Segmentation** | Sentences | NLTK Punkt |
| **Local Embeddings** | Vectors with 384 dimensions | sentence-transformers |
| **Period-Aware Embeddings** | Vectors with 384 or 768 dimensions | Model selected by document year or domain |
| **OpenAI Embeddings** | Vectors with 3072 dimensions | OpenAI API |
| **Named Entities + Concepts** | Entities and noun phrases | spaCy |
| **Definition Extraction** | Terms and their definitions | Pattern matching and spaCy |
| **Temporal Extraction** | Dates and periods | spaCy and regular expressions |

## Process a Document

1. Open the experiment and select **Document Pipeline**.
2. Leave **Processing Mode** set to **Manual**.
3. Select the process icon of a document.
4. Select the operations.
5. Select **Run Selected Tools**.

![Document Pipeline](../assets/images/screenshots/experiment-pipeline-content.png)

| Button | Runs |
|--------|------|
| **Run Selected Tools** | Selected operations |
| **Run Local Tools** | All operations that do not call an external API |
| **Run All Tools** | All operations, including OpenAI embeddings |

An operation that has run is marked as **Already applied**. The previous and next buttons open the other documents of the experiment. [LLM Orchestration](llm-orchestration.md) processes all documents of an experiment in one run.

## Segmentation

Segmentation divides the text into paragraphs or sentences and stores the position of each segment. Both methods can be applied to the same document.

**Paragraph Segmentation** is selected automatically with an embedding method or definition extraction if it has not run. Clear it to process the document without segments.

## Embeddings

An embedding is a vector that represents the meaning of a text. OntExtract stores one vector for the document and one for each segment. Without segments, only the document vector is stored.

| Method | Use |
|--------|-----|
| **Local** | Modern general text |
| **Period-Aware** | Historical texts and texts from a specialized domain |
| **OpenAI** | Vectors from an external model, which requires `OPENAI_API_KEY` |

Vectors from different models cannot be compared with each other. Use one method for all documents that are compared. [Period-Aware Embeddings](period-aware-embeddings.md) describes the model selection.

## Entity Extraction

The entity labels come from the spaCy model for English. Common labels are:

| Label | Contents |
|-------|----------|
| `PERSON` | People |
| `ORG` | Organizations |
| `GPE` | Countries, cities, and states |
| `DATE` | Dates and periods |
| `WORK_OF_ART` | Titles of works |
| `CONCEPT` | Noun phrases that are not named entities |

## Definition Extraction

Definitions are found by these patterns:

| Pattern | Form | Confidence |
|---------|------|------------|
| `dictionary` | X. Signifies Y, with the term in capital letters | 0.90 |
| `explicit_definition` | X is defined as Y | 0.90 |
| `explicit_reference` | X refers to Y, X denotes Y | 0.85 |
| `acronym` | IRA (Information Retrieval Agent) | 0.85 |
| `meaning` | X means Y | 0.80 |
| `meaning` | X represents Y | 0.75 |
| `meaning` | X describes Y | 0.70 |
| `also_known_as` | X (also known as Y) | 0.80 |
| `ie_explanation` | X (i.e., Y) | 0.75 |
| `appositive` | X, a Y, found with dependency parsing | 0.70 |
| `copula` | X is a Y | 0.65 |

A pattern is used if its confidence reaches the **Confidence Threshold** in [Settings](settings.md#nlp-tools). The default threshold of 0.70 excludes the `copula` pattern.

These rules remove incorrect matches:

- The initial letters of the expansion must match the acronym, which has two to six capital letters
- A term has at most three words
- A definition has 10 to 200 characters
- Citations and lists of years are rejected

## Temporal Extraction

Temporal extraction finds dates, years, decades, centuries, and relative expressions such as "recently". Each result has a position in the text and, if the expression can be parsed, a normalized value.

## LLM Text Cleanup

Text cleanup sends the text to the Anthropic API and proposes corrections of recognition errors, spelling, and formatting. It requires `ANTHROPIC_API_KEY`.

1. Open the document, select the three-dot menu, and choose **Clean with LLM**. In the Document Pipeline, select the broom icon of the document.
2. Wait for the comparison to appear. Long documents can take several minutes.
3. Select individual changes to accept or reject them, or use **Accept All** and **Reject All**.
4. Select **Save Changes**.

The accepted changes are saved as a new version of type **Cleaned**. Run cleanup before the other operations, because their results refer to positions in the text.

## Limitations

- The spaCy model is trained on modern general English. Results for historical and technical texts need to be checked.
- Definition extraction finds only definitions that follow one of the patterns.
- Text cleanup can change spellings that are correct for the period of the document. Check each change before saving.

## Troubleshooting

| Problem | Action |
|---------|--------|
| An operation returns no results | Confirm that the document has text |
| OpenAI embeddings fail | Confirm that `OPENAI_API_KEY` is set on the server |
| Local embeddings fail | [Download the models](../getting-started/installation.md#python-environment) |
| **Clean with LLM** is not shown | Confirm that `ANTHROPIC_API_KEY` is set on the server |

## Related Guides

- [Period-Aware Embeddings](period-aware-embeddings.md)
- [LLM Orchestration](llm-orchestration.md)
- [View Results](view-results.md)
