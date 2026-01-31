from pydantic import BaseModel, EmailStr, Field, field_validator
from datetime import datetime, date
from enum import Enum


# ✅ ENUM aligned with DB values (stored as VARCHAR)
class AttendanceStatusEnum(str, Enum):
    PRESENT = "PRESENT"
    ABSENT = "ABSENT"


class EmployeeBase(BaseModel):
    employee_id: str = Field(..., min_length=1, max_length=50)
    full_name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    department: str = Field(..., min_length=1, max_length=100)


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeResponse(EmployeeBase):
    # Store datetime as string for Railway compatibility
    created_at: str

    class Config:
        from_attributes = True


class AttendanceBase(BaseModel):
    employee_id: str = Field(..., min_length=1, max_length=50)
    attendance_date: str  # Store date as string for Railway compatibility
    status: AttendanceStatusEnum

    # ✅ Accept date object or string, convert to string format
    @field_validator("attendance_date", mode="before")
    @classmethod
    def format_date(cls, value):
        if isinstance(value, date):
            return value.strftime("%Y-%m-%d")
        elif isinstance(value, str):
            # Validate date format
            try:
                datetime.strptime(value, "%Y-%m-%d")
                return value
            except ValueError:
                raise ValueError("Date must be in YYYY-MM-DD format")
        return value

    # ✅ Accept "Present", "present", "PRESENT" → normalize to "PRESENT"
    @field_validator("status", mode="before")
    @classmethod
    def normalize_status(cls, value):
        if isinstance(value, str):
            return value.upper()
        return value


class AttendanceCreate(AttendanceBase):
    pass


class AttendanceResponse(AttendanceBase):
    # Store datetime as string for Railway compatibility
    created_at: str

    class Config:
        from_attributes = True
