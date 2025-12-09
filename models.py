from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Grade(Base):
    __tablename__ = "grades"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(String, nullable=False, index=True)
    course_id = Column(String, nullable=False, index=True)
    assignment_name = Column(String, nullable=False)
    grade_value = Column(Float, nullable=False)
    max_grade = Column(Float, default=100.0)
    weight = Column(Float, default=1.0)
    semester = Column(String)
    grade_date = Column(DateTime, default=datetime.utcnow)
    comments = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)