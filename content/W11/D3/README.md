# W11 Wednesday: RAG end to end, then loading and chunking

Why can a model not answer from the bank's own policies, and how do those policies become chunks it can search? Two sessions on six policy documents of one bank.

## What was covered in class

| Session | Topic | Open |
|---|---|---|
| Morning | What a bare LLM cannot know: the knowledge cutoff and the context window | `1_in_class_training_content/notebooks/C2_W11_D03_s5_01_rag_end_to_end.ipynb` |
| Morning | Indexing: chunks with IDs, embeddings, a store holding the text and the vector | the same notebook |
| Morning | Retrieval: the question as a vector, similarity, top-k | the same notebook |
| Morning | Augment and generate: the prompt template, and why the model gets text, never vectors | the same notebook |
| Morning | A new document added without rebuilding the index | the same notebook |
| Morning | LangChain loaders and splitters: chunk size, overlap, recursive, Markdown and code splitters | `1_in_class_training_content/notebooks/C2_W11_D03_s6_01_loading_and_chunking.ipynb` |
| Afternoon | Choosing a chunk size from the average paragraph, and when overlap helps | `1_in_class_training_content/notebooks/C2_W11_D03_s6_01_loading_and_chunking.ipynb` |
| Afternoon | Loading PDFs, load against lazy_load, what a PDF loses | the same notebook |
| Afternoon | Noise in a retrieved chunk | `1_in_class_training_content/notebooks/C2_W11_D03_s6_02_noise_semantic_and_agentic_chunking.ipynb` |
| Afternoon | Semantic chunking: cut where the similarity drops | the same notebook |
| Afternoon | Agentic chunking: the model writes one-fact spans | the same notebook |
| Afternoon | Images, audio and video need text descriptions first | the same notebook |
| Afternoon | Vector stores against vector databases | `3_study_material_for_students/C2_W11_D03_s6_study_notes.pdf` |

## Before the first notebook

Run this once in a Codespace. Nothing needs a GPU.

```bash
pip install -r content/W11/D3/1_in_class_training_content/notebooks/C2_W11_D03_requirements.txt
```

- Every notebook finds this day's `data/` and `prompts/` folders by itself, so run it from its own folder.
- Every notebook is saved with its outputs, so you can read it before you run it.
- The notebooks embed with GloVe vectors by default (128 MB the first time, reused from Mon 14 Dec), so they run offline. Set `EMBEDDER = "minilm"` near the top of a notebook to compare with `all-MiniLM-L6-v2`.
- Cells that call a model need the `OPENROUTER_API_KEY` Codespaces secret. Without it they print the prompt they would send.

## After class

| What | Where |
|---|---|
| Study notes for the morning, start here | `3_study_material_for_students/C2_W11_D03_s5_study_notes.pdf` |
| Study notes for the afternoon | `3_study_material_for_students/C2_W11_D03_s6_study_notes.pdf` |
| Assignment 5, set in class: chunk your own documents (average paragraph size, chunk size and overlap, where the cuts fall, a directory loader) | `2_assignments/C2_W11_D03_assignment5_chunk_your_own_documents.ipynb` |
| `data/` and `prompts/` | Six bank policies (three also as PDFs), a seventh policy to add later, three staff-only documents, a 20-question golden set, 30 labelled customer messages, and the versioned prompt templates. `outputs/` and `chroma_db/` appear when you run the notebooks. |

## The order to study in

1. Read the morning notes up to the first "Practise it" pointer, then run the `s5_` notebook. Predict each result before you run the cell.
2. Read the afternoon notes and run the two `s6_` notebooks in number order.
3. Do Assignment 5 on your own PDFs. Write down your chunk size and overlap, and why.
4. Do the "Your turn" cells at the end of each notebook, then finish with the Interview corner in each set of notes.
