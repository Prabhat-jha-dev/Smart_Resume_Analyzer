import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Ensure required nltk data is downloaded
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab', quiet=True)

stop_words = set(stopwords.words('english'))

# Extended common tech skills for better matching
TECH_SKILLS = {
    "python", "java", "javascript", "c++", "c#", "ruby", "php", "swift", "kotlin", "go", "rust", "typescript",
    "react", "angular", "vue", "node.js", "express", "django", "flask", "spring", "asp.net", "laravel",
    "sql", "mysql", "postgresql", "mongodb", "redis", "cassandra", "elasticsearch", "oracle", "sqlite",
    "aws", "azure", "gcp", "docker", "kubernetes", "jenkins", "terraform", "ansible", "linux", "unix",
    "git", "github", "gitlab", "bitbucket", "jira", "confluence", "trello", "agile", "scrum", "kanban",
    "machine learning", "deep learning", "nlp", "computer vision", "tensorflow", "pytorch", "keras", "scikit-learn",
    "pandas", "numpy", "matplotlib", "seaborn", "tableau", "power bi", "excel", "hadoop", "spark", "kafka",
    "html", "css", "sass", "less", "bootstrap", "tailwind", "figma", "sketch", "adobe xd", "photoshop", "illustrator",
    "rest", "graphql", "soap", "grpc", "websockets", "microservices", "serverless", "ci/cd", "devops",
    "testing", "jest", "mocha", "chai", "cypress", "selenium", "junit", "pytest", "mocking", "tdd", "bdd"
}

def clean_text(text: str) -> str:
    # Lowercase
    text = text.lower()
    # Remove special characters
    text = re.sub(r'[^a-z0-9\s#\+]', ' ', text)
    # Tokenize
    tokens = word_tokenize(text)
    # Remove stopwords
    tokens = [word for word in tokens if word not in stop_words]
    return " ".join(tokens)

def extract_keywords(text: str) -> set:
    cleaned = clean_text(text)
    words = set(cleaned.split())
    # Match against known tech skills
    found_skills = words.intersection(TECH_SKILLS)
    
    # Also extract bigrams like "machine learning"
    for skill in TECH_SKILLS:
        if " " in skill and skill in cleaned:
            found_skills.add(skill)
            
    return found_skills

def calculate_match(resume_text: str, jd_text: str, role: str = "Software Engineer"):
    clean_resume = clean_text(resume_text)
    clean_jd = clean_text(jd_text)
    
    # Role-based keywords logic
    role_lower = role.lower()
    role_keywords = set()
    if "data" in role_lower:
        role_keywords = {"python", "sql", "tableau", "power bi", "machine learning", "pandas", "numpy", "statistics"}
    elif "backend" in role_lower:
        role_keywords = {"node.js", "python", "java", "go", "sql", "postgresql", "mongodb", "docker", "kubernetes", "api"}
    elif "frontend" in role_lower:
        role_keywords = {"react", "javascript", "typescript", "html", "css", "vue", "angular", "tailwind"}
    else:
        role_keywords = {"javascript", "python", "java", "git", "sql", "react", "node.js"}
        
    # Extract keywords
    jd_skills = extract_keywords(jd_text)
    # Add role specific keywords if JD is very short
    if len(jd_skills) < 5:
        jd_skills.update(role_keywords)
    
    # TF-IDF Cosine Similarity
    vectorizer = TfidfVectorizer()
    try:
        tfidf_matrix = vectorizer.fit_transform([clean_jd, clean_resume])
        cosine_sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    except ValueError:
        # Occurs if empty texts
        cosine_sim = 0.0
        
    score = round(cosine_sim * 100, 2)
    
    # Extract keywords
    resume_skills = extract_keywords(resume_text)
    
    # Give a small boost if role-specific keywords are found
    role_bonus = len(resume_skills.intersection(role_keywords)) * 0.5
    
    matched_skills = jd_skills.intersection(resume_skills)
    missing_skills = jd_skills - resume_skills
    
    # Simple Match Percentage based on skills
    if len(jd_skills) > 0:
        skills_match = (len(matched_skills) / len(jd_skills)) * 100
    else:
        skills_match = 100.0 if score > 0 else 0.0
        
    keywords_match = score # which is cosine_sim * 100
    
    # Proxy for experience match: Action verbs + numbers count
    action_verbs = {"developed", "built", "designed", "created", "led", "managed", "implemented", "engineered", "optimized", "increased", "reduced", "collaborated", "architected"}
    resume_words = set(clean_resume.split())
    verb_count = len(resume_words.intersection(action_verbs))
    has_numbers = any(char.isdigit() for char in resume_text)
    
    experience_base = min(100.0, verb_count * 10 + (20 if has_numbers else 0))
    # Blend with overall similarity so it's not totally disconnected from JD
    experience_match = (experience_base * 0.6) + (keywords_match * 0.4)
    
    # Weighted Final Score (40% skills, 30% experience, 30% keywords) + Role bonus
    final_score = min(100.0, round((skills_match * 0.4) + (experience_match * 0.3) + (keywords_match * 0.3) + role_bonus, 2))
    
    # Section Scores for Heatmap
    text_lower = resume_text.lower()
    section_scores = {
        "Skills": round(skills_match, 1),
        "Projects": min(100, 40 + (30 if "project" in text_lower else 0) + (10 * verb_count)),
        "Experience": round(experience_match, 1),
        "Education": 100 if any(w in text_lower for w in ["education", "degree", "university", "bachelor", "master"]) else 20
    }
    
    # Top keywords frequency in JD (basic count)
    jd_words = clean_jd.split()
    jd_word_freq = {}
    for word in jd_words:
        if word in TECH_SKILLS or len(word) > 4:
            jd_word_freq[word] = jd_word_freq.get(word, 0) + 1
            
    top_keywords = sorted(jd_word_freq.items(), key=lambda x: x[1], reverse=True)[:10]
    top_keywords_formatted = [{"name": k, "count": v} for k, v in top_keywords]
    
    return {
        "score": final_score,
        "score_breakdown": {
            "skills_match": round(skills_match, 1),
            "experience_match": round(experience_match, 1),
            "keywords_match": round(keywords_match, 1)
        },
        "section_scores": section_scores,
        "matched_skills": list(matched_skills),
        "missing_skills": list(missing_skills),
        "top_keywords": top_keywords_formatted
    }
