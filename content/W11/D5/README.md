# W11 Friday: reranking, LangChain's building blocks, output parsers and LCEL chains

Two retrievers give two ranked lists: how do you merge them and put the best chunk first? Then the framework the rest of the course uses: prompt templates, messages, models, parsers that turn text into a record, and chains that join them.

## What was covered in class

| Session | Topic | Open |
|---|---|---|
| Morning | Hybrid search: keyword and semantic ranked lists | `1_in_class_training_content/notebooks/C2_W11_D05_s9_01_fusion_and_reranking.ipynb` |
| Morning | Reciprocal Rank Fusion and its constant k | the same notebook |
| Morning | What one vector loses, and a recap of attention | `3_study_material_for_students/C2_W11_D05_s9_study_notes.pdf` |
| Morning | Cross-encoders: the question and the chunk read together | `1_in_class_training_content/notebooks/C2_W11_D05_s9_01_fusion_and_reranking.ipynb` |
| Morning | Reranking a short pool, and when to add routing, multi-query or step-back | the same notebook |
| Morning | Why a framework: LangChain and its alternatives | `1_in_class_training_content/notebooks/C2_W11_D05_s9_02_langchain_prompts_and_models.ipynb` |
| Morning | Static and dynamic prompts, prompt templates | the same notebook |
| Morning | System, human and AI messages, MessagesPlaceholder for chat history | the same notebook |
| Morning | LLMs against chat models, open against closed models | the same notebook |
| Afternoon | Why parse output: the next function needs fields | `1_in_class_training_content/notebooks/C2_W11_D05_s10_01_output_parsers.ipynb` |
| Afternoon | TypedDict with Annotated hints, Pydantic with Field and validation errors | the same notebook |
| Afternoon | JSON schema, structured output and function calling | the same notebook |
| Afternoon | Runnables and the pipe: prompt, model, parser | `1_in_class_training_content/notebooks/C2_W11_D05_s10_02_lcel_chains.ipynb` |
| Afternoon | Sequential and parallel chains | the same notebook |
| Afternoon | Trimming chat history by tokens | the same notebook |

Conditional chains were moved to Monday 21 Dec.

## Before the first notebook

Run this once in a Codespace. Nothing needs a GPU.

```bash
pip install -r content/W11/D5/1_in_class_training_content/notebooks/C2_W11_D05_requirements.txt
```

- Every notebook finds this day's `data/` and `prompts/` folders by itself, so run it from its own folder.
- Every notebook is saved with its outputs, so you can read it before you run it.
- The notebooks embed with GloVe vectors by default (128 MB the first time, reused from Mon 14 Dec), so they run offline. Set `EMBEDDER = "minilm"` near the top of a notebook to compare with `all-MiniLM-L6-v2`.
- Cells that call a model need the `OPENROUTER_API_KEY` Codespaces secret. Without it they print the prompt they would send.
- The reranker cells download a small cross-encoder (about 80 MB) the first time.

## After class

| What | Where |
|---|---|
| Study notes for the morning, start here | `3_study_material_for_students/C2_W11_D05_s9_study_notes.pdf` |
| Study notes for the afternoon | `3_study_material_for_students/C2_W11_D05_s10_study_notes.pdf` |
| Assignment 6: a structured feedback analyser, a Pydantic schema, a versioned prompt and an LCEL chain over 30 customer messages scored against hand labels, about 2 to 3 hours | `2_assignments/C2_W11_D05_assignment6_structured_feedback_analyser.ipynb` |
| `data/` and `prompts/` | Six bank policies (three also as PDFs), a seventh policy to add later, three staff-only documents, a 20-question golden set, 30 labelled customer messages, and the versioned prompt templates. `outputs/` and `chroma_db/` appear when you run the notebooks. |

## The order to study in

1. Read the morning notes up to the first "Practise it" pointer, then run the two `s9_` notebooks in number order. Predict each result before you run the cell.
2. Read the afternoon notes and run the two `s10_` notebooks.
3. Do Assignment 6.
4. Do the "Your turn" cells at the end of each notebook, then finish with the Interview corner in each set of notes.
