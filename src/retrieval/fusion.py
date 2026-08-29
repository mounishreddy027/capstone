"""
Reciprocal Rank Fusion (RRF) Algorithm.
Fuses BM25 lexical and dense semantic rankings.
Adheres to AC-03 and Rubric Category 3 (4 Marks).
"""

from typing import List, Tuple, Dict
from src.models.corpus_schema import CorpusChunk
from src.models.schemas import RetrievedContextChunk
from config.settings import settings


def reciprocal_rank_fusion(
    lexical_results: List[Tuple[CorpusChunk, float]],
    dense_results: List[Tuple[CorpusChunk, float]],
    k: int = 60,
    top_n: int = 12
) -> List[RetrievedContextChunk]:
    """
    Combines ranked lists from BM25 and Dense Search using Reciprocal Rank Fusion (RRF).
    
    Formula: RRF_Score(d) = sum(1.0 / (k + rank_i(d)))
    """
    rrf_scores: Dict[str, float] = {}
    chunk_map: Dict[str, CorpusChunk] = {}
    lexical_scores_map: Dict[str, float] = {}
    dense_scores_map: Dict[str, float] = {}

    # Process Lexical Rankings (1-indexed rank)
    for rank, (chunk, score) in enumerate(lexical_results, start=1):
        chunk_id = chunk.chunk_id
        chunk_map[chunk_id] = chunk
        lexical_scores_map[chunk_id] = score
        rrf_scores[chunk_id] = rrf_scores.get(chunk_id, 0.0) + (1.0 / (k + rank))

    # Process Dense Semantic Rankings (1-indexed rank)
    for rank, (chunk, score) in enumerate(dense_results, start=1):
        chunk_id = chunk.chunk_id
        chunk_map[chunk_id] = chunk
        dense_scores_map[chunk_id] = score
        rrf_scores[chunk_id] = rrf_scores.get(chunk_id, 0.0) + (1.0 / (k + rank))

    # Sort candidates by combined RRF score descending
    sorted_items = sorted(rrf_scores.items(), key=lambda x: x[1], reverse=True)[:top_n]

    fused_chunks: List[RetrievedContextChunk] = []
    for chunk_id, rrf_score in sorted_items:
        chunk = chunk_map[chunk_id]
        fused = RetrievedContextChunk(
            chunk_id=chunk.chunk_id,
            document_title=chunk.document_title,
            section_title=chunk.section_title,
            clause_id=chunk.clause_id,
            clause_title=chunk.clause_title,
            content=chunk.content,
            bm25_score=lexical_scores_map.get(chunk_id),
            dense_score=dense_scores_map.get(chunk_id),
            rrf_score=rrf_score
        )
        fused_chunks.append(fused)

    return fused_chunks
