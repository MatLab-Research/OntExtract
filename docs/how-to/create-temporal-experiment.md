# Create a Temporal Experiment

A temporal evolution experiment links one focus term to a set of dated documents.

## Before You Start

- [Create an anchor term](create-anchor-terms.md) for the word to track
- [Upload documents](upload-documents.md) from the periods to compare, and check their publication dates

## Create the Experiment

1. Go to **Experiments** and select **New Experiment**.
2. Choose **Temporal Evolution** as the **Experiment Type**. The **Focus Term** field appears.
3. Complete the form.
4. Select **Create Experiment**. The Document Pipeline opens.

![New experiment form](../assets/images/screenshots/experiment-new-content.png)

| Field | Contents |
|-------|----------|
| **Focus Term** | Anchor term to track (required) |
| **Experiment Name** | Name shown in the list of experiments (required) |
| **Experiment Type** | **Document Analysis** or **Temporal Evolution** (required) |
| **Description** | Research question and scope, included in the request for LLM recommendations |
| **Source Documents** | Documents to analyze |
| **References** | Dictionary entries to store with the experiment |

A **Document Analysis** experiment processes documents without a focus term or a timeline.

### Add References

Select **Quick Add** in the **References** panel, enter a term, and choose Merriam-Webster (**MW**) or the Oxford English Dictionary (**OED**). The entry is saved as a reference in the library and can be selected for the experiment. The experiment page lists the selected references.

![References panel](../assets/images/screenshots/experiment-new-references-content.png)

## Define the Timeline

1. Open the experiment.
2. Select **Define Periods** in the **Temporal Periods** card. The button is **Manage** if periods exist.
3. Select **Auto-generate from document dates** to add a marker for each publication year.
4. Add named periods and semantic events with **Add Element**.

[Manage Temporal Terms](temporal-term-management.md) describes the element types.

## Process the Documents

Select **Document Pipeline** on the experiment page. The documents can be processed in two ways:

- **Manual**: choose the tools for each document, as described in [Process Documents](document-processing.md)
- **LLM**: request a recommendation for all documents, as described in [LLM Orchestration](llm-orchestration.md)

## View the Results

The **View Results** card on the experiment page opens the definitions, entities, embeddings, segments, and temporal expressions of all documents. See [View Results](view-results.md).

**Continue to Semantic Analysis** in the Document Pipeline opens a timeline of the versions of the focus term, with the definition, the domain, and the source of each version. The button appears when all documents are processed.

## Manage an Experiment

| Action | Effect |
|--------|--------|
| **Edit** | Changes the fields and documents of a draft |
| **Mark Complete** | Locks the experiment |
| **Duplicate** | Creates an editable copy of a completed experiment |
| **Delete** | Removes the experiment |

## Troubleshooting

| Problem | Action |
|---------|--------|
| A document is missing from the timeline | Check its publication date with [Edit Metadata](manage-library.md#edit-metadata) |
| A document has no results | Confirm that it has text, then run the tools on its processing page |
| **Edit** is not shown | Duplicate the experiment if it is marked as complete |

## Related Guides

- [Manage Temporal Terms](temporal-term-management.md)
- [Process Documents](document-processing.md)
- [View Results](view-results.md)
