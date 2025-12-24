
from pydantic import BaseModel, Field


class TodoRequest(BaseModel):

    title:       str = Field(min_length=3)
    description: str = Field(min_length=3)
    pripority:   int = Field(gt=0, lt=6)
    completed:   bool = False


    def __init__(self, title: str, description: str, completed: bool = False):
        self.title       = title
        self.description = description
        self.completed   = completed