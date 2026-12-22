# W12 Monday: evaluating RAG, Corrective and Self-RAG, access control and chain patterns

How do you tell whether a RAG system is good and which part is failing, when should it correct its search or refuse, and how do you keep each user to the documents they may see? Two sessions on the same bank policies as Week 11.

## What was covered in class

| Session | Topic | Open |
|---|---|---|
| Morning | Evaluating the system, not the model: answer relevance, faithfulness, context precision and recall | `1_in_class_training_content/notebooks/C2_W12_D01_s11_01_measuring_retrieval_and_answers.ipynb` |
| Morning | Which metrics need a reference answer, and building ground truth with reviewers | the same notebook |
| Morning | Evaluating the decision path: the right answer by the wrong path | the same notebook |
| Morning | Noise, context compression and the context budget: count tokens, trim before the limit | the same notebook |
| Morning | Traces and observability | the same notebook |
| Morning | Corrective RAG: the retrieval evaluator, correct, ambiguous or incorrect, knowledge refinement | `1_in_class_training_content/notebooks/C2_W12_D01_s11_02_corrective_rag.ipynb` |
| Afternoon | Corrective RAG against Self-RAG: correct or refuse | `3_study_material_for_students/C2_W12_D01_s12_study_notes.pdf` |
| Afternoon | Self-RAG's four questions and its decision loop with a limit | `3_study_material_for_students/C2_W12_D01_s12_study_notes.pdf`, then sections 6 and 7 of `1_in_class_training_content/notebooks/C2_W12_D01_s12_01_access_control_and_scope.ipynb` |
| Afternoon | Knowing what the assistant covers: scope checks, out-of-scope refusals and monkey tests | `1_in_class_training_content/notebooks/C2_W12_D01_s12_01_access_control_and_scope.ipynb` |
| Afternoon | Role-based access as a metadata filter on retrieval, and row-level security | the same notebook |
| Afternoon | Sequential and parallel chains | `1_in_class_training_content/notebooks/C2_W12_D01_s12_02_chain_patterns.ipynb` |
| Afternoon | Passthrough and conditional chains: a sentiment router | the same notebook |

## Before the first notebook

Run this once in a Codespace. Nothing needs a GPU.

```bash
pip install -r content/W12/D1/1_in_class_training_content/notebooks/C2_W12_D01_requirements.txt
```

- Every notebook finds this day's `data/` and `prompts/` folders by itself, so run it from its own folder.
- Every notebook is saved with its outputs, so you can read it before you run it.
- The notebooks embed with GloVe vectors by default (128 MB the first time, reused from Mon 14 Dec), so they run offline. Set `EMBEDDER = "minilm"` near the top of a notebook to compare with `all-MiniLM-L6-v2`.
- Cells that call a model need the `OPENROUTER_API_KEY` Codespaces secret. Without it they print the prompt they would send.

## After class

| What | Where |
|---|---|
| Study notes for the morning, start here | `3_study_material_for_students/C2_W12_D01_s11_study_notes.pdf` |
| Study notes for the afternoon | `3_study_material_for_students/C2_W12_D01_s12_study_notes.pdf` |
| Practice set in class: write your own sequential, parallel and conditional chains, to show on Wed 23 Dec | `1_in_class_training_content/notebooks/C2_W12_D01_s12_02_chain_patterns.ipynb` for the patterns |
| Assignment 7: a role-aware policy assistant, with a scope check, role-filtered retrieval, cited answers or a decline, escalation for complaints, and tests for leaks, about 2 to 3 hours | `2_assignments/C2_W12_D01_assignment7_role_aware_policy_assistant.ipynb` |
| `data/` and `prompts/` | Six bank policies (three also as PDFs), a seventh policy to add later, three staff-only documents, a 20-question golden set, 30 labelled customer messages, and the versioned prompt templates. `outputs/` and `chroma_db/` appear when you run the notebooks. |

## The order to study in

1. Read the morning notes up to the first "Practise it" pointer, then run the two `s11_` notebooks in number order. Predict each result before you run the cell.
2. Read the afternoon notes and run the two `s12_` notebooks.
3. Write your own chains, then do Assignment 7.
4. Do the "Your turn" cells at the end of each notebook, then finish with the Interview corner in each set of notes.
