-- Railway Database Schema (No Autoincrement, No Foreign Keys, No ENUM, No TIMESTAMP, No DATE/DATETIME)
-- Fully compatible with Railway Cloud Provider limitations
-- All date/time fields use VARCHAR

-- Employees Table
CREATE TABLE employees (
    employee_id VARCHAR(50) PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    department VARCHAR(100) NOT NULL,
    created_at VARCHAR(50) NOT NULL  -- Store datetime as string (e.g., '2026-01-31 20:07:00')
);

-- Attendance Table
CREATE TABLE attendance (
    employee_id VARCHAR(50) NOT NULL,
    attendance_date VARCHAR(20) NOT NULL,  -- Store date as string (e.g., '2026-01-31')
    status VARCHAR(10) NOT NULL,  -- Will store 'PRESENT' or 'ABSENT'
    created_at VARCHAR(50) NOT NULL,  -- Store datetime as string
    
    -- Composite Primary Key (no foreign key constraint)
    PRIMARY KEY (employee_id, attendance_date)
);

-- Indexes for better performance
CREATE INDEX idx_employees_email ON employees(email);
CREATE INDEX idx_employees_department ON employees(department);
CREATE INDEX idx_attendance_employee_id ON attendance(employee_id);
CREATE INDEX idx_attendance_date ON attendance(attendance_date);
CREATE INDEX idx_attendance_status ON attendance(status);
