from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import HTTPException

from database import engine, Base, get_db
from models import Intern
from schemas import InternCreate

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post("/interns", status_code=201)
def create_intern(
    intern: InternCreate,
    db: Session = Depends(get_db)
):

    new_intern = Intern(
        name=intern.name,
        email=intern.email,
        department=intern.department
    )

    db.add(new_intern)
    db.commit()
    db.refresh(new_intern)

    return new_intern


@app.get("/interns")
def get_interns(db: Session = Depends(get_db)):

    interns = db.scalars(select(Intern)).all()
    return interns



@app.get("/interns/{intern_id}")
def get_intern(
    intern_id: int,
    db: Session = Depends(get_db)
):

    intern = db.get(Intern, intern_id)

    if intern is None:
        raise HTTPException(
            status_code=404,
            detail="Intern not found"
        )

    return intern



@app.put("/interns/{intern_id}")
def update_intern(
    intern_id : int,
    updated_data : InternCreate,
    db: Session = Depends(get_db)
):

    intern = db.get(Intern, intern_id)

    if intern is None:
        raise HTTPException(
            status_code=404,
            detail="Intern not found"
        )
    intern.name = updated_data.name
    intern.email = updated_data.email
    intern.department = updated_data.department

    db.commit()
    db.refresh(intern)

    return intern


@app.delete("/interns/{intern_id}")
def delete_intern(
    intern_id: int,
    db: Session = Depends(get_db)
):

    intern = db.get(Intern, intern_id)

    if intern is None:
        raise HTTPException(
            status_code=404,
            detail="Intern not found"
        )

    db.delete(intern)
    db.commit()

    return {"message": "Intern deleted successfully"}