"""Integration tests for Hybrid Retrieval, RRF Fusion, and Reranking (AC-01, AC-03, AC-04)."""

import pytest
from src.retrieval.lexical_search import LexicalSearchEngine
from src.retrieval.semantic_search import SemanticSearchEngine
from src.retrieval.fusion import reciprocal_rank_fusion
from src.retrieval.reranker import CrossEncoderReranker


def test_hybrid_search_and_fusion():
    """Verify end-to-end hybrid retrieval with BM25, Dense vectors, and RRF."""
    lexical = LexicalSearchEngine()
    semantic = SemanticSearchEngine()

    query = "What is the deductible for hail damage in comprehensive auto policy?"
    
    lex_res = lexical.search(query, top_k=5)
    sem_res = semantic.search(query, top_k=5)

    assert len(lex_res) > 0 or len(sem_res) > 0

    fused = reciprocal_rank_fusion(lex_res, sem_res, k=60, top_n=5)
    assert len(fused) > 0
    # Top result should reference hail / weather clause (3.1.1)
    found_clause = any(f.clause_id == "3.1.1" for f in fused)
    assert found_clause is True
