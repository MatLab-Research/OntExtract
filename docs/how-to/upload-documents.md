# Upload Documents

The upload page accepts PDF files of up to 16 MB. An administrator can change the size limit with the `MAX_CONTENT_LENGTH` environment variable, which is given in bytes.

## Upload a Document

1. Go to **Library** > **Add Source**, or select **Upload Document** in the sources list.
2. Drop a PDF file on the page, or select **Browse Files**.
3. Enter a title, a date, or authors if the extracted values should be replaced.
4. Select **Upload and Extract Metadata**.
5. Check the metadata in the form that opens.
6. Select **Confirm and Save Document**.

![Upload page](../assets/images/screenshots/upload-content.png)

## Automatic Metadata Extraction

OntExtract looks for an identifier or a title in the PDF and queries academic databases with it. The methods are tried in this order:

1. **arXiv ID** from the filename or the text, looked up in Semantic Scholar
2. **DOI** from the text, looked up in Semantic Scholar and then CrossRef
3. **Title and authors** from the text, searched in CrossRef
4. **PDF properties** embedded in the file
5. **Filename**, used as the title

| Database | Coverage | Fields |
|----------|----------|--------|
| **Semantic Scholar** | arXiv papers and preprints | Title, authors, year, abstract |
| **CrossRef** | Published articles and books | Title, authors, journal, volume, pages, DOI |

A badge next to each field shows the source of its value.

| Badge | Source |
|-------|--------|
| Green | CrossRef |
| Blue | Semantic Scholar |
| Yellow | PDF file |
| Cyan | Value entered by the user |

Recent and very old publications are often missing from both databases.

### Enter Metadata Manually

Clear **Automatic metadata extraction** to skip the database queries. The form then shows the complete list of fields. This option suits unpublished documents and historical texts that are not indexed.

## Metadata Fields

| Group | Fields |
|-------|--------|
| **Basic** | Title, Date, Authors |
| **Publication** | Editor, Edition, Journal, Container Title, Volume, Issue, Pages, Series, Publisher, Publication Place |
| **Identifiers** | DOI, URL, ISBN, ISSN, Access Date |
| **Additional** | Entry Term, Document Type, Abstract, Notes |

The date can be a year, a year and month, or a full date, such as `1910`, `1910-03`, or `1910-03-15`. Temporal evolution experiments place documents by this date.

## Several Copies of One Work

Each upload creates a separate document, and OntExtract does not link documents with the same DOI or title. A preprint and its published version are therefore two documents. Delete a duplicate from its document page.

## Scanned Documents

A scanned PDF needs a text layer, because OntExtract does not perform character recognition. [LLM text cleanup](document-processing.md#llm-text-cleanup) can correct recognition errors in an existing text layer.

## Troubleshooting

| Problem | Action |
|---------|--------|
| The upload fails | Check the file size and format, and confirm that you are logged in |
| The document has no text | Add a text layer with OCR software and upload the file again |
| The publication date is wrong | Correct it with [Edit Metadata](manage-library.md#edit-metadata) |

## Related Guides

- [Manage the Library](manage-library.md)
- [Create Anchor Terms](create-anchor-terms.md)
- [Create Temporal Experiment](create-temporal-experiment.md)
- [Process Documents](document-processing.md)
