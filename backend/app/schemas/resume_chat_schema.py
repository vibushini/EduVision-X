from pydantic import BaseModel


class ResumeChatRequest(
    BaseModel
):

    candidate_id: int

    question: str