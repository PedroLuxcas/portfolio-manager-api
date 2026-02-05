from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Schema para criação
class ProjectCreate(BaseModel):
    title: str
    description: Optional[str] = None
    image_url: Optional[str] = None
    github_url: Optional[str] = None
    live_url: Optional[str] = None
    technologies: Optional[str] = None

# Schema para atualização
class ProjectUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    image_url: Optional[str] = None
    github_url: Optional[str] = None
    live_url: Optional[str] = None
    technologies: Optional[str] = None

# Schema para resposta (CORRETO)
class ProjectResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    image_url: Optional[str]
    github_url: Optional[str]
    live_url: Optional[str]
    technologies: Optional[str]
    created_at: datetime    # ← COM 'd'
    updated_at: datetime    # ← COM 'd'
    
    class Config:
        from_attributes = True

class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None