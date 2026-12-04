from pydantic import BaseModel


class CareerResponse(BaseModel):

    recommended_roles: list[str]

    reasons: list[str]