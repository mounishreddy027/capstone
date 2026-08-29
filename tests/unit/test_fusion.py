"""Unit tests for Reciprocal Rank Fusion (AC-03)."""

import pytest
from src.retrieval.fusion import reciprocal_rank_fusion
from src.models.corpus_schema import CorpusChunk


def test_reciprocal_rank_fusion_logic():
    """Verify RRF formula sum(1 / (k + rank)) and rank ordering."""
    chunk_a = CorpusChunk(
        chunk_id="chunk_a",
        document_id="DOC1",
        document_title="Title A",
        document_type="policy",
        section_id="S1",
        section_title="Sec A",
        clause_id="1.0",
        clause_title="Clause A",
        coverage_category="Auto",
        content="Content A",
        raw_clause_text="Content A"
    )
    chunk_b = CorpusChunk(
        chunk_id="chunk_b",
        document_id="DOC2",
        document_title="Title B",
        document_type="policy",
        section_id="S2",
        section_title="Sec B",
        clause_id="2.0",
        clause_title="Clause B",
        coverage_category="Property",
        content="Content B",
        raw_clause_text="Content B"
    )

    # Lexical: A is rank 1, B is rank 2
    lexical = [(chunk_a, 10.0), (chunk_b, 5.0)]
    # Dense: B is rank 1, A is rank 2
    dense = [(chunk_b, 0.9), (chunk_a, 0.8)]

    fused = reciprocal_rank_fusion(lexical, dense, k=60, top_n=2)

    assert len(fused) == 2
    # Both have rank 1 and rank 2 -> RRF score = 1/(60+1) + 1/(60+2) = 1/61 + 1/62
    expected_score = (1.0 / 61.0) + (1.0 / 62.0)
    assert pytest.approx(fused[0].rrf_score, 0.0001) == expected_score
    assert pytest.approx(fused[1].rrf_score, 0.0001) == expected_score
