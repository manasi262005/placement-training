from fastapi import FastAPI
from auth import hash_password, verify_password, create_token, get_current_user
from models import LoginUser, RegisterUser, Category, TaskCreate, TaskUpdate
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.exceptions import HTTPException
from fastapi import Depends
from database import supabase

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to JWT Project"
        }

@app.post("/register")
def register(user: RegisterUser):
    existing_user = supabase.table("users").select("*").eq("email", user.email).execute()
    if existing_user.data:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = hash_password(user.password)
    new_user = supabase.table("users").insert({
        "email": user.email,
        "password": hashed_password,
        "name": user.name
    }).execute()
    
    return {
        "message": "User registered successfully",
        "user": new_user.data[0]
        }



@app.post("/login")
def login(user : LoginUser):
    res = supabase.table("users").select("*").eq("email", user.email).execute()

    if not res.data:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    
    db_user = res.data[0]
    if not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    
    token = create_token({"user_id": db_user["id"]})
    return {
        "message": "Login successful",
        "token": token
    }

@app.post("/categories")
def create_category(category: Category, user_id: str = Depends(get_current_user)):
    res = supabase.table("categories").insert({

        "name": category.name, 
        "user_id": user_id}
    ).execute()

    return{
        "message": "Category created successfully",
        "category_id": res.data[0]
    }

@app.get("/get_categories")
def get_categories(user_id: str = Depends(get_current_user)):
    res = supabase.table("categories").select("*").eq("user_id", user_id).execute()
    return res.data
    
@app.post("/tasks")
def create_task(task: TaskCreate, user_id: str = Depends(get_current_user)):
    res = supabase.table("tasks").insert({
        "title": task.title,
        "description": task.description,
        "category_id": task.category_id,
        "user_id": user_id
    }).execute()

    return {
        "message": "Task created successfully",
        "task_id": res.data[0]
    }

@app.get("/get_tasks")
def get_tasks(user_id: str = Depends(get_current_user)):
    res = supabase.table("tasks").select("*").eq("user_id", user_id).execute()
    return res.data

@app.get("/get_tasks/{task_id}")
def get_task(task_id: str, user_id: str = Depends(get_current_user)):
    res = supabase.table("tasks").select("*").eq("id", task_id).eq("user_id", user_id).execute()
    return res.data[0]

@app.delete("/delete_tasks")
def delete_tasks(user_id: str = Depends(get_current_user)):
    res = supabase.table("tasks").delete().eq("user_id", user_id).execute()
    return {
        "message": "All tasks deleted successfully"
    }



@app.delete("/delete_tasks/{task_id}")
def delete_task(task_id: str, user_id: str = Depends(get_current_user)):
    res = supabase.table("tasks").delete().eq("id", task_id).eq("user_id", user_id).execute()
    return res.data[0]