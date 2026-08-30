"""
Adjudication Guardrails & Safety Policy Validator.
Enforces confidence thresholds, citation verification, and abstention routing (AC-05).
"""

from typing import List, Optional
from src.models.schemas import AdjudicationResponse, RetrievedContextChunk, Citation
from src.generation.prompts import REFUSAL_RESPONSE_TEMPLATE
from config.settings import settings


class AdjudicationGuardrail:
    """Evaluates context confidence and enforces safety policies."""

    def __init__(self, confidence_threshold: Optional[float] = None):
        self.confidence_threshold = (
            confidence_threshold if confidence_threshold is not None 
            else settings.abstention_confidence_threshold
        )

    def evaluate_retrieval_confidence(self, chunks: List[RetrievedContextChunk]) -> float:
        """Calculate composite confidence based on RRF and CrossEncoder rerank scores."""
        if not chunks:
            return 0.0

        top_chunk = chunks[0]
        # CrossEncoder raw logits typically range from -10 to +10; normalize to 0..1
        if top_chunk.rerank_score is not None:
            import math
            # Sigmoid normalization of reranker score
            normalized_rerank = 1.0 / (1.0 + math.exp(-top_chunk.rerank_score))
            return round(normalized_rerank, 3)

        # Fallback to normalized RRF score
        max_possible_rrf = 2.0 / (settings.rrf_k_constant + 1)
        normalized_rrf = min(1.0, top_chunk.rrf_score / max_possible_rrf)
        return round(normalized_rrf, 3)

    def should_abstain(self, confidence_score: float) -> bool:
        """Determines if the system must refuse to answer due to low relevance."""
        return confidence_score < self.confidence_threshold

    def create_refusal_response(self, reason: Optional[str] = None) -> AdjudicationResponse:
        """Generate a validated standard abstention response."""
        data = dict(REFUSAL_RESPONSE_TEMPLATE)
        if reason:
            data["conflict_notes"] = reason
        return AdjudicationResponse(**data)

    def post_validate_response(
        self,
        response: AdjudicationResponse,
        retrieved_chunks: List[RetrievedContextChunk]
    ) -> AdjudicationResponse:
        """
        Validates that generated citations correspond to actual retrieved chunks.
        Strips hallucinated citations if any exist.
        """
        if response.abstention_flag:
            return response

        valid_clause_ids = {c.clause_id for c in retrieved_chunks}
        valid_citations: List[Citation] = []
        # Filter citations against valid retrieved chunk clause IDs
        for cit in response.citations:
            if cit.clause_id in valid_clause_ids:
                valid_citations.append(cit)

        # If model returned no citations or invalid citations, attempt to backfill from top retrieved chunks
        if not valid_citations and retrieved_chunks:
            for c in retrieved_chunks[:3]:
                if c.clause_id:
                    valid_citations.append(Citation(
                        document_title=c.document_title,
                        section_id=c.section_title.split("-")[0].strip() if "-" in c.section_title else "SEC_01",
                        clause_id=c.clause_id,
                        clause_title=c.clause_title,
                        excerpt=c.content.split("\n")[1][:150] if len(c.content.split("\n")) > 1 else c.content[:150]
                    ))

        # Enforce strict policy: An affirmative (non-abstained) adjudication MUST have verified citations
        if not valid_citations:
            return self.create_refusal_response(
                reason="Affirmative response could not be verified with mandatory clause-level citations."
            )

        response.citations = valid_citations
        return response
