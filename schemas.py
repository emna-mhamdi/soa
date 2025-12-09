from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class GradeBase(BaseModel):
    student_id: str
    course_id: str
    assignment_name: str
    grade_value: float = Field(ge=0)
    max_grade: float = Field(default=100.0, gt=0)
    weight: float = Field(default=1.0, ge=0)
    semester: Optional[str] = None
    comments: Optional[str] = None

class GradeCreate(GradeBase):
    pass

class GradeUpdate(BaseModel):
    grade_value: Optional[float] = None
    comments: Optional[str] = None

class GradeResponse(GradeBase):
    id: int
    grade_date: datetime
    created_at: datetime
    
    class Config:
        from_attributes = True

class AverageResponse(BaseModel):
    student_id: str
    course_id: Optional[str] = None
    average: float
    total_grades: int