from pydantic import BaseModel


class SkillGapRequest(BaseModel):

    target_role: str