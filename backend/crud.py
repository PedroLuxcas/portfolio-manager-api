from sqlalchemy.orm import Session
from models import Project, User
from schemas import ProjectCreate, ProjectUpdate
import schemas

# CREATE
def create_project(db: Session, project: ProjectCreate):
    db_project = Project(**project.dict())
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

# READ (TODOS os projetos) - PLURAL
def get_projects(db: Session, skip: int = 0, limit: int = 100):  # ✅ PLURAL
    return db.query(Project).offset(skip).limit(limit).all()

# READ (UM projeto) - SINGULAR
def get_project(db: Session, project_id: int):  # ✅ SINGULAR
    return db.query(Project).filter(Project.id == project_id).first()

# UPDATE
def update_project(db: Session, project_id: int, project: ProjectUpdate):
    db_project = get_project(db, project_id)
    if db_project:
        update_data = project.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_project, key, value)
        db.commit()
        db.refresh(db_project)
    return db_project

# DELETE
def delete_project(db: Session, project_id: int):
    db_project = get_project(db, project_id)
    if db_project:
        db.delete(db_project)
        db.commit()
        return True
    return False

# Operações para usuários

def create_user(db: Session, user: schemas.UserCreate):
    from auth import get_password_hash  # Import aqui para evitar circular
    
    hashed_password = get_password_hash(user.password)
    db_user = User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()