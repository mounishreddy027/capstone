"""
Clause Conflict Surfacing Engine (Good-to-Have Differentiator).
Identifies tensions between affirmative coverage terms and statutory exclusions.
"""

from typing import List, Optional
from src.models.schemas import RetrievedContextChunk


class ClauseConflictDetector:
    """Scans retrieved policy chunks to surface coverage-exclusion collisions."""

    def detect_conflicts(self, chunks: List[RetrievedContextChunk]) -> Optional[str]:
        """
        Analyzes chunks for co-occurring affirmative coverage and exclusion clauses.
        """
        has_coverage = False
        has_exclusion = False
        coverage_clauses = []
        exclusion_clauses = []

        for chunk in chunks:
            content_lower = chunk.content.lower()
            if "we will pay" in content_lower or "covers direct" in content_lower or "provides coverage" in content_lower:
                has_coverage = True
                coverage_clauses.append(f"{chunk.document_title} (Clause {chunk.clause_id})")
            if "we will not pay" in content_lower or "exclusion" in content_lower or "no coverage" in content_lower:
                has_exclusion = True
                exclusion_clauses.append(f"{chunk.document_title} (Clause {chunk.clause_id})")

        if has_coverage and has_exclusion:
            return (
                f"Potential Policy Conflict Surfaced: Affirmative coverage in {', '.join(set(coverage_clauses))} "
                f"may be restricted by exclusion provisions in {', '.join(set(exclusion_clauses))}. "
                f"Adjuster review of endorsement schedule is advised."
            )

        return None
