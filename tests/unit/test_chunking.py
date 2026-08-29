"""Unit tests for Clause-Aware Hierarchical Chunker (AC-01)."""

import pytest
from src.ingestion.chunker import ClauseAwareChunker
from src.models.corpus_schema import PolicyDocument, PolicySection, PolicyClause


def test_clause_aware_chunking_preserves_hierarchy():
    """Verify that chunk headers contain full document, section, and clause hierarchy."""
    doc = PolicyDocument(
        document_id="TEST_001",
        title="Test Policy 2024",
        document_type="policy_wording",
        coverage_category="Auto",
        sections=[
            PolicySection(
                section_id="SEC_01",
                title="Collision Coverage",
                clauses=[
                    PolicyClause(
                        clause_id="1.1",
                        title="Vehicle Collision",
                        text="Covers accidental physical collision damage.",
                        conditions=["Active policy", "Permissive driver"],
                        exclusions=["Mechanical wear"],
                        required_docs=["Police report"]
                    )
                ]
            )
        ]
    )

    chunker = ClauseAwareChunker()
    chunks = chunker.chunk_documents([doc])

    assert len(chunks) == 1
    chunk = chunks[0]
    assert chunk.clause_id == "1.1"
    assert "[DOCUMENT: Test Policy 2024" in chunk.content
    assert "SECTION: SEC_01 - Collision Coverage" in chunk.content
    assert "CLAUSE: 1.1 - Vehicle Collision" in chunk.content
    assert "Mandatory Conditions: Active policy; Permissive driver" in chunk.content
    assert "Specific Exclusions: Mechanical wear" in chunk.content
    assert "Required Documentation: Police report" in chunk.content
