# Provenance Tracking

OntExtract records each operation with the concepts of the W3C PROV-O ontology. The records show which activity generated a result, which inputs it used, and which person or tool was responsible.

## Concepts

| Concept | Meaning | Examples |
|---------|---------|----------|
| **Entity** | Object that is created or used | Document, segment, extracted definition |
| **Activity** | Process that uses or generates entities | Upload, segmentation, entity extraction |
| **Agent** | Person or software responsible for an activity | User, spaCy, language model |

| Relationship | Links |
|--------------|-------|
| `wasGeneratedBy` | An entity to the activity that created it |
| `used` | An activity to its inputs |
| `wasDerivedFrom` | An entity to the entity it is based on |
| `wasAssociatedWith` | An activity to the responsible agent |

## View the Timeline

Go to **Provenance** > **Timeline**. The page lists the activities with the most recent first.

![Provenance timeline](../assets/images/screenshots/provenance-timeline-content.png)

| Filter | Effect |
|--------|--------|
| **Experiment** | Activities of one experiment |
| **Document** | Activities of a document and all its versions |
| **Term** | Activities of one anchor term |
| **Activity Type** | Activities of one type |
| **Show** | Number of activities, from 25 to 200 |
| **Include deleted** | Adds records of deleted objects, for administrators only |

The **Document** list contains original documents. A selection includes the versions that were derived from the document.

### Activity Types

| Group | Types |
|-------|-------|
| **Documents** | `document_upload`, `text_extraction`, `metadata_extraction`, `metadata_extraction_pdf`, `document_save`, `metadata_update`, `metadata_field_update` |
| **Terms** | `term_creation`, `term_update` |
| **Processing** | `document_segmentation`, `embedding_generation`, `entity_extraction`, `temporal_extraction`, `definition_extraction` |
| **Experiments** | `experiment_creation`, `experiment_document_processing`, `tool_execution`, `orchestration_run` |
| **Semantic events** | `semantic_event_creation`, `semantic_event_update`, `semantic_event_deletion` |

## View the Graph

Go to **Provenance** > **Graph View**. The graph shows entities, activities, and agents as nodes and their relationships as edges. It can be exported as a PNG image.

The pages of documents, terms, and experiments have a **Provenance** card with links to their own graph and timeline.

## Document Versions

Processing creates a new version of a document, which is linked to its original with `wasDerivedFrom`. [Manage the Library](manage-library.md#document-versions) lists the version types.

The form for a new experiment lists original documents only. The experiment works on its own versions of these documents.

## Repeat an Analysis

Segmentation and the local extraction tools return the same results for the same text, tool version, and parameters. The provenance record contains the method and the parameters of each operation.

Results of a language model can differ between runs. For an orchestrated run, OntExtract stores the recommendations, the confidence scores, the changes made during the review, and the tools that were executed. **Download JSON** on the results page of the run exports this record in PROV-O form.

## Deleted Objects

The setting **Purge provenance records on delete** determines whether provenance records are removed with a deleted object or kept and marked as invalidated. See [Settings](settings.md#provenance).

## Related Guides

- [Process Documents](document-processing.md)
- [View Results](view-results.md)
- [LLM Orchestration](llm-orchestration.md)
