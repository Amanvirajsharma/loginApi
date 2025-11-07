from fastapi import FastAPI, Form, HTTPException

app = FastAPI()

# Dummy user database
users = {
    "aman": "1234",
    "admin": "admin123"
}

@app.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    # Check if username exists
    if username not in users:
        raise HTTPException(status_code=400, detail="User not found")

    # Check password
    if users[username] != password:
        raise HTTPException(status_code=401, detail="Invalid password")

    # If valid, return success message
    return {"message": f"Welcome back, {username}!"}


@app.get("/")
def home():
    return {"msg": "Login API is running without token!"}
