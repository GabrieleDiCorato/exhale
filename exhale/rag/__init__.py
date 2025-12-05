"""RAG (Retrieval-Augmented Generation) package for Exhale.

Provides knowledge base management and document retrieval services.
The RAG module is ADK-independent and can be used standalone.
"""

from exhale.rag.rag_service import RagService as RagService
from exhale.rag.pdf_handler import PdfHandler as PdfHandler
from exhale.rag.web_handler import WebHandler as WebHandler
from exhale.rag.embedding_handler import EmbeddingHandler as EmbeddingHandler

__all__ = [
    "RagService",
    "PdfHandler",
    "WebHandler",
    "EmbeddingHandler",
]
