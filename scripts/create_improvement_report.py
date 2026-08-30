from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak,
    KeepTogether,
)


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "output" / "pdf" / "claims_adjudication_improvement_roadmap.pdf"


def p(text, style):
    return Paragraph(text, style)


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#D9E2F0"))
    canvas.line(42, 34, A4[0] - 42, 34)
    canvas.setFillColor(colors.HexColor("#52616B"))
    canvas.setFont("Helvetica", 8)
    canvas.drawString(42, 20, "Claims Adjudication Policy Assistant - Improvement Roadmap")
    canvas.drawRightString(A4[0] - 42, 20, f"Page {doc.page}")
    canvas.restoreState()


def build_pdf():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="TitleBlue", parent=styles["Title"], fontName="Helvetica-Bold",
        fontSize=22, leading=27, textColor=colors.HexColor("#102A43"), spaceAfter=10,
    ))
    styles.add(ParagraphStyle(
        name="Subtitle", parent=styles["Normal"], fontName="Helvetica", fontSize=10.5,
        leading=15, textColor=colors.HexColor("#52616B"), spaceAfter=14,
    ))
    styles.add(ParagraphStyle(
        name="H1Blue", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=15,
        leading=19, textColor=colors.HexColor("#102A43"), spaceBefore=9, spaceAfter=8,
    ))
    styles.add(ParagraphStyle(
        name="H2Blue", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11.5,
        leading=14, textColor=colors.HexColor("#1F5A85"), spaceBefore=7, spaceAfter=5,
    ))
    styles.add(ParagraphStyle(
        name="Body", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.3,
        leading=13.2, textColor=colors.HexColor("#243B53"), spaceAfter=6,
    ))
    styles.add(ParagraphStyle(
        name="Small", parent=styles["BodyText"], fontName="Helvetica", fontSize=8.1,
        leading=10.5, textColor=colors.HexColor("#243B53"),
    ))
    styles.add(ParagraphStyle(
        name="Callout", parent=styles["BodyText"], fontName="Helvetica-Bold", fontSize=11,
        leading=15, textColor=colors.HexColor("#102A43"), alignment=TA_CENTER,
    ))

    doc = SimpleDocTemplate(
        str(OUTPUT), pagesize=A4, rightMargin=42, leftMargin=42,
        topMargin=46, bottomMargin=46,
        title="Claims Adjudication Policy Assistant - Improvement Roadmap",
        author="Codex",
    )
    story = []
    story.append(p("Claims Adjudication Policy Assistant", styles["TitleBlue"]))
    story.append(p("Improvement roadmap based on the AAIE_016_INS RAG Engineering Rubric", styles["Subtitle"]))

    score_box = Table([[p("<b>Current evidence-based assessment: 74 / 100 - Pass</b><br/>The repository has a strong retrieval architecture and documentation base. The primary barriers to Merit and Distinction are measurement integrity, runtime configuration, and citation enforcement.", styles["Callout"])]], colWidths=[7.0 * inch])
    score_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EAF3FA")),
        ("BOX", (0, 0), (-1, -1), 0.8, colors.HexColor("#6BAED6")),
        ("LEFTPADDING", (0, 0), (-1, -1), 16),
        ("RIGHTPADDING", (0, 0), (-1, -1), 16),
        ("TOPPADDING", (0, 0), (-1, -1), 14),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
    ]))
    story += [score_box, Spacer(1, 14)]

    story.append(p("Executive priority", styles["H1Blue"]))
    story.append(p("Do not spend time polishing the UI. The rubric explicitly prioritizes retrieval quality and evidence. First replace the placeholder evaluation and model-comparison logic with real, reproducible experiments; then harden the grounding checks and make configuration truly runtime-driven.", styles["Body"]))

    story.append(p("Rubric score recovery plan", styles["H1Blue"]))
    score_data = [
        [p("<b>Category</b>", styles["Small"]), p("<b>Now</b>", styles["Small"]), p("<b>Target</b>", styles["Small"]), p("<b>Highest-value change</b>", styles["Small"])],
        [p("Business and requirements", styles["Small"]), p("15/15", styles["Small"]), p("15/15", styles["Small"]), p("Maintain existing evidence.", styles["Small"])],
        [p("Ingestion and indexing", styles["Small"]), p("15/15", styles["Small"]), p("15/15", styles["Small"]), p("Document a clean re-index verification.", styles["Small"])],
        [p("Retrieval quality", styles["Small"]), p("21/25", styles["Small"]), p("25/25", styles["Small"]), p("Load retrieval YAML and execute decomposed subqueries.", styles["Small"])],
        [p("Generation and grounding", styles["Small"]), p("10/15", styles["Small"]), p("15/15", styles["Small"]), p("Require one validated clause citation on every non-abstained answer.", styles["Small"])],
        [p("RAG evaluation", styles["Small"]), p("9/20", styles["Small"]), p("20/20", styles["Small"]), p("Run actual RAGAS metrics with Gemini judge and preserve raw outputs.", styles["Small"])],
        [p("Model selection and engineering", styles["Small"]), p("4/10", styles["Small"]), p("10/10", styles["Small"]), p("Measure two Gemini models on the golden set; remove hard-coded claims.", styles["Small"])],
    ]
    score_table = Table(score_data, colWidths=[1.35*inch, 0.6*inch, 0.7*inch, 4.35*inch], repeatRows=1)
    score_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F5A85")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F7FAFC")),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#C8D6E5")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story += [score_table, Spacer(1, 12)]

    story.append(p("1. Replace the pseudo-RAGAS evaluator - highest priority", styles["H1Blue"]))
    story.append(p("<b>Problem:</b> <font name='Courier'>evaluation/ragas_evaluator.py</font> labels custom heuristics as RAGAS. It does not call the RAGAS library, and it assigns values such as answer relevancy and faithfulness from fixed rules. The resulting 0.9659 score cannot substantiate the rubric claim.", styles["Body"]))
    story.append(p("<b>Make this change:</b> Build a RAGAS dataset from the golden set with question, answer, contexts, reference answer, and reference contexts. Use the Gemini-compatible RAGAS evaluator for context precision, context recall, faithfulness, and answer relevancy. Store per-query results, model/version, judge configuration, run timestamp, errors, and aggregate scores in a committed JSON report.", styles["Body"]))
    story.append(p("<b>Acceptance check:</b> A fresh <font name='Courier'>python scripts/run_evaluation.py</font> run produces the committed report from the same golden set. A regression test reads the real metrics and fails below the declared thresholds.", styles["Body"]))

    story.append(p("2. Turn the model comparison into an experiment", styles["H1Blue"]))
    story.append(p("<b>Problem:</b> <font name='Courier'>evaluation/llm_comparator.py</font> constructs fixed results for Gemini Flash and Pro. No candidate model is called, so the reported costs, latency, and quality values are not benchmark evidence.", styles["Body"]))
    story.append(p("<b>Make this change:</b> Iterate over two approved Gemini model IDs and the entire golden set. Capture wall-clock latency for each request, token usage where returned by the SDK, failures/retries, abstention rate, and the real RAGAS result per model. Calculate cost from a versioned, cited pricing snapshot or label it as an estimate. Commit the raw machine-readable results plus a concise selection rationale.", styles["Body"]))
    story.append(p("<b>Acceptance check:</b> The report can trace each aggregate number to per-query records and clearly states the exact models, date, data size, judge, and evaluation mode.", styles["Body"]))

    story.append(p("3. Enforce citations as a hard safety invariant", styles["H1Blue"]))
    story.append(p("<b>Problem:</b> <font name='Courier'>AdjudicationGuardrail.post_validate_response()</font> abstains only if invalid citations were supplied. An answer with an empty citation list can pass even though the PDF requires at least one clause-level citation per supported answer.", styles["Body"]))
    story.append(p("<b>Make this change:</b> After filtering citations, return a refusal when <i>no valid citations remain</i>, regardless of whether the LLM originally supplied none or invalid ones. Validate document title, section ID, clause ID, and citation membership against retrieved chunks. Add a test for an LLM response with an empty citations array.", styles["Body"]))
    story.append(p("<b>Suggested invariant:</b> <font name='Courier'>if not response.abstention_flag and len(valid_citations) == 0: refuse</font>.", styles["Body"]))

    story.append(p("4. Make external configuration real", styles["H1Blue"]))
    story.append(p("<b>Problem:</b> <font name='Courier'>config/retrieval_config.yaml</font> advertises retrieval parameters, but the runtime reads values from defaults in <font name='Courier'>config/settings.py</font>. The YAML is not loaded; this weakens NFR-04.", styles["Body"]))
    story.append(p("<b>Make this change:</b> Parse the YAML once into typed Pydantic settings. Feed chunk size/overlap to the chunker; lexical and dense top-K, RRF constant, reranker top-K/threshold, query-transformation flags, and abstention threshold to their runtime components. Add a test that changes a temporary YAML value and demonstrates the component receives it.", styles["Body"]))

    story.append(p("5. Complete multi-part query handling", styles["H1Blue"]))
    story.append(p("The transformer records subqueries, but the pipeline searches only <font name='Courier'>transformed_query</font>. For decomposed questions, retrieve for each subquery, combine candidate lists, then fuse and rerank once. Add golden-set cases that require separate coverage, exclusion, and documentation clauses.", styles["Body"]))

    story.append(PageBreak())
    story.append(p("6. Improve reproducibility and submission hygiene", styles["H1Blue"]))
    hygiene = [
        [p("<b>Action</b>", styles["Small"]), p("<b>Why it matters</b>", styles["Small"])],
        [p("Commit intended report and sample-output updates before submission.", styles["Small"]), p("The rubric scores committed repository evidence only.", styles["Small"])],
        [p("Make evaluation deterministic where possible; record API failures and retry counts.", styles["Small"]), p("Prevents a passing report from hiding partial or failed API runs.", styles["Small"])],
        [p("Use the declared max_retries and timeout settings in generator calls.", styles["Small"]), p("Aligns implementation with NFR-05 claims.", styles["Small"])],
        [p("Commit an evaluation manifest with package versions, model IDs, and command line.", styles["Small"]), p("Lets reviewers regenerate results and audit drift.", styles["Small"])],
        [p("Keep a clean git status at final submission.", styles["Small"]), p("Avoids evidence being present locally but absent from the scored commit.", styles["Small"])],
    ]
    hygiene_table = Table(hygiene, colWidths=[2.8*inch, 4.2*inch], repeatRows=1)
    hygiene_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F5A85")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F7FAFC")),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#C8D6E5")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story += [hygiene_table, Spacer(1, 12)]

    story.append(p("Recommended implementation order", styles["H1Blue"]))
    order = [
        "1. Implement real RAGAS and commit a fresh, reproducible report.",
        "2. Benchmark two Gemini candidates over the golden set and commit raw results plus the comparison.",
        "3. Make empty or unverified citations trigger abstention; extend end-to-end tests.",
        "4. Load and test retrieval YAML; retrieve over every decomposed subquery.",
        "5. Run ingestion, evaluation, and full tests from a clean environment; commit all intended evidence.",
    ]
    for item in order:
        story.append(p(item, styles["Body"]))

    story.append(Spacer(1, 9))
    story.append(p("Expected outcome: completing items 1-4 should reasonably close the 26-point gap and make a Distinction submission defensible on both static review and technical audit.", styles["Callout"]))
    doc.build(story, onFirstPage=footer, onLaterPages=footer)


if __name__ == "__main__":
    build_pdf()
    print(OUTPUT)
