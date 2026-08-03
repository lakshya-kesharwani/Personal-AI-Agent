from pathlib import Path

# ==============================
# Project Root
# ==============================

BASE_DIR = Path(__file__).resolve().parent

# ==============================
# PDF
# ==============================

PDF_PATH = BASE_DIR / "docs" / "physics.pdf"

# ==============================
# Vector Database
# ==============================

VECTOR_STORE_PATH = str(BASE_DIR / "vector_store")

# ==============================
# Embedding Model
# ==============================

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# ==============================
# LLM
# ==============================

OLLAMA_MODEL = "qwen2.5-coder:7b"

# ==============================
# Retrieval
# ==============================

TOP_K = 3
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100