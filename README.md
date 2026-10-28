# Smart MCQ Solver — Hybrid NLP Ensemble

Hybrid question-answering system built for the **Smart MCQ Solver Challenge** (evaluated by MAP@3), combining deterministic semantic retrieval with neural reasoning and an interactive Streamlit web app.

## Architecture
- **Knowledge Base Retrieval:** `all-MiniLM-L6-v2` Sentence-BERT semantic similarity for high-precision Rank-1 matching
- **Zero-Shot Reasoning:** `cross-encoder/nli-deberta-v3-base` pipeline for Rank-2 and Rank-3 candidate scoring
- **Scratch Classifier:** PyTorch MLP baseline trained on engineered text representations
- **Interactive App (`app.py`):** Streamlit demo interface loading the hybrid DeBERTa + SBERT stack

## Run Demo
```bash
pip install streamlit transformers sentence-transformers torch
streamlit run app.py
```
