career_skills = {

    "AI Engineer": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "PyTorch",
        "TensorFlow",
        "Git",
        "Linux",
        "NumPy",
        "Pandas"
    ],

    "Data Scientist": [
        "Python",
        "SQL",
        "Pandas",
        "NumPy",
        "Machine Learning",
        "Statistics",
        "Power BI"
    ],

    "Full Stack Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Python",
        "Flask",
        "SQL",
        "Git"
    ]
}

def skill_gap(user_skills, career):

    required = career_skills.get(career, [])

    available = []
    missing = []

    for skill in required:

        if skill in user_skills:
            available.append(skill)

        else:
            missing.append(skill)

    return available, missing