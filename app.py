from flask import Flask, render_template, request
from skill_extractor import extract_top_skills
from gap_analyzer import calculate_skill_gap
from sprint_generator import generate_learning_sprint 
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    gap_skills = None
    sprint_plan = None
    market_skills_dict = None
    
    if request.method == "POST":
        user_input = request.form.get("user_skills")
        user_skills_list = [s.strip() for s in user_input.split(",")]

        market_skills_dict = extract_top_skills("scraped_full_jobs.csv")
        
        if market_skills_dict:
            market_skills_list = list(market_skills_dict.keys())
            gap_skills = calculate_skill_gap(market_skills_list, user_skills_list)
            
            if gap_skills:
                sprint_plan = generate_learning_sprint(gap_skills, API_KEY)

    return render_template("index.html", gap_skills=gap_skills, sprint_plan=sprint_plan, chart_data=market_skills_dict)

if __name__ == "__main__":
    app.run(debug=True, port=5000)