# W11 Monday: where these files came from

The day was delivered by Anish as a visiting industry practitioner session, two sessions on Mon 14 Dec. The pack was received as `W11_Mon14Dec_student_pack.zip` plus the two session study-note PDFs, and filed on Tue 15 Dec 2026. The two uploaded study-note PDFs are byte-identical to the copies inside the zip.

## Original name to filed name

| In the pack | Filed as |
|---|---|
| `pdfs/Session1_NLP_in_practice_with_spaCy.pdf` | `1_in_class_training_content/slides/C2_W11_D01_s1_spacy_handout_STUDENT.pdf` |
| `pdfs/Session2_Word_vectors_in_practice.pdf` | `1_in_class_training_content/slides/C2_W11_D01_s2_word_vectors_handout_STUDENT.pdf` |
| `notebooks/session1_spacy/0N_*.ipynb` | `1_in_class_training_content/notebooks/C2_W11_D01_s1_0N_*_STUDENT.ipynb` |
| `notebooks/session2_word_vectors/0N_*.ipynb` | `1_in_class_training_content/notebooks/C2_W11_D01_s2_0N_*_STUDENT.ipynb` |
| `requirements.txt` | `1_in_class_training_content/notebooks/C2_W11_D01_requirements_STUDENT.txt` |
| `notebooks/practice_day1/01_from_text_to_counts.ipynb` | `2_take_home_mandatory/C2_W11_D01_practice01_from_text_to_counts_STUDENT.ipynb` |
| `notebooks/practice_day1/02_from_counts_to_meaning.ipynb` | `2_take_home_mandatory/C2_W11_D01_practice02_from_counts_to_meaning_STUDENT.ipynb` |
| `notebooks/assignments/A1_amounts_and_merchants.ipynb` | `2_take_home_mandatory/C2_W11_D01_assignment1_amounts_and_merchants_STUDENT.ipynb` |
| `notebooks/assignments/A2_typo_fixer_with_fasttext.ipynb` | `2_take_home_mandatory/C2_W11_D01_assignment2_typo_fixer_fasttext_STUDENT.ipynb` |
| `pdfs/Session1_14Dec_Study_notes.pdf` | `3_study_material_for_students/C2_W11_D01_s1_study_notes_STUDENT.pdf` |
| `pdfs/Session2_14Dec_Study_notes.pdf` | `3_study_material_for_students/C2_W11_D01_s2_study_notes_STUDENT.pdf` |
| `pdfs/Day1_14Dec_Study_notes.pdf` | `3_study_material_for_students/C2_W11_D01_day_study_notes_STUDENT.pdf` |
| `data/tickets.csv`, `data/make_tickets.py` | `data/tickets.csv`, `data/make_tickets.py`, names unchanged |
| `README.md` | replaced by the day `README.md` |

## Why `data/` keeps its own names

Every notebook locates the dataset by walking up from its own folder to the first `data/tickets.csv`. Keeping `data/` at the day root under its original names lets all thirteen notebooks run unedited from both `1_in_class_training_content/notebooks/` and `2_take_home_mandatory/`. `scripts/verify.py` flags this folder because the Week 5 shape has no `data/`.

## Not in the pack

No deck source, explorer, practice set, cheat sheet, interview bank, trainer guide or lab solutions arrived. Eleven of the thirteen notebooks ship without saved outputs; only the two practice notebooks are executed.

## Against the calendar

`docs/programme/calendar.md` lists W11/D1 as Chunking trade-offs under RAG. What was delivered is NLP in practice (spaCy, word vectors). The handouts give the storyline as: text to vectors Mon 14 to Tue 15 morning, the LLM as a tool Tue 15 afternoon to Thu 17, RAG Fri 18 to Tue 22, LangGraph Wed 23 to Thu 24.
