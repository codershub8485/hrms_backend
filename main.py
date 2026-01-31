from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.employee_routes import router as employee_router
from app.attendance_routes import router as attendance_router
# from app.database import engine
# from app.models import Base

# Create database tables - Commented out for Railway deployment
# Run the railway_schema.sql manually on Railway database instead
# Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Employee Management System",
    description="Complete Employee and Attendance Management System with MySQL database",
    version="1.0.0"
)

# ✅ CORS Configuration
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,      # frontend URLs
    allow_credentials=True,
    allow_methods=["*"],        # GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],        # Authorization, Content-Type, etc.
)

# Include routers
app.include_router(employee_router, prefix="/api/v1")
app.include_router(attendance_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {
        "message": "Welcome to Employee Management System",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "system": "Employee Management System"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
