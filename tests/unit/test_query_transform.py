"""Unit tests for Query Transformation Engine (AC-07)."""

import pytest
from src.retrieval.query_transform import QueryTransformer


def test_acronym_expansion():
    """Verify expansion of insurance abbreviations."""
    transformer = QueryTransformer(enable_expansion=True, enable_decomposition=False)
    query = "Does UM/UIM apply to hit-and-run claims and what is the ACV depreciation?"
    res = transformer.transform(query)

    assert "Uninsured and Underinsured Motorist" in res.transformed_query
    assert "Actual Cash Value" in res.transformed_query


def test_compound_query_decomposition():
    """Verify decomposition of multi-part questions."""
    transformer = QueryTransformer(enable_expansion=False, enable_decomposition=True)
    query = "Is hail covered under the auto policy and also what documents are required?"
    res = transformer.transform(query)

    assert len(res.sub_queries) >= 2
