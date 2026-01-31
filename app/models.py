from sqlalchemy import Column, Integer, String, Date
from sqlalchemy.sql import func
from .database import Base


class Employee(Base):
    __tablename__ = "employees"

    # Use employee_id as primary key instead of autoincrement id
    employee_id = Column(String(50), primary_key=True, index=True, nullable=False)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    department = Column(String(100), nullable=False)
    # Use VARCHAR instead of DATETIME for Railway compatibility
    created_at = Column(String(50), nullable=False)


class Attendance(Base):
    __tablename__ = "attendance"

    # Use composite primary key instead of autoincrement id
    # No foreign key constraint for Railway compatibility
    # Use VARCHAR instead of ENUM for Railway compatibility
    employee_id = Column(String(50), primary_key=True, nullable=False)
    attendance_date = Column(String(20), primary_key=True, nullable=False)  # Use VARCHAR instead of DATE
    
    # Use VARCHAR with constraint instead of ENUM
    status = Column(String(10), nullable=False)  # Will store 'PRESENT' or 'ABSENT'

    # Use VARCHAR instead of DATETIME for Railway compatibility
    created_at = Column(String(50), nullable=False)
