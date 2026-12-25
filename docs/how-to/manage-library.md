# Manage the Library

The library contains two kinds of sources:

- **Documents** are the primary texts to analyze
- **References** are dictionary entries and other texts that define a term

## Browse Sources

Go to **Library** > **Sources**. The tabs **All**, **Documents**, and **References** filter the list, which shows 10 sources per page.

![Sources list](../assets/images/screenshots/documents-list-content.png)

Each card shows the title, the type, the latest version number, the available bibliographic metadata, and the beginning of the text.

## Document Versions

Processing creates new versions of a document and leaves the original unchanged. Select the **versions** button on a card to list the versions with their creation times. **View Latest** opens the most recent one.

| Type | Created by |
|------|------------|
| **Original** | Upload |
| **Processed** | A processing operation outside an experiment |
| **Experimental** | Processing within an experiment |
| **Cleaned** | LLM text cleanup |

## Document Details

Select the title of a document to open its page. The version menu below the title switches between versions.

| Section | Contents |
|---------|----------|
| **Document Metadata** | Bibliographic fields and the **Edit Metadata** button |
| **Content** | Text of the selected version |
| **Provenance** | Links to the graph and the timeline of the document |
| **Statistics** | Number of words, characters, experiments, and processing results |
| **Related Experiments** | Experiments that use this version or any version |
| **Metadata Provenance** | Source of each metadata field |

## Edit Metadata

1. Open the document.
2. Expand **Document Metadata** and select **Edit Metadata**.
3. Change the fields.
4. Save the changes.

Metadata belongs to the original version, and all versions of the document show the same values. The text of a document cannot be edited on this page. [LLM text cleanup](document-processing.md#llm-text-cleanup) creates a version with corrected text.

## Delete Documents

### One Document

1. Open the document.
2. Select the three-dot menu, then **Delete**.
3. Confirm the deletion.

A document that is used in an experiment cannot be deleted. Remove it from the experiment first, or delete the experiment.

### All Versions of a Document

The three-dot menu shows **Delete All Versions** if a document has more than one version. This option removes the original and each version derived from it.

### All Documents

Administrators can remove all documents:

1. Go to **Library** > **Sources**.
2. Select **Delete All Documents**.
3. Type `DELETE ALL` and confirm.

!!! warning
    This action removes all documents, files, processing results, and provenance records. It cannot be undone.

## Related Guides

- [Upload Documents](upload-documents.md)
- [Create Temporal Experiment](create-temporal-experiment.md)
- [Process Documents](document-processing.md)
