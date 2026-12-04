from pydantic import BaseModel


class ResumeRequest(BaseModel):
    filename: str