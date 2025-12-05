# Crewzy Employee Directory

A full-stack employee management application built with React, FastAPI, and PostgreSQL. The entire application is containerized and runs with a single command.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Prerequisites](#prerequisites)
- [Setup & Installation](#setup--installation)
- [Running the Application](#running-the-application)
- [Project Structure](#project-structure)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Design Decisions](#design-decisions)
- [Optional Enhancements Implemented](#optional-enhancements-implemented)

## ✨ Features

### Authentication
- JWT-based login system
- Secure token storage in localStorage
- Protected routes for authenticated users

### Employee Management
- **View Employees**: Display all employees in a responsive grid layout
- **Search Employees**: Real-time filtering by name or role
- **Add Employee**: Create new employees with all required information
- **Delete Employee**: Remove employees from the directory
- **View Details**: Modal popup to view full employee information

### UI/UX
- Clean, modern Tailwind CSS styling
- Responsive design (mobile, tablet, desktop)
- Loading states and error handling
- Confirmation dialogs for destructive actions

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Frontend** | React 18.3 | UI components and state management |
| **Frontend Build** | Vite 5.4 | Fast build tool and dev server |
| **Frontend Styling** | Tailwind CSS 3.4 | Utility-first CSS framework |
| **Frontend Routing** | React Router 6.21 | Client-side navigation |
| **API Client** | Axios 1.6 | HTTP requests with interceptors |
| **Backend** | FastAPI 0.123 | Async Python web framework |
| **Backend Server** | Uvicorn 0.32 | ASGI web server |
| **Authentication** | JWT (python-jose) | Secure token-based auth |
| **Password Hashing** | Argon2 | Memory-hard password hashing |
| **Database** | PostgreSQL 16 | Relational database |
| **Database Driver** | psycopg2 3.9.9 | PostgreSQL adapter for Python |
| **Testing** | pytest 8.3.3 | Unit testing framework |
| **Containerization** | Docker & Docker Compose | Application orchestration |

## 📦 Prerequisites

Before running the application, ensure you have:

- **Docker** (version 20.10+) - [Install Docker](https://docs.docker.com/get-docker/)
- **Docker Compose** (version 1.29+) - [Install Docker Compose](https://docs.docker.com/compose/install/)
- **Git** - For cloning the repository
- ~500MB free disk space for Docker images

### Verify Installation

```bash
docker --version
docker-compose --version
```

## 🚀 Setup & Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd crewzy-employee-directory
```

### 2. Environment Configuration

The application uses default environment variables that work out of the box. If you need custom values, create a `.env` file in the project root:

```bash
# Backend
JWT_SECRET=your-secret-key-change-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Database
POSTGRES_DB=crewzy
POSTGRES_USER=crewzy
POSTGRES_PASSWORD=crewzy123
```

## ▶️ Running the Application

### Start All Services

```bash
docker-compose up --build
```

This command will:
1. Build Docker images for frontend, backend, and database
2. Start all three services
3. Initialize the PostgreSQL database with the `employees` table
4. Seed the admin user for testing

**Expected output:**
```
✔ Container crewzy_db       Up 1 second (healthy)
✔ Container crewzy_backend  Up 2 seconds
✔ Container crewzy_frontend Up 2 seconds
```

### Access the Application

Once all services are running, open your browser and navigate to:

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs (Swagger)**: http://localhost:8000/docs

### Login Credentials

```
Email: admin@crewzy.com
Password: admin123
```

### Stop the Application

```bash
docker-compose down
```

To remove all data and start fresh:

```bash
docker-compose down -v
```

## 📁 Project Structure

```
crewzy-employee-directory/
├── docker-compose.yml          # Container orchestration
├── README.md                   # This file
│
├── backend/                    # Python FastAPI backend
│   ├── Dockerfile             # Backend container image
│   ├── requirements.txt        # Python dependencies
│   ├── app/
│   │   ├── main.py           # FastAPI app entry point
│   │   ├── auth.py           # JWT authentication logic
│   │   ├── db.py             # Database setup & initialization
│   │   ├── config.py         # Configuration
│   │   ├── schemas.py        # Pydantic models
│   │   └── routers/
│   │       ├── auth_routes.py    # Login endpoint
│   │       └── employees.py      # Employee CRUD endpoints
│   └── tests/
│       └── test_employees.py # Unit tests
│
├── frontend/                   # React Vite frontend
│   ├── Dockerfile             # Frontend container image
│   ├── package.json           # Node.js dependencies
│   ├── vite.config.js         # Vite configuration
│   ├── tailwind.config.js     # Tailwind CSS config
│   ├── postcss.config.js      # PostCSS config
│   ├── index.html             # HTML entry point
│   ├── .env                   # Frontend env variables
│   └── src/
│       ├── index.jsx          # React entry point
│       ├── index.css          # Global styles
│       ├── App.jsx            # Main app component
│       ├── api.js             # Axios API client
│       └── components/
│           ├── Login.jsx          # Login page
│           ├── Dashboard.jsx      # Employee list page
│           └── AddEmployee.jsx    # Add employee form
```

## 🔌 API Documentation

### Authentication

#### POST `/auth/login`
Login with email and password.

**Request:**
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin@crewzy.com&password=admin123"
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Employees

#### GET `/employees`
Get all employees with optional search filtering.

**Request:**
```bash
curl -X GET "http://localhost:8000/employees" \
  -H "Authorization: Bearer <token>"

# With search
curl -X GET "http://localhost:8000/employees?search=john" \
  -H "Authorization: Bearer <token>"
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "role": "Engineer",
    "date_joined": "2025-01-15"
  }
]
```

#### POST `/employees`
Create a new employee (requires authentication).

**Request:**
```bash
curl -X POST "http://localhost:8000/employees" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jane Smith",
    "email": "jane@example.com",
    "role": "Designer",
    "date_joined": "2025-12-05",
    "password": "TempPassword123!"
  }'
```

**Response:**
```json
{
  "id": 2,
  "name": "Jane Smith",
  "email": "jane@example.com",
  "role": "Designer",
  "date_joined": "2025-12-05"
}
```

#### GET `/employees/{id}`
Get a specific employee by ID.

**Request:**
```bash
curl -X GET "http://localhost:8000/employees/1" \
  -H "Authorization: Bearer <token>"
```

#### DELETE `/employees/{id}`
Delete an employee (requires authentication).

**Request:**
```bash
curl -X DELETE "http://localhost:8000/employees/1" \
  -H "Authorization: Bearer <token>"
```

**Response:**
```json
{
  "message": "Employee 1 deleted"
}
```

## 🧪 Testing

### Run Backend Tests

```bash
# Run tests inside Docker
docker-compose run backend pytest tests/test_employees.py -v

# Run with coverage
docker-compose run backend pytest tests/test_employees.py --cov=app
```

### Test Coverage

The backend includes 5 unit tests covering:
- ✅ User login
- ✅ List employees
- ✅ Create employee
- ✅ Get employee by ID
- ✅ Delete employee

**Run all tests:**
```bash
docker-compose run backend pytest tests/ -v
```

**Expected output:**
```
tests/test_employees.py::test_login_success PASSED        [ 20%]
tests/test_employees.py::test_list_employees_initial PASSED [ 40%]
tests/test_employees.py::test_create_employee PASSED      [ 60%]
tests/test_employees.py::test_get_employee_by_id PASSED   [ 80%]
tests/test_employees.py::test_delete_employee PASSED      [100%]

================= 5 passed in 2.84s =================
```

### Manual Frontend Testing

1. **Test Login Flow**
   - Open http://localhost:5173
   - Enter credentials: admin@crewzy.com / admin123
   - Verify redirect to dashboard

2. **Test Employee Listing**
   - View all employees in grid layout
   - Verify admin user is pre-populated

3. **Test Search**
   - Type in search bar
   - Verify employees filter by name/role in real-time

4. **Test Add Employee**
   - Click "+ Add Employee" button
   - Fill form and submit
   - Verify employee appears in list

5. **Test Delete**
   - Click "Delete" on an employee
   - Confirm deletion
   - Verify employee removed

## 🎨 Design Decisions

### 1. **Argon2 for Password Hashing**
- **Decision**: Used Argon2 instead of bcrypt
- **Reason**: Argon2 is memory-hard and resistant to GPU cracking attacks. It has better security properties than bcrypt. Also resolved compatibility issues with passlib's bcrypt backend initialization.

### 2. **JWT for Authentication**
- **Decision**: Stateless JWT tokens instead of session cookies
- **Reason**: JWT tokens are stateless, scalable, and work well with REST APIs. They're stored in localStorage for client-side persistence.

### 3. **Axios with Interceptors**
- **Decision**: Created API client with axios interceptors
- **Reason**: Centralized API configuration, automatic JWT injection into all requests, consistent error handling.

### 4. **CORS Middleware**
- **Decision**: Enabled CORS for all origins in development
- **Reason**: Allows frontend (port 5173) to communicate with backend (port 8000). In production, should restrict to specific origins.

### 5. **Database Seeding on Startup**
- **Decision**: Auto-create admin user on backend startup
- **Reason**: Provides out-of-the-box demo credentials for testing. Makes setup seamless.

### 6. **Tailwind CSS**
- **Decision**: Used Tailwind utility-first CSS
- **Reason**: Rapid UI development, no extra CSS files, responsive design built-in, consistent design tokens.

### 7. **React Router for Navigation**
- **Decision**: Client-side routing with protected routes
- **Reason**: Seamless navigation without page reloads. ProtectedRoute component ensures only authenticated users access dashboard.

### 8. **Vite for Frontend Build**
- **Decision**: Used Vite instead of Create React App
- **Reason**: Faster dev server startup, faster build times, better HMR (hot module replacement), modern ES module based approach.

### 9. **Uvicorn with Reload**
- **Decision**: Enabled reload flag for backend in Docker
- **Reason**: Supports hot reloading during development. File changes auto-refresh the server.

### 10. **Volume Mounts for Development**
- **Decision**: Frontend and backend code mounted as volumes
- **Reason**: Enables hot reloading. Changes in local files are immediately reflected in containers.

## 🎁 Optional Enhancements Implemented

### ✅ Hot Reloading
- **Frontend**: Vite's HMR enabled - file changes auto-refresh the browser
- **Backend**: Uvicorn reload flag - file changes restart the server
- **How it works**: Docker volume mounts bind local source directories to container directories

### ✅ UI Styling with Tailwind CSS
- Complete Tailwind CSS integration
- Responsive grid layout for employee cards
- Modern color scheme with gradients
- Hover effects and transitions
- Modal dialogs for forms and details
- Loading and error states

### ✅ Testing
- 5 comprehensive unit tests covering all main endpoints
- Test database initialization
- JWT token generation and validation testing

### ✅ Protected Routes
- Login page redirects to dashboard when authenticated
- Dashboard requires valid JWT token
- Automatic logout clears token and redirects to login
- API calls include Authorization header automatically

## 🔐 Security Considerations

### Implemented
- ✅ JWT-based authentication
- ✅ Argon2 password hashing (memory-hard)
- ✅ Secure token storage (localStorage)
- ✅ Protected API routes require authentication
- ✅ CSRF protection ready (with SameSite cookies)

### Production Recommendations
- 🔒 Change JWT_SECRET to a strong random value
- 🔒 Enable HTTPS/TLS
- 🔒 Restrict CORS to specific frontend domain
- 🔒 Implement rate limiting on login endpoint
- 🔒 Use environment variables for sensitive data
- 🔒 Add request validation and sanitization
- 🔒 Implement audit logging

## 📝 Database Schema

```sql
CREATE TABLE employees (
  id SERIAL PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(100) UNIQUE NOT NULL,
  role VARCHAR(50) NOT NULL,
  date_joined DATE NOT NULL,
  password VARCHAR(200) NOT NULL
);
```

## 🐛 Troubleshooting

### Services won't start
```bash
# Check logs
docker-compose logs backend
docker-compose logs frontend
docker-compose logs db

# Rebuild images
docker-compose build --no-cache
```

### Port conflicts
```bash
# Change ports in docker-compose.yml
# Or stop other services using ports 5173, 8000, 5432
```

### Database connection errors
```bash
# Ensure db is healthy
docker-compose ps

# Restart db container
docker-compose restart db
```

### Frontend can't connect to backend
- Verify VITE_API_URL environment variable is set correctly
- Check backend is running: `http://localhost:8000/docs`
- Check browser console for CORS errors

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [Tailwind CSS Documentation](https://tailwindcss.com/)
- [Docker Documentation](https://docs.docker.com/)
- [JWT Best Practices](https://tools.ietf.org/html/rfc8949)

## 📄 License

This project is provided as-is for educational and demonstration purposes.

---

**Built with ❤️ using React, FastAPI, and PostgreSQL**
