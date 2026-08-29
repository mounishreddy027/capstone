#!/usr/bin/env python3
"""
Corpus Ingestion & Indexing Pipeline.
Idempotently processes synthetic policy documents into ChromaDB & BM25.
Adheres to AC-01 and NFR-02 (Single-command execution).
"""

import sys
import argparse
from pathlib import Path

# Add project root to sys.path
BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from src.ingestion.loader import PolicyLoader
from src.ingestion.chunker import ClauseAwareChunker
from src.ingestion.indexer import PolicyIndexer
from config.settings import settings


def run_ingestion(force_reindex: bool = False):
    print("==================================================")
    print(" CLAIMS POLICY CORPUS - INGESTION & INDEXING")
    print("==================================================")

    # 1. Load documents
    loader = PolicyLoader()
    documents = loader.load_all_documents()
    print(f"[INFO] Loaded {len(documents)} policy documents from {loader.corpus_dir}")

    if len(documents) < 30:
        print(f"[WARN] Corpus document count ({len(documents)}) is below the required 30 documents!")
    else:
        print(f"[PASS] AC-01 Requirement Met: >= 30 documents ({len(documents)} documents)")

    # 2. Chunk documents
    chunker = ClauseAwareChunker()
    chunks = chunker.chunk_documents(documents)
    print(f"[INFO] Generated {len(chunks)} clause-aware hierarchical chunks")

    # 3. Index into Vector Store & BM25
    indexer = PolicyIndexer()
    summary = indexer.index_chunks(chunks, force_reindex=force_reindex)

    print("\n--- INGESTION SUMMARY ---")
    for k, v in summary.items():
        print(f"  {k:20}: {v}")
    print("--------------------------------------------------")
    print("[SUCCESS] Ingestion & Indexing completed idempotently.")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Ingest and index synthetic claims corpus")
    parser.add_argument("--reindex", action="store_true", help="Force rebuild of index")
    args = parser.parse_args()

    return run_ingestion(force_reindex=args.reindex)


if __name__ == "__main__":
    sys.exit(main())
