def generate_suggestions(missing_skills: list) -> list:
    suggestions = []
    
    # Rule-based suggestions based on missing skills
    for skill in missing_skills:
        skill_lower = skill.lower()
        if skill_lower in ["python", "java", "c++", "c#", "go", "rust"]:
            suggestions.append(f"Consider adding {skill} to your skills section and highlighting related projects.")
        elif skill_lower in ["react", "angular", "vue"]:
            suggestions.append(f"The job requires frontend expertise in {skill}. Add any relevant UI/UX experience.")
        elif skill_lower in ["sql", "mysql", "postgresql", "mongodb", "database"]:
            suggestions.append(f"Mention your database experience, specifically with {skill}.")
        elif skill_lower in ["aws", "azure", "gcp", "cloud"]:
            suggestions.append(f"Cloud experience ({skill}) is missing. Include any deployment or infrastructure tasks you've handled.")
        elif skill_lower in ["docker", "kubernetes", "ci/cd", "devops"]:
            suggestions.append(f"Highlight your DevOps skills or familiarity with containerization ({skill}).")
        elif skill_lower in ["machine learning", "nlp", "tensorflow", "pytorch"]:
            suggestions.append(f"The role involves AI/ML. Add any relevant models or algorithms you've worked with ({skill}).")
        elif skill_lower in ["agile", "scrum", "jira"]:
            suggestions.append(f"Soft skill/methodology missing: {skill}. Mention your experience working in Agile teams.")
        else:
            suggestions.append(f"Missing keyword: '{skill}'. Try to incorporate it naturally into your experience bullets.")
            
    # Generic suggestions if too many are missing
    if len(missing_skills) > 5:
        suggestions.insert(0, "Your resume is missing several key requirements. Tailor your resume more specifically to the job description.")
        
    return suggestions[:8] # Limit to 8 suggestions to not overwhelm

def check_resume_quality(resume_text: str, match_results: dict = None) -> dict:
    text_lower = resume_text.lower()
    
    # Section Detection
    sections_detected = []
    if any(word in text_lower for word in ["skills", "technologies", "tools"]):
        sections_detected.append("Skills")
    if any(word in text_lower for word in ["experience", "employment", "work history"]):
        sections_detected.append("Experience")
    if any(word in text_lower for word in ["education", "degree", "university", "college"]):
        sections_detected.append("Education")
    if any(word in text_lower for word in ["project", "projects"]):
        sections_detected.append("Projects")

    # Weak Points
    weak_points = []
    if match_results and match_results.get("score_breakdown", {}).get("keywords_match", 0) < 40:
        weak_points.append("Low keyword density")
        
    has_numbers = any(char.isdigit() for char in resume_text)
    if not has_numbers:
        weak_points.append("No measurable achievements")
        
    word_count = len(resume_text.split())
    if word_count < 150:
        weak_points.append("Resume is too short")
    elif word_count > 1000:
        weak_points.append("Resume is too long")
        
    if "Experience" not in sections_detected:
        weak_points.append("Missing 'Experience' section")
        
    # Bullet Point Quality Analyzer
    bullet_points = [s.strip() for s in resume_text.split('\n') if s.strip().startswith('-') or s.strip().startswith('•')]
    if not bullet_points:
        # fallback to sentences
        bullet_points = [s.strip() for s in resume_text.replace('\n', '.').split('.') if len(s.strip()) > 20]
        
    action_verbs = ["developed", "built", "designed", "created", "led", "managed", "implemented", "engineered", "optimized", "increased", "reduced", "collaborated", "architected", "spearheaded", "integrated", "improved"]
    
    bullet_analysis = []
    
    for bp in bullet_points[:10]: # limit to 10 to avoid huge payloads
        bp_lower = bp.lower()
        has_action_verb = any(verb in bp_lower for verb in action_verbs)
        has_number = any(char.isdigit() for char in bp)
        
        # Only analyze if it seems like a professional bullet point
        if len(bp.split()) > 4:
            if not has_action_verb or not has_number:
                suggestion = ""
                if not has_action_verb and not has_number:
                    suggestion = "Start with a strong action verb (e.g., 'Engineered', 'Optimized') and quantify your impact (e.g., 'by 30%')."
                elif not has_action_verb:
                    suggestion = "Start with a strong action verb like 'Developed' or 'Spearheaded' instead of passive phrasing."
                elif not has_number:
                    suggestion = "Add metrics or numbers to show measurable impact (e.g., 'reducing load time by 20%')."
                    
                bullet_analysis.append({
                    "original": bp,
                    "suggestion": suggestion,
                    "has_action_verb": has_action_verb,
                    "has_number": has_number
                })

    return {
        "sections_detected": sections_detected,
        "weak_points": weak_points,
        "bullet_analysis": bullet_analysis
    }
