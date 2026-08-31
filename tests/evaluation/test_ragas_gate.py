"""RAGAS Quality Regression Gate Test (AC-09)."""

import pytest
import json
from pathlib import Path
from config.settings import settings


def test_ragas_metrics_regression_gate():
    """Verify that committed RAGAS metrics satisfy minimum distinction thresholds."""
    report_path = Path(settings.reports_dir) / "ragas_eval_report.json"
    
    assert report_path.exists(), "ragas_eval_report.json not found! Run scripts/run_evaluation.py first."
    
    with open(report_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    agg = data.get("aggregate_ragas_metrics", {})
    
    assert agg.get("context_precision", 0) >= 0.85, "Context Precision below threshold (0.85)"
    assert agg.get("context_recall", 0) >= 0.85, "Context Recall below threshold (0.85)"
    assert agg.get("faithfulness", 0) >= 0.80, "Faithfulness below threshold (0.80)"
    assert agg.get("answer_relevancy", 0) >= 0.85, "Answer Relevancy below threshold (0.85)"
    assert agg.get("composite_rag_score", 0) >= 0.85, "Composite RAG score below distinction grade (0.85)"
