import os
import psycopg2

# Build DSN from environment variables with safe defaults
dsn = (
    f"dbname={os.getenv('POSTGRES_DB', 'crewzy')} "
    f"user={os.getenv('POSTGRES_USER', 'crewzy')} "
    f"password={os.getenv('POSTGRES_PASSWORD', 'crewzy123')} "
    f"host={os.getenv('POSTGRES_HOST', 'crewzy_db')} "
    f"port={os.getenv('POSTGRES_PORT', '5432')}"
)

def get_conn():
    # autocommit ensures inserts/deletes persist without manual commit
    conn = psycopg2.connect(dsn)
    conn.autocommit = True
    return conn

# ✅ Dependency for FastAPI
def get_db():
    conn = get_conn()
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    from app.auth import get_password_hash
    
    with get_conn() as conn:
        with conn.cursor() as cur:
            # Create enum for user roles if not exists
            cur.execute("""
            DO $$ BEGIN
                CREATE TYPE user_role AS ENUM ('Admin', 'Manager', 'User');
            EXCEPTION WHEN duplicate_object THEN null;
            END $$;
            """)
            
            cur.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                role VARCHAR(50) NOT NULL,
                date_joined DATE NOT NULL,
                password VARCHAR(200) NOT NULL
            );
            """)
            
            # Add user_role column if it doesn't exist
            cur.execute("""
            ALTER TABLE employees
            ADD COLUMN IF NOT EXISTS user_role VARCHAR(20) NOT NULL DEFAULT 'User';
            """)
            
            # Check if admin user exists
            cur.execute("SELECT id FROM employees WHERE email = 'admin@crewzy.com'")
            if not cur.fetchone():
                # Create admin user with hashed password
                hashed_pw = get_password_hash("admin123")
                cur.execute(
                    """
                    INSERT INTO employees (name, email, role, date_joined, password, user_role)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """,
                    ("Admin User", "admin@crewzy.com", "Admin", "2025-01-01", hashed_pw, "Admin")
                )
            
            # Create manager user
            cur.execute("SELECT id FROM employees WHERE email = 'manager@crewzy.com'")
            if not cur.fetchone():
                hashed_pw = get_password_hash("manager123")
                cur.execute(
                    """
                    INSERT INTO employees (name, email, role, date_joined, password, user_role)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """,
                    ("Manager User", "manager@crewzy.com", "Manager", "2025-01-01", hashed_pw, "Manager")
                )
