"""RAG: guarda los documentos de docs/ en ChromaDB y busca los fragmentos más parecidos a una consulta."""

import logging
from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config import settings
from app.modelos import crear_embeddings

log = logging.getLogger("rag")
_base: Chroma | None = None


def iniciar_base() -> Chroma:
    """Abre la base vectorial. Si está vacía, carga los documentos (chunking + embeddings)."""
    global _base
    embeddings, tipo = crear_embeddings()
    # Una colección por tipo de embeddings: no se pueden mezclar vectores de modelos distintos
    _base = Chroma(collection_name=f"runbooks_{tipo}", embedding_function=embeddings, persist_directory=settings.chroma_dir)

    if not _base.get(limit=1)["ids"]:
        docs = [
            Document(page_content=p.read_text(encoding="utf-8"), metadata={"fuente": p.name})
            for p in sorted(Path(settings.docs_dir).glob("*.md"))
        ]
        # Chunking: cortamos cada documento en pedazos de ~500 caracteres (con 50 de solapamiento)
        pedazos = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50).split_documents(docs)
        _base.add_documents(pedazos)
        log.info("📚 Base vectorial cargada: %d documentos → %d fragmentos", len(docs), len(pedazos))
    return _base


async def buscar(consulta: str, k: int = 3) -> list[Document]:
    """Devuelve los k fragmentos más parecidos a la consulta (async: no bloquea la API)."""
    base = _base or iniciar_base()
    return await base.asimilarity_search(consulta, k=k)
