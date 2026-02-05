from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
import bcrypt  # ← Vamos usar bcrypt DIRETAMENTE

from database import get_db
from models import User

# ========== CONFIGURAÇÕES ==========

SECRET_KEY = "sua-chave-super-secreta-aqui-mude-em-producao-32-chars"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Configurar OAuth2
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login", auto_error=False)

# ========== FUNÇÕES DE HASH COM BCRYPT DIRETO ==========

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verifica senha usando bcrypt diretamente"""
    try:
        # Converte a senha para bytes
        plain_password_bytes = plain_password.encode('utf-8')
        hashed_password_bytes = hashed_password.encode('utf-8')
        
        # Verifica com bcrypt
        return bcrypt.checkpw(plain_password_bytes, hashed_password_bytes)
    except Exception:
        return False

def get_password_hash(password: str) -> str:
    """Gera hash usando bcrypt diretamente"""
    # Converte para bytes e garante que não passe de 72 bytes
    password_bytes = password.encode('utf-8')
    
    # Se for maior que 72 bytes, trunca
    if len(password_bytes) > 72:
        password_bytes = password_bytes[:72]
    
    # Gera salt e hash
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    
    # Retorna como string
    return hashed.decode('utf-8')

# ========== FUNÇÕES DE BANCO ==========

def get_user(db: Session, username: str) -> Optional[User]:
    """Busca usuário pelo username"""
    return db.query(User).filter(User.username == username).first()

def authenticate_user(db: Session, username: str, password: str) -> Optional[User]:
    """Autentica usuário com username e password"""
    user = get_user(db, username)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user

# ========== FUNÇÕES JWT ==========

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Cria token JWT de acesso"""
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# ========== DEPENDÊNCIA PARA USUÁRIO ATUAL ==========

async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> User:
    """Dependency para obter usuário atual do token JWT"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Não foi possível validar as credenciais",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        
        if username is None:
            raise credentials_exception
            
    except JWTError:
        raise credentials_exception
    
    user = get_user(db, username=username)
    if user is None:
        raise credentials_exception
    
    return user