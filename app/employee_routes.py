from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from .database import get_db
from .models import Employee
from .schemas import EmployeeCreate, EmployeeResponse

router = APIRouter()

@router.post("/employees", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
async def create_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):
    # Check if employee with employee_id already exists
    db_employee = db.query(Employee).filter(Employee.employee_id == employee.employee_id).first()
    if db_employee:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "error": "Duplicate employee ID",
                "message": f"Employee with ID '{employee.employee_id}' already exists",
                "code": "DUPLICATE_EMPLOYEE_ID"
            }
        )
    
    # Check if employee with email already exists
    db_employee = db.query(Employee).filter(Employee.email == employee.email).first()
    if db_employee:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "error": "Duplicate email",
                "message": f"Email '{employee.email}' is already registered",
                "code": "DUPLICATE_EMAIL"
            }
        )
    
    # Create new employee with current timestamp as string
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    employee_data = employee.dict()
    employee_data["created_at"] = current_time
    
    db_employee = Employee(**employee_data)
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee

@router.get("/employees", response_model=List[EmployeeResponse])
async def get_employees(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return"),
    department: Optional[str] = Query(None, description="Filter by department"),
    db: Session = Depends(get_db)
):
    query = db.query(Employee)
    
    # Apply department filter if provided
    if department:
        query = query.filter(Employee.department.ilike(f"%{department}%"))
    
    employees = query.offset(skip).limit(limit).all()
    return employees

@router.get("/employees/{employee_id}", response_model=EmployeeResponse)
async def get_employee(employee_id: str, db: Session = Depends(get_db)):
    db_employee = db.query(Employee).filter(Employee.employee_id == employee_id).first()
    if db_employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "Employee not found",
                "message": f"Employee with ID '{employee_id}' does not exist",
                "code": "EMPLOYEE_NOT_FOUND"
            }
        )
    return db_employee

@router.delete("/employees/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_employee(employee_id: str, db: Session = Depends(get_db)):
    db_employee = db.query(Employee).filter(Employee.employee_id == employee_id).first()
    if db_employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "Employee not found",
                "message": f"Employee with ID '{employee_id}' does not exist",
                "code": "EMPLOYEE_NOT_FOUND"
            }
        )
    
    db.delete(db_employee)
    db.commit()
    return None
