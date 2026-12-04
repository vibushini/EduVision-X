from pydantic import BaseModel


class ProfileCreate(BaseModel):
    name: str
    department: str
    year: int
    college: str