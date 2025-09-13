# Atlas Notes API

Atlas Notes API is a **RESTful backend service** for managing personal notes and tags.  
It is built with **FastAPI** and **SQLAlchemy**, focusing on clean architecture, authentication, and practical features like search, filtering, and pagination.

---

## 🚀 Features
- **User Authentication**
  - Register and login with JWT (access & refresh tokens)
  - Password hashing with bcrypt
- **Notes Management**
  - Create, read, update, and soft-delete notes
  - Ownership: each user only sees their own notes
- **Tags**
  - Add tags to notes
  - Filter notes by tags
- **Search & Pagination**
  - Search notes by title or content
  - Limit & offset pagination for lists
- **Interactive API Docs**
  - Swagger UI available at `/docs`

---

## 🛠 Tech Stack
- **Python 3.11**
- **FastAPI** – REST API framework
- **SQLAlchemy 2.0** – ORM
- **Alembic** – Database migrations
- **PostgreSQL** (or SQLite for local development)
- **Pytest** – Testing framework
- **Docker & Docker Compose**
- **GitHub Actions** – Continuous Integration (CI)
- **Pre-commit hooks** – black, isort, flake8

---

## ⚙️ Getting Started

### Local Setup
```bash
# 1. Clone the repository
git clone https://github.com/MohammadRad/atlas-notes-api.git
cd atlas-notes-api

# 2. Create & activate a virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -U pip
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env

# 5. Run migrations
alembic upgrade head

# 6. Start the server
uvicorn app.main:app --reload
