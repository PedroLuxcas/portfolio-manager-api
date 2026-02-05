from fastapi import FastAPI, Depends, HTTPException, status, Header, File, UploadFile
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from database import engine, get_db
from datetime import timedelta, datetime
from models import Base, Project, User
from schemas import ProjectCreate, ProjectUpdate, ProjectResponse, UserCreate, UserResponse, Token
from crud import (
    create_project, get_projects, 
    get_project, update_project, delete_project
)
from auth import (
    authenticate_user, create_access_token, 
    get_current_user, ACCESS_TOKEN_EXPIRE_MINUTES, get_password_hash
)

import crud
import shutil
import os

# Importações existeentes

app = FastAPI(
    title="Portfolio API",
    version="1.0.0",
    swagger_ui_parameters={
        "oauth2RedirectUrl": None,  # ← Remove modal OAuth2
        "persistAuthorization": True,
    }
)

# Criar tabelas 
Base.metadata.create_all(bind=engine)

# Configurar CORS

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], # Next.js roda aqui!
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

@app.get("/")
def read_root():
    return {"message": "Portfólio API está funcionando!"}

@app.get("/health")
def health_check():
    return{"status": "healthy"}

def get_token_header(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido ou faltando"
        )
    return authorization.replace("Bearer ", "")

# ========== ENDPOINTS DE PROJETOS (PROTEGIDOS) ==========

# GET /projects - Listar todos projetos (mantém público)
@app.get("/projects", response_model=List[ProjectResponse])
def read_projects(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db)
    # SEM current_user: Listagem pode ser pública
):
    projects = get_projects(db, skip=skip, limit=limit)
    return projects

# GET /projects/{id} - Buscar projeto específico (mantém público)
@app.get("/projects/{project_id}", response_model=ProjectResponse)
def read_project(project_id: int, db: Session = Depends(get_db)):
    db_project = get_project(db, project_id=project_id)
    if db_project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return db_project

# POST /projects - Criar novo projeto (PROTEGIDO)
@app.post("/projects", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
def create_new_project(
    project: ProjectCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)  # ← EXIGE LOGIN
):
    return create_project(db=db, project=project)

# PUT /projects/{id} - Atualizar projeto (PROTEGIDO)
@app.put("/projects/{project_id}", response_model=ProjectResponse)
def update_existing_project(
    project_id: int, 
    project: ProjectUpdate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)  # ← EXIGE LOGIN
):
    db_project = update_project(db, project_id=project_id, project=project)
    if db_project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return db_project

# DELETE /projects/{id} - Deletar projeto (PROTEGIDO)
@app.delete("/projects/{project_id}")
def delete_existing_project(
    project_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)  # ← EXIGE LOGIN
):
    success = delete_project(db, project_id=project_id)
    if not success:
        raise HTTPException(status_code=404, detail="Project not found")
    return {"message": "Project deleted successfully"}


# POST /projects/{id}/upload - Upload de imagem para projeto
@app.post("/projects/{project_id}/upload")
async def upload_project_image(
    project_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Verificar se projeto existe
    project = get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    # Validar se é imagem
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    # Criar nome único para o arquivo
    file_extension = file.filename.split(".")[-1]
    filename = f"project_{project_id}_{int(datetime.utcnow().timestamp())}.{file_extension}"
    file_path = f"uploads/projects/{filename}"
    
    # Salvar arquivo
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Atualizar URL da imagem no projeto
    project.image_url = f"/{file_path}"  # Ex: /uploads/projects/project_1_123456.jpg
    db.commit()
    db.refresh(project)
    
    return {
        "message": "Image uploaded successfully",
        "image_url": project.image_url,
        "filename": filename
    }

# ========== ENDPOINTS DE AUTENTICAÇÃO ==========

# POST /auth/register - Registrar novo usuário
@app.post("/auth/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    # Verificar se usuário já existe
    db_user = crud.get_user_by_username(db, username=user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username já registrado")
    
    db_user_email = crud.get_user_by_email(db, email=user.email)
    if db_user_email:
        raise HTTPException(status_code=400, detail="Email já registrado")
    
    return crud.create_user(db=db, user=user)

# POST /auth/login - Login e obter token
@app.post("/auth/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Username ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

# GET /auth/me - Obter dados do usuário logado
@app.get("/auth/me", response_model=UserResponse)
async def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user