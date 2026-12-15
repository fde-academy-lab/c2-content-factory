# W11 Monday: NLP in practice, from text to meaning

Which product, reference number and date is each bank support ticket about, and does knowing what words mean route tickets better than counting them? Two sessions on one shared dataset of 2,241 bank tickets with a frozen train and test split.

## What was covered in class

| Session | Topic | Open |
|---|---|---|
| Morning | The bank's question, the metric and the session plan | `1_in_class_training_content/slides/C2_W11_D01_s1_spacy_handout.pdf` |
| Morning | The spaCy pipeline: tokens, lemmas, POS, domain stop words | `1_in_class_training_content/notebooks/C2_W11_D01_s1_01_spacy_pipeline.ipynb` |
| Morning | Named entities and the exact-span scorer | `1_in_class_training_content/notebooks/C2_W11_D01_s1_02_named_entities.ipynb` |
| Morning | Rules: regex, Matcher, PhraseMatcher, EntityRuler | `1_in_class_training_content/notebooks/C2_W11_D01_s1_03_rules_and_matchers.ipynb` |
| Morning | Lab: the ticket field extractor | `1_in_class_training_content/notebooks/C2_W11_D01_s1_04_lab_ticket_extractor.ipynb` |
| Afternoon | The bank's question, the metric and the session plan | `1_in_class_training_content/slides/C2_W11_D01_s2_word_vectors_handout.pdf` |
| Afternoon | Pretrained vectors, cosine by hand, neighbours, analogies | `1_in_class_training_content/notebooks/C2_W11_D01_s2_01_pretrained_word_vectors.ipynb` |
| Afternoon | Where vectors mislead: two meanings, bias, jargon | `1_in_class_training_content/notebooks/C2_W11_D01_s2_02_where_vectors_mislead.ipynb` |
| Afternoon | fastText and character n-grams | `1_in_class_training_content/notebooks/C2_W11_D01_s2_03_fasttext_subwords.ipynb` |
| Afternoon | Choosing vectors: corpus, dimensions, skip-gram | `1_in_class_training_content/notebooks/C2_W11_D01_s2_04_choosing_and_training_vectors.ipynb` |
| Afternoon | Lab: averaged vectors against TF-IDF | `1_in_class_training_content/notebooks/C2_W11_D01_s2_05_lab_avg_vectors_vs_tfidf.ipynb` |

## Before the first notebook

Run these once in a Codespace. Nothing needs a GPU or an API key.

```bash
pip install -r content/W11/D1/1_in_class_training_content/notebooks/C2_W11_D01_requirements.txt
python -m spacy download en_core_web_sm
```

- Every notebook finds `data/tickets.csv` by itself, so run it from its own folder.
- The first word-vector notebook downloads GloVe `glove-wiki-gigaword-100` (128 MB) once and caches it for every later notebook.
- `data/make_tickets.py` regenerates `data/tickets.csv` if it is ever lost. Never re-split it.

## After class

| What | Where |
|---|---|
| Study notes for the morning, start here | `3_study_material_for_students/C2_W11_D01_s1_study_notes.pdf` |
| Study notes for the afternoon | `3_study_material_for_students/C2_W11_D01_s2_study_notes.pdf` |
| Both sets of notes in one file | `3_study_material_for_students/C2_W11_D01_day_study_notes.pdf` |
| Practice 1: cleaning, negation, bag of words, n-grams, TF-IDF by hand | `2_take_home_mandatory/C2_W11_D01_practice01_from_text_to_counts.ipynb` |
| Practice 2: CBOW in NumPy, PII masking, BM25 against semantic search | `2_take_home_mandatory/C2_W11_D01_practice02_from_counts_to_meaning.ipynb` |
| Assignment 1: amounts and merchants | `2_take_home_mandatory/C2_W11_D01_assignment1_amounts_and_merchants.ipynb` |
| Assignment 2: a fastText typo fixer | `2_take_home_mandatory/C2_W11_D01_assignment2_typo_fixer_fasttext.ipynb` |

## The order to study in

1. Read Parts 1 and 2 of the morning notes, then run sections 1 and 2 of Practice 2 (CBOW).
2. Read Part 3 and run the four `s1_` notebooks, then do Assignment 1.
3. Read Parts 4 and 5 and run the rest of Practice 2 (PII, search).
4. Read Parts 2 and 3 of the afternoon notes and run Practice 1.
5. Read Part 4 and run the five `s2_` notebooks, then do Assignment 2.
6. Read Part 5. Finish each set of notes with its Interview corner.

In every notebook, "Your turn" cells are yours to complete. Cells marked **Extra practice** are optional.
