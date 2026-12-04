from pydantic import BaseModel


class ApplicationRequest(
    BaseModel
):

    company: str
    role: str


class ApplicationUpdateRequest(
    BaseModel
):

    company: str
    status: str