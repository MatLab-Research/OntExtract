# OntExtract

OntExtract is a web application for processing documents and studying how the meaning of terms changes over time. PROV-O provenance concepts are part of the database schema, and each processing operation stores its output with a record of the source document, the tool, and the user.

The system was presented at the Joint Conference on Digital Libraries (JCDL 2025), December 15-19, 2025.

- **Documentation:** [matlab-research.github.io/OntExtract](https://matlab-research.github.io/OntExtract/)
- **Live system:** [ontextract.ontorealm.net](https://ontextract.ontorealm.net)
- **Paper:** [OntExtract_JCDL2025.pdf](papers/OntExtract_JCDL2025.pdf)

## Research Workflow

An experiment links a set of documents to the terms under study. Different processing strategies can be applied to the same documents, and the results can be compared.

| Step | Task | Guide |
|------|------|-------|
| 1 | Create anchor terms, with context anchors and versions for each period | [Create anchor terms](docs/how-to/create-anchor-terms.md) |
| 2 | Upload source documents from different periods | [Upload documents](docs/how-to/upload-documents.md) |
| 3 | Create an experiment and define its periods | [Create a temporal experiment](docs/how-to/create-temporal-experiment.md) |
| 4 | Request a processing strategy from the language model (optional) | [LLM orchestration](docs/how-to/llm-orchestration.md) |
| 5 | Run the selected tools | [Process documents](docs/how-to/document-processing.md) |
| 6 | Inspect the results and their provenance | [View results](docs/how-to/view-results.md) |

## Operational Modes

**Standalone mode** runs without an external API. Users select the tools in the interface, and processing uses spaCy, NLTK, and sentence-transformers on the local machine.

**API-enhanced mode** is available when an Anthropic API key is set. It adds LLM text cleanup and an orchestration workflow with five stages:

1. **Analyze:** the language model receives the experiment description and document metadata, and returns the research goals and focus terms.
2. **Recommend:** the language model returns a set of tools for each document, with a rationale and a confidence score.
3. **Review:** the researcher approves, modifies, or rejects the strategy.
4. **Execute:** OntExtract runs the approved tools on the documents in parallel.
5. **Synthesize:** the language model generates a summary of patterns across the documents.

By default, no tool runs until a researcher has approved the strategy. The same processing tools are used in both modes, and the review decision is stored with the orchestration run.

## Processing Tools

| Tool | Output | Implementation |
|------|--------|----------------|
| Segmentation | Paragraphs, sentences, or groups of sentences | Regular expressions, NLTK, or spaCy |
| Entity extraction | People, places, organizations, and noun phrases | spaCy `en_core_web_sm`, NLTK, or Google Gemini |
| Temporal extraction | Dates, decades, centuries, and named periods | spaCy date entities and regular expressions |
| Definition extraction | Terms with their definitions | Pattern matching for eight types of definition |
| Embedding generation | Vectors for similarity comparison | sentence-transformers, with a model selected by document year or domain, or the OpenAI API |
| Term drift | A score between 0 and 1 for two versions of a term | Share of context anchors that differ (Jaccard distance) |
| LLM text cleanup | A corrected version of the document text | Claude, with each change shown for review |

Definitions from the Oxford English Dictionary and Merriam-Webster can be added to terms. These dictionaries, Gemini, and OpenAI each require their own API credentials.

## Provenance

OntExtract records entities, activities, and agents according to the W3C PROV-O model. Agents include users, processing tools, and language models. The relations `wasDerivedFrom`, `wasGeneratedBy`, `used`, and `wasAssociatedWith` connect each result to its source document and to the operation that produced it. Failed orchestration runs are recorded as well.

Provenance is shown as a timeline and as a graph. The graph can be exported as an image, and the provenance of an orchestration run is available as JSON. The [provenance guide](docs/how-to/provenance-tracking.md) describes the views.

## Semantic Change Ontology

Semantic change events in an experiment are annotated with types from the [Semantic Change Ontology](ontologies/semantic-change-ontology-v2.ttl). The ontology has 34 classes based on the literature on lexical semantic change and ontology drift. Event types include pejoration, amelioration, linguistic drift, intensional drift, extensional drift, lexical emergence, and lexical obsolescence.

## Installation

### Live System

The live system requires no installation. Sign in with the username `demo` and the password `demo123` to open the experiment on the term "agent", which covers documents from 1910 to 2024.

### Docker

```bash
git clone https://github.com/MatLab-Research/OntExtract.git
cd OntExtract
docker-compose up -d
```

The application is then available at `http://localhost:8765`, with the default login `admin` and `admin123`.

To use API-enhanced mode, add the key to a file named `.env` in the same directory before starting the services:

```bash
ANTHROPIC_API_KEY=your-key
```

The Compose file is a development configuration. Change the administrator password, the database password, and `SECRET_KEY` before the application is made available to other users. [DOCKER_SETUP.md](DOCKER_SETUP.md) covers configuration, logs, backups, and troubleshooting.

### Manual Installation

Manual installation requires Python 3.12, PostgreSQL 14 or later with pgvector, and Redis 6 or later. Follow the [manual installation steps](DOCKER_SETUP.md#manual-installation-alternative) with one change. On a new database, run these commands in place of `flask db upgrade`:

```bash
python -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all()"
flask db stamp head
```

The migrations update an existing database and cannot create the first schema. Use `flask db upgrade` for later updates.

### Embedding Models

OntExtract loads embedding models from the local cache and does not download them. Run this command once to download the two models used for period-aware embeddings:

```bash
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2'); SentenceTransformer('all-mpnet-base-v2')"
```

With Docker, run the command in the `web` container and in the `celery` container by placing `docker-compose exec web` or `docker-compose exec celery` before it. The models have to be downloaded again when a container is recreated.

## Tests

The tests require a PostgreSQL database with the pgvector extension, separate from the application database.

```bash
export TEST_DATABASE_URL=postgresql://user:password@localhost:5432/ontextract_test
pytest
```

## Architecture

| Component | Technology |
|-----------|------------|
| Web application | Flask, Bootstrap 5 |
| Database | PostgreSQL with pgvector, SQLAlchemy |
| Background tasks | Celery, Redis |
| Orchestration | LangGraph, Claude |
| Language processing | spaCy, NLTK, sentence-transformers |

## Limitations

- The processing tools use English-language models.
- Each analysis covers individual terms, not phrases.
- The accuracy of entity extraction depends on how closely the documents match the training data of the spaCy model. Results from historical and technical texts should be checked.
- Orchestration requires the Anthropic API, and its recommendations can differ between runs.

## Citation

Christopher B. Rauch, Hyung Wook Choi, and Mat Kelly. "OntExtract: PROV-O Provenance Tracking for Document Analysis Workflows." Joint Conference on Digital Libraries (JCDL), 2025.

## License

OntExtract is available under the [MIT License](LICENSE).
