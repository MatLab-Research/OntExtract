# Period-Aware Embeddings

Historical texts differ from modern texts in vocabulary and spelling. The period-aware method selects an embedding model for each document from its domain, its publication year, or the words it contains.

## Generate Embeddings

1. Open the experiment and select **Document Pipeline**.
2. Select the process icon of a document.
3. Select **Period-Aware Embeddings**.
4. Select **Run Selected Tools**.

The method can also be recommended in an [orchestrated run](llm-orchestration.md).

## Model Selection

The first rule that applies determines the model:

1. **Domain**: a model for the domain, if a domain is given
2. **Year**: a model for the publication year
3. **Text**: a model chosen by archaic or technical words in the text
4. **Default**: the general model

### Models by Year

| Publication year | Model | Dimensions |
|------------------|-------|------------|
| Before 1850 | `all-mpnet-base-v2` | 768 |
| 1850 to 1949 | `all-mpnet-base-v2` | 768 |
| 1950 to 1999 | `all-MiniLM-L6-v2` | 384 |
| 2000 and later | `all-mpnet-base-v2` | 768 |

### Models by Domain

| Domain | Model |
|--------|-------|
| **Scientific** | `allenai/scibert_scivocab_uncased` |
| **Legal** | `nlpaueb/legal-bert-base-uncased` |
| **Biomedical** | `dmis-lab/biobert-base-cased-v1.1` |

OntExtract uses `all-MiniLM-L6-v2` if the selected model is not installed.

### Selection by Text

A document without a domain and a year is checked for two groups of words:

| Group | Words |
|-------|-------|
| **Archaic** | thou, thee, thy, thine, hath, doth, whence, wherefore, wherein, whereby, heretofore, hereunto, notwithstanding |
| **Technical** | hypothesis, methodology, parameter, coefficient, algorithm, paradigm, empirical, statistical, quantitative, qualitative |

One archaic word selects the model for 1850 to 1949. Three or more technical words select the scientific model.

The archaic words belong to two classes that are characteristic of Early Modern English. The first class consists of the second-person singular pronouns and the verb forms *hath* and *doth* (Burnley, 2000; Wales, 1996). The second class consists of pronominal adverbs, which also occur in legal English. Archer et al. (2015) describe the normalization of such forms in Early Modern English corpora, and Piotrowski (2012) gives an overview of language processing for historical texts.

## Install the Models

The Docker image includes the two general models. In a manual installation, download them once:

```bash
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2'); SentenceTransformer('all-mpnet-base-v2')"
```

The domain models are optional. Pass the name of a model from the table above to `SentenceTransformer` to download it.

## Read the Results

The **Embeddings** results page shows these values for each document:

| Value | Meaning |
|-------|---------|
| **Model** | Model that generated the vectors |
| **Dimensions** | Length of each vector |
| **Chunks** | Number of vectors |
| **Period** | Period or domain that selected the model |
| **Selection confidence** | Fixed value for the rule that applied, from 0.5 for the default to 0.9 for a domain |

## Drift Classes

Drift between two embeddings is the cosine distance between them.

| Class | Distance |
|-------|----------|
| **Stable** | Up to 0.2 |
| **Minor change** | Above 0.2 and up to 0.4 |
| **Moderate drift** | Above 0.4 and up to 0.7 |
| **Major shift** | Above 0.7 |

## Limitations

- The general models are trained on modern text. No model in the table is trained on texts from a historical period.
- Vectors with different dimensions cannot be compared. Documents from 1950 to 1999 have vectors of a different length than documents from other periods. Use **Local Embeddings** to compare documents across these periods.
- The check for archaic words also matches parts of longer words, such as "thou" in "without". Add a publication date so that the year determines the model.

## References

- Archer, D., Kytö, M., Baron, A., & Rayson, P. (2015). Guidelines for normalising Early Modern English corpora: Decisions and justifications. *ICAME Journal*, 39, 5-24.
- Burnley, D. (2000). *The History of the English Language: A Source Book* (2nd ed.). Longman.
- Piotrowski, M. (2012). *Natural Language Processing for Historical Texts*. Morgan & Claypool.
- Wales, K. (1996). *Personal Pronouns in Present-Day English*. Cambridge University Press.

## Related Guides

- [Process Documents](document-processing.md)
- [Create Temporal Experiment](create-temporal-experiment.md)
- [View Results](view-results.md)
