import pandas as pd
import spacy
from collections import Counter

def setup_nlp_pipeline():
    print("Loading NLP model...")
    nlp = spacy.load("en_core_web_sm")

    ruler = nlp.add_pipe("entity_ruler", before="ner")

    tech_skills = [
        "Python", "SQL", "Java", "C++", "R", "Go", 
        "AWS", "GCP", "Azure", "Docker", "Kubernetes", "Terraform",
        "PyTorch", "TensorFlow", "Scikit-Learn", "Keras", "Pandas",
        "MLflow", "Airflow", "CI/CD", "Git", "Jenkins", "Linux", "Spark"
    ]
    
    patterns = [{"label": "TECH_SKILL", "pattern": [{"LOWER": skill.lower()}]} for skill in tech_skills]

    patterns.append({"label": "TECH_SKILL", "pattern": [{"LOWER": "scikit"}, {"LOWER": "learn"}]})
    patterns.append({"label": "TECH_SKILL", "pattern": [{"LOWER": "machine"}, {"LOWER": "learning"}]})
    
    ruler.add_patterns(patterns)
    return nlp

def extract_top_skills(csv_path):
    nlp = setup_nlp_pipeline()
    
    print(f"Reading data from {csv_path}...")
    try:
        df = pd.read_csv(csv_path)
    except FileNotFoundError:
        print("Error: Could not find the CSV file. Did you run the scraper?")
        return

    df = df.dropna(subset=['description'])
    
    all_extracted_skills = []
    
    print("Processing job descriptions. This might take a few seconds...")
    for text in df['description']:
        doc = nlp(text)

        for ent in doc.ents:
            if ent.label_ == "TECH_SKILL":
                all_extracted_skills.append(ent.text.title())
                
    skill_counts = Counter(all_extracted_skills)
    
    print("\n--- TOP REQUESTED SKILLS ---")
    for skill, count in skill_counts.most_common(10):
        print(f"{skill}: {count} mentions")
   
    top_skills_dict = dict(skill_counts.most_common(10))
    return top_skills_dict

if __name__ == "__main__":
    extract_top_skills("scraped_full_jobs.csv")
