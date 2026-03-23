import pandas as pd
import spacy
from collections import Counter

def setup_nlp_pipeline():
    print("Loading NLP model...")
    # Load the pre-trained English model
    nlp = spacy.load("en_core_web_sm")
    
    # Create an EntityRuler to find our specific tech skills
    # We add it before the 'ner' (Named Entity Recognition) pipe
    ruler = nlp.add_pipe("entity_ruler", before="ner")
    
    # DEV NOTE: For our MVP, we are hardcoding a small list of MLOps skills. 
    # In production at Meta, we'd pull a massive taxonomy from a database!
    tech_skills = [
        "Python", "SQL", "Java", "C++", "R", "Go", 
        "AWS", "GCP", "Azure", "Docker", "Kubernetes", "Terraform",
        "PyTorch", "TensorFlow", "Scikit-Learn", "Keras", "Pandas",
        "MLflow", "Airflow", "CI/CD", "Git", "Jenkins", "Linux", "Spark"
    ]
    
    # Format the rules for spaCy. We label them all as 'TECH_SKILL'
    # We use lower() in the pattern to make it case-insensitive
    patterns = [{"label": "TECH_SKILL", "pattern": [{"LOWER": skill.lower()}]} for skill in tech_skills]
    
    # Add a few multi-word or special case skills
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
        
    # Drop any rows where the description might be completely empty
    df = df.dropna(subset=['description'])
    
    all_extracted_skills = []
    
    print("Processing job descriptions. This might take a few seconds...")
    for text in df['description']:
        # Process the text through our custom spaCy pipeline
        doc = nlp(text)
        
        # Loop through the entities found in the text
        for ent in doc.ents:
            # If the entity matches our custom 'TECH_SKILL' label, save it!
            if ent.label_ == "TECH_SKILL":
                # Capitalize it nicely for consistency (e.g., 'python' -> 'Python')
                all_extracted_skills.append(ent.text.title())
                
    # Count up the frequencies of each skill
    skill_counts = Counter(all_extracted_skills)
    
    print("\n--- TOP REQUESTED SKILLS ---")
    # Get the top 10 most common skills
    for skill, count in skill_counts.most_common(10):
        print(f"{skill}: {count} mentions")
    
    # Return a dictionary of the top 10 skills and their counts
    top_skills_dict = dict(skill_counts.most_common(10))
    return top_skills_dict

if __name__ == "__main__":
    # Point this to the CSV you generated in Phase 2
    extract_top_skills("scraped_full_jobs.csv")
