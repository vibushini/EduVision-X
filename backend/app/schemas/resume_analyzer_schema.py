from pydantic import BaseModel


class ResumeAnalysisResponse(BaseModel):

    resume_score: int

    strengths: list[str]

    weaknesses: list[str]

    suggestions: list[str]