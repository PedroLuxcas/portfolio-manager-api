# 📋 README do Projeto - API REST + Dashboard de Portfólio

```markdown
# 🚀 Portfolio Manager API & Dashboard

Um sistema completo para gerenciar projetos de portfólio, com backend em FastAPI e frontend em Next.js.

## ✨ Funcionalidades

### Backend (FastAPI)
- ✅ CRUD completo de projetos
- ✅ Autenticação JWT
- ✅ Upload de imagens
- ✅ Banco de dados SQLite
- ✅ Documentação automática Swagger
- ✅ API RESTful

### Frontend (Next.js)
- ✅ Dashboard administrativo
- ✅ Listagem de projetos
- ✅ Criação/edição de projetos
- ✅ Upload de imagens
- ✅ Autenticação frontend
- ✅ Interface responsiva com Tailwind CSS

## 🏗️ Arquitetura

```
portfolio-manager/
├── backend/                 # API FastAPI
│   ├── app/
│   │   ├── api/           # Endpoints
│   │   ├── core/          # Configurações
│   │   ├── models/        # SQLAlchemy models
│   │   ├── schemas/       # Pydantic schemas
│   │   └── services/      # Lógica de negócio
│   ├── tests/             # Testes
│   ├── requirements.txt   # Dependências Python
│   └── main.py           # Entry point
├── frontend/              # Dashboard Next.js
│   ├── app/              # App Router
│   ├── components/       # Componentes React
│   ├── lib/              # Utilities
│   ├── public/           # Arquivos estáticos
│   └── package.json      # Dependências Node
└── README.md             # Este arquivo
```

## 🚀 Começando

### Pré-requisitos
- Python 3.8+
- Node.js 16+
- Git

### 1. Clonar o repositório
```bash
git clone https://github.com/seu-usuario/portfolio-manager.git
cd portfolio-manager
```

### 2. Configurar Backend
```bash
cd backend

# Criar ambiente virtual (opcional mas recomendado)
python -m venv venv

# Ativar ambiente (Windows)
venv\Scripts\activate
# Ativar ambiente (Mac/Linux)
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Rodar servidor
uvicorn main:app --reload --port 8000
```

### 3. Configurar Frontend
```bash
cd frontend

# Instalar dependências
npm install

# Rodar servidor de desenvolvimento
npm run dev
```

## 🔧 Configuração

### Backend
Acesse a documentação interativa:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

Variáveis de ambiente (crie um arquivo `.env`):
```env
DATABASE_URL=sqlite:///./portfolio.db
SECRET_KEY=sua-chave-secreta-aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Frontend
O frontend roda em: http://localhost:3000

Configure o arquivo `.env.local`:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 📚 API Endpoints

### Autenticação
- `POST /api/auth/login` - Login de usuário
- `POST /api/auth/register` - Registro de usuário
- `GET /api/auth/me` - Dados do usuário logado

### Projetos (requer autenticação)
- `GET /api/projects` - Listar todos projetos
- `GET /api/projects/{id}` - Buscar projeto por ID
- `POST /api/projects` - Criar novo projeto
- `PUT /api/projects/{id}` - Atualizar projeto
- `DELETE /api/projects/{id}` - Deletar projeto
- `POST /api/projects/{id}/upload` - Upload de imagem

## 🎨 Frontend

### Estrutura de páginas
- `/` - Página inicial
- `/login` - Login de usuário
- `/dashboard` - Dashboard principal
- `/dashboard/projects` - Lista de projetos
- `/dashboard/projects/new` - Criar novo projeto
- `/dashboard/projects/{id}/edit` - Editar projeto

### Tecnologias utilizadas
- **Next.js 14** - Framework React
- **Tailwind CSS** - Estilização
- **Axios** - Cliente HTTP
- **React Hook Form** - Formulários
- **Zustand** - Gerenciamento de estado
- **NextAuth.js** - Autenticação (opcional)

## 🗄️ Banco de Dados

### Modelo Project
```python
class Project:
    id: int (PK)
    title: str
    description: str
    image_url: str
    github_url: str
    live_url: str
    technologies: str  # "Python, FastAPI, Next.js"
    created_at: datetime
    updated_at: datetime
```

### Modelo User
```python
class User:
    id: int (PK)
    username: str (unique)
    email: str (unique)
    hashed_password: str
    is_active: bool
    created_at: datetime
```

## 🔒 Autenticação

### Fluxo JWT
1. Usuário faz login com username/password
2. Backend valida e retorna access_token
3. Frontend armazena token em cookies/localStorage
4. Token é enviado em cada requisição no header `Authorization: Bearer {token}`

## 📦 Deploy

### Backend (Exemplo: Railway/Render)
```bash
# Instalar gunicorn para produção
pip install gunicorn

# Rodar em produção
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Frontend (Vercel)
```bash
# Build de produção
npm run build

# Rodar build
npm start
```

## 🧪 Testes

### Testes Backend
```bash
cd backend
pytest tests/
```

### Testes Frontend
```bash
cd frontend
npm test
```

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -m 'Add nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para detalhes.

## 🙏 Agradecimentos

- [FastAPI](https://fastapi.tiangolo.com/) - Framework web moderno e rápido
- [Next.js](https://nextjs.org/) - Framework React para produção
- [Tailwind CSS](https://tailwindcss.com/) - Framework CSS utilitário
- [SQLAlchemy](https://www.sqlalchemy.org/) - ORM para Python

## 📞 Suporte

Encontrou um problema? [Abra uma issue](https://github.com/seu-usuario/portfolio-manager/issues)

---

Desenvolvido por Pedro Nascimento
```