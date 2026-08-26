from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional
import tempfile
import json
from extractor import ResumeExtractor


app = FastAPI(
    title="Resume Parser API",
    description="Extract structured data from resumes (PDF/TXT)",
    version="1.0.0"
)


class ResumeData(BaseModel):
    """Response model for parsed resume data."""
    name: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    skills: List[str]
    experience: List[dict]
    education: List[dict]


class MatchRequest(BaseModel):
    """Request model for skill matching."""
    job_description: str
    threshold: float = 0.6


class MatchResponse(BaseModel):
    """Response model for skill matching."""
    match_score: float
    matched_skills: List[str]
    missing_skills: List[str]
    meets_threshold: bool


@app.get("/")
async def root():
    """API health check and info."""
    return {
        "service": "Resume Parser API",
        "version": "1.0.0",
        "endpoints": {
            "parse": "POST /parse - Upload resume and extract data",
            "match": "POST /match - Match resume against job description",
            "docs": "GET /docs - Interactive API documentation"
        }
    }


@app.post("/parse", response_model=ResumeData)
async def parse_resume(file: UploadFile = File(...)):
    """Parse a resume file and extract structured information.
    
    Supported formats: PDF, TXT
    """
    try:
        # Validate file type
        if file.content_type not in ["application/pdf", "text/plain"]:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported file type: {file.content_type}. Supported: PDF, TXT"
            )
        
        # Determine file extension
        filename = file.filename.lower()
        if filename.endswith('.pdf'):
            ext = '.pdf'
        elif filename.endswith('.txt'):
            ext = '.txt'
        else:
            raise HTTPException(status_code=400, detail="File must be .pdf or .txt")
        
        # Save to temp file and parse
        with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp.flush()
            
            extractor = ResumeExtractor()
            result = extractor.parse(tmp.name)
            
            return ResumeData(**result)
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error parsing resume: {str(e)}")


@app.post("/match")
async def match_resume(
    file: UploadFile = File(...),
    request: MatchRequest = None,
    job_description: str = None,
    threshold: float = 0.6
) -> MatchResponse:
    """Match resume skills against a job description.
    
    Returns match score and list of matched/missing skills.
    """
    try:
        if not job_description:
            raise HTTPException(status_code=400, detail="job_description is required")
        
        # Determine file extension
        filename = file.filename.lower()
        if filename.endswith('.pdf'):
            ext = '.pdf'
        elif filename.endswith('.txt'):
            ext = '.txt'
        else:
            raise HTTPException(status_code=400, detail="File must be .pdf or .txt")
        
        # Parse resume
        with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp.flush()
            
            extractor = ResumeExtractor()
            resume_data = extractor.parse(tmp.name)
            
            # Extract job skills
            job_skills = extractor.extract_skills(job_description)
            resume_skills = set(resume_data['skills'])
            
            # Calculate match
            matched = sorted(list(resume_skills.intersection(set(job_skills))))
            missing = sorted(list(set(job_skills) - resume_skills))
            match_score = len(matched) / len(job_skills) if job_skills else 0.0
            
            return MatchResponse(
                match_score=round(match_score, 2),
                matched_skills=matched,
                missing_skills=missing,
                meets_threshold=match_score >= threshold
            )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error matching resume: {str(e)}")


@app.get("/skills")
async def get_available_skills():
    """Get list of all available skills in the database."""
    extractor = ResumeExtractor()
    return {
        "total": len(extractor.skills_db),
        "skills": sorted(list(extractor.skills_db))
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
