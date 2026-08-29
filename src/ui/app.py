"""
Interactive Streamlit UI for Claims Adjudication Policy Assistant.
Provides live query adjudication, citation highlighting, and provenance inspection.
"""

import sys
from pathlib import Path
import streamlit as st

# Add project root to sys.path
BASE_DIR = Path(__file__).resolve().parent.parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from src.pipeline import ClaimsRAGPipeline
from config.settings import settings

st.set_page_config(
    page_title="Claims Policy Adjudication Assistant",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Claims Adjudication Policy Assistant")
st.caption(f"Business Case: {settings.project_id} · Gen AI & RAG Capstone Engineering")

# Sidebar Configuration
st.sidebar.header("⚙️ Pipeline Configuration")
enable_reranker = st.sidebar.checkbox("Enable Neural Cross-Encoder Reranker", value=True)
enable_query_transform = st.sidebar.checkbox("Enable Query Transformation", value=True)
enable_conflict = st.sidebar.checkbox("Enable Clause Conflict Surfacing", value=True)
abstention_threshold = st.sidebar.slider(
    "Abstention Confidence Cutoff",
    min_value=0.0,
    max_value=1.0,
    value=settings.abstention_confidence_threshold,
    step=0.05
)

# Sample Queries
st.sidebar.subheader("📋 Preset Adjudication Scenarios")
sample_queries = {
    "Auto Hail & Windshield Waiver": "Is hail damage covered under the commercial auto policy, and what happens to the deductible if repaired by a preferred glazier?",
    "Hit-and-Run Police Report Rule": "What conditions and police report deadlines apply to hit-and-run claims under Uninsured Motorist coverage?",
    "Water Backup & Sump Overflow": "What is the sublimit and deductible for sump pump overflow under the commercial property policy?",
    "Total Loss ACV Mileage Adjustment": "How is vehicle mileage adjustment calculated when determining Actual Cash Value (ACV)?",
    "Out-of-Domain Refusal Test": "Is damage to a lunar orbital satellite covered under this commercial auto policy?"
}

selected_scenario = st.sidebar.selectbox("Choose a scenario:", ["-- Custom Query --"] + list(sample_queries.keys()))

if selected_scenario != "-- Custom Query --":
    query_input = sample_queries[selected_scenario]
else:
    query_input = ""

user_query = st.text_area("Enter Claims Policy Inquiry:", value=query_input, height=100)

if st.button("🔎 Adjudicate Claim", type="primary"):
    if not user_query.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Executing hybrid retrieval, reranking, and grounded generation..."):
            pipeline = ClaimsRAGPipeline(
                enable_reranker=enable_reranker,
                enable_query_transform=enable_query_transform,
                enable_conflict_detection=enable_conflict
            )
            pipeline.guardrail.confidence_threshold = abstention_threshold
            
            resp = pipeline.adjudicate(user_query)

        col1, col2 = st.columns([2, 1])

        with col1:
            if resp.abstention_flag:
                st.error("⚠️ Assistant Abstained from Answering")
                st.info(resp.answer_text)
                if resp.conflict_notes:
                    st.caption(f"Reason: {resp.conflict_notes}")
            else:
                st.success("✅ Grounded Adjudication Output")
                st.markdown(f"### Answer\n{resp.answer_text}")

                if resp.conflict_notes:
                    st.warning(f"⚠️ **Conflict Alert**: {resp.conflict_notes}")

                # Citations
                st.subheader("📚 Verified Clause-Level Citations")
                for cit in resp.citations:
                    with st.expander(f"📌 [{cit.document_title}] Clause {cit.clause_id} - {cit.clause_title}"):
                        st.write(f"**Section**: {cit.section_id}")
                        if cit.excerpt:
                            st.info(f'"{cit.excerpt}..."')

                # Conditions & Required Documents
                tab1, tab2 = st.tabs(["📋 Mandatory Conditions", "📂 Required Documentation"])
                with tab1:
                    if resp.coverage_conditions:
                        for cond in resp.coverage_conditions:
                            st.write(f"• **Clause {cond.clause_id}**: {cond.condition_description}")
                    else:
                        st.write("No specific preconditions identified.")

                with tab2:
                    if resp.required_documentation:
                        for doc in resp.required_documentation:
                            st.write(f"• **{doc.document_name}** (Mandated by Clause {doc.clause_reference})")
                    else:
                        st.write("No required documents specified.")

        with col2:
            st.subheader("📊 Confidence & Metadata")
            st.metric("Grounding Confidence", f"{resp.confidence_score * 100:.1f}%")
            st.write(f"**Applicable Clauses**: `{', '.join(resp.applicable_clauses) if resp.applicable_clauses else 'None'}`")
            st.caption(f"_{resp.disclaimer}_")
