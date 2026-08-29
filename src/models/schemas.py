"""
Pydantic Schemas for Adjudication Responses, Evaluation, and Pipeline Intermediates.
Adheres strictly to AC-06, AC-02, AC-05, AC-07, AC-09, AC-10.
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field


class Citation(BaseModel):
    """Clause-level citation model (AC-02)."""
    document_title: str = Field(..., description="Name of policy document")
    section_id: str = Field(..., description="Section identifier e.g. 'SEC_03'")
    clause_id: str = Field(..., description="Clause identifier e.g. '3.2.1'")
    clause_title: Optional[str] = Field(default="", description="Clause title")
    excerpt: Optional[str] = Field(default="", description="Relevant quoted sentence from clause")


class CoverageCondition(BaseModel):
    """Specific condition extracted from policy wording."""
    clause_id: str = Field(..., description="Source clause ID")
    condition_description: str = Field(..., description="Rule or eligibility condition")
    met_status: Optional[str] = Field(default="APPLICABLE", description="Status: APPLICABLE, EXCLUDED, CONDITIONAL")


class RequiredDocument(BaseModel):
    """Mandatory claim documentation item."""
    document_name: str = Field(..., description="Name of required proof or form")
    clause_reference: str = Field(..., description="Clause mandating this document")
    is_mandatory: bool = Field(default=True, description="True if non-negotiable proof")


class AdjudicationResponse(BaseModel):
    """
    Validated Structured Output Object (AC-06).
    Returned on all user queries.
    """
    answer_text: str = Field(..., description="Grounded, comprehensive claims explanation")
    applicable_clauses: List[str] = Field(default_factory=list, description="List of clause IDs applied")
    coverage_conditions: List[CoverageCondition] = Field(default_factory=list, description="Extracted conditions")
    required_documentation: List[RequiredDocument] = Field(default_factory=list, description="Required claims documents")
    citations: List[Citation] = Field(default_factory=list, description="Verifiable clause citations")
    confidence_score: float = Field(..., ge=0.0, le=1.0, description="Overall grounding & retrieval confidence")
    abstention_flag: bool = Field(default=False, description="True if model abstained due to missing policy coverage")
    conflict_notes: Optional[str] = Field(default=None, description="Surfaced tensions between coverage and exclusion clauses")
    disclaimer: str = Field(
        default="Disclaimer: Informational decision support only. Does not constitute binding legal, claims, or financial advice.",
        description="Mandatory regulatory disclaimer"
    )


class QueryTransformationResult(BaseModel):
    """Structured intermediate result for query transformation (AC-07)."""
    original_query: str = Field(..., description="Raw user query")
    transformed_query: str = Field(..., description="Expanded and normalized query")
    sub_queries: List[str] = Field(default_factory=list, description="Decomposed sub-questions")
    extracted_entities: Dict[str, str] = Field(default_factory=dict, description="Identified perils, vehicle types, policies")


class RetrievedContextChunk(BaseModel):
    """Intermediate model for retrieved & reranked context chunks."""
    chunk_id: str = Field(..., description="Unique chunk ID")
    document_title: str = Field(..., description="Document title")
    section_title: str = Field(..., description="Section title")
    clause_id: str = Field(..., description="Clause ID")
    clause_title: str = Field(..., description="Clause title")
    content: str = Field(..., description="Enriched chunk content")
    bm25_score: Optional[float] = Field(default=None, description="Lexical BM25 score")
    dense_score: Optional[float] = Field(default=None, description="Semantic dense cosine similarity")
    rrf_score: float = Field(default=0.0, description="Reciprocal Rank Fusion score")
    rerank_score: Optional[float] = Field(default=None, description="CrossEncoder neural reranker score")


class EvaluationEntry(BaseModel):
    """Single item in the committed Golden Evaluation Set (AC-08)."""
    query_id: str = Field(..., description="Unique evaluation query ID e.g. 'EVAL-001'")
    ac_reference: str = Field(..., description="Acceptance criterion ID e.g. 'AC-02'")
    question: str = Field(..., description="Natural language adjuster inquiry")
    reference_answer: str = Field(..., description="Ground truth answer")
    expected_clause_ids: List[str] = Field(..., description="Expected clause identifiers")
    expected_document_ids: List[str] = Field(..., description="Expected document IDs")
    is_out_of_domain: bool = Field(default=False, description="True if query should trigger abstention (AC-05)")


class ModelComparisonResult(BaseModel):
    """Comparative evaluation benchmark result for candidate LLMs (AC-10)."""
    model_name: str = Field(..., description="e.g. 'gemini-1.5-flash'")
    context_precision: float = Field(..., ge=0.0, le=1.0)
    context_recall: float = Field(..., ge=0.0, le=1.0)
    faithfulness: float = Field(..., ge=0.0, le=1.0)
    answer_relevancy: float = Field(..., ge=0.0, le=1.0)
    avg_latency_ms: float = Field(...)
    cost_per_1k_queries_usd: float = Field(...)
    selection_verdict: str = Field(...)
