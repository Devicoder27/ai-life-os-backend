from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import Base, engine
from app.models import user, task, note, reminder  # noqa: F401 ensures models are registered
from app.api import auth, tasks, notes, reminders, dashboard

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Life OS API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(tasks.router)
app.include_router(notes.router)
app.include_router(reminders.router)
app.include_router(dashboard.router)

@app.get("/health")
def health():
    return {"status": "ok"}
