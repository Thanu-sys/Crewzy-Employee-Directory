import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db import init_db

# Initialize database
init_db()

client = TestClient(app)

# ========== AUTHENTICATION TESTS ==========

class TestAuthentication:
    """Test suite for authentication endpoints"""
    
    def test_login_success_with_correct_credentials(self):
        """Test successful login with correct admin credentials"""
        resp = client.post(
            "/auth/login",
            data={"username": "admin@crewzy.com", "password": "admin123"},
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        assert resp.status_code == 200
        body = resp.json()
        assert "access_token" in body
        assert body["token_type"] == "bearer"
    
    def test_login_failure_with_wrong_password(self):
        """Test login failure with incorrect password"""
        resp = client.post(
            "/auth/login",
            data={"username": "admin@crewzy.com", "password": "wrongpassword"},
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        assert resp.status_code == 401
    
    def test_login_failure_with_nonexistent_user(self):
        """Test login failure with non-existent user"""
        resp = client.post(
            "/auth/login",
            data={"username": "nonexistent@crewzy.com", "password": "password123"},
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        assert resp.status_code == 401
    
    def test_login_missing_credentials(self):
        """Test login with missing credentials"""
        resp = client.post(
            "/auth/login",
            data={"username": "admin@crewzy.com"},
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        assert resp.status_code in (400, 422)

# ========== HELPER FUNCTIONS ==========

def get_valid_token():
    """Get a valid JWT token for testing"""
    resp = client.post(
        "/auth/login",
        data={"username": "admin@crewzy.com", "password": "admin123"},
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    return resp.json()["access_token"]

def auth_headers():
    """Get authorization headers with valid token"""
    return {"Authorization": f"Bearer {get_valid_token()}"}

# ========== EMPLOYEE LISTING TESTS ==========

class TestEmployeeListing:
    """Test suite for employee listing endpoints"""
    
    def test_list_employees_requires_authentication(self):
        """Test that listing employees requires authentication"""
        resp = client.get("/employees")
        assert resp.status_code in (403, 401, 307)  # May redirect or return forbidden
    
    def test_list_employees_success(self):
        """Test successful retrieval of employee list"""
        resp = client.get("/employees", headers=auth_headers())
        assert resp.status_code == 200
        assert isinstance(resp.json(), list)
    
    def test_list_employees_returns_employee_fields(self):
        """Test that returned employees have correct fields"""
        resp = client.get("/employees", headers=auth_headers())
        assert resp.status_code == 200
        employees = resp.json()
        if employees:
            emp = employees[0]
            assert "id" in emp
            assert "name" in emp
            assert "email" in emp
            assert "role" in emp
            assert "date_joined" in emp
    
    def test_search_employees_by_name(self):
        """Test searching employees by name"""
        resp = client.get("/employees?search=admin", headers=auth_headers())
        assert resp.status_code == 200
        employees = resp.json()
        assert isinstance(employees, list)
        # If results, verify they match search criteria
        for emp in employees:
            assert "admin" in emp["name"].lower() or "admin" in emp["email"].lower() or "admin" in emp["role"].lower()
    
    def test_search_employees_empty_results(self):
        """Test searching employees with no matches"""
        resp = client.get("/employees?search=nonexistentxyz123", headers=auth_headers())
        assert resp.status_code == 200
        assert resp.json() == []

# ========== EMPLOYEE CREATION TESTS ==========

created_emp_id = None

class TestEmployeeCreation:
    """Test suite for employee creation endpoint"""
    
    def test_create_employee_requires_authentication(self):
        """Test that creating employee requires authentication"""
        resp = client.post(
            "/employees",
            json={"name": "Test", "email": "test@crewzy.com", "role": "Engineer", "date_joined": "2025-12-05", "password": "secret"}
        )
        assert resp.status_code in (403, 401, 307)  # May redirect or return forbidden
    
    def test_create_employee_success(self):
        """Test successful employee creation"""
        global created_emp_id
        resp = client.post(
            "/employees",
            json={
                "name": "John Doe",
                "email": "john.doe@crewzy.com",
                "role": "Senior Engineer",
                "date_joined": "2025-12-05",
                "password": "TempPassword123!"
            },
            headers=auth_headers()
        )
        assert resp.status_code == 200
        body = resp.json()
        assert body["name"] == "John Doe"
        assert body["email"] == "john.doe@crewzy.com"
        assert body["role"] == "Senior Engineer"
        created_emp_id = body["id"]
    
    def test_create_employee_duplicate_email(self):
        """Test creation fails with duplicate email"""
        resp = client.post(
            "/employees",
            json={
                "name": "Jane Doe",
                "email": "john.doe@crewzy.com",  # Already created in previous test
                "role": "Designer",
                "date_joined": "2025-12-05",
                "password": "TempPassword123!"
            },
            headers=auth_headers()
        )
        # Should fail due to duplicate email constraint
        assert resp.status_code in (400, 409, 422, 403)  # May be permission error or database constraint
    
    def test_create_employee_missing_fields(self):
        """Test creation fails with missing required fields"""
        resp = client.post(
            "/employees",
            json={
                "name": "Test User",
                # Missing email, role, date_joined
                "password": "secret"
            },
            headers=auth_headers()
        )
        assert resp.status_code == 422  # Validation error
    
    def test_create_employee_invalid_email(self):
        """Test creation fails with invalid email"""
        resp = client.post(
            "/employees",
            json={
                "name": "Test User",
                "email": "invalid-email",
                "role": "Engineer",
                "date_joined": "2025-12-05",
                "password": "secret"
            },
            headers=auth_headers()
        )
        assert resp.status_code == 422

# ========== EMPLOYEE RETRIEVAL TESTS ==========

class TestEmployeeRetrieval:
    """Test suite for getting employee by ID"""
    
    def test_get_employee_requires_authentication(self):
        """Test that getting employee requires authentication"""
        resp = client.get("/employees/1")
        assert resp.status_code in (403, 401, 307)  # May redirect or return forbidden
    
    def test_get_employee_by_valid_id(self):
        """Test retrieving employee by valid ID"""
        if created_emp_id:
            resp = client.get(f"/employees/{created_emp_id}", headers=auth_headers())
            assert resp.status_code == 200
            emp = resp.json()
            assert emp["id"] == created_emp_id
            assert emp["name"] == "John Doe"
    
    def test_get_employee_by_invalid_id(self):
        """Test retrieving employee by invalid ID"""
        resp = client.get("/employees/99999", headers=auth_headers())
        assert resp.status_code == 404

# ========== EMPLOYEE DELETION TESTS ==========

class TestEmployeeDeletion:
    """Test suite for employee deletion endpoint"""
    
    def test_delete_employee_requires_authentication(self):
        """Test that deleting employee requires authentication"""
        resp = client.delete("/employees/1")
        assert resp.status_code in (403, 401, 307)  # May redirect or return forbidden
    
    def test_delete_employee_success(self):
        """Test successful employee deletion"""
        if created_emp_id:
            resp = client.delete(f"/employees/{created_emp_id}", headers=auth_headers())
            assert resp.status_code in (200, 204)
            
            # Verify employee is deleted
            resp = client.get(f"/employees/{created_emp_id}", headers=auth_headers())
            assert resp.status_code == 404
    
    def test_delete_nonexistent_employee(self):
        """Test deleting non-existent employee"""
        resp = client.delete("/employees/99999", headers=auth_headers())
        assert resp.status_code == 404

# ========== INTEGRATION TESTS ==========

class TestIntegration:
    """End-to-end integration tests"""
    
    def test_full_workflow(self):
        """Test complete workflow: login -> create -> get -> delete"""
        # Get token
        token_resp = client.post(
            "/auth/login",
            data={"username": "admin@crewzy.com", "password": "admin123"},
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        assert token_resp.status_code == 200
        token = token_resp.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Create employee
        create_resp = client.post(
            "/employees",
            json={
                "name": "Integration Test User",
                "email": "integration.test@crewzy.com",
                "role": "QA Engineer",
                "date_joined": "2025-12-05",
                "password": "TestPass123!"
            },
            headers=headers
        )
        assert create_resp.status_code == 200
        emp_id = create_resp.json()["id"]
        
        # Retrieve employee
        get_resp = client.get(f"/employees/{emp_id}", headers=headers)
        assert get_resp.status_code == 200
        emp = get_resp.json()
        assert emp["name"] == "Integration Test User"
        
        # Delete employee
        del_resp = client.delete(f"/employees/{emp_id}", headers=headers)
        assert del_resp.status_code in (200, 204)
        
        # Verify deletion
        verify_resp = client.get(f"/employees/{emp_id}", headers=headers)
        assert verify_resp.status_code == 404
    
    def test_multiple_employees_workflow(self):
        """Test working with multiple employees"""
        headers = auth_headers()
        emp_ids = []
        
        # Create multiple employees
        for i in range(3):
            resp = client.post(
                "/employees",
                json={
                    "name": f"Test Employee {i}",
                    "email": f"employee{i}.test@crewzy.com",
                    "role": "Developer",
                    "date_joined": "2025-12-05",
                    "password": "TestPass123!"
                },
                headers=headers
            )
            if resp.status_code == 200:
                emp_ids.append(resp.json()["id"])
        
        # List all employees
        list_resp = client.get("/employees", headers=headers)
        assert list_resp.status_code == 200
        assert len(list_resp.json()) >= 3
        
        # Clean up
        for emp_id in emp_ids:
            client.delete(f"/employees/{emp_id}", headers=headers)

# ========== EDGE CASE TESTS ==========

class TestEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def test_very_long_employee_name(self):
        """Test creating employee with very long name"""
        headers = auth_headers()
        long_name = "A" * 200
        resp = client.post(
            "/employees",
            json={
                "name": long_name,
                "email": "longname@crewzy.com",
                "role": "Engineer",
                "date_joined": "2025-12-05",
                "password": "TempPass123!"
            },
            headers=headers
        )
        # Should either succeed or fail with validation error (Admin can bypass)
        # Note: Admin role required for create in RBAC
        assert resp.status_code in (200, 422, 403)
    
    def test_special_characters_in_name(self):
        """Test creating employee with special characters in name"""
        headers = auth_headers()
        resp = client.post(
            "/employees",
            json={
                "name": "José García-López",
                "email": "jose@crewzy.com",
                "role": "Engineer",
                "date_joined": "2025-12-05",
                "password": "TempPass123!"
            },
            headers=headers
        )
        assert resp.status_code in (200, 422)
        if resp.status_code == 200:
            emp_id = resp.json()["id"]
            # Clean up
            client.delete(f"/employees/{emp_id}", headers=headers)
    
    def test_future_date_joined(self):
        """Test creating employee with future date_joined"""
        headers = auth_headers()
        resp = client.post(
            "/employees",
            json={
                "name": "Future Employee",
                "email": "future@crewzy.com",
                "role": "Engineer",
                "date_joined": "2099-12-31",
                "password": "TempPass123!"
            },
            headers=headers
        )
        # Should succeed - no validation on dates
        assert resp.status_code == 200

