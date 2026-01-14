# 🚀 Career Catalyst

**Career Catalyst** is an AI-powered placement assistant designed to help students understand how well their resume matches a target role, identify skill gaps, and receive a personalized roadmap to improve their placement readiness.

It combines **ATS-style rule-based analysis** with **AI-powered insights** to deliver actionable, student-friendly guidance.

---

## 🎯 Problem Statement

Many students struggle with:
- Understanding why their resume gets rejected
- Knowing which skills they are missing for a role
- Preparing systematically for campus placements
- Practicing interviews effectively

Most tools only analyze resumes — **Career Catalyst goes further by guiding students step by step**.

---

## 💡 Solution

Career Catalyst analyzes a student’s resume against a target role and provides:

- 📄 **ATS Resume Match Score**
- 🛠️ **Skill gap analysis**
- ⚠️ **Resume weakness detection**
- 🗓️ **Personalized 30-day placement roadmap**
- 🎤 **Mock interview questions (Technical, HR & Coding)**

All inside a clean, interactive web application.

---

## ✨ Key Features

### 📄 ATS Resume Match Score
- Simulates real Applicant Tracking System (ATS) behavior
- Shows matched and missing keywords
- Provides a clear percentage score

### ⚠️ Resume Weakness Analysis
- Detects weak action verbs
- Identifies missing metrics and impact
- Flags lack of internships or experience

### 🗓️ 30-Day Placement Roadmap
- Week-by-week actionable plan
- Focused on resume improvement, skills, interviews, and applications

### 🎤 Mock Interview Generator
- Role-based technical questions
- Common HR questions
- Coding and problem-solving prompts

### 🤖 AI Resume Analysis
- Uses Google Gemini to generate summaries, project ideas, learning paths, and placement tips

---

## 🛠️ Tech Stack

- **Frontend / UI**: Streamlit
- **Backend Logic**: Python
- **AI Model**: Google Gemini (Dynamic model detection)
- **Resume Parsing**: PyPDF2
- **Environment Management**: python-dotenv
- **Version Control**: Git & GitHub

---

## 🏗️ Project Structure
```
Career-Catalyst/
│
├── app.py
│
├── services/
│ ├── init.py
│ ├── resume_parser.py
│ ├── ats_scorer.py
│ ├── weakness_detector.py
│ ├── roadmap_generator.py
│ └── interview_generator.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/BhaveshV23/Career-Catalyst.git
cd Career-Catalyst
```
2️⃣ Create Virtual Environment (Optional but Recommended)
```
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```
3️⃣ Install Dependencies
```
pip install -r requirements.txt
```
4️⃣ Set Up Environment Variables
Create a .env file in the project root:
```
GEMINI_API_KEY=your_api_key_here
```
⚠️ Never commit .env to GitHub.

5️⃣ Run the App
```
python -m streamlit run app.py
```
The app will open at:
```
http://localhost:8501
```

## 🎬 Demo Flow (For Judges)
1. Select a Target Role

2. Upload a Resume (PDF)

3. Click Analyze My Resume

4. View:

- ATS Score & skill gaps

- Resume weaknesses

- 30-day roadmap

- Mock interview questions

## 🧠 Design Philosophy
- Explainable AI: ATS scoring is rule-based for transparency

- Action-Oriented: Focus on “what to do next”, not just analysis

- Student-Centric: Built specifically for campus placements

- Modular Architecture: Easy to extend with JD upload, analytics, or dashboards

## 🔮 Future Enhancements
- Job Description (JD) upload & comparison

- AI-powered resume bullet rewriting

- Progress tracking for roadmap tasks

- PDF export of roadmap and feedback

- College-level skill gap analytics

## 👨‍💻 Author
**Bhavesh Vadnere**

Engineering Student | Python | Building Projects

GitHub:[BhaveshV23](https://github.com/BhaveshV23)

Linkedin: [bhavesh-vadnere](https://www.linkedin.com/in/bhavesh-vadnere/)

## 🏁 Conclusion
Career Catalyst is not just a resume analyzer —
it is a complete placement preparation assistant that bridges the gap between students and their dream roles.
