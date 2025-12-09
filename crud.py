from sqlalchemy.orm import Session
from sqlalchemy import func
from models import Grade
from schemas import GradeCreate, GradeUpdate
from typing import List, Optional

def create_grade(db: Session, grade: GradeCreate) -> Grade:
    db_grade = Grade(**grade.model_dump())
    db.add(db_grade)
    db.commit()
    db.refresh(db_grade)
    return db_grade

def get_grade(db: Session, grade_id: int) -> Optional[Grade]:
    return db.query(Grade).filter(Grade.id == grade_id).first()

def get_grades(db: Session, skip: int = 0, limit: int = 100,
               student_id: Optional[str] = None,
               course_id: Optional[str] = None) -> List[Grade]:
    query = db.query(Grade)
    if student_id:
        query = query.filter(Grade.student_id == student_id)
    if course_id:
        query = query.filter(Grade.course_id == course_id)
    return query.offset(skip).limit(limit).all()

def update_grade(db: Session, grade_id: int, grade_update: GradeUpdate) -> Optional[Grade]:
    db_grade = get_grade(db, grade_id)
    if db_grade:
        for key, value in grade_update.model_dump(exclude_unset=True).items():
            setattr(db_grade, key, value)
        db.commit()
        db.refresh(db_grade)
    return db_grade

def delete_grade(db: Session, grade_id: int) -> bool:
    db_grade = get_grade(db, grade_id)
    if db_grade:
        db.delete(db_grade)
        db.commit()
        return True
    return False

def calculate_average(db: Session, student_id: str, 
                     course_id: Optional[str] = None) -> dict:
    query = db.query(
        func.avg(Grade.grade_value * Grade.weight / Grade.max_grade * 100).label('average'),
        func.count(Grade.id).label('count')
    ).filter(Grade.student_id == student_id)
    
    if course_id:
        query = query.filter(Grade.course_id == course_id)
    
    result = query.first()
    return {
        "student_id": student_id,
        "course_id": course_id,
        "average": round(result.average or 0, 2),
        "total_grades": result.count or 0
    }