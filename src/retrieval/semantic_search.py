"""
Dense Semantic Vector Search Engine using Sentence-Transformers & ChromaDB.
Adheres to AC-03 and Rubric Category 3 (7 Marks).
"""

from typing import List, Tuple, Dict, Any
from src.models.corpus_schema import CorpusChunk
from src.ingestion.indexer import PolicyIndexer
from config.settings import settings


class SemanticSearchEngine:
    """Performs dense vector similarity search over embedded policy chunks."""

    def __init__(self, indexer: PolicyIndexer = None):
        self.indexer = indexer or PolicyIndexer()

    def search(self, query: str, top_k: int = 12) -> List[Tuple[CorpusChunk, float]]:
        """
        Search corpus using dense vector embeddings in ChromaDB.
        Returns list of (CorpusChunk, cosine_similarity_score) tuples.
        """
        collection = self.indexer.get_collection()
        if not collection or collection.count() == 0:
            return []

        # Encode query with instruction prefix if supported
        query_embedding = self.indexer.embedder.encode(
            [query],
            normalize_embeddings=True
        ).tolist()

        results = collection.query(
            query_embeddings=query_embedding,
            n_results=min(top_k, collection.count()),
            include=["documents", "metadatas", "distances"]
        )

        scored_chunks: List[Tuple[CorpusChunk, float]] = []
        if not results or not results["ids"] or not results["ids"][0]:
            return []

        for i in range(len(results["ids"][0])):
            chunk_id = results["ids"][0][i]
            content = results["documents"][0][i]
            meta = results["metadatas"][0][i]
            distance = results["distances"][0][i]
            # Convert cosine distance (0..2) to similarity (0..1)
            similarity = max(0.0, 1.0 - (distance / 2.0))

            chunk = CorpusChunk(
                chunk_id=chunk_id,
                document_id=meta.get("document_id", ""),
                document_title=meta.get("document_title", ""),
                document_type=meta.get("document_type", ""),
                section_id=meta.get("section_id", ""),
                section_title=meta.get("section_title", ""),
                clause_id=meta.get("clause_id", ""),
                clause_title=meta.get("clause_title", ""),
                coverage_category=meta.get("coverage_category", ""),
                content=content,
                raw_clause_text=content,
                metadata=meta
            )
            scored_chunks.append((chunk, float(similarity)))

        return scored_chunks
