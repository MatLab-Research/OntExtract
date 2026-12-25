# Create Anchor Terms

An anchor term is a word or phrase whose meaning is tracked across periods. It has a reference definition, a citation, and a list of related words. The word "agent", for example, has different meanings in commercial law, philosophy, and artificial intelligence.

## Create a Term from a Dictionary

1. Go to **Library** > **Terms** and select **Add New Anchor Term**.
2. Select a service on the **Connected Services** tab and enter the search term.
3. Select an entry from the results. The button is **Use This Definition**, **Use This Entry**, or **Use This Synset**, depending on the service.
4. Check the fields that were filled in.
5. Enter a **Research Domain**.
6. Select **Create Term**.

![Connected Services tab](../assets/images/screenshots/term-add-connected-services-content.png)

| Service | Contents | Configuration |
|---------|----------|---------------|
| **Merriam-Webster Dictionary** | American English definitions | `MERRIAM_WEBSTER_DICTIONARY_API_KEY` |
| **Merriam-Webster Thesaurus** | Synonyms and antonyms | `MERRIAM_WEBSTER_THESAURUS_API_KEY` |
| **Oxford English Dictionary** | Historical definitions of English words | `OED_USE_API`, `OED_APP_ID`, `OED_ACCESS_KEY` |
| **WordNet** | Synonym sets and their relations | None |

The administrator sets these environment variables on the server.

## Create a Term Manually

1. Open the **Manual Entry** tab.
2. Complete the form.
3. Select **Create Term**.

| Field | Contents | Example |
|-------|----------|---------|
| **Term Text** | Word or phrase to track | agent |
| **Source Type** | Kind of source, such as corpus, dictionary, or technical standard | Dictionary |
| **Meaning Description** | Reference definition | A person who acts for another |
| **Context Anchors** | Related words, separated by commas | principal, authority, representative |
| **Corpus Source** | Name of the source | Merriam-Webster |
| **Source Citation** | Citation of the source (required) | Merriam-Webster.com Dictionary, s.v. "agent" |
| **Research Domain** | Field of study | Law |
| **Additional Notes** | Other information | Commercial sense only |

### Context Anchors

Context anchors are words that occur with the term in the described sense. A dictionary entry can supply them, and the **Thesaurus** button adds synonyms. They can also be typed into the field.

The drift between two versions of a term is the share of context anchors that differ between the versions.

## Choose Suitable Terms

- Use the base form of the word, such as "agent" for "agents"
- Choose a term that occurs in most of the documents
- Enter a phrase, such as "artificial intelligence", if its parts have a different meaning

## View and Edit a Term

Select a term in the list to see its definition, citation, versions, and statistics. **Provenance** links to the graph and the timeline of the term.

![Term page](../assets/images/screenshots/term-detail-content.png)

The creator of a term and administrators can change it with **Edit Term**. A change applies to all experiments that use the term.

## Find Terms

The list of terms can be searched by text and filtered by **Status** and **Research Domain**.

## Delete a Term

Administrators can delete terms:

1. Go to **Library** > **Terms**.
2. Select the trash icon of the term.
3. Confirm the deletion.

!!! warning
    The deletion also removes all versions of the term. It cannot be undone.

## Related Guides

- [Create Temporal Experiment](create-temporal-experiment.md)
- [Upload Documents](upload-documents.md)
