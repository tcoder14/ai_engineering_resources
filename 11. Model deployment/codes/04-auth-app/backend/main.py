import hashlib
import sqlite3

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr

# SQLite stores the whole database in one file: users.db
# shortcut: one connection shared by all requests, open one per request if many users sign up at once
db = sqlite3.connect("users.db", check_same_thread=False)
db.execute("CREATE TABLE IF NOT EXISTS users (email TEXT PRIMARY KEY, name TEXT, password TEXT)")

app = FastAPI(title="Auth API")

# Side note: lets the web page (port 5500) call this API (port 8000).
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


class SignIn(BaseModel):
    email: EmailStr  # rejects text that isn't an email
    password: str


class SignUp(SignIn):
    name: str


# Never store plain passwords. Real apps use bcrypt or argon2; sha256 keeps the demo short.
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


@app.post("/signup", status_code=201)
def signup(user: SignUp):
    try:
        with db:
            db.execute(
                "INSERT INTO users VALUES (?, ?, ?)",
                (user.email, user.name, hash_password(user.password)),
            )
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Email already registered")
    return {"message": "Account created. Please sign in."}


@app.post("/signin")
def signin(user: SignIn):
    row = db.execute(
        "SELECT name FROM users WHERE email = ? AND password = ?",
        (user.email, hash_password(user.password)),
    ).fetchone()
    if row is None:
        raise HTTPException(status_code=401, detail="Wrong email or password")
    return {"message": f"Welcome, {row[0]}!"}


@app.get("/users")
def list_users():
    rows = db.execute("SELECT name, email FROM users").fetchall()
    return [{"name": name, "email": email} for name, email in rows]
