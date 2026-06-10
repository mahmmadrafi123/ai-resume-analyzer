import streamlit as st
import json
from app.database.db_setup import create_tables
from app.utils.file_parser import extract_text_from_pdf, extract_text_from_docx, validate_file
from app.services.ai_service import (analyze_ats_score, detect_missing_skills,
                                      generate_improvement_suggestions,
                                      generate_interview_questions, match_job_description)
from app.repositories.resume_repository import save_upload, save_ats_score, save_analysis_report, get_all_uploads

def main():
    # Database tables create cheyyi
    create_tables()

    st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
    st.title("🤖 AI Resume Analyzer")
    st.markdown("Upload your resume and get AI-powered insights!")

    # Sidebar menu
    menu = st.sidebar.selectbox("Select Feature", [
        "📤 Upload & Analyze",
        "🎯 ATS Score",
        "🔍 Missing Skills",
        "💡 Improvement Suggestions",
        "❓ Interview Questions",
        "💼 Job Description Match",
        "📊 History"
    ])

    # File upload
    uploaded_file = st.file_uploader("Upload Resume (PDF/DOCX)", type=["pdf", "docx"])

    if uploaded_file:
        # Validate cheyyi
        is_valid, message = validate_file(uploaded_file)
        if not is_valid:
            st.error(message)
            return

        # Text extract cheyyi
        if uploaded_file.name.endswith(".pdf"):
            resume_text = extract_text_from_pdf(uploaded_file)
        else:
            resume_text = extract_text_from_docx(uploaded_file)

        if not resume_text:
            st.error("Resume text extract cheyyaleka poyindi!")
            return

        # DB lo save cheyyi
        upload_id = save_upload(uploaded_file.name, uploaded_file.name.split(".")[-1])
        st.success("✅ Resume uploaded successfully!")

        # Extracted text show cheyyi
        with st.expander("📄 View Extracted Text"):
            st.text(resume_text[:2000])

        # ATS Score
        if menu == "🎯 ATS Score":
            if st.button("Generate ATS Score"):
                with st.spinner("Analyzing resume..."):
                    try:
                        raw = analyze_ats_score(resume_text)
                        clean = raw.replace("```json", "").replace("```", "").strip()
                        result = json.loads(clean)

                        st.metric("🎯 ATS Score", f"{result['total_score']}/100")
                        st.subheader("Score Breakdown")
                        for key, value in result['breakdown'].items():
                            st.write(f"**{key.replace('_', ' ').title()}**: {value}")
                            st.progress(min(value / 20, 1.0))

                        st.info(f"💬 Feedback: {result['feedback']}")
                        save_ats_score(upload_id, result['total_score'], result['breakdown'])

                    except Exception as e:
                        st.error(f"Error: {e}")

        # Missing Skills
        elif menu == "🔍 Missing Skills":
            target_role = st.text_input("Enter Target Role (e.g., Python Developer)")
            if st.button("Analyze Skills") and target_role:
                with st.spinner("Detecting skills..."):
                    try:
                        raw = detect_missing_skills(resume_text, target_role)
                        clean = raw.replace("```json", "").replace("```", "").strip()
                        result = json.loads(clean)

                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.success("✅ Existing Skills")
                            for skill in result['existing_skills']:
                                st.write(f"• {skill}")
                        with col2:
                            st.error("❌ Missing Skills")
                            for skill in result['missing_skills']:
                                st.write(f"• {skill}")
                        with col3:
                            st.info("💡 Recommended")
                            for skill in result['recommended_skills']:
                                st.write(f"• {skill}")

                        save_analysis_report(upload_id, "skills", clean)

                    except Exception as e:
                        st.error(f"Error: {e}")

        # Improvement Suggestions
        elif menu == "💡 Improvement Suggestions":
            if st.button("Get Suggestions"):
                with st.spinner("Generating suggestions..."):
                    try:
                        raw = generate_improvement_suggestions(resume_text)
                        clean = raw.replace("```json", "").replace("```", "").strip()
                        result = json.loads(clean)

                        for key, values in result.items():
                            st.subheader(f"📌 {key.replace('_', ' ').title()}")
                            for item in values:
                                st.write(f"• {item}")

                        save_analysis_report(upload_id, "suggestions", clean)

                    except Exception as e:
                        st.error(f"Error: {e}")

        # Interview Questions
        elif menu == "❓ Interview Questions":
            if st.button("Generate Questions"):
                with st.spinner("Generating questions..."):
                    try:
                        raw = generate_interview_questions(resume_text)
                        clean = raw.replace("```json", "").replace("```", "").strip()
                        result = json.loads(clean)

                        st.subheader("💻 Technical Questions")
                        for q in result['technical_questions']:
                            st.write(f"• {q}")

                        st.subheader("🤝 HR Questions")
                        for q in result['hr_questions']:
                            st.write(f"• {q}")

                        st.subheader("📁 Project Based Questions")
                        for q in result['project_based_questions']:
                            st.write(f"• {q}")

                        save_analysis_report(upload_id, "interview", clean)

                    except Exception as e:
                        st.error(f"Error: {e}")

        # Job Description Match
        elif menu == "💼 Job Description Match":
            job_desc = st.text_area("Enter Job Description")
            if st.button("Match JD") and job_desc:
                with st.spinner("Matching..."):
                    try:
                        raw = match_job_description(resume_text, job_desc)
                        clean = raw.replace("```json", "").replace("```", "").strip()
                        result = json.loads(clean)

                        st.metric("Match Percentage", f"{result['match_percentage']}%")

                        col1, col2 = st.columns(2)
                        with col1:
                            st.success("✅ Matching Keywords")
                            for kw in result['matching_keywords']:
                                st.write(f"• {kw}")
                        with col2:
                            st.error("❌ Missing Keywords")
                            for kw in result['missing_keywords']:
                                st.write(f"• {kw}")

                        st.subheader("💡 Improvement Suggestions")
                        for s in result['improvement_suggestions']:
                            st.write(f"• {s}")

                        save_analysis_report(upload_id, "jd_match", clean)

                    except Exception as e:
                        st.error(f"Error: {e}")

        # History
        elif menu == "📊 History":
            st.subheader("📊 Upload History")
            uploads = get_all_uploads()
            if uploads:
                for upload in uploads:
                    st.write(f"📄 {upload[1]} — {upload[2]} — {upload[3]}")
            else:
                st.info("No uploads yet!")