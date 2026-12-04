import os

from fastapi import APIRouter, File, HTTPException, UploadFile

from backend.app.services.candidate_upload_service import (
    process_candidate_resume,
)

router = APIRouter(
    prefix="/candidate-upload",
    tags=["Candidate Upload"],
)

# Upload directory
UPLOAD_DIR = "uploads/candidates"


@router.post(
    "/",
    summary="Upload Candidate Resume",
    description="Upload a candidate PDF resume, analyze it, generate embeddings, and add it to the recruiter pipeline.",
)
async def upload_candidate_resume(
    candidate_name: str,
    file: UploadFile = File(...),
) -> dict:
    """
    Upload a candidate resume.

    Steps:
    1. Save uploaded PDF.
    2. Parse resume.
    3. Calculate Resume Score.
    4. Calculate ATS Score.
    5. Store candidate in database.
    6. Generate embeddings.
    7. Build FAISS vector index.
    """

    # Validate file type
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF resume files are supported.",
        )

    # Create upload directory
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename,
    )

    try:
        # Save uploaded file
        with open(file_path, "wb") as buffer:
            buffer.write(await file.read())

        # Process resume
        candidate = process_candidate_resume(
            pdf_path=file_path,
            candidate_name=candidate_name,
        )

        return candidate

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Resume processing failed: {str(e)}",
        )