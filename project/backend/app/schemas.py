from datetime import datetime
from typing import List

from pydantic import BaseModel


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None


class UserBase(BaseModel):
    username: str
    role: str


class UserCreate(UserBase):
    password: str


class UserOut(UserBase):
    id: int
    is_active: bool

    class Config:
        from_attributes = True


class EmployeeBase(BaseModel):
    name: str
    department: str
    position: str


class EmployeeCreate(EmployeeBase):
    manager_id: int | None = None


class EmployeeOut(EmployeeBase):
    id: int
    manager_id: int | None

    class Config:
        from_attributes = True


class CourseBase(BaseModel):
    name: str
    duration: str
    description: str = ""


class CourseCreate(CourseBase):
    pass


class CourseOut(CourseBase):
    id: int

    class Config:
        from_attributes = True


class ReportOut(BaseModel):
    id: int
    title: str
    content: str
    created_at: datetime
    created_by: int

    class Config:
        from_attributes = True


class DashboardStats(BaseModel):
    total_employees: int
    total_courses: int
    total_reports: int
    departments: List[str]
