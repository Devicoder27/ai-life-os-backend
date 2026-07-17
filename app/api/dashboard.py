from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime, timezone, timedelta
from app.core.database import get_db
from app.models.task import Task
from app.models.user import User
from app.api.deps import get_current_user

router = APIRouter(prefix="/api/v1/dashboard", tags=["dashboard"])

@router.get("/summary")
def summary(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    now = datetime.now(timezone.utc)
    today_end = now.replace(hour=23, minute=59, second=59)
    base = db.query(Task).filter(Task.owner_id == user.id, Task.is_deleted == False)

    total = base.count()
    completed = base.filter(Task.status == "completed").count()
    pending = base.filter(Task.status == "pending").count()
    overdue = base.filter(Task.status != "completed", Task.due_date != None, Task.due_date < now).count()
    today = base.filter(Task.due_date != None, Task.due_date >= now.replace(hour=0, minute=0, second=0), Task.due_date <= today_end).count()
    urgent = base.filter(Task.priority.in_(["urgent", "critical"]), Task.status != "completed").count()

    productivity_score = round((completed / total) * 100, 1) if total else 0.0

    return {
        "total_tasks": total,
        "completed_tasks": completed,
        "pending_tasks": pending,
        "overdue_tasks": overdue,
        "today_tasks": today,
        "urgent_tasks": urgent,
        "productivity_score": productivity_score,
    }
