from flask import Flask, render_template, request, jsonify
from scraper.job_scraper import scrape_jobs
from nlp.skill_extractor import extract_skills
from matcher.skill_matcher import match_skills
from recommender.course_recommender import recommend_courses
from analytics.dashboard import generate_skill_chart
from config import DEBUG

app = Flask(__name__)
app.config["DEBUG"] = DEBUG

@app.route("/", methods=["GET", "POST"])
def index():
    
    results = []
    courses = []
    chart_path = None

    if request.method == "POST":
        user_input = request.form.get("skills", "")
        user_skills = [s.strip().lower() for s in user_input.split(",") if s]

        jobs = scrape_jobs()
        all_skills = []

        for job in jobs:
            job_skills = extract_skills(job)
            all_skills.extend(job_skills)

            score, matched = match_skills(user_skills, job_skills)

            results.append({
                "job": job,
                "score": round(score, 2),
                "matched": matched
            })

        if all_skills:
            chart_path = generate_skill_chart(all_skills)
        courses = recommend_courses(user_skills)

    return render_template(
        "index.html",
        results=results,
        courses=courses,
        chart=chart_path
    )

@app.route("/api/match", methods=["POST"])
def api_match():
   
    data = request.get_json()
    user_skills = data.get("skills", [])

    jobs = scrape_jobs()
    results = []

    for job in jobs:
        job_skills = extract_skills(job)
        score, matched = match_skills(user_skills, job_skills)

        results.append({
            "job": job,
            "score": round(score, 2),
            "matched": matched
        })

    return jsonify({"results": results})

if __name__ == "__main__":
    app.run(debug=True)
print(scrape_jobs())