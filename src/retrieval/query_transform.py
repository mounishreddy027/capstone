"""
Query Transformation Engine (AC-07).
Implements acronym expansion, domain entity normalization, and compound query decomposition.
"""

import re
from typing import List, Tuple
from src.models.schemas import QueryTransformationResult

INSURANCE_ACRONYMS: List[Tuple[str, str]] = [
    (r"UM/UIM", "Uninsured and Underinsured Motorist"),
    (r"\bUM\b(?!/)", "Uninsured Motorist"),
    (r"(?<!/)\bUIM\b", "Underinsured Motorist"),
    (r"\bACV\b", "Actual Cash Value"),
    (r"\bRCV\b", "Replacement Cost Value"),
    (r"\bTNC\b", "Transportation Network Company rideshare"),
    (r"\bLKQ\b", "Like Kind and Quality replacement parts"),
    (r"\bTLT\b", "Constructive Total Loss Threshold formula"),
    (r"\bCIH\b", "Certified Industrial Hygienist mold spore testing"),
    (r"\bAPS\b", "Attending Physician Statement"),
    (r"\bAD&D\b", "Accidental Death and Dismemberment"),
    (r"\bUB-04\b", "Hospital UB-04 CMS-1500 billing form")
]


class QueryTransformer:
    """Transforms, enriches, and decomposes complex claims queries."""

    def __init__(self, enable_expansion: bool = True, enable_decomposition: bool = True):
        self.enable_expansion = enable_expansion
        self.enable_decomposition = enable_decomposition

    def expand_terms(self, query: str) -> str:
        """Expand domain-specific insurance abbreviations and acronyms."""
        transformed = query
        for pattern, expansion in INSURANCE_ACRONYMS:
            transformed = re.sub(pattern, expansion, transformed, flags=re.IGNORECASE)
        return transformed

    def decompose_query(self, query: str) -> List[str]:
        """Decompose compound questions into focused sub-queries."""
        sub_queries = [query]
        
        # Split on conjunctions or question marks if present
        delimiters = [r"\band also\b", r"\bas well as\b", r"\bplus what\b", r"\b\?\s+"]
        parts = [query]
        for d in delimiters:
            new_parts = []
            for p in parts:
                splits = re.split(d, p, flags=re.IGNORECASE)
                new_parts.extend([s.strip() for s in splits if len(s.strip()) > 5])
            parts = new_parts

        if len(parts) > 1:
            sub_queries.extend(parts)
            
        # Deduplicate while preserving order
        seen = set()
        unique_subs = []
        for q in sub_queries:
            clean = q.rstrip("?").strip()
            if clean and clean not in seen:
                seen.add(clean)
                unique_subs.append(clean)
                
        return unique_subs

    def transform(self, query: str) -> QueryTransformationResult:
        """Execute full transformation pipeline."""
        expanded = self.expand_terms(query) if self.enable_expansion else query
        subs = self.decompose_query(expanded) if self.enable_decomposition else [expanded]

        return QueryTransformationResult(
            original_query=query,
            transformed_query=expanded,
            sub_queries=subs,
            extracted_entities={"acronyms_expanded": str(self.enable_expansion)}
        )
