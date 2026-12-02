from sqlalchemy.orm import Session
from app.models.project import Project

def create(db: Session, owner_id: int, title: str) -> Project:
    p = Project(title=title, owner_id=owner_id)
    db.add(p); db.commit(); db.refresh(p)
    return p

def list_for_user(db: Session, owner_id: int) -> list[Project]:
    return db.query(Project).filter(Project.owner_id == owner_id).all()