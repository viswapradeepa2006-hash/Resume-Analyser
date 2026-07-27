from resume_parser import extract_text
from extract_info import extract_name, extract_email, extract_phone
from skill_extractor import extract_skills
from resume_score import calculate_score
from skill_gap import skill_gap
from project_recommender import recommend_projects

resume_path = r"C:\Users\harivishnu\Desktop\resume analyzer\Vishwa_Pradeepa_Resume-5.pdf"

text = extract_text(resume_path)

print("="*50)
print("        AI RESUME ANALYZER")
print("="*50)

print("\nName      :", extract_name(text))
print("Email     :", extract_email(text))
print("Phone     :", extract_phone(text))

skills = extract_skills(text)

print("\nSkills Found:")

for skill in skills:
    print("✔", skill)

    score = calculate_score(
    extract_name(text),
    extract_email(text),
    extract_phone(text),
    skills,
    text
)

print("\nResume Score :", score, "/100")

career = "AI Engineer"

available, missing = skill_gap(skills, career)

print("\nTarget Career :", career)

print("\nAvailable Skills")

for skill in available:
    print("✔", skill)

print("\nMissing Skills")

for skill in missing:
    print("❌", skill)

    projects = recommend_projects(skills)

print("\nRecommended Projects")

for project in projects:
    print("✔", project)

    from roadmap import generate_roadmap

roadmap = generate_roadmap(career)

print("\nStudy Roadmap")

for week in roadmap:
    print("✔", week)