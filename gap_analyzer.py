def calculate_skill_gap(market_skills, user_skills):
    """
    Compares what the market demands against what the user knows.
    Returns the missing skills (the gap).
    """
    print(f"Market demands: {market_skills}")
    print(f"User already knows: {user_skills}")
    
    # 1. Convert both lists to lowercase sets for accurate comparison.
    # We do this so 'Python' and 'python' are treated as the exact same skill.
    market_set = {skill.lower() for skill in market_skills}
    user_set = {skill.lower() for skill in user_skills}
    
    # 2. The magic of Python Sets: Set Difference
    # This finds everything in the market_set that is NOT in the user_set
    gap_set = market_set - user_set
    
    # 3. Map the lowercase skills back to their original formatting for display
    # We create a dictionary like {'python': 'Python', 'mlflow': 'MLflow'}
    original_case_map = {skill.lower(): skill for skill in market_skills}
    
    # 4. Generate the final list of missing skills
    missing_skills = [original_case_map[skill] for skill in gap_set]
    
    return missing_skills

if __name__ == "__main__":
    # Let's simulate the data flow to test our logic
    
    # Imagine these came directly from our Phase 3 spaCy script
    top_market_skills = ["Python", "AWS", "Kubernetes", "PyTorch", "MLflow", "Docker"]
    
    # Imagine the user typed these into our frontend dashboard
    current_user_skills = ["Python", "Java", "Docker", "SQL"]
    
    print("--- Running Skill-Gap Analysis ---")
    
    # Calculate the gap
    gap = calculate_skill_gap(top_market_skills, current_user_skills)
    
    print(f"\nResult: The user needs to learn: {gap}")
