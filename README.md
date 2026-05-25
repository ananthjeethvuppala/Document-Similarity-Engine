# Document Similarity Engine

A Python-based NLP project that compares two text documents using **TF-IDF Vectorization** and **Cosine Similarity**.

It also includes a **Resume Mode** that compares a resume with a job description and identifies missing keywords.

---

## Features

### Normal Mode
- Compare any two `.txt` files
- Get similarity score in percentage

### Resume Mode (Bonus)
- Compare `resume.txt` with `job_description.txt`
- Get similarity score
- Find missing keywords

---

## Project Structure

```txt
document-similarity-engine/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── modules/
│   ├── __init__.py
│   ├── cleaner.py
│   ├── vectorizer.py
│   ├── similarity.py
│   └── keyword_checker.py
│
└── documents/
    ├── doc1.txt
    ├── doc2.txt
    ├── resume.txt
    └── job_description.txt