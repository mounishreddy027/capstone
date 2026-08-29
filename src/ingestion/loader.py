"""
Corpus Loader for Synthetic Claims Documents.
Loads and validates policy wordings, claims manuals, and checklists.
"""

import json
from pathlib import Path
from typing import List, Optional
from src.models.corpus_schema import PolicyDocument
from config.settings import settings


class PolicyLoader:
    """Loads and validates policy documents from corpus directory."""

    def __init__(self, corpus_dir: Optional[Path] = None):
        self.corpus_dir = Path(corpus_dir) if corpus_dir else settings.corpus_dir

    def load_all_documents(self) -> List[PolicyDocument]:
        """Load and validate all JSON documents in corpus directory."""
        if not self.corpus_dir.exists():
            raise FileNotFoundError(f"Corpus directory not found at: {self.corpus_dir}")

        documents: List[PolicyDocument] = []
        for file_path in self.corpus_dir.glob("*.json"):
            if file_path.name == "corpus_inventory.json":
                continue
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                doc = PolicyDocument(**data)
                documents.append(doc)
            except Exception as e:
                print(f"[WARN] Failed to load {file_path.name}: {e}")

        return documents

    def get_document_by_id(self, document_id: str) -> Optional[PolicyDocument]:
        """Retrieve a specific document by its ID."""
        file_path = self.corpus_dir / f"{document_id}.json"
        if not file_path.exists():
            return None
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return PolicyDocument(**data)
