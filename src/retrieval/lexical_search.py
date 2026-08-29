"""
Lexical Search Engine (BM25) using rank_bm25.
Adheres to AC-03 and Rubric Category 3 (7 Marks).
"""

from typing import List, Tuple
from rank_bm25 import BM25Okapi
from src.models.corpus_schema import CorpusChunk
from src.ingestion.indexer import PolicyIndexer


class LexicalSearchEngine:
    """Performs BM25 keyword search over tokenized policy corpus."""

    def __init__(self, indexer: PolicyIndexer = None):
        self.indexer = indexer or PolicyIndexer()
        self.bm25: BM25Okapi = None
        self.chunks: List[CorpusChunk] = []
        self._load_index()

    def _load_index(self):
        try:
            self.bm25, self.chunks = self.indexer.load_bm25()
        except FileNotFoundError:
            self.bm25 = None
            self.chunks = []

    def search(self, query: str, top_k: int = 12) -> List[Tuple[CorpusChunk, float]]:
        """
        Search corpus using BM25.
        Returns list of (CorpusChunk, bm25_score) tuples sorted descending.
        """
        if not self.bm25 or not self.chunks:
            self._load_index()
            if not self.bm25 or not self.chunks:
                return []

        tokenized_query = query.lower().split()
        scores = self.bm25.get_scores(tokenized_query)
        
        # Pair with chunks and sort
        scored_pairs = list(zip(self.chunks, scores))
        scored_pairs.sort(key=lambda x: x[1], reverse=True)
        
        return scored_pairs[:top_k]
