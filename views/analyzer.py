import streamlit as st
from modules.pdf_parser import extract_text_from_pdf
from modules.skill_extractor import extract_skills
from modules.ats_score import calculate_ats_score
from modules.resume_info import *
from modules.job_match import job_match
from modules.pdf_report import create_report


def show_analyzer():

    st.title("📄 AI Resume Analyzer")

    uploaded_file = st.file_uploader(
        "Upload Resume",
        type=["pdf"]
    )

    if uploaded_file:

        # Extract resume text
        text = extract_text_from_pdf(uploaded_file)

        # Skills
        skills = extract_skills(text)

        # ATS Score
        ats_score = calculate_ats_score(text, skills)

        # Job Match
        match, required = job_match(skills)

        # Candidate Details
        name = extract_name(text)
        email = extract_email(text)
        phone = extract_phone(text)
        education = extract_education(text)
        experience = extract_experience(text)

        st.success("✅ Resume Uploaded Successfully!")

        # ---------------- Candidate Details ----------------

        st.subheader("👤 Candidate Details")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Name:**", name)
            st.write("**Email:**", email)

        with col2:
            st.write("**Phone:**", phone)

        if education:
            st.write("**Education:**", ", ".join(education))
        else:
            st.write("**Education:** Not Found")

        if experience:
            st.write("**Experience:**", ", ".join(experience))
        else:
            st.write("**Experience:** Not Found")

        st.divider()

        # ---------------- Scores ----------------

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("🎯 ATS Score")
            st.metric("ATS Score", f"{ats_score}/100")
            st.progress(ats_score / 100)

        with col2:
            st.subheader("💼 Job Match")
            st.metric("Match Score", f"{match}%")
            st.progress(match / 100)

        st.divider()

        # ---------------- Skills ----------------

        st.subheader("💻 Skills Detected")

        if skills:
            for skill in skills:
                st.success(skill)
        else:
            st.warning("No skills detected.")

        st.divider()

        # ---------------- Missing Skills ----------------

        st.subheader("📌 Missing Skills")

        missing = []

        for skill in required:
            if skill not in skills:
                missing.append(skill)

        if missing:
            for skill in missing:
                st.warning(skill)
        else:
            st.success("🎉 No Missing Skills")

        st.divider()

        # ---------------- Resume Text ----------------

        st.subheader("📄 Resume Text")

        st.text_area(
            "Extracted Resume",
            text,
            height=300
        )

        st.divider()

        # ---------------- Download Report ----------------

        st.subheader("📥 Download Report")

        report = create_report(
            name,
            email,
            phone,
            ats_score,
            match,
            skills
        )

        with open(report, "rb") as file:

            st.download_button(
                label="📄 Download PDF Report",
                data=file,
                file_name="Resume_Report.pdf",
                mime="application/pdf"
            )

    else:
        st.info("📄 Please upload a PDF resume.")