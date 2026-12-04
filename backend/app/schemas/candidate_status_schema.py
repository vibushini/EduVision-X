
from typing import Literal

from pydantic import BaseModel, Field


CandidateStatus = Literal[
    "Pending",
    "Shortlisted",
    "Interview Scheduled",
    "Hired",
    "Rejected",
]


class CandidateStatusRequest(BaseModel):

    candidate_id: int = Field(gt=0)

    status: CandidateStatus


class CandidateActionRequest(BaseModel):

    candidate_id: int = Field(gt=0)
