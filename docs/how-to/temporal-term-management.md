# Manage Temporal Terms

The temporal term manager is the page for the timeline of a temporal evolution experiment. It shows document years, named periods, and semantic change events for the focus term.

## Open the Manager

1. Go to **Experiments** and open a temporal evolution experiment.
2. Select **Manage** in the **Temporal Periods** card. The button is **Define Periods** if the timeline is empty.

![Temporal term manager](../assets/images/screenshots/temporal-term-manager-content.png)

## Generate Markers from Document Dates

Select **Auto-generate from document dates** and confirm. The manager adds one marker for each publication year and lists the documents of that year on its card. The badge below the button shows how many documents have a publication date.

## Add an Element

1. Select **Add Element**.
2. Choose the element type.
3. Complete the form and select **Save**.

![Form for a temporal element](../assets/images/screenshots/temporal-add-element-modal-content.png)

### Document Artifact

A document artifact marks a year and the documents that belong to it.

### Named Period

A named period covers a range of years.

| Field | Contents |
|-------|----------|
| **Period Type** | Type from the ontology, such as Historical Period, Disciplinary Era, or Technological Epoch |
| **Name** | Name of the period |
| **Start Year**, **End Year** | First and last year (required) |
| **Description** | Historical context |

### Semantic Event

A semantic event records a change in the meaning of the term.

| Field | Contents |
|-------|----------|
| **Event Type** | Type of change from the ontology (required) |
| **From Year** | Year in which the event started (required) |
| **End Year** | Last year, or empty for a single point in time |
| **Description** | What changed (required) |
| **Related Documents** | Documents that provide evidence for the event |

## Event Types

The form offers these event types from the semantic change ontology, and it shows the definition and the source of the selected type:

Amelioration, Conceptual Bridge, Cultural Shift, Decline, Domain Network, Emergence, Extensional Drift, Inflection Point, Intensional Drift, Label Drift, Lexical Replacement, Pejoration, Semantic Drift, Sense-Level Change, Stable Polysemy, Structural Drift, and Word-Level Change.

## Read the Timeline

Each card shows a year and the documents, period, or event that belongs to it.

| Badge | Meaning |
|-------|---------|
| **ARTIFACT** | Marker generated from a document date |
| **MANUAL** | Marker added by hand |
| **START** | First year of a named period |
| **END** | Last year of a named period |

Changes are saved when an element is added, edited, or deleted.

## Example

A timeline for the word "agent" between 1910 and 2024 can be built in these steps:

1. Generate the markers from the document dates.
2. Add the named period "Computational Agent Era" from 1995 to 2024.
3. Add a Conceptual Bridge event in 1957 for the analysis of intentional action by Anscombe.
4. Add an Inflection Point event in 1995 for the definition of intelligent agents by Wooldridge and Jennings.

## Related Guides

- [Create Temporal Experiment](create-temporal-experiment.md)
- [View Results](view-results.md)
- [Provenance Tracking](provenance-tracking.md)
