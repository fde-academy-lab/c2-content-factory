# Week 11: from text to vectors, then on to RAG

One dataset of 2,241 bank support tickets carries Monday and Tuesday. Six policy documents of one bank carry Wednesday to Friday and continue into Week 12. Each stage of the storyline ends with something working.

| Stage | Days |
|---|---|
| From text to vectors | Mon 14 Dec to Tue 15 Dec morning |
| How an LLM works | Tue 15 Dec afternoon |
| RAG, then LangChain | Wed 16 Dec to Mon 21 Dec |
| LangGraph | from Tue 22 Dec |

## The week on one screen

| Day | Topic | The question the day answers | Start here |
|---|---|---|---|
| Mon 14 Dec | NLP in practice: spaCy and word vectors | Which product, reference and date is each ticket about, and does meaning route tickets better than counting words? | [D1/README.md](D1/README.md) |
| Tue 15 Dec | Sentence embeddings and how an LLM works | Which past tickets describe the same problem, and what does sending every ticket to an LLM cost? | [D2/README.md](D2/README.md) |
| Wed 16 Dec | RAG end to end, then loading and chunking | Why can a model not answer from the bank's own policies, and how do the policies become chunks it can search? | [D3/README.md](D3/README.md) |
| Thu 17 Dec | Vector search at scale, and data beyond one store | How does search work over millions of vectors, why does retrieval fail, and what if the answer sits in a table or a graph? | [D4/README.md](D4/README.md) |
| Fri 18 Dec | Reranking, LangChain, output parsers and LCEL chains | How do you put the best chunk first, and turn a model's text into a record a program can trust? | [D5/README.md](D5/README.md) |

The week continues in [Week 12](../W12/README.md) on Mon 21 Dec.

## What every day folder holds

| Folder | Who opens it | When |
|---|---|---|
| `README.md` | everyone, first | what was covered in class and the order to study in |
| `1_in_class_training_content/` | every learner, in class | the session notebooks, plus the handouts on Monday and Tuesday |
| `2_assignments/` | every learner | after class: practice notebooks and assignments |
| `3_study_material_for_students/` | every learner | after class and before interviews: study notes |
| `data/` | the notebooks | the shared dataset: bank tickets on Monday and Tuesday, bank policies from Wednesday |
| `prompts/` | the notebooks, from Wednesday | versioned prompt templates, one folder per task, one file per version |
