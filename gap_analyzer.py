def calculate_skill_gap(market_skills, user_skills):
    """
    Compares what the market demands against what the user knows.
    Returns the missing skills (the gap).
    """
    print(f"Market demands: {market_skills}")
    print(f"User already knows: {user_skills}")

    market_set = {skill.lower() for skill in market_skills}
    user_set = {skill.lower() for skill in user_skills}

    gap_set = market_set - user_set

    original_case_map = {skill.lower(): skill for skill in market_skills}
    
    missing_skills = [original_case_map[skill] for skill in gap_set]
    
    return missing_skills

if __name__ == "__main__":
    top_market_skills = ["Python", "AWS", "Kubernetes", "PyTorch", "MLflow", "Docker"]

    current_user_skills = ["Python", "Java", "Docker", "SQL"]
    
    print("--- Running Skill-Gap Analysis ---")

    gap = calculate_skill_gap(top_market_skills, current_user_skills)
    
    print(f"\nResult: The user needs to learn: {gap}")
