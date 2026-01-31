from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import List, Optional
from datetime import datetime, date

from .database import get_db
from .models import Employee, Attendance
from .schemas import AttendanceCreate, AttendanceResponse

router = APIRouter()


@router.post(
    "/attendance",
    response_model=AttendanceResponse,
    status_code=status.HTTP_201_CREATED
)
async def mark_attendance(
    attendance: AttendanceCreate,
    db: Session = Depends(get_db)
):
    # ✅ Validate employee exists
    employee = db.query(Employee).filter(
        Employee.employee_id == attendance.employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "Employee not found",
                "message": f"Employee with ID '{attendance.employee_id}' does not exist",
                "code": "EMPLOYEE_NOT_FOUND"
            }
        )

    # ✅ Validate attendance date (convert string to date for comparison)
    try:
        attendance_date_obj = datetime.strptime(attendance.attendance_date, "%Y-%m-%d").date()
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "error": "Invalid date format",
                "message": "Date must be in YYYY-MM-DD format",
                "code": "INVALID_DATE_FORMAT"
            }
        )

    if attendance_date_obj > date.today():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "error": "Invalid date",
                "message": "Attendance date cannot be in the future",
                "code": "INVALID_DATE"
            }
        )

    # ✅ Check duplicate attendance
    existing_attendance = db.query(Attendance).filter(
        and_(
            Attendance.employee_id == attendance.employee_id,
            Attendance.attendance_date == attendance.attendance_date
        )
    ).first()

    if existing_attendance:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "error": "Duplicate attendance",
                "message": (
                    f"Attendance already marked for employee "
                    f"'{attendance.employee_id}' on {attendance.attendance_date}"
                ),
                "code": "DUPLICATE_ATTENDANCE"
            }
        )

    # ✅ Create record with current timestamp as string
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    db_attendance = Attendance(
        employee_id=attendance.employee_id,
        attendance_date=attendance.attendance_date,
        status=attendance.status.value,
        created_at=current_time
    )

    db.add(db_attendance)
    db.commit()
    db.refresh(db_attendance)

    return db_attendance


@router.get(
    "/attendance/{employee_id}",
    response_model=List[AttendanceResponse]
)
async def get_employee_attendance(
    employee_id: str,
    start_date: Optional[str] = Query(None, description="Filter attendance from this date (YYYY-MM-DD)"),
    end_date: Optional[str] = Query(None, description="Filter attendance to this date (YYYY-MM-DD)"),
    db: Session = Depends(get_db)
):
    # ✅ Validate employee
    employee = db.query(Employee).filter(
        Employee.employee_id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "Employee not found",
                "message": f"Employee with ID '{employee_id}' does not exist",
                "code": "EMPLOYEE_NOT_FOUND"
            }
        )

    query = db.query(Attendance).filter(
        Attendance.employee_id == employee_id
    )

    # Apply date filters (string comparison works for YYYY-MM-DD format)
    if start_date:
        query = query.filter(Attendance.attendance_date >= start_date)
    if end_date:
        query = query.filter(Attendance.attendance_date <= end_date)

    return query.order_by(Attendance.attendance_date.desc()).all()


@router.get(
    "/attendance",
    response_model=List[AttendanceResponse]
)
async def get_all_attendance(
    date_filter: Optional[str] = Query(None, description="Filter by specific date (YYYY-MM-DD)"),
    start_date: Optional[str] = Query(None, description="Filter attendance from this date (YYYY-MM-DD)"),
    end_date: Optional[str] = Query(None, description="Filter attendance to this date (YYYY-MM-DD)"),
    status_filter: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(Attendance)

    if date_filter:
        query = query.filter(Attendance.attendance_date == date_filter)
    else:
        if start_date:
            query = query.filter(Attendance.attendance_date >= start_date)
        if end_date:
            query = query.filter(Attendance.attendance_date <= end_date)

    if status_filter:
        status_upper = status_filter.upper()
        # Validate status manually since we're not using ENUM
        if status_upper not in ['PRESENT', 'ABSENT']:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "error": "Invalid status",
                    "message": "Status must be either 'PRESENT' or 'ABSENT'",
                    "code": "INVALID_STATUS"
                }
            )

        query = query.filter(Attendance.status == status_upper)

    return query.order_by(
        Attendance.attendance_date.desc(),
        Attendance.employee_id
    ).all()
