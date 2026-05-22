from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn

from parser import extract_text_from_pdf
from analyzer import calculate_match
from suggestions import generate_suggestions, check_resume_quality

app = FastAPI(title="Smart Resume Analyzer API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to Smart Resume Analyzer API"}

@app.post("/analyze")
async def analyze_resume(
    role: str = Form("Software Engineer"),
    jd_text: Optional[str] = Form(None),
    jd_file: Optional[UploadFile] = File(None),
    resume_file: Optional[UploadFile] = File(None),
    resume_text: Optional[str] = Form(None)
):
    async def extract_text_from_upload(upload_file: UploadFile) -> str:
        contents = await upload_file.read()
        if upload_file.filename.lower().endswith('.pdf'):
            return extract_text_from_pdf(contents)
        else:
            return contents.decode('utf-8', errors='ignore')

    final_jd_text = ""
    if jd_file:
        final_jd_text = await extract_text_from_upload(jd_file)
    elif jd_text:
        final_jd_text = jd_text
        
    if not final_jd_text.strip():
        raise HTTPException(status_code=400, detail="Please provide either a Job Description file or text")
        
    final_resume_text = ""
    if resume_file:
        final_resume_text = await extract_text_from_upload(resume_file)
    elif resume_text:
        final_resume_text = resume_text
        
    if not final_resume_text.strip():
        raise HTTPException(status_code=400, detail="Please provide either a Resume file or text")
        
    # Analyze
    match_results = calculate_match(final_resume_text, final_jd_text, role)
    
    # Generate suggestions
    suggestions = generate_suggestions(match_results["missing_skills"])
    
    # Check resume quality
    quality_analysis = check_resume_quality(final_resume_text, match_results)
    
    return {
        "match_score": match_results["score"],
        "score_breakdown": match_results["score_breakdown"],
        "section_scores": match_results["section_scores"],
        "matched_skills": match_results["matched_skills"],
        "missing_skills": match_results["missing_skills"],
        "top_keywords": match_results["top_keywords"],
        "suggestions": suggestions,
        "quality_warnings": quality_analysis["weak_points"],
        "sections_detected": quality_analysis["sections_detected"],
        "bullet_analysis": quality_analysis["bullet_analysis"]
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
