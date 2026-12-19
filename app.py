import streamlit as st
from PyPDF2 import PdfReader

from collections import Counter



# ----------------------------
# Page setup
# ----------------------------
st.set_page_config(
    page_title="AI Resume & Interview Coach (Offline)",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume & Interview Coach")
st.subheader("100% Offline | Free | No API | No Internet")

st.divider()

# ----------------------------
# Upload Resume
# ----------------------------
uploaded_file = st.file_uploader("Upload Resume (PDF only)", type=["pdf"])

resume_text = ""

if uploaded_file:
    reader = PdfReader(uploaded_file)
    for page in reader.pages:
        if page.extract_text():
            resume_text += page.extract_text()

    st.success("Resume uploaded successfully!")

    with st.expander("View Resume Text"):
        st.write(resume_text)

    st.divider()

    # ----------------------------
    # Job Role
    # ----------------------------
    job_role = st.selectbox(
        "Select Target Job Role",
        ["Software Engineer", "Data Analyst", "Web Developer"]
    )

    # ----------------------------
    # Resume Analysis
    # ----------------------------
    st.header("1️⃣ Resume Analysis")

    if st.button("Analyze Resume"):

        words = resume_text.lower().split()
        
        common_skills = {
            "Software Engineer": ["python", "java", "sql", "git", "api"],
            "Data Analyst": ["excel", "sql", "python", "statistics", "powerbi"],
            "Web Developer": ["html", "css", "javascript", "react", "node"]
        }

        found_skills = []
        missing_skills = []

        for skill in common_skills[job_role]:
            if skill in words:
                found_skills.append(skill)
            else:
                missing_skills.append(skill)

        st.subheader("✅ Strengths")
        st.write(found_skills if found_skills else "No key skills detected")

        st.subheader("❌ Missing Skills")
        st.write(missing_skills)

        score = int((len(found_skills) / len(common_skills[job_role])) * 100)
        st.subheader("📊 Resume Score")
        st.progress(score)
        st.write(f"Score: {score}/100")

        st.subheader("💡 Suggestions")
        for skill in missing_skills:
            st.write(f"- Learn {skill}")

    st.divider()

    # ----------------------------
    # Interview Questions
    # ----------------------------
    st.header("2️⃣ Interview Questions")

    interview_questions = {
        "Software Engineer": [
            "What is OOP?",
            "Explain REST APIs",
            "What is Git?",
            "Difference between list and tuple?",
            "Explain SDLC"
        ],
        "Data Analyst": [
            "What is data cleaning?",
            "Explain SQL joins",
            "What is mean vs median?",
            "What is Power BI?",
            "Explain data visualization"
        ],
        "Web Developer": [
            "What is HTML?",
            "Difference between CSS and JS?",
            "What is React?",
            "Explain REST APIs",
            "What is responsive design?"
        ]
    }

    if st.button("Generate Interview Questions"):
        for q in interview_questions[job_role]:
            st.write("•", q)

    st.divider()

    # ----------------------------
    # Skill Recommendations
    # ----------------------------
    st.header("3️⃣ Skill Recommendations")

    skill_recommendations = {
        "Software Engineer": [
            "Python",
            "Data Structures",
            "Algorithms",
            "Git & GitHub",
            "System Design"
        ],
        "Data Analyst": [
            "Excel Advanced",
            "SQL",
            "Python",
            "Statistics",
            "Power BI"
        ],
        "Web Developer": [
            "HTML/CSS",
            "JavaScript",
            "React",
            "Node.js",
            "MongoDB"
        ]
    }

    if st.button("Recommend Skills"):
        for skill in skill_recommendations[job_role]:
            st.write("•", skill)

else:
    st.info("Please upload a resume PDF to begin.")