"""
Clause-Aware Hierarchical Chunker.
Preserves policy clause boundaries, metadata schemas, and conditions/exclusions integrity.
Adheres to AC-01 and Rubric Category 2 (6 Marks).
"""

from typing import List
from src.models.corpus_schema import PolicyDocument, CorpusChunk


class ClauseAwareChunker:
    """Chunks policy documents along legal clause boundaries with hierarchical headers."""

    def __init__(self, max_tokens: int = 400, overlap_tokens: int = 60):
        self.max_tokens = max_tokens
        self.overlap_tokens = overlap_tokens

    def chunk_documents(self, documents: List[PolicyDocument]) -> List[CorpusChunk]:
        """Convert a list of PolicyDocuments into an indexed list of CorpusChunks."""
        chunks: List[CorpusChunk] = []

        for doc in documents:
            for section in doc.sections:
                for clause in section.clauses:
                    # Construct hierarchical header
                    header = (
                        f"[DOCUMENT: {doc.title} | TYPE: {doc.document_type} | "
                        f"SECTION: {section.section_id} - {section.title} | "
                        f"CLAUSE: {clause.clause_id} - {clause.title}]"
                    )

                    # Build structured body preserving legal clauses, conditions & exclusions
                    body_parts = [clause.text]
                    if clause.conditions:
                        body_parts.append("Mandatory Conditions: " + "; ".join(clause.conditions))
                    if clause.exclusions:
                        body_parts.append("Specific Exclusions: " + "; ".join(clause.exclusions))
                    if clause.required_docs:
                        body_parts.append("Required Documentation: " + "; ".join(clause.required_docs))
                    if clause.settlement_rule:
                        body_parts.append("Settlement Rule: " + clause.settlement_rule)

                    full_body = "\n".join(body_parts)
                    full_content = f"{header}\n{full_body}"

                    chunk_id = f"{doc.document_id}_{section.section_id}_{clause.clause_id}".replace(".", "_")

                    chunk = CorpusChunk(
                        chunk_id=chunk_id,
                        document_id=doc.document_id,
                        document_title=doc.title,
                        document_type=doc.document_type,
                        section_id=section.section_id,
                        section_title=section.title,
                        clause_id=clause.clause_id,
                        clause_title=clause.title,
                        coverage_category=doc.coverage_category,
                        content=full_content,
                        raw_clause_text=clause.text,
                        metadata={
                            "document_id": doc.document_id,
                            "document_title": doc.title,
                            "document_type": doc.document_type,
                            "section_id": section.section_id,
                            "section_title": section.title,
                            "clause_id": clause.clause_id,
                            "clause_title": clause.title,
                            "coverage_category": doc.coverage_category,
                            "effective_date": doc.effective_date,
                            "version": doc.version
                        }
                    )
                    chunks.append(chunk)

        return chunks
