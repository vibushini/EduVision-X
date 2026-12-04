from pydantic import BaseModel


class ATSResponse(BaseModel):

    ats_score: int

    missing_keywords: list[str]

    recommendations: list[str]