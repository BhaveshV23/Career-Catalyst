def generate_mock_interview(role, skills, missing_skills):
    interview = {
        "technical": [],
        "hr": [],
        "coding": []
    }

    # --- Technical Questions ---
    interview["technical"].append(
        f"Explain the core responsibilities of a {role}."
    )

    for skill in skills[:3]:
        interview["technical"].append(
            f"Explain how you have used {skill} in a project."
        )

    for skill in missing_skills[:2]:
        interview["technical"].append(
            f"What do you know about {skill} and how would you learn it quickly?"
        )

    # --- HR Questions ---
    interview["hr"] = [
        "Tell me about yourself.",
        "What are your strengths and weaknesses?",
        "Describe a challenge you faced and how you handled it.",
        "Why should we hire you for this role?"
    ]

    # --- Coding / Problem Solving ---
    interview["coding"] = [
        "Write a function to reverse a string.",
        "Find the second largest number in an array.",
        "Explain the time complexity of binary search."
    ]

    return interview
