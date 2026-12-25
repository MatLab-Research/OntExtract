# View Results

The results pages of an experiment combine the extracted data of all its documents.

## Open the Results

1. Go to **Experiments** and open the experiment.
2. Select a result type in the **View Results** card.

| Page | Contents |
|------|----------|
| **Definitions** | Terms, definitions, patterns, and confidence scores |
| **Entities** | Named entities and noun phrases with their context |
| **Embeddings** | Model, dimensions, and number of vectors for each document |
| **Segments** | Paragraphs and sentences with their length |
| **Temporal** | Dates and periods with their position and normalized value |

Each page can be filtered by document. The **Process Document** page has links to the results of a single document.

## Definitions

![Definitions page](../assets/images/screenshots/results-definitions-content.png)

The page shows the term, the definition, the publication year of the document, and the [pattern](document-processing.md#definition-extraction) that matched. **Min Confidence** hides definitions below a score. The score is a fixed value for each pattern.

## Entities

![Entities page](../assets/images/screenshots/results-entities-content.png)

The buttons above the list filter the entities by label. Named entities have a confidence score of 0.85 and noun phrases a score of 0.65. These scores are fixed values and do not measure the accuracy of a single result.

## Temporal Expressions

![Temporal expressions page](../assets/images/screenshots/results-temporal-content.png)

The page lists each expression with its type and its position in the text. A normalized value contains the parts of the date that the text states, such as `1857`, `1890-03`, or `1957-05-12`.

## Results of an Orchestrated Run

1. Open the **Document Pipeline** of the experiment.
2. Select **View Results** in the banner of the completed run.

The page shows the operations for each document and the generated synthesis. See [LLM Orchestration](llm-orchestration.md).

## Export

| Data | Format | Location |
|------|--------|----------|
| Temporal expressions | CSV, JSON | **Temporal** page of the experiment |
| Segments, entities, and definitions | CSV | Results of a single document |
| Provenance record of an orchestrated run | JSON | Results page of the run |
| Provenance graph | PNG | **Provenance** > **Graph View** |

## Troubleshooting

| Problem | Action |
|---------|--------|
| A results page is empty | Check the applied operations in the **Document Pipeline** |
| A document is missing | Clear the document filter, and confirm that the operation ran for the document |

## Related Guides

- [Process Documents](document-processing.md)
- [LLM Orchestration](llm-orchestration.md)
- [Provenance Tracking](provenance-tracking.md)
