from fastapi import FastAPI, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from typing import List, Optional
import json

from backend.database import get_db, engine
from backend.models import Base, User, Project, Task
from backend.schemas import (
    UserCreate, UserResponse, ProjectCreate, ProjectResponse,
    TaskCreate, TaskUpdate, TaskResponse, QuickAddRequest,
    ProjectStats, SearchIndexItem
)
from backend.algorithms import insertion_sort, binary_search, linear_search
from backend.ai_parser import parse_task_description
from backend.middleware import LoggingMiddleware, setup_cors

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(title="TaskFlow API", version="1.0.0")

# Setup middleware
app.add_middleware(LoggingMiddleware)
setup_cors(app, frontend_origin="http://127.0.0.1:5500")

# ==================== USERS ENDPOINTS ====================

@app.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """Create a new user."""
    # Check if user exists
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    db_user = User(email=user.email, name=user.name)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/users", response_model=List[UserResponse])
def get_users(db: Session = Depends(get_db)):
    """Get all users."""
    return db.query(User).all()

# ==================== PROJECTS ENDPOINTS ====================

@app.post("/projects", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
def create_project(project: ProjectCreate, db: Session = Depends(get_db)):
    """Create a new project."""
    # Verify owner exists
    user = db.query(User).filter(User.id == project.owner_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    db_project = Project(
        name=project.name,
        description=project.description,
        owner_id=project.owner_id
    )
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

@app.get("/projects", response_model=List[ProjectResponse])
def get_projects(db: Session = Depends(get_db)):
    """Get all projects."""
    return db.query(Project).all()

# ==================== TASKS ENDPOINTS ====================

@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    """Create a new task."""
    # Verify project exists
    project = db.query(Project).filter(Project.id == task.project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    db_task = Task(
        title=task.title,
        description=task.description,
        priority=task.priority,
        due_date=task.due_date,
        status=task.status,
        project_id=task.project_id
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

@app.get("/tasks", response_model=List[TaskResponse])
def get_tasks(
    sort: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get all tasks, optionally sorted by priority."""
    # Get tasks from database
    tasks = db.query(Task).all()
    
    if sort == "priority":
        # Convert tasks to dicts with priority rank
        task_dicts = []
        priority_map = {"low": 1, "medium": 2, "high": 3}
        
        for task in tasks:
            task_dict = {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "priority": task.priority,
                "priority_rank": priority_map.get(task.priority, 2),
                "due_date": task.due_date,
                "status": task.status,
                "project_id": task.project_id
            }
            task_dicts.append(task_dict)
        
        # Sort using insertion_sort
        if task_dicts:
            insertion_sort(task_dicts, "priority_rank")
        
        # Remove internal field and return as TaskResponse
        result = []
        for task_dict in task_dicts:
            # Remove internal field
            del task_dict["priority_rank"]
            result.append(TaskResponse(**task_dict))
        
        return result
    
    # Return as is
    return tasks

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    """Get a specific task by ID."""
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_update: TaskUpdate, db: Session = Depends(get_db)):
    """Update a task."""
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    # Update fields if provided
    if task_update.title is not None:
        task.title = task_update.title
    if task_update.description is not None:
        task.description = task_update.description
    if task_update.priority is not None:
        task.priority = task_update.priority
    if task_update.due_date is not None:
        task.due_date = task_update.due_date
    if task_update.status is not None:
        task.status = task_update.status
    
    db.commit()
    db.refresh(task)
    return task

@app.delete("/tasks/{task_id}", status_code=status.HTTP_200_OK)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Delete a task."""
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    db.delete(task)
    db.commit()
    return {"message": "Task deleted successfully"}

# ==================== STATISTICS ENDPOINT ====================

@app.get("/stats/projects", response_model=List[ProjectStats])
def get_project_stats(db: Session = Depends(get_db)):
    """Get per-project task statistics using SQL aggregation."""
    # Query tasks grouped by project with counts
    # Using SQLAlchemy's aggregate functions
    stats = db.query(
        Project.id.label("project_id"),
        Project.name.label("project_name"),
        func.count(Task.id).label("total_tasks"),
        func.sum(func.case((Task.status == "pending", 1), else_=0)).label("pending"),
        func.sum(func.case((Task.status == "in_progress", 1), else_=0)).label("in_progress"),
        func.sum(func.case((Task.status == "completed", 1), else_=0)).label("completed"),
        func.sum(func.case((Task.priority == "low", 1), else_=0)).label("low"),
        func.sum(func.case((Task.priority == "medium", 1), else_=0)).label("medium"),
        func.sum(func.case((Task.priority == "high", 1), else_=0)).label("high"),
    ).join(Task, Project.id == Task.project_id, isouter=True).group_by(Project.id).all()
    
    # Format results
    result = []
    for stat in stats:
        priority_breakdown = {
            "low": stat.low or 0,
            "medium": stat.medium or 0,
            "high": stat.high or 0
        }
        result.append(ProjectStats(
            project_id=stat.project_id,
            project_name=stat.project_name,
            total_tasks=stat.total_tasks or 0,
            pending_tasks=stat.pending or 0,
            in_progress_tasks=stat.in_progress or 0,
            completed_tasks=stat.completed or 0,
            priority_breakdown=priority_breakdown
        ))
    
    return result

# ==================== SEARCH ENDPOINT ====================

@app.get("/tasks/search", response_model=TaskResponse)
def search_task(
    title: str = Query(..., description="Exact title to search for"),
    algo: str = Query("binary", description="Search algorithm: binary or linear"),
    db: Session = Depends(get_db)
):
    """Search for a task by exact title using specified algorithm."""
    # Build in-memory index from database
    tasks = db.query(Task).all()
    if not tasks:
        raise HTTPException(status_code=404, detail="No tasks found")
    
    index = [{"id": task.id, "title": task.title} for task in tasks]
    
    if algo == "binary":
        # Sort index by title using insertion_sort
        if index:
            insertion_sort(index, "title")
        # Search using binary_search
        pos = binary_search(index, title, "title")
    else:  # linear
        pos = linear_search(index, title, "title")
    
    if pos == -1:
        raise HTTPException(status_code=404, detail=f"Task with title '{title}' not found")
    
    # Get the full task
    task = db.query(Task).filter(Task.id == index[pos]["id"]).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return task

# ==================== AI QUICK-ADD ENDPOINT ====================

@app.post("/tasks/quick-add", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def quick_add_task(request: QuickAddRequest, db: Session = Depends(get_db)):
    """Quick add a task using natural language description."""
    # Verify project exists
    project = db.query(Project).filter(Project.id == request.project_id).first()
    if not project:
        raise HTTPException(status_code=422, detail="Project not found")
    
    # Parse the description
    parsed = parse_task_description(request.description)
    
    # Prepare task data
    task_data = {
        "title": parsed["title"],
        "priority": parsed["priority"],
        "due_date": parsed["due_date_hint"],
        "project_id": request.project_id,
        "status": "pending"
    }
    
    # Validate with Pydantic schema
    try:
        validated_task = TaskCreate(**task_data)
    except Exception as e:
        raise HTTPException(status_code=422, detail=str(e))
    
    # Create task
    db_task = Task(**task_data)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    
    return db_task

# ==================== ROOT ENDPOINT ====================

@app.get("/")
def root():
    return {
        "message": "Welcome to TaskFlow API",
        "version": "1.0.0",
        "endpoints": {
            "users": "/users",
            "projects": "/projects",
            "tasks": "/tasks",
            "stats": "/stats/projects",
            "search": "/tasks/search",
            "quick_add": "/tasks/quick-add"
        }
    }