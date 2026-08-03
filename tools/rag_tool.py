"""
RAG Tool

Handles PDF loading, embeddings and FAISS retrieval.
"""

import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from core.task import Task
from tools.base_tool import BaseTool

from config import (
    PDF_PATH,
    VECTOR_STORE_PATH,
    EMBEDDING_MODEL,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    TOP_K
)


class RAGTool(BaseTool):

    def __init__(self):

        print("🔄 Loading embedding model...")

        self.embedding = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL
        )

        self.db = self._load_database()

    @property
    def name(self) -> str:
        return "rag"

    @property
    def description(self) -> str:
        return "Retrieves relevant information from the Physics PDF."

    @property
    def category(self) -> str:
        return "retrieval"

    def _load_database(self):

        index_path = os.path.join(
            VECTOR_STORE_PATH,
            "index.faiss"
        )

        if os.path.exists(index_path):

            print("📂 Loading existing FAISS database...")

            db = FAISS.load_local(
                VECTOR_STORE_PATH,
                self.embedding,
                allow_dangerous_deserialization=True
            )

            print("✅ FAISS Loaded!")

            return db

        print("📚 Creating FAISS Database...")

        loader = PyPDFLoader(PDF_PATH)

        documents = loader.load()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )

        chunks = splitter.split_documents(
            documents
        )

        db = FAISS.from_documents(
            chunks,
            self.embedding
        )

        db.save_local(
            VECTOR_STORE_PATH
        )

        print("💾 FAISS Saved!")

        return db

    def execute(self, task: Task) -> dict:

        docs = self.db.similarity_search(
            task.query,
            k=TOP_K
        )

        context = "\n\n".join(
            doc.page_content
            for doc in docs
        )

        # Store context inside the task
        task.context["context"] = context

        return {
            "context": context
        }