from google import genai
import streamlit as st
import json
import os
from dotenv import load_dotenv
from services.resume_parser import parse_resume
from services.ats_scorer import calculate_ats_score
from services.weakness_detector import detect_resume_weakness
from services.roadmap_generator import generate_30_day_roadmap
from services.interview_generator import generate_mock_interview



# --- CONFIGURATION ---
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="Career Catalyst",
    page_icon="🚀",
    layout="wide"
)


if not API_KEY:
    st.error("❌ Missing GEMINI_API_KEY in .env file")
    st.stop()

# Initialize Gemini Client (ONLY ONCE)
client = genai.Client(
    api_key=API_KEY,
    http_options=genai.types.HttpOptions(api_version="v1")
)



# --- FUNCTIONS ---

@st.cache_data(show_spinner=False)
def get_first_available_model():
    models = client.models.list()
    if not models:
        return None
    return models[0].name


model_name = get_first_available_model()

if not model_name:
    st.error("❌ No Gemini models available for this API key")
    st.stop()

st.sidebar.success(f"Using model: {model_name}")






def get_ai_analysis(resume_text, job_role):
    prompt = f"""
You are a Technical Interviewer for top-tier companies.

Compare the resume with the job role: {job_role}

Return ONLY valid JSON:
{{
  "match_score": 0-100,
  "summary": "Short summary",
  "missing_skills": ["Skill 1", "Skill 2"],
  "project_ideas": ["Project 1"],
  "learning_path": ["Course 1"],
  "placement_tip": "Tip for Indian campus placements"
}}

RESUME TEXT:
{resume_text}
"""

    try:
        response = client.models.generate_content(
            model=model_name,
            contents=[
                {
                    "role": "user",
                    "parts": [{"text": prompt}]
                }
            ]
        )

        raw = response.text.strip()
        start = raw.find("{")
        end = raw.rfind("}") + 1
        return json.loads(raw[start:end])

    except Exception as e:
        st.error(f"Gemini API Error: {e}")
        return None





# --- UI ---
st.title("🎓 Career Catalyst")
st.subheader("Bridging the gap between students and their dream roles.")

with st.sidebar:
    st.header("Settings")
    role = st.selectbox(
        "Target Role",
        [
            "Frontend Developer",
            "Backend Developer",
            "Data Scientist",
            "Cloud Engineer",
            "Android Developer"
        ]
    )
    uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")




if st.button("Analyze My Resume ✨") and uploaded_file:
    with st.spinner("Analyzing your resume..."):
        resume_data = parse_resume(uploaded_file)
        resume_text = resume_data["raw_text"]


        if not resume_text:
            st.error("❌ Could not extract text from PDF.")
            st.stop()




        # ATS SCORE
        
        ats_result = calculate_ats_score(
        resume_data["skills"],
        role
        )

        st.subheader("📄 ATS Compatibility Score")

        st.progress(ats_result["ats_score"] / 100)
        st.metric("ATS Score", f"{ats_result['ats_score']}%")

        st.write("✅ Matched Keywords")
        st.success(", ".join(ats_result["matched_keywords"]) or "None")

        st.write("❌ Missing Keywords")
        st.warning(", ".join(ats_result["missing_keywords"]) or "None")

        st.info("📌 Tip: Improving missing ATS keywords can significantly increase shortlisting chances.")



        # Resume Weakness Analysis

        st.subheader("⚠️ Resume Weakness Analysis")

        weaknesses = detect_resume_weakness(resume_text)

        if weaknesses:
            for w in weaknesses:
                st.error(w)
        else:
            st.success("Great! No major resume weaknesses detected.")




        # AI analysis

        analysis = get_ai_analysis(resume_text, role)

        if analysis:
            st.divider()
            col1, col2 = st.columns([1, 2])

            with col1:
                st.metric("Match Score", f"{analysis.get('match_score', 'N/A')}%")
                st.write("**AI Summary**")
                st.info(analysis.get("summary", "N/A"))
                st.write("**🎯 Placement Tip**")
                st.success(analysis.get("placement_tip", "Focus on DSA & projects"))

            with col2:
                st.subheader("🛠 Missing Skills")
                for skill in analysis.get("missing_skills", []):
                    st.warning(skill)

                st.subheader("💡 Project Ideas")
                for project in analysis.get("project_ideas", []):
                    st.markdown(f"- {project}")

                st.subheader("📚 Learning Path")
                for item in analysis.get("learning_path", []):
                    st.write(f"✅ {item}")



        # Generate Roadmap 

        st.subheader("🗓️ Personalized 30-Day Placement Roadmap")

        roadmap = generate_30_day_roadmap(
            role,
            ats_result["missing_keywords"],
            weaknesses
        )

        for week, tasks in roadmap.items():
            st.markdown(f"### {week}")
            for task in tasks:
                st.write(f"✅ {task}")



        # Mock Interview Questions

        st.subheader("🎤 Mock Interview Questions")

        interview = generate_mock_interview(
            role,
            resume_data["skills"],
            ats_result["missing_keywords"]
        )

        with st.expander("🧠 Technical Questions"):
            for q in interview["technical"]:
                st.write(f"❓ {q}")

        with st.expander("🧑‍💼 HR Questions"):
            for q in interview["hr"]:
                st.write(f"❓ {q}")

        with st.expander("💻 Coding / Problem Solving"):
            for q in interview["coding"]:
                st.write(f"❓ {q}")




else:
    st.info("Upload your resume and select a role to see the magic!")





