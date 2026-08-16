from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime

class UserBase(BaseModel):
    email: str
    name: str

class UserCreate(UserBase):
    pass

class UserResponse(UserBase):
    id: int
    
    class Config:
        from_attributes = True

class ProjectBase(BaseModel):
    name: str
    description: Optional[str] = None

class ProjectCreate(ProjectBase):
    owner_id: int

class ProjectResponse(ProjectBase):
    id: int
    owner_id: int
    
    class Config:
        from_attributes = True

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    priority: str = "medium"
    due_date: Optional[str] = None
    status: Optional[str] = "pending"

class TaskCreate(TaskBase):
    project_id: int
    
    @validator('title')
    def validate_title(cls, v):
        trimmed = v.strip()
        if not trimmed:
            raise ValueError('Title cannot be empty or whitespace only')
        return trimmed
    
    @validator('priority')
    def validate_priority(cls, v):
        if v not in ['low', 'medium', 'high']:
            raise ValueError('Priority must be one of: low, medium, high')
        return v

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[str] = None
    due_date: Optional[str] = None
    status: Optional[str] = None
    
    @validator('title')
    def validate_title(cls, v):
        if v is not None:
            trimmed = v.strip()
            if not trimmed:
                raise ValueError('Title cannot be empty or whitespace only')
            return trimmed
        return v
    
    @validator('priority')
    def validate_priority(cls, v):
        if v is not None and v not in ['low', 'medium', 'high']:
            raise ValueError('Priority must be one of: low, medium, high')
        return v

class TaskResponse(TaskBase):
    id: int
    project_id: int
    
    class Config:
        from_attributes = True

class QuickAddRequest(BaseModel):
    description: str
    project_id: int

class QuickAddResponse(TaskResponse):
    pass

class ProjectStats(BaseModel):
    project_id: int
    project_name: str
    total_tasks: int
    pending_tasks: int
    in_progress_tasks: int
    completed_tasks: int
    priority_breakdown: Dict[str, int]

class SearchIndexItem(BaseModel):
    id: int
    title: str