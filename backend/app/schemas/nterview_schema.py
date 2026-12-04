from pydantic import BaseModel


class InterviewResponse(BaseModel):

    questions: list[str]