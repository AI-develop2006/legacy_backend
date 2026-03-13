from fastapi import APIRouter, HTTPException, Depends, Body
from fastapi.security import OAuth2PasswordRequestForm
from app.core.security import create_access_token, get_password_hash, verify_password
from pydantic import BaseModel, EmailStr
import sqlite3

router = APIRouter()

# Schema to handle the JSON coming from React
class UserRegister(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

@router.post("/register") # Changed from /signup to /register to match React
async def signup(user_data: UserRegister):
    hashed = get_password_hash(user_data.password)
    try:
        conn = sqlite3.connect("legacy_erp.db")
        cursor = conn.cursor()
        # Ensure your table has 3 columns: username, email, hashed_password
        cursor.execute(
            "INSERT INTO users (username, email, hashed_password) VALUES (?, ?, ?)", 
            (user_data.username, user_data.email, hashed)
        )
        conn.commit()
        conn.close()
        return {"msg": "User created successfully"}
    except Exception as e:
        print(f"DB Error: {e}")
        raise HTTPException(status_code=400, detail="Username or Email already exists")

@router.post("/login")
async def login(user_data: UserLogin): # Changed to accept JSON instead of Form Data
    conn = sqlite3.connect("legacy_erp.db")
    cursor = conn.cursor()
    cursor.execute("SELECT hashed_password FROM users WHERE username = ?", (user_data.username,))
    row = cursor.fetchone()
    conn.close()
    
    if not row or not verify_password(user_data.password, row[0]):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    access_token = create_access_token(data={"sub": user_data.username})
    return {"access_token": access_token, "token_type": "bearer"}