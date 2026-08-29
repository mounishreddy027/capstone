"""Unit tests for Output Schemas & PII Masking (AC-06, NFR-03)."""

import pytest
from pydantic import ValidationError
from src.models.schemas import AdjudicationResponse, Citation, CoverageCondition, RequiredDocument
from src.pipeline import ClaimsRAGPipeline


def test_adjudication_response_valid_schema():
    """Verify that AdjudicationResponse validates structured fields."""
    resp = AdjudicationResponse(
        answer_text="Collision damage is covered under Clause 2.1.",
        applicable_clauses=["2.1"],
        coverage_conditions=[
            CoverageCondition(clause_id="2.1", condition_description="Permissive driver")
        ],
        required_documentation=[
            RequiredDocument(document_name="Police Report", clause_reference="2.1", is_mandatory=True)
        ],
        citations=[
            Citation(
                document_title="Auto Policy",
                section_id="SEC_01",
                clause_id="2.1",
                clause_title="Collision"
            )
        ],
        confidence_score=0.95,
        abstention_flag=False
    )
    assert resp.confidence_score == 0.95
    assert len(resp.citations) == 1
    assert resp.citations[0].clause_id == "2.1"


def test_pii_masking_regex():
    """Verify that PII patterns (policy IDs, SSNs, VINs) are masked."""
    pipeline = ClaimsRAGPipeline(enable_reranker=False)
    query = "Check claim for POL-2024-ABCD123 with SSN 123-45-6789 and VIN 1HGCR2F83HA123456"
    masked = pipeline.mask_pii(query)

    assert "POL-2024-ABCD123" not in masked
    assert "[REDACTED_POLICY_ID]" in masked
    assert "123-45-6789" not in masked
    assert "[REDACTED_SSN]" in masked
    assert "1HGCR2F83HA123456" not in masked
    assert "[REDACTED_VIN]" in masked
