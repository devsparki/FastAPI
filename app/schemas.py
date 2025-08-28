from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional, List
from .models import RoleEnum, IssueStatus

# Users
class UserCreate(BaseModel):
    email: EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def strong_password(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters")
        return v

class UserOut(BaseModel):
    id: int
    email: EmailStr
    role: RoleEnum

    class Config:
        from_attributes = True

# Auth
class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class TokenRefreshIn(BaseModel):
    refresh_token: str

class LoginIn(BaseModel):
    email: EmailStr
    password: str

# Projects
class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None

class ProjectOut(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

    class Config:
        from_attributes = True

# Issues
class IssueCreate(BaseModel):
    title: str
    description: Optional[str] = None
    project_id: int
    assignee_id: Optional[int] = None

class IssueUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[IssueStatus] = None
    assignee_id: Optional[int] = None

class IssueOut(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    status: IssueStatus
    project_id: int
    reporter_id: int
    assignee_id: Optional[int] = None

    class Config:
        from_attributes = True
