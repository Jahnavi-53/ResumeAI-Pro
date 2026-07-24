import streamlit as st
from views.dashboard import show_dashboard
from views.analyzer import show_analyzer

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title=" ResumeAI Pro",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LOAD CSS ----------------
def load_css():
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# ---------------- SIDEBAR ----------------
st.sidebar.title("🚀 ResumeAI Pro")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "📄 Resume Analyzer",
        "ℹ️ About"
    ]
)

# ---------------- PAGES ----------------

if page == "🏠 Dashboard":
    show_dashboard()

elif page == "📄 Resume Analyzer":
    show_analyzer()

elif page == "ℹ️ About":

    st.title("ℹ️ About ResumeAI Pro")

    st.markdown("""
### ResumeAI Pro

ResumeAI Pro is an AI-powered Resume Analyzer developed using **Python** and **Streamlit**.

### Features

- 📄 Resume Upload
- 👤 Candidate Details
- 💻 Skill Extraction
- 🎯 ATS Score
- 💼 Job Match Score
- 📊 Skills Chart
- 📥 PDF Report Download

### Technologies Used

- Python
- Streamlit
- PyPDF2
- Plotly
- Regular Expressions

---

**Developed by Jaanu ❤️**
""")