"""
End-to-End Claims Adjudication RAG Pipeline Orchestrator.
Connects transformation, hybrid search, RRF fusion, reranking, conflict detection, guardrails, and Gemini generation.
"""

import time
import re
from typing import Optional, Dict, Any, List
from src.models.schemas import AdjudicationResponse, RetrievedContextChunk
from src.retrieval.query_transform import QueryTransformer
from src.retrieval.lexical_search import LexicalSearchEngine
from src.retrieval.semantic_search import SemanticSearchEngine
from src.retrieval.fusion import reciprocal_rank_fusion
from src.retrieval.reranker import CrossEncoderReranker
from src.retrieval.conflict_detector import ClauseConflictDetector
from src.generation.guardrails import AdjudicationGuardrail
from src.generation.generator import GeminiAdjudicationGenerator
from config.settings import settings


class ClaimsRAGPipeline:
    """Production Claims Adjudication RAG Pipeline."""

    def __init__(
        self,
        enable_reranker: Optional[bool] = None,
        enable_query_transform: Optional[bool] = None,
        enable_conflict_detection: Optional[bool] = None,
        llm_model: Optional[str] = None
    ):
        use_reranker = settings.enable_reranking if enable_reranker is None else enable_reranker
        use_query_transform = settings.enable_query_transformation if enable_query_transform is None else enable_query_transform
        use_conflict = settings.enable_clause_conflict_surfacing if enable_conflict_detection is None else enable_conflict_detection

        self.transformer = QueryTransformer(enable_expansion=use_query_transform)
        self.lexical_engine = LexicalSearchEngine()
        self.semantic_engine = SemanticSearchEngine()
        self.enable_reranker = use_reranker
        self.reranker = CrossEncoderReranker() if use_reranker else None
        self.enable_conflict_detection = use_conflict
        self.conflict_detector = ClauseConflictDetector() if use_conflict else None
        self.guardrail = AdjudicationGuardrail()
        self.generator = GeminiAdjudicationGenerator(model_name=llm_model)

    def mask_pii(self, text: str) -> str:
        """Redacts synthetic PII in queries prior to logging (NFR-03)."""
        masked = text
        masked = re.sub(r"(POL-\d{4}-[A-Z0-9]{4,8})", "[REDACTED_POLICY_ID]", masked, flags=re.IGNORECASE)
        masked = re.sub(r"(\b\d{3}-\d{2}-\d{4}\b)", "[REDACTED_SSN]", masked)
        masked = re.sub(r"(\b[A-HJ-NPR-Z0-9]{17}\b)", "[REDACTED_VIN]", masked)
        return masked

    def adjudicate(self, user_query: str) -> AdjudicationResponse:
        """
        Executes end-to-end claims query adjudication.
        """
        start_time = time.time()
        safe_query = self.mask_pii(user_query)

        # 1. Query Transformation (AC-07)
        transform_res = self.transformer.transform(user_query)
        search_query = transform_res.transformed_query

        # 2. Parallel Dual Retrieval (AC-03)
        lexical_results = self.lexical_engine.search(search_query, top_k=settings.retrieval_top_k)
        semantic_results = self.semantic_engine.search(search_query, top_k=settings.retrieval_top_k)

        # 3. Reciprocal Rank Fusion (AC-03)
        fused_candidates = reciprocal_rank_fusion(
            lexical_results=lexical_results,
            dense_results=semantic_results,
            k=settings.rrf_k_constant,
            top_n=settings.retrieval_top_k
        )

        if not fused_candidates:
            return self.guardrail.create_refusal_response(reason="No relevant policy documentation retrieved.")

        # 4. Neural Reranking (AC-04)
        if self.enable_reranker and self.reranker:
            top_chunks = self.reranker.rerank(
                query=user_query,
                candidates=fused_candidates,
                top_k=settings.rerank_top_k
            )
        else:
            top_chunks = fused_candidates[:settings.rerank_top_k]

        # 5. Guardrail Relevance & Abstention Evaluation (AC-05)
        confidence = self.guardrail.evaluate_retrieval_confidence(top_chunks)
        if self.guardrail.should_abstain(confidence):
            return self.guardrail.create_refusal_response(
                reason=f"Retrieval confidence score ({confidence:.2f}) below minimum safety threshold ({self.guardrail.confidence_threshold:.2f})."
            )

        # 6. Clause Conflict Surfacing (Bonus Good-to-Have)
        conflict_notes = None
        if self.enable_conflict_detection and self.conflict_detector:
            conflict_notes = self.conflict_detector.detect_conflicts(top_chunks)

        # 7. Grounded Generation & Validation (AC-02, AC-06)
        raw_response = self.generator.generate(
            query=user_query,
            context_chunks=top_chunks,
            conflict_notes=conflict_notes
        )

        # 8. Post-Validation of Citations
        final_response = self.guardrail.post_validate_response(raw_response, top_chunks)
        if not final_response.abstention_flag:
            final_response.confidence_score = max(final_response.confidence_score, confidence)

        return final_response
