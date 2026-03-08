
# Elite AI Resume Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.10-blue)
![NLP](https://img.shields.io/badge/NLP-spaCy-green)
![Embeddings](https://img.shields.io/badge/Embeddings-BERT-orange)
![Dashboard](https://img.shields.io/badge/UI-Streamlit-red)

---

## Architecture

```mermaid
flowchart LR
A[Resume PDFs] --> B[PDF Parser]
B --> C[NLP Preprocessing]
C --> D[Skill Ontology Matching]
C --> E[BERT Embeddings]
E --> F[Semantic Ranking]
D --> G[ATS Skill Match]
F --> H[Candidate Score]
G --> H
H --> I[Clustering + XAI]
I --> J[Recruiter Dashboard]
```

---

## Features

- 1000+ skill ontology
- BERT semantic ranking
- Resume clustering
- Explainable AI skill gap analysis
- Recruiter dashboard
- LLM-ready resume analysis

---

## Run

pip install -r requirements.txt

python -m spacy download en_core_web_sm

streamlit run dashboard/recruiter_dashboard.py
