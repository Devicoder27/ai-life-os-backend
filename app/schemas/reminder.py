from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class ReminderCreate(BaseModel):
    title: str
    remind_at: datetime
    repeat: str = "none"
    task_id: Optional[int] = None

class ReminderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    remind_at: datetime
    repeat: str
    is_sent: bool
    is_active: bool
    task_id: Optional[int]
