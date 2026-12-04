
from pydantic import BaseModel, Field


class HiringAssistantRequest(BaseModel):

    candidate_id: int = Field(
        default=0,
        ge=0
    )

    question: str = Field(
        min_length=1,
        max_length=4000
    )


class HiringAssistantResponse(BaseModel):

    candidate_id: int

    question: str

    answer: str

    mode: str
