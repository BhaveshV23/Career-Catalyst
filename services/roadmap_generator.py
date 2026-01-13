def generate_30_day_roadmap(role, missing_skills, weaknesses):
    roadmap = {
        "Week 1": [],
        "Week 2": [],
        "Week 3": [],
        "Week 4": []
    }

    # Week 1 – Foundations + Resume
    roadmap["Week 1"].append("Refine resume using ATS feedback")
    roadmap["Week 1"].append("Replace weak action verbs with strong impact verbs")

    if weaknesses:
        roadmap["Week 1"].append("Add measurable outcomes to projects (numbers, % improvement)")

    # Week 2 – Skill Building
    if missing_skills:
        roadmap["Week 2"].append(f"Learn missing core skills: {', '.join(missing_skills[:3])}")
    roadmap["Week 2"].append(f"Build 1 mini-project aligned with {role}")

    # Week 3 – Interview Prep
    roadmap["Week 3"].append("Practice DSA (arrays, strings, basic recursion)")
    roadmap["Week 3"].append("Prepare answers for common HR questions")
    roadmap["Week 3"].append("Revise core CS fundamentals")

    # Week 4 – Apply & Optimize
    roadmap["Week 4"].append("Apply to 10–15 relevant companies")
    roadmap["Week 4"].append("Update LinkedIn and GitHub profiles")
    roadmap["Week 4"].append("Attend mock interviews or contests")

    return roadmap
