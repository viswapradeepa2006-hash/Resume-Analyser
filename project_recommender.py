project_database = {

    "Python": [
        "Student Management System",
        "Library Management System",
        "Expense Tracker"
    ],

    "Machine Learning": [
        "House Price Prediction",
        "Spam Email Detection",
        "Loan Prediction"
    ],

    "Deep Learning": [
        "Brain Tumor Detection",
        "Lung Segmentation",
        "Pneumonia Detection"
    ],

    "SQL": [
        "Hospital Database",
        "Bank Management System"
    ],

    "HTML": [
        "Portfolio Website",
        "College Website"
    ],

    "Flask": [
        "Resume Analyzer",
        "AI Career Mentor",
        "Online Quiz System"
    ],

    "PyTorch": [
        "Image Classification",
        "Object Detection"
    ]
}


def recommend_projects(user_skills):

    projects = set()

    for skill in user_skills:

        if skill in project_database:

            projects.update(project_database[skill])

    return sorted(projects)