ROLE_KEYWORDS = {
    "Frontend Developer": [
        "html", "css", "javascript", "react", "responsive design",
        "api", "git", "browser"
    ],
    "Backend Developer": [
        "python", "java", "node", "sql", "api",
        "database", "authentication", "docker"
    ],
    "Data Scientist": [
        "python", "pandas", "numpy", "machine learning",
        "statistics", "sql", "visualization"
    ],
    "Cloud Engineer": [
        "aws", "docker", "kubernetes", "linux",
        "ci/cd", "terraform", "cloud"
    ],
    "Android Developer": [
        "java", "kotlin", "android studio",
        "api", "firebase", "ui"
    ]
}


def calculate_ats_score(resume_skills, role):
    role_keywords = ROLE_KEYWORDS.get(role, [])

    resume_skills_lower = [s.lower() for s in resume_skills]

    matched = [kw for kw in role_keywords if kw in resume_skills_lower]
    missing = [kw for kw in role_keywords if kw not in resume_skills_lower]

    score = int((len(matched) / len(role_keywords)) * 100) if role_keywords else 0

    return {
        "ats_score": score,
        "matched_keywords": matched,
        "missing_keywords": missing
    }

