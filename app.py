import streamlit as st
from utils.file_loader import load_pdf, load_docx, load_txt
from utils.preprocess import clean_text, split_clauses
from utils.clause_detector import detect_clauses
from utils.risk_analyzer import analyze_risk
from utils.explanation import explain_clause

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="AI Contract Risk Bot",
    page_icon="⚖️",
    layout="wide"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
body {
    background: linear-gradient(120deg, #fdfbfb 0%, #ebedee 100%);
}
.glass {
    background: rgba(255, 255, 255, 0.7);
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 8px 32px rgba(31,38,135,.1);
    backdrop-filter: blur(6px);
}
.metric {
    text-align: center;
    padding: 15px;
}
.badge-high {color:#fff;background:#ff4b4b;padding:6px 14px;border-radius:20px;}
.badge-medium {color:#fff;background:#f59e0b;padding:6px 14px;border-radius:20px;}
.badge-low {color:#fff;background:#22c55e;padding:6px 14px;border-radius:20px;}
.clause-card {
    background: white;
    padding: 16px;
    border-radius: 14px;
    margin-bottom: 12px;
    border-left: 6px solid #6366f1;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("<h1>⚖️ AI Contract Risk Assessment</h1>", unsafe_allow_html=True)
st.caption("Understand contracts. Detect risks. Make smarter decisions.")

st.divider()

# ---------------- SIDEBAR ----------------
st.sidebar.header("📤 Upload Contract")
uploaded_file = st.sidebar.file_uploader(
    "PDF / DOCX / TXT",
    type=["pdf", "docx", "txt"]
)

st.sidebar.markdown("### ⚙️ Filters")
risk_filter = st.sidebar.multiselect(
    "Filter by Risk Level",
    ["High", "Medium", "Low"],
    default=["High", "Medium", "Low"]
)

# ---------------- PROCESS ----------------
if uploaded_file:
    with st.spinner("🔍 AI is analyzing the contract..."):
        if uploaded_file.type == "application/pdf":
            raw_text = load_pdf(uploaded_file)
        elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            raw_text = load_docx(uploaded_file)
        else:
            raw_text = load_txt(uploaded_file)

        cleaned = clean_text(raw_text)
        clauses = split_clauses(cleaned)
        detected = detect_clauses(clauses)
        results, overall_risk = analyze_risk(detected)

    # ---------------- METRICS ----------------
    high = sum(1 for r in results if r["risk"] == "High")
    medium = sum(1 for r in results if r["risk"] == "Medium")
    low = sum(1 for r in results if r["risk"] == "Low")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Clauses", len(results))
    col2.metric("🔴 High Risk", high)
    col3.metric("🟠 Medium Risk", medium)
    col4.metric("🟢 Low Risk", low)

    st.divider()

    # ---------------- RISK BAR ----------------
    risk_value = {"Low": 30, "Medium": 65, "High": 90}[overall_risk]
    st.markdown("### 📊 Overall Contract Risk")
    st.progress(risk_value)

    if overall_risk == "High":
        st.error("🚨 High Risk Contract – Review carefully")
    elif overall_risk == "Medium":
        st.warning("⚠️ Medium Risk Contract")
    else:
        st.success("✅ Low Risk Contract")

    # ---------------- TABS ----------------
    tab1, tab2, tab3 = st.tabs(["📌 Clause Analysis", "📄 Contract Summary", "🧾 Raw Text"])

    # -------- TAB 1 --------
    with tab1:
        for r in results:
            if r["risk"] not in risk_filter:
                continue

            badge = f"badge-{r['risk'].lower()}"
            with st.expander(f"{r['type']} Clause"):
                st.markdown(f"""
                <div class="clause-card">
                    <span class="{badge}">{r['risk']} Risk</span>
                    <p>{r['text']}</p>
                </div>
                """, unsafe_allow_html=True)
                st.info(explain_clause(r["type"]))

    # -------- TAB 2 --------
    with tab2:
        st.markdown("<div class='glass'>", unsafe_allow_html=True)
        st.write("""
        **Contract Overview**
        - Automatically analyzed using NLP
        - Key legal clauses identified
        - Risk levels assigned using rule-based AI
        - Simplified explanations provided for SMEs
        """)
        st.markdown("</div>", unsafe_allow_html=True)

    # -------- TAB 3 --------
    with tab3:
        st.text_area("Extracted Contract Text", cleaned, height=400)

else:
    st.info("👈 Upload a contract from the sidebar to start")

