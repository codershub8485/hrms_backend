# FastAPI Project

A simple FastAPI application with MySQL database integration.

## Setup Instructions

### 1. Virtual Environment
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1  # On Windows
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Environment Configuration
Update the `.env` file with your database credentials:
```
DATABASE_URL=mysql+pymysql://username:password@localhost:3306/dbname
```

### 4. Database Migration (Optional)
```bash
alembic init alembic
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

### 5. Run the Application
```bash
uvicorn main:app --reload
```

## Project Structure
```
fastapi-project/
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── models.py
│   ├── routers.py
│   └── schemas.py
├── tests/
├── main.py
├── requirements.txt
├── .env
└── README.md
```

## API Endpoints
- `GET /` - Welcome message
- `GET /health` - Health check
- `GET /api/v1/` - API endpoints (defined in routers)

## Technologies Used
- FastAPI - Modern web framework for building APIs
- SQLAlchemy - SQL toolkit and ORM
- PyMySQL - MySQL database connector
- Alembic - Database migration tool
- Pydantic - Data validation using Python type annotations
- Uvicorn - ASGI server
