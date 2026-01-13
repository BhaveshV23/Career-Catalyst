def detect_resume_weakness(resume_text):
    weaknesses = []

    text = resume_text.lower()

    # Weak action verbs
    weak_verbs = ["worked on", "helped", "responsible for", "knowledge of"]
    if any(verb in text for verb in weak_verbs):
        weaknesses.append("Uses weak action verbs. Use stronger verbs like built, designed, optimized.")

    # No metrics / numbers
    if not any(char.isdigit() for char in text):
        weaknesses.append("No measurable impact found (numbers, percentages, metrics missing).")

    # Projects section too small
    if "project" in text and len(text.split("project")) < 2:
        weaknesses.append("Projects section is too weak or lacks detail.")

    # Internship / experience missing
    if "intern" not in text and "experience" not in text:
        weaknesses.append("No internships or work experience mentioned.")

    return weaknesses
