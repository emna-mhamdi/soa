from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
import uvicorn
import os

from database import get_db, init_db
from schemas import GradeCreate, GradeUpdate, GradeResponse, AverageResponse
from middleware.auth import verify_token
import crud

app = FastAPI(title="Grade Service", version="1.0.0")

@app.on_event("startup")
def startup():
    init_db()

@app.get("/health")
def health_check():
    return {"status": "UP", "service": "grade-service"}

@app.post("/api/grades", response_model=GradeResponse, dependencies=[Depends(verify_token)])
def create_grade(grade: GradeCreate, db: Session = Depends(get_db)):
    return crud.create_grade(db, grade)

@app.get("/api/grades", response_model=List[GradeResponse], dependencies=[Depends(verify_token)])
def get_grades(
    skip: int = 0,
    limit: int = 100,
    student_id: Optional[str] = None,
    course_id: Optional[str] = None,
    db: Session = Depends(get_db)
):
    return crud.get_grades(db, skip, limit, student_id, course_id)

@app.get("/api/grades/{grade_id}", response_model=GradeResponse, dependencies=[Depends(verify_token)])
def get_grade(grade_id: int, db: Session = Depends(get_db)):
    grade = crud.get_grade(db, grade_id)
    if not grade:
        raise HTTPException(status_code=404, detail="Grade not found")
    return grade

@app.put("/api/grades/{grade_id}", response_model=GradeResponse, dependencies=[Depends(verify_token)])
def update_grade(grade_id: int, grade_update: GradeUpdate, db: Session = Depends(get_db)):
    grade = crud.update_grade(db, grade_id, grade_update)
    if not grade:
        raise HTTPException(status_code=404, detail="Grade not found")
    return grade

@app.delete("/api/grades/{grade_id}", dependencies=[Depends(verify_token)])
def delete_grade(grade_id: int, db: Session = Depends(get_db)):
    if not crud.delete_grade(db, grade_id):
        raise HTTPException(status_code=404, detail="Grade not found")
    return {"message": "Grade deleted successfully"}

@app.get("/api/grades/average/{student_id}", response_model=AverageResponse, 
         dependencies=[Depends(verify_token)])
def get_student_average(
    student_id: str,
    course_id: Optional[str] = None,
    db: Session = Depends(get_db)
):
    return crud.calculate_average(db, student_id, course_id)

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8084))
    uvicorn.run(app, host="0.0.0.0", port=port)