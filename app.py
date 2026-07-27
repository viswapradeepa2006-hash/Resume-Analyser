from flask import Flask, render_template, request
import os

from resume_parser import extract_text
from extract_info import extract_name, extract_email, extract_phone
from skill_extractor import extract_skills
from resume_score import calculate_score
from skill_gap import skill_gap
from project_recommender import recommend_projects
from roadmap import generate_roadmap

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    file = request.files["resume"]

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    text = extract_text(filepath)

    name = extract_name(text)
    email = extract_email(text)
    phone = extract_phone(text)

    skills = extract_skills(text)

    score = calculate_score(name, email, phone, skills, text)

    career = request.form["career"]

    available, missing = skill_gap(skills, career)

    projects = recommend_projects(skills)

    roadmap = generate_roadmap(career)

    return render_template(
        "result.html",
        name=name,
        email=email,
        phone=phone,
        skills=skills,
        score=score,
        available=available,
        missing=missing,
        projects=projects,
        roadmap=roadmap
    )


if __name__ == "__main__":
    app.run(debug=True)