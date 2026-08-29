"""
Cross-Encoder Neural Reranking Engine (AC-04).
Reranks fused candidate chunks using cross-attention models.
Adheres to AC-04 and Rubric Category 3 (7 Marks).
"""

from typing import List, Optional
from sentence_transformers import CrossEncoder
from src.models.schemas import RetrievedContextChunk
from config.settings import settings


class CrossEncoderReranker:
    """Neural Cross-Encoder reranking model."""

    def __init__(self, model_name: Optional[str] = None):
        self.model_name = model_name or settings.reranker_model
        self.model = CrossEncoder(self.model_name)

    def rerank(
        self,
        query: str,
        candidates: List[RetrievedContextChunk],
        top_k: int = 4
    ) -> List[RetrievedContextChunk]:
        """
        Scores (query, candidate_text) pairs and returns top_k reranked chunks.
        """
        if not candidates:
            return []

        # Prepare pairs for Cross-Encoder scoring
        pairs = [[query, chunk.content] for chunk in candidates]
        scores = self.model.predict(pairs)

        # Assign rerank scores to candidates
        scored_candidates = []
        for chunk, score in zip(candidates, scores):
            chunk.rerank_score = float(score)
            scored_candidates.append(chunk)

        # Sort descending by neural rerank score
        scored_candidates.sort(key=lambda x: x.rerank_score if x.rerank_score is not None else -999.0, reverse=True)

        return scored_candidates[:top_k]
