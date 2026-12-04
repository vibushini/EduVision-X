import os

from fastapi import APIRouter
from fastapi import File
from fastapi import HTTPException
from fastapi import UploadFile

from backend.app.schemas.document_schema import ResumeRequest

from backend.app.services.pdf_service import extract_text_from_pdf
from backend.app.services.skill_service import extract_skills
from backend.app.services.resume_analyzer_service import analyze_resume
from backend.app.services.career_service import recommend_careers
from backend.app.services.roadmap_service import generate_roadmap
from backend.app.services.quiz_service import generate_quiz
from backend.app.services.flashcard_service import generate_flashcards

router = APIRouter(
    prefix="/document",
    tags=["Document"],
)

UPLOAD_DIR = "uploads/resumes"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True,
)


def get_resume_path(filename: str) -> str:

    pdf_path = os.path.join(
        UPLOAD_DIR,
        filename,
    )

    if not os.path.exists(pdf_path):
        raise HTTPException(
            status_code=404,
            detail="Resume not found.",
        )

    return pdf_path


# =====================================================
# Upload Resume
# =====================================================

@router.post("/upload-resume")
async def upload_resume(
    file: UploadFile = File(...),
):

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename,
    )

    with open(
        file_path,
        "wb",
    ) as buffer:

        buffer.write(await file.read())

    return {
        "message": "Resume uploaded successfully.",
        "filename": file.filename,
    }


# =====================================================
# Extract Text
# =====================================================

@router.post("/extract-text")
def extract_resume_text(
    request: ResumeRequest,
):

    pdf_path = get_resume_path(
        request.filename,
    )

    text = extract_text_from_pdf(
        pdf_path,
    )

    return {
        "text": text,
    }


# =====================================================
# Extract Skills
# =====================================================

@router.post("/extract-skills")
def extract_resume_skills(
    request: ResumeRequest,
):

    pdf_path = get_resume_path(
        request.filename,
    )

    text = extract_text_from_pdf(
        pdf_path,
    )

    skills = extract_skills(
        text,
    )

    return {
        "skills": skills,
    }


# =====================================================
# Resume Analysis
# =====================================================

@router.post("/analyze-resume")
def analyze_uploaded_resume(
    request: ResumeRequest,
):

    pdf_path = get_resume_path(
        request.filename,
    )

    text = extract_text_from_pdf(
        pdf_path,
    )

    analysis = analyze_resume(
        text,
    )

    return analysis


# =====================================================
# Career Recommendation
# =====================================================

@router.post("/career-recommendation")
def career_recommendation(
    request: ResumeRequest,
):

    pdf_path = get_resume_path(
        request.filename,
    )

    text = extract_text_from_pdf(
        pdf_path,
    )

    skills = extract_skills(
        text,
    )

    careers = recommend_careers(
        skills,
    )

    return {
        "skills": skills,
        "recommended_roles": careers,
    }


# =====================================================
# Learning Roadmap
# =====================================================

@router.post("/learning-roadmap")
def learning_roadmap(
    request: ResumeRequest,
):

    pdf_path = get_resume_path(
        request.filename,
    )

    text = extract_text_from_pdf(
        pdf_path,
    )

    skills = extract_skills(
        text,
    )

    careers = recommend_careers(
        skills,
    )

    selected_role = careers[0] if careers else "Software Engineer"

    roadmap = generate_roadmap(
        selected_role,
    )

    return {
        "role": selected_role,
        "roadmap": roadmap,
    }


# =====================================================
# Quiz
# =====================================================

@router.post("/generate-quiz")
def generate_resume_quiz(
    request: ResumeRequest,
):

    pdf_path = get_resume_path(
        request.filename,
    )

    text = extract_text_from_pdf(
        pdf_path,
    )

    skills = extract_skills(
        text,
    )

    questions = generate_quiz(
        skills,
    )

    return {
        "skills": skills,
        "questions": questions,
    }


# =====================================================
# Flashcards
# =====================================================

@router.post("/generate-flashcards")
def generate_resume_flashcards(
    request: ResumeRequest,
):

    pdf_path = get_resume_path(
        request.filename,
    )

    text = extract_text_from_pdf(
        pdf_path,
    )

    skills = extract_skills(
        text,
    )

    flashcards = generate_flashcards(
        skills,
    )

    return {
        "skills": skills,
        "flashcards": flashcards,
    }