# LLM Orchestration

In an orchestrated run, a language model recommends processing tools for each document of an experiment. OntExtract then runs the tools and requests a summary of the results across documents.

## Before You Start

- The `ANTHROPIC_API_KEY` environment variable is set on the server
- The Celery worker is running
- The experiment has documents with extracted text

## Start a Run

1. Open the experiment and select **Document Pipeline**.
2. Set **Processing Mode** to **LLM**.
3. Leave **Review recommendations before processing** selected to check the recommendations before the tools run.
4. Select **LLM Analyze**.

![Document Pipeline in LLM mode](../assets/images/screenshots/experiment-orchestration-content.png)

## Stages

| Stage | Description |
|-------|-------------|
| **Analyze** | The model receives the experiment description, the focus term, and information about the documents |
| **Recommend** | The model returns a list of tools for each document, its reasoning, and a confidence score |
| **Review** | The recommendations are approved, changed, or rejected |
| **Execute** | OntExtract runs the approved tools on each document |
| **Synthesize** | The model summarizes the results across documents |

If **Review recommendations before processing** is cleared, the recommendations are approved automatically and the tools start without a review.

## Review the Recommendations

The review page shows the goal of the experiment, the reasoning for the strategy, the temporal markers, and the recommended tools for each document.

1. Read the recommendation for each document.
2. Select **Edit** to add or remove tools.
3. Remove temporal markers that do not belong in the timeline.
4. Enter notes about the changes. The notes are stored with the run.
5. Select **Approve & Execute**, or select **Reject** to stop the run.

[Process Documents](document-processing.md) describes the tools.

## View the Results

A banner in the Document Pipeline links to the results when the run is complete. The results page shows the processing status of each document and the synthesis. In a temporal evolution experiment, the synthesis includes a card for each term with its use in each period.

**Download JSON** exports the PROV-O record of the run.

## Run States

| State | Meaning |
|-------|---------|
| `analyzing` | The experiment is being analyzed |
| `recommending` | The recommendations are being generated |
| `reviewing` | The recommendations are ready for review |
| `executing` | The tools are running |
| `synthesizing` | The summary is being generated |
| `completed` | The run is finished |
| `failed` | An error stopped the run |
| `cancelled` | The run was rejected or cancelled |

## Limitations

- Recommendations can differ between two runs with the same input.
- The synthesis is generated text. Check its statements against the extracted data before citing them.
- The recommendations are based on titles, metadata, and the experiment description. The model does not receive the text of the documents at this stage.
- The synthesis request contains extracted results. Each run therefore sends parts of the documents to the Anthropic API and creates API costs.

## Troubleshooting

| Problem | Action |
|---------|--------|
| **LLM** mode is unavailable | Check the API key status on the **Settings** page |
| The run does not proceed | Confirm that the Celery worker and Redis are running, and inspect the log of the worker |
| The recommendations do not suit the documents | Add publication dates and a more specific experiment description, then start a new run |

## Related Guides

- [Create Temporal Experiment](create-temporal-experiment.md)
- [Process Documents](document-processing.md)
- [View Results](view-results.md)
