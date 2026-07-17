from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class NoteCreate(BaseModel):
    title: str
    content: str = ""
    tags: str = ""

class NoteUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    tags: Optional[str] = None

class NoteOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    content: str
    tags: str
    created_at: datetime
    updated_at: datetime
