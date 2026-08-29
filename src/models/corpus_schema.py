"""
Corpus and Policy Schema Definitions.
Supports hierarchical policy representation and clause-aware chunking.
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field


class PolicyClause(BaseModel):
    """Represents an atomic policy clause or rule."""
    clause_id: str = Field(..., description="Unique clause identifier e.g. '3.2.1'")
    title: str = Field(..., description="Clause title e.g. 'Collision Physical Damage'")
    text: str = Field(..., description="Full legal/procedural clause wording")
    conditions: List[str] = Field(default_factory=list, description="Conditions for coverage")
    exclusions: List[str] = Field(default_factory=list, description="Explicit exclusions or carve-outs")
    required_docs: List[str] = Field(default_factory=list, description="Mandatory claims documentation")
    settlement_rule: Optional[str] = Field(default=None, description="Deductible or calculation formula")


class PolicySection(BaseModel):
    """Represents a major section within a policy document."""
    section_id: str = Field(..., description="Section identifier e.g. 'SEC_03'")
    title: str = Field(..., description="Section title e.g. 'Coverage & Perils'")
    description: Optional[str] = Field(default="", description="Section scope overview")
    clauses: List[PolicyClause] = Field(default_factory=list, description="List of clauses in this section")


class PolicyDocument(BaseModel):
    """Represents a complete policy wording, claims manual, or checklist."""
    document_id: str = Field(..., description="Unique document ID e.g. 'AUTO_POL_001'")
    title: str = Field(..., description="Document title e.g. 'Commercial Auto Policy 2024'")
    document_type: str = Field(..., description="Type: policy_wording, claims_manual, exclusion_schedule, checklist, settlement_rules")
    coverage_category: str = Field(..., description="Category: Auto, Property, Health, Liability, Life")
    effective_date: str = Field(default="2024-01-01", description="Effective policy date")
    version: str = Field(default="1.0", description="Policy version string")
    sections: List[PolicySection] = Field(default_factory=list, description="Sections comprising the document")


class CorpusChunk(BaseModel):
    """Represents an indexed chunk with rich hierarchical metadata."""
    chunk_id: str = Field(..., description="Unique chunk identifier")
    document_id: str = Field(..., description="Source document ID")
    document_title: str = Field(..., description="Source document title")
    document_type: str = Field(..., description="Document type")
    section_id: str = Field(..., description="Section ID")
    section_title: str = Field(..., description="Section title")
    clause_id: str = Field(..., description="Clause ID e.g. '3.2.1'")
    clause_title: str = Field(..., description="Clause title")
    coverage_category: str = Field(..., description="Category: Auto, Property, etc.")
    content: str = Field(..., description="Full text payload of the chunk with context header")
    raw_clause_text: str = Field(..., description="Pure clause text without header")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Arbitrary metadata dict")
