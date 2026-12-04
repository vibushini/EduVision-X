from pydantic import BaseModel


class ResumeAssistantRequest(BaseModel):
    candidate_id: int
    task: str