from pydantic import BaseModel


class InterviewScheduleRequest(
    BaseModel
):

    interviewer: str
    date: str


class InterviewFeedbackRequest(
    BaseModel
):

    score: float
    feedback: str