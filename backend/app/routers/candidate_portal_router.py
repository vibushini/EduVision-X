
import json
import logging
import os
import tempfile

from pathlib import Path

from fastapi import (
    APIRouter,
    Depends,
    File,
    HTTPException,
    UploadFile,
)

from pydantic import BaseModel, Field

from backend.app.models.user import User

from backend.app.dependencies.recruiter_dependency import (
    get_authenticated_account,
    get_user_role,
)

from backend.app.services.pdf_service import extract_text_from_pdf
from backend.app.services.resume_analyzer_service import analyze_resume
from backend.app.services.ats_service import check_ats
from backend.app.services.skill_service import extract_skills
from backend.app.services.career_service import recommend_careers
from backend.app.services.groq_service import generate_answer
from backend.app.services.privacy_service import redact_sensitive_information
from backend.app.services.resume_assistant_service import TASKS


logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/candidate-portal",
    tags=["Candidate Portal"],
)

STORAGE_DIR = Path("uploads/personal_resumes")

MAX_FILE_SIZE = 5 * 1024 * 1024
MAX_CONTEXT_LENGTH = 20000


# Candidate authorization

def require_candidate(
    user: User = Depends(get_authenticated_account),
):

    if get_user_role(user) != "user":

        raise HTTPException(
            status_code=403,
            detail="Candidate account required",
        )

    return user


# Personal resume storage

def get_resume_path(user_id: int):

    return STORAGE_DIR / f"{user_id}.json"


def load_personal_resume(user_id: int):

    path = get_resume_path(user_id)

    if not path.exists():
        return None

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_personal_resume(user_id: int, data: dict):

    STORAGE_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    temporary_path = None

    try:

        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=STORAGE_DIR,
            suffix=".tmp",
            delete=False,
        ) as file:

            temporary_path = Path(file.name)

            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=2,
            )

        os.replace(
            temporary_path,
            get_resume_path(user_id),
        )

    finally:

        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


# AI request schema

class PersonalAssistantRequest(BaseModel):

    question: str = Field(
        default="",
        max_length=4000,
    )

    task: str | None = Field(
        default=None,
        max_length=100,
    )


# Candidate Dashboard

@router.get("/dashboard")
def candidate_dashboard(
    user: User = Depends(require_candidate),
):

    resume = load_personal_resume(user.id)

    return {
        "username": user.username,
        "email": user.email,
        "has_resume": resume is not None,
        "analysis": resume["analysis"] if resume else None,
    }


# Personal Resume Upload

@router.post("/upload")
def upload_personal_resume(
    file: UploadFile = File(...),
    user: User = Depends(require_candidate),
):

    try:

        if not (file.filename or "").lower().endswith(".pdf"):

            raise HTTPException(
                status_code=400,
                detail="Only PDF resumes are supported.",
            )

        content = file.file.read(MAX_FILE_SIZE + 1)

        if len(content) > MAX_FILE_SIZE:

            raise HTTPException(
                status_code=413,
                detail="Resume must be smaller than 5 MB.",
            )

        if not content.startswith(b"%PDF-"):

            raise HTTPException(
                status_code=400,
                detail="Invalid PDF file.",
            )

        # Temporary PDF with a generated filename

        with tempfile.TemporaryDirectory() as folder:

            pdf_path = Path(folder) / "resume.pdf"

            pdf_path.write_bytes(content)

            resume_text = extract_text_from_pdf(
                str(pdf_path)
            )

        if not resume_text or not resume_text.strip():

            raise HTTPException(
                status_code=400,
                detail="No readable resume text found.",
            )

        if len(resume_text) > 500000:

            raise HTTPException(
                status_code=400,
                detail="Resume text is too large.",
            )

        # Reuse existing analysis engines

        resume_text = redact_sensitive_information(
            resume_text
        )

        analysis = analyze_resume(resume_text)

        ats_result = check_ats(resume_text)

        skills = extract_skills(resume_text)

        careers = recommend_careers(skills)

        result = {

            "resume_score": analysis.get(
                "resume_score", 0
            ),

            "ats_score": ats_result.get(
                "ats_score", 0
            ),

            "skills": skills,

            "strengths": analysis.get(
                "strengths", []
            ),

            "weaknesses": analysis.get(
                "weaknesses", []
            ),

            "education": analysis.get(
                "education", []
            ),

            "projects": analysis.get(
                "projects", []
            ),

            "experience": analysis.get(
                "experience", []
            ),

            "careers": careers,
        }

        save_personal_resume(
            user.id,
            {
                "resume_text": resume_text,
                "analysis": result,
            },
        )

        return {
            "message": "Resume analysed successfully.",
            "analysis": result,
        }

    except HTTPException:
        raise

    except Exception:

        logger.exception(
            "Personal resume analysis failed."
        )

        raise HTTPException(
            status_code=500,
            detail="Unable to analyse resume.",
        )

    finally:

        file.file.close()


# Candidate AI Resume Assistant

@router.post("/assistant")
def personal_assistant(
    request: PersonalAssistantRequest,
    user: User = Depends(require_candidate),
):

    resume = load_personal_resume(user.id)

    if resume is None:

        raise HTTPException(
            status_code=400,
            detail="Please upload your resume first.",
        )

    if request.task:

        question = TASKS.get(request.task)

        if not question:

            raise HTTPException(
                status_code=400,
                detail="Invalid assistant task.",
            )

    else:

        question = request.question.strip()

    if not question:

        raise HTTPException(
            status_code=400,
            detail="Please enter a question.",
        )

    context = resume["resume_text"]

    if len(context) > MAX_CONTEXT_LENGTH:

        context = context[:MAX_CONTEXT_LENGTH]

        context += "\n[Resume context truncated]"

        question += (
            "\nAcknowledge that the resume context "
            "is incomplete."
        )

    question = (
        "Provide constructive career and resume guidance "
        "to the resume owner. Do not invent qualifications "
        "or achievements. "
        + question
    )

    try:

        answer = generate_answer(
            question=question,
            context=context,
        )

        if not answer or not answer.strip():

            raise HTTPException(
                status_code=502,
                detail="No AI response received.",
            )

        return {
            "answer": answer,
        }

    except HTTPException:
        raise

    except Exception:

        logger.exception(
            "Candidate AI assistant failed."
        )

        raise HTTPException(
            status_code=502,
            detail="Unable to generate AI response.",
        )
