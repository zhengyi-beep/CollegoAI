
# Campus Info Agent (Advanced Version)

Features:
- RAG-based QA (FAISS + embeddings)
- Learning path recommendation
- FastAPI backend
- Modular structure
- Ready for extension (multi-agent, frontend)

## Run
pip install -r requirements.txt
python build_kb.py
uvicorn api:app --reload
