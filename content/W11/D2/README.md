# W11 Tuesday: from sentence vectors to how an LLM answers

When a new ticket arrives, which past tickets describe the same problem? And if every ticket goes to an LLM, what are we paying for, and why can a fluent answer be wrong? Two sessions on the same 2,241 bank tickets as Monday.

## What was covered in class

| Session | Topic | Open |
|---|---|---|
| Morning | The bank's question, the metric and the session plan | `1_in_class_training_content/slides/C2_W11_D02_s3_sentence_embeddings_handout.pdf` |
| Morning | Sentence embeddings: the model, the model card, negation and truncation | `1_in_class_training_content/notebooks/C2_W11_D02_s3_01_sentence_embeddings.ipynb` |
| Morning | Semantic search: keyword against semantic, hit@k | `1_in_class_training_content/notebooks/C2_W11_D02_s3_02_semantic_search.ipynb` |
| Morning | Lab: find similar tickets and route by nearest neighbours | `1_in_class_training_content/notebooks/C2_W11_D02_s3_03_lab_find_similar_tickets.ipynb` |
| Morning | Clustering ticket topics: choose k, describe the clusters | `1_in_class_training_content/notebooks/C2_W11_D02_s3_04_clustering_ticket_topics.ipynb` |
| Afternoon | The bank's question, the metric and the session plan | `1_in_class_training_content/slides/C2_W11_D02_s4_how_an_llm_works_handout.pdf` |
| Afternoon | Tokens: three tokenizers, IDs, Hindi and Hinglish | `1_in_class_training_content/notebooks/C2_W11_D02_s4_01_tokens.ipynb` |
| Afternoon | Attention in one picture: QKV by hand, the causal mask | `1_in_class_training_content/notebooks/C2_W11_D02_s4_02_attention_in_one_picture.ipynb` |
| Afternoon | Next-token prediction: logits to probabilities, the greedy loop | `1_in_class_training_content/notebooks/C2_W11_D02_s4_03_next_token_prediction.ipynb` |
| Afternoon | Model families: encoder, base against instruct, chat templates | `1_in_class_training_content/notebooks/C2_W11_D02_s4_04_model_families.ipynb` |
| Afternoon | Context window, token budget and the monthly bill | `1_in_class_training_content/notebooks/C2_W11_D02_s4_05_context_window_cost_and_choices.ipynb` |
| Afternoon | Lab: measuring an LLM for speed, a fact in the prompt and overflow | `1_in_class_training_content/notebooks/C2_W11_D02_s4_06_lab_measuring_an_llm.ipynb` |

## Before the first notebook

Run this once in a Codespace. Nothing needs a GPU.

```bash
pip install -r content/W11/D2/1_in_class_training_content/notebooks/C2_W11_D02_requirements.txt
```

- Every notebook finds `data/tickets.csv` by itself, so run it from its own folder.
- The morning notebooks download `all-MiniLM-L6-v2` (90 MB) once. The afternoon notebooks download small open models (SmolLM2 and the Qwen2.5 tokenizer).
- Practice 1 reuses the GloVe file from Monday's word-vector notebooks, which is 128 MB if it is not cached yet.
- Two sections of Practice 2 call a model through OpenRouter and need the `OPENROUTER_API_KEY` Codespaces secret from Wednesday. Every other section runs without it.
- `data/make_tickets.py` regenerates `data/tickets.csv` if it is ever lost. Never re-split it.

## After class

| What | Where |
|---|---|
| Study notes for the morning, start here | `3_study_material_for_students/C2_W11_D02_s3_study_notes.pdf` |
| Study notes for the afternoon | `3_study_material_for_students/C2_W11_D02_s4_study_notes.pdf` |
| Practice 1: cosine, normalisation, temperature, top-k, top-p, penalties and seed by hand | `2_assignments/C2_W11_D02_practice01_similarity_and_sampling.ipynb` |
| Practice 2: roles, the chat loop, token growth, trimming and summarising, the system prompt | `2_assignments/C2_W11_D02_practice02_chat_history_and_context_budget.ipynb` |
| Assignment 3: a duplicate-ticket detector | `2_assignments/C2_W11_D02_assignment3_duplicate_ticket_detector.ipynb` |
| Assignment 4: tokens, cost and concepts | `2_assignments/C2_W11_D02_assignment4_tokens_cost_and_concepts.ipynb` |

## The order to study in

1. Read Parts 1 to 3 of the morning notes, then run sections 1 to 3 of Practice 1.
2. Run the four `s3_` notebooks with Parts 3 and 4 beside you, then do Assignment 3.
3. Read Parts 5 to 7, then run section 4 of Practice 1 (temperature) and section 5 of Practice 2 (the system prompt).
4. Read Part 2 of the afternoon notes, then run the rest of Practice 1 (top-k, top-p, penalties, seed).
5. Run the six `s4_` notebooks with Part 3 beside you, then do Assignment 4.
6. Read Parts 4 and 5 and run sections 1 to 4 of Practice 2. Finish each set of notes with its Interview corner.

In every notebook, "Your turn" cells are yours to complete. Cells marked **Extra practice** are optional.
