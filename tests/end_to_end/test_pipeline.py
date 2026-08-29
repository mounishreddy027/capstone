"""End-to-End Tests for Claims Adjudication Pipeline (AC-02, AC-05)."""

import pytest
from src.pipeline import ClaimsRAGPipeline


def test_grounded_affirmative_query_adjudication():
    """Verify grounded answering with clause-level citations (AC-02)."""
    pipeline = ClaimsRAGPipeline(enable_reranker=False)
    query = "What is the daily rental allowance under the commercial auto policy?"
    
    resp = pipeline.adjudicate(query)
    
    assert resp.abstention_flag is False
    assert len(resp.citations) >= 1
    assert any("5.1.1" in c.clause_id or "5.1" in c.clause_id for c in resp.citations)
    assert resp.confidence_score >= 0.65


def test_strict_out_of_domain_abstention():
    """Verify abstention behavior on out-of-domain / unsupported queries (AC-05)."""
    pipeline = ClaimsRAGPipeline(enable_reranker=False)
    query = "Is damages to a nuclear orbital space probe covered under the homeowners policy?"
    
    resp = pipeline.adjudicate(query)
    
    assert resp.abstention_flag is True
    assert resp.confidence_score < 0.65 or len(resp.citations) == 0
