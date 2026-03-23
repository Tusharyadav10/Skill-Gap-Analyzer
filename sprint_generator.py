from google import genai
import json

def generate_learning_sprint(missing_skills, api_key):
    print("Generating AI learning sprint... this might take a few seconds.")
    
    # Configure the API
    client = genai.Client(api_key=api_key)
    
    
    # Join the skills into a string
    skills_string = ", ".join(missing_skills)
    
    # The Prompt: Notice how heavily we restrict the output format!
    prompt = f"""
    The developer needs to learn the following skills to meet current market demand: {skills_string}.
    
    Create a highly focused 4-week learning sprint. 
    You MUST output ONLY a valid JSON object. Do not include markdown formatting like ```json.
    
    Use this exact JSON structure:
    {{
        "week_1": {{"focus": "Brief description of week 1", "tasks": ["task 1", "task 2"], "resource_link": "[https://official-docs-link.com](https://official-docs-link.com)"}},
        "week_2": {{"focus": "Brief description of week 4", "tasks": ["task 1", "task 2"], "resource_link": "[https://official-docs-link.com](https://official-docs-link.com)"}}
    }}
    """
    
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        ) 
        
        raw_text = response.text.strip()
        
        # Sometimes AI adds markdown backticks anyway, let's clean them just in case
        if raw_text.startswith("```json"):
            raw_text = raw_text[7:-3]
            
        # Parse the string into a Python dictionary
        sprint_data = json.loads(raw_text)
        return sprint_data
        
    except Exception as e:
        print(f"⚠️ API Error encountered: {e}")
        print("Switching to mock data so development can continue...")
        
        # This is our mock JSON payload
        mock_sprint = {
            "week_1": {
                "focus": f"Introduction to {missing_skills[0] if missing_skills else 'your first skill'}", 
                "tasks": ["Read official overview", "Complete 'Hello World' tutorial"], 
                "resource_link": "https://devdocs.io/"
            },
            "week_2": {
                "focus": "Core Concepts & Architecture", 
                "tasks": ["Build a small local project", "Review best practices"], 
                "resource_link": "https://devdocs.io/"
            },
            "week_3": {
                "focus": "Advanced Implementations", 
                "tasks": ["Integrate with existing systems", "Learn debugging tools"], 
                "resource_link": "https://devdocs.io/"
            },
            "week_4": {
                "focus": "Production & Deployment", 
                "tasks": ["Write unit tests", "Deploy to a test server"], 
                "resource_link": "https://devdocs.io/"
            }
        }
        return mock_sprint