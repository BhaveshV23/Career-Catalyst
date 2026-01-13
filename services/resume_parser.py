import PyPDF2
import re

COMMON_SKILLS = [
    "python", "java", "c++", "sql", "javascript", "html", "css",
    "react", "node", "django", "flask", "git", "github",
    "docker", "aws", "machine learning", "data science",
    "numpy", "pandas", "tensorflow"
]

def extract_text_from_pdf(uploaded_file):
    reader = PyPDF2.PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text.strip()


def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    return text.lower()


def extract_skills(text):
    found_skills = set()
    for skill in COMMON_SKILLS:
        if skill in text:
            found_skills.add(skill.title())
    return list(found_skills)


def extract_section(text, section_name):
    """
    Simple heuristic-based section extraction
    """
    pattern = rf"{section_name}(.+?)(education|projects|experience|skills|$)"
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1).strip() if match else ""


def parse_resume(uploaded_file):
    raw_text = extract_text_from_pdf(uploaded_file)
    cleaned_text = clean_text(raw_text)

    return {
        "raw_text": raw_text,
        "skills": extract_skills(cleaned_text),
        "projects": extract_section(raw_text, "projects"),
        "education": extract_section(raw_text, "education"),
        "experience": extract_section(raw_text, "experience")
    }
