from fastapi import APIRouter, Depends, HTTPException, status
import psycopg2
from typing import List, Optional

from app.db import get_db
from app.schemas import EmployeeCreate, EmployeeOut
from app.auth import require_token, get_current_user, require_admin, require_manager_or_admin, get_password_hash

router = APIRouter(prefix="/employees", tags=["employees"])

@router.post("/", response_model=EmployeeOut)
def create_employee(
    employee: EmployeeCreate,
    conn = Depends(get_db),
    current_user: dict = Depends(require_manager_or_admin)  # Only Managers and Admins can create
):
    """Create a new employee - requires Manager or Admin role"""
    hashed_pw = get_password_hash(employee.password)
    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO employees (name, email, role, date_joined, password, user_role)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING id, name, email, role, date_joined, user_role
            """,
            (employee.name, employee.email, employee.role, employee.date_joined, hashed_pw, "User")
        )
        row = cur.fetchone()
        conn.commit()
        if not row:
            raise HTTPException(status_code=400, detail="Employee not created")
        return EmployeeOut(id=row[0], name=row[1], email=row[2], role=row[3], date_joined=row[4], user_role=row[5])


@router.get("/", response_model=List[EmployeeOut])
def list_employees(
    search: Optional[str] = None,
    conn = Depends(get_db),
    current_user: dict = Depends(get_current_user)  # Authenticated users only
):
    """List employees - requires authentication"""
    with conn.cursor() as cur:
        if search:
            cur.execute(
                """
                SELECT id, name, email, role, date_joined, user_role
                FROM employees
                WHERE name ILIKE %s OR role ILIKE %s OR email ILIKE %s
                ORDER BY id
                """,
                (f"%{search}%", f"%{search}%", f"%{search}%")
            )
        else:
            cur.execute("SELECT id, name, email, role, date_joined, user_role FROM employees ORDER BY id")
        rows = cur.fetchall()
    return [EmployeeOut(id=r[0], name=r[1], email=r[2], role=r[3], date_joined=r[4], user_role=r[5]) for r in rows]

@router.get("/{employee_id}", response_model=EmployeeOut)
def get_employee(
    employee_id: int,
    conn = Depends(get_db),
    current_user: dict = Depends(get_current_user)  # Authenticated users only
):
    """Get employee by ID - requires authentication"""
    with conn.cursor() as cur:
        cur.execute(
            "SELECT id, name, email, role, date_joined, user_role FROM employees WHERE id = %s",
            (employee_id,)
        )
        row = cur.fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Employee not found")
        return EmployeeOut(id=row[0], name=row[1], email=row[2], role=row[3], date_joined=row[4], user_role=row[5])

@router.delete("/{employee_id}")
def delete_employee(
    employee_id: int,
    conn = Depends(get_db),
    current_user: dict = Depends(require_admin)  # Only Admins can delete
):
    """Delete employee - requires Admin role"""
    with conn.cursor() as cur:
        cur.execute("DELETE FROM employees WHERE id = %s RETURNING id", (employee_id,))
        row = cur.fetchone()
        conn.commit()
        if not row:
            raise HTTPException(status_code=404, detail="Employee not found")
        return {"message": f"Employee {employee_id} deleted"}

@router.get("/role/{employee_id}", response_model=dict)
def get_employee_role(
    employee_id: int,
    conn = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Get employee's user role - requires authentication"""
    with conn.cursor() as cur:
        cur.execute("SELECT user_role FROM employees WHERE id = %s", (employee_id,))
        row = cur.fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Employee not found")
        return {"user_role": row[0]}

@router.post("/{employee_id}/promote-to-manager")
def promote_to_manager(
    employee_id: int,
    conn = Depends(get_db),
    current_user: dict = Depends(require_admin)  # Only Admins can promote
):
    """Promote employee to Manager - requires Admin role"""
    with conn.cursor() as cur:
        cur.execute(
            "UPDATE employees SET user_role = 'Manager' WHERE id = %s RETURNING id, name, user_role",
            (employee_id,)
        )
        row = cur.fetchone()
        conn.commit()
        if not row:
            raise HTTPException(status_code=404, detail="Employee not found")
        return {"message": f"Employee promoted to Manager", "id": row[0], "name": row[1], "user_role": row[2]}

@router.post("/{employee_id}/demote-to-user")
def demote_to_user(
    employee_id: int,
    conn = Depends(get_db),
    current_user: dict = Depends(require_admin)  # Only Admins can demote
):
    """Demote employee to User - requires Admin role"""
    with conn.cursor() as cur:
        cur.execute(
            "UPDATE employees SET user_role = 'User' WHERE id = %s RETURNING id, name, user_role",
            (employee_id,)
        )
        row = cur.fetchone()
        conn.commit()
        if not row:
            raise HTTPException(status_code=404, detail="Employee not found")
        return {"message": f"Employee demoted to User", "id": row[0], "name": row[1], "user_role": row[2]}
