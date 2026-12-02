from sqlalchemy.orm import Session
from app.models.task import Task
from app.models.project import Project
from app.tasks.notifications import send_task_created_notification

def create(db: Session, project_id: int, title: str) -> Task:
    project = db.get(Project, project_id)
    if not project:
        raise ValueError("Project not found")
    task = Task(title=title, project_id=project_id)
    db.add(task); db.commit(); db.refresh(task)
    send_task_created_notification.delay(task.id, project.owner.email, task.title)
    return task

def list_for_project(db: Session, project_id: int) -> list[Task]:
    return db.query(Task).filter(Task.project_id == project_id).all()