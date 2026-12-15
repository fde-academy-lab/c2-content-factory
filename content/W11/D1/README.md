# W11 Monday: NLP in practice, from text to meaning

Which product, reference number and date is each bank support ticket about, and does knowing what words mean route tickets better than counting them? Two sessions on one shared dataset of 2,241 bank tickets with a frozen train and test split.

## The run table

The morning session runs 120 minutes and the afternoon session runs 240 minutes. Both plans come from the session handouts.

| Block | Minutes | Who acts | Open |
|---|---|---|---|
| Morning: the bank's question and the metric | 5 | trainer | `1_in_class_training_content/slides/C2_W11_D01_s1_spacy_handout_STUDENT.pdf` |
| The spaCy pipeline: tokens, lemmas, POS, domain stop words | 15 | trainer | `notebooks/C2_W11_D01_s1_01_spacy_pipeline_STUDENT.ipynb` |
| Your turn: top verbs per route, search by lemma | 10 | learners | the same notebook |
| Named entities and the exact-span scorer | 20 | trainer | `notebooks/C2_W11_D01_s1_02_named_entities_STUDENT.ipynb` |
| Rules: regex, Matcher, PhraseMatcher, EntityRuler | 20 | trainer | `notebooks/C2_W11_D01_s1_03_rules_and_matchers_STUDENT.ipynb` |
| Lab: the ticket field extractor | 45 | learners | `notebooks/C2_W11_D01_s1_04_lab_ticket_extractor_STUDENT.ipynb` |
| Close: recall questions, Assignment 1 set | 5 | trainer | `2_take_home_mandatory/C2_W11_D01_assignment1_amounts_and_merchants_STUDENT.ipynb` |
| Afternoon: recall answers, the bank's question | 10 | trainer | `1_in_class_training_content/slides/C2_W11_D01_s2_word_vectors_handout_STUDENT.pdf` |
| Pretrained vectors, cosine by hand, neighbours, analogies | 30 | trainer | `notebooks/C2_W11_D01_s2_01_pretrained_word_vectors_STUDENT.ipynb` |
| Your turn: odd one out, query expansion | 10 | learners | the same notebook |
| Where vectors mislead: two meanings, bias, jargon | 25 | trainer, then learners | `notebooks/C2_W11_D01_s2_02_where_vectors_mislead_STUDENT.ipynb` |
| Break | 10 | everyone | |
| fastText and character n-grams | 20 | trainer | `notebooks/C2_W11_D01_s2_03_fasttext_subwords_STUDENT.ipynb` |
| Your turn: short against long n-grams, unseen words | 15 | learners | the same notebook |
| Choosing vectors: corpus, dimensions, skip-gram | 15 | trainer | `notebooks/C2_W11_D01_s2_04_choosing_and_training_vectors_STUDENT.ipynb` |
| Your turn: three words, three sources, your own word2vec | 15 | learners | the same notebook |
| Break | 10 | everyone | |
| Lab: averaged vectors against TF-IDF | 70 | learners | `notebooks/C2_W11_D01_s2_05_lab_avg_vectors_vs_tfidf_STUDENT.ipynb` |
| Close: the scorecard, recall questions, Assignment 2 set | 10 | trainer | `2_take_home_mandatory/C2_W11_D01_assignment2_typo_fixer_fasttext_STUDENT.ipynb` |

## Before the first notebook

Run these once in a Codespace. Nothing needs a GPU or an API key.

```bash
pip install -r content/W11/D1/1_in_class_training_content/notebooks/C2_W11_D01_requirements_STUDENT.txt
python -m spacy download en_core_web_sm
```

- Every notebook finds `data/tickets.csv` by itself, so run it from its own folder.
- The first word-vector notebook downloads GloVe `glove-wiki-gigaword-100` (128 MB) once and caches it for every later notebook.
- `data/make_tickets.py` regenerates `data/tickets.csv` if it is ever lost. Never re-split it.

## After class

| What | Where |
|---|---|
| Study notes for the morning, start here | `3_study_material_for_students/C2_W11_D01_s1_study_notes_STUDENT.pdf` |
| Study notes for the afternoon | `3_study_material_for_students/C2_W11_D01_s2_study_notes_STUDENT.pdf` |
| Both sets of notes in one file | `3_study_material_for_students/C2_W11_D01_day_study_notes_STUDENT.pdf` |
| Practice 1: cleaning, negation, bag of words, n-grams, TF-IDF by hand | `2_take_home_mandatory/C2_W11_D01_practice01_from_text_to_counts_STUDENT.ipynb` |
| Practice 2: CBOW in NumPy, PII masking, BM25 against semantic search | `2_take_home_mandatory/C2_W11_D01_practice02_from_counts_to_meaning_STUDENT.ipynb` |
| Assignment 1: amounts and merchants | `2_take_home_mandatory/C2_W11_D01_assignment1_amounts_and_merchants_STUDENT.ipynb` |
| Assignment 2: a fastText typo fixer | `2_take_home_mandatory/C2_W11_D01_assignment2_typo_fixer_fasttext_STUDENT.ipynb` |

## The order to study in

1. Read Parts 1 and 2 of the morning notes, then run sections 1 and 2 of Practice 2 (CBOW).
2. Read Part 3 and run the four `s1_` notebooks, then do Assignment 1.
3. Read Parts 4 and 5 and run the rest of Practice 2 (PII, search).
4. Read Parts 2 and 3 of the afternoon notes and run Practice 1.
5. Read Part 4 and run the five `s2_` notebooks, then do Assignment 2.
6. Read Part 5. Finish each set of notes with its Interview corner.

In every notebook, "Your turn" cells are yours to complete. Cells marked **Extra practice** are optional.
