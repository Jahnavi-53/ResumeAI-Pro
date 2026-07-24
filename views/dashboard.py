import streamlit as st

def show_dashboard():

    st.markdown("""
    <div style="
        background:linear-gradient(135deg,#0F172A,#1E293B);
        padding:35px;
        border-radius:20px;
        border:1px solid #334155;
        margin-bottom:25px;
    ">
        <h1 style="color:white;">👋 Welcome Back</h1>
        <h3 style="color:#CBD5E1;font-weight:400;">
            Analyze your resume with AI and boost your ATS score.
        </h3>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("ATS Score", "89%", "+5%")

    with col2:
        st.metric("Skills", "24", "+3")

    with col3:
        st.metric("Projects", "7", "+1")

    with col4:
        st.metric("Job Match", "91%", "+8%")

    st.write("")

    left, right = st.columns([2,1])

    with left:

        st.markdown("""
        ### 📄 Resume Upload
        Upload your latest resume below.
        """)

        resume = st.file_uploader(
            "",
            type=["pdf"]
        )

        if resume:

            st.success("Resume Uploaded Successfully!")

    with right:

        st.markdown("""
        <div style="
        background:#18181B;
        padding:25px;
        border-radius:18px;
        border:1px solid #27272A;
        ">
        <h3 style="color:white;">🤖 AI Assistant</h3>

        <p style="color:#A1A1AA;">
        ✔ Resume Review<br>
        ✔ ATS Optimization<br>
        ✔ Missing Skills<br>
        ✔ Job Match
        </p>

        </div>
        """, unsafe_allow_html=True)

    st.write("")

    c1,c2=st.columns(2)

    with c1:

        st.markdown("""
        <div style="
        background:#18181B;
        padding:25px;
        border-radius:18px;
        border:1px solid #27272A;
        ">
        <h3 style="color:white;">🔥 Resume Strength</h3>

        ⭐⭐⭐⭐☆

        <br><br>

        Resume is well structured.
        </div>
        """,unsafe_allow_html=True)

    with c2:

        st.markdown("""
        <div style="
        background:#18181B;
        padding:25px;
        border-radius:18px;
        border:1px solid #27272A;
        ">
        <h3 style="color:white;">🎯 Suggestions</h3>

        • Add GitHub

        • Add LinkedIn

        • Improve Skills Section

        • Add Certifications

        </div>
        """,unsafe_allow_html=True)