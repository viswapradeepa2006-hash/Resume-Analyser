def calculate_score(name, email, phone, skills, text):

    score = 0

    # Name
    if name != "Not Found":
        score += 10

    # Email
    if email != "Not Found":
        score += 5

    # Phone
    if phone != "Not Found":
        score += 5

    # Skills
    if len(skills) >= 10:
        score += 40
    elif len(skills) >= 7:
        score += 30
    elif len(skills) >= 5:
        score += 20
    elif len(skills) >= 3:
        score += 10

    # Education
    education_keywords = [
        "B.E","B.Tech","M.E","M.Tech",
        "B.Sc","M.Sc","MBA","Diploma"
    ]

    if any(keyword.lower() in text.lower() for keyword in education_keywords):
        score += 20

    # Projects
    if "project" in text.lower():
        score += 20

    return score