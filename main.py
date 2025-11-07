from fastapi import FastAPI, Form, HTTPException

app = FastAPI()


users = {
    "aman": "1234",
    "admin": "admin123"
}

@app.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
 
    if username not in users:
        raise HTTPException(status_code=400, detail="User not found")

    
    if users[username] != password:
        raise HTTPException(status_code=401, detail="Invalid password")

    
    return {"message": f"Welcome back, {username}!"}


@app.get("/")
def home():
    return {"msg": "Login API is running without token!"}
