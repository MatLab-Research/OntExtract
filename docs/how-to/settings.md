# Settings

Administrators open this page with **Settings** in the user menu. The settings apply to all users. Each tab is saved separately with **Save Changes**.

## LLM Integration

![LLM Integration tab](../assets/images/screenshots/settings-llm-content.png)

The page shows whether an API key was found and which model is in use. **Test Connection** sends a short request to the Anthropic API.

| Setting | Default | Description |
|---------|---------|-------------|
| **Enable LLM Template Enhancement** | On | Improves the text generated from prompt templates with a language model |
| **Max Tokens** | 200 | Maximum length of the enhanced text, from 50 to 1000 |

These values are set as environment variables on the server:

| Variable | Description |
|----------|-------------|
| `ANTHROPIC_API_KEY` | API key for all LLM functions |
| `CLAUDE_DEFAULT_MODEL` | Model to use in place of the default |

## NLP Tools

| Setting | Default | Description |
|---------|---------|-------------|
| **Confidence Threshold** | 0.70 | Minimum confidence of extracted definitions, from 0.5 to 0.95 |

The confidence depends on the pattern that matched. [Definition Extraction](document-processing.md#definition-extraction) lists the value of each pattern.

## Prompt Templates

The table lists the Jinja2 templates for experiment descriptions with their category, their variables, and their support for LLM enhancement. The buttons in the last column open a template for viewing or editing.

## Provenance

| Setting | Default | Description |
|---------|---------|-------------|
| **Purge provenance records on delete** | On | Removes provenance records with the deleted object. If the setting is off, the records are kept and marked as invalidated |
| **Show deleted items in timeline by default** | Off | Includes invalidated records in the timeline |

## Processing

![Processing tab](../assets/images/screenshots/settings-processing-content.png)

| Setting | Default | Description |
|---------|---------|-------------|
| **Enable concurrent chunk processing** | On | Sends several parts of a document to the API at the same time |
| **Maximum Concurrent Chunks** | 3 | Number of simultaneous requests, from 1 to 10 |

Text cleanup splits documents of more than 8,000 characters at paragraph boundaries, corrects each part, and joins the parts in their original order. A higher number of simultaneous requests shortens the cleanup of long documents and can exceed the rate limit of the API key.

## Related Guides

- [LLM Orchestration](llm-orchestration.md)
- [Process Documents](document-processing.md)
- [Provenance Tracking](provenance-tracking.md)
