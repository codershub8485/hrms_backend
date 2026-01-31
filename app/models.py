from sqlalchemy import Column, Integer, String, DateTime, Date, Enum
from sqlalchemy.sql import func
from .database import Base
import enum


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(String(50), unique=True, index=True, nullable=False)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    department = Column(String(100), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# ✅ ENUM VALUES MUST MATCH DB EXACTLY
class AttendanceStatus(enum.Enum):
    PRESENT = "PRESENT"
    ABSENT = "ABSENT"


class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(String(50), nullable=False, index=True)
    attendance_date = Column(Date, nullable=False)

    status = Column(
        Enum(AttendanceStatus, name="attendancestatus"),
        nullable=False
    )

    created_at = Column(DateTime(timezone=True), server_default=func.now())
