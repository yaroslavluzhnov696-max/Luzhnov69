from pydantic import BaseModel, Field

class ProjectCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)

class ProjectOut(BaseModel):
    id: int
    title: str
    owner_id: int
    class Config: from_attributes = True