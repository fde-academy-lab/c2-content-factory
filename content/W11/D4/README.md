# W11 Thursday: vector search at scale, and data beyond one vector store

How does a database find the nearest vectors among millions, why does retrieval still fail, and what do you do when the answer sits in a table, a graph or another store? Two sessions on the same bank policies as Wednesday.

## What was covered in class

| Session | Topic | Open |
|---|---|---|
| Morning | Vector stores against vector databases | `1_in_class_training_content/notebooks/C2_W11_D04_s7_01_vector_search_at_scale.ipynb` |
| Morning | The worst case: compare the question with every vector | the same notebook |
| Morning | Locality-sensitive hashing: buckets | the same notebook |
| Morning | Clustering indexes: centroids and k-means | the same notebook |
| Morning | Rate limits, regions, latency and failover in production | the same notebook |
| Morning | Top-k against a similarity threshold, and BM25 for exact words | `1_in_class_training_content/notebooks/C2_W11_D04_s7_02_when_retrieval_fails.ipynb` |
| Morning | Why retrieval fails: k too small, duplicates, noise, spread-out answers, answers in tables | the same notebook |
| Morning | Fixing the question: multi-query, sub-questions, step-back | the same notebook |
| Morning | Versioned prompt templates, contextual compression, MMR, query routing | the same notebook |
| Afternoon | Structured data: text-to-SQL with a plan and a guard, fact and dimension tables | `1_in_class_training_content/notebooks/C2_W11_D04_s8_01_tables_and_graphs.ipynb` |
| Afternoon | Graph databases, Cypher and multi-hop questions | the same notebook |
| Afternoon | Iterative retrieval with a loop cap, against decomposition | `1_in_class_training_content/notebooks/C2_W11_D04_s8_02_langchain_retrievers_and_routing.ipynb` |
| Afternoon | Routing across separate stores by domain and role | the same notebook |
| Afternoon | LangChain retrievers: a vector store as a retriever, MMR, MultiQueryRetriever, contextual compression | the same notebook |

## Before the first notebook

Run this once in a Codespace. Nothing needs a GPU.

```bash
pip install -r content/W11/D4/1_in_class_training_content/notebooks/C2_W11_D04_requirements.txt
```

- Every notebook finds this day's `data/` and `prompts/` folders by itself, so run it from its own folder.
- Every notebook is saved with its outputs, so you can read it before you run it.
- The notebooks embed with GloVe vectors by default (128 MB the first time, reused from Mon 14 Dec), so they run offline. Set `EMBEDDER = "minilm"` near the top of a notebook to compare with `all-MiniLM-L6-v2`.
- Cells that call a model need the `OPENROUTER_API_KEY` Codespaces secret. Without it they print the prompt they would send.
- The reranker cells download a small cross-encoder (about 80 MB) the first time.

## After class

| What | Where |
|---|---|
| Study notes for the morning, start here | `3_study_material_for_students/C2_W11_D04_s7_study_notes.pdf` |
| Study notes for the afternoon | `3_study_material_for_students/C2_W11_D04_s8_study_notes.pdf` |
| Homework set in class, split by roll number as announced: one half builds a baseline text-to-SQL over four tables (one fact, three dimension), the other half a baseline step-back | `1_in_class_training_content/notebooks/C2_W11_D04_s8_01_tables_and_graphs.ipynb` and `1_in_class_training_content/notebooks/C2_W11_D04_s7_02_when_retrieval_fails.ipynb` for the patterns |
| `data/` and `prompts/` | Six bank policies (three also as PDFs), a seventh policy to add later, three staff-only documents, a 20-question golden set, 30 labelled customer messages, and the versioned prompt templates. `outputs/` and `chroma_db/` appear when you run the notebooks. |

## The order to study in

1. Read the morning notes up to the first "Practise it" pointer, then run the two `s7_` notebooks in number order. Predict each result before you run the cell.
2. Read the afternoon notes and run the two `s8_` notebooks.
3. Build your half of the homework.
4. Do the "Your turn" cells at the end of each notebook, then finish with the Interview corner in each set of notes.
