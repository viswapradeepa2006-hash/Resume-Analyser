skills_db = [
    "Python",
    "Java",
    "C",
    "C++",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "Machine Learning",
    "Deep Learning",
    "PyTorch",
    "TensorFlow",
    "Flask",
    "Django",
    "Git",
    "GitHub",
    "Docker",
    "NumPy",
    "Pandas",
    "OpenCV",
    "MONAI",
    "Scikit-learn",
    "Linux"
]

def extract_skills(text):
    found_skills = []

    text = text.lower()

    for skill in skills_db:
        if skill.lower() in text:
            found_skills.append(skill)

    return found_skills