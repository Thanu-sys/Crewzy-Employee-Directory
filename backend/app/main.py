from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db import init_db
from app.routers import employees, auth_routes

app = FastAPI()

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for dev, restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Run init_db when the app starts
@app.on_event("startup")
def startup_event():
    init_db()

# include routers
app.include_router(auth_routes.router)
app.include_router(employees.router)

if __name__ == "__main__":
    import uvicorn
    print("✅ Backend running inside Docker at: http://0.0.0.0:8000")
    print("🌐 Access from your browser at: http://localhost:8000")
    print("📘 Swagger docs available at: http://localhost:8000/docs")
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
