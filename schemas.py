from pydantic import BaseModel


class BlogCreate(BaseModel):
    title:str
    content:str

from pydantic import BaseModel, ConfigDict


class BlogCreate(BaseModel):
    title: str
    content: str


class BlogResponse(BaseModel):
    id: int
    title: str
    content: str

    model_config = ConfigDict(from_attributes=True)
        