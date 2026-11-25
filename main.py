from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import Base, engine, get_db

from models.user import User
from models.calculation import Calculation

from schemas.user import UserCreate, UserRead
from schemas.calculation import (
    CalculationCreate,
    CalculationRead,
    CalculationType
)

from security import hash_password

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "Module 10 API Running"}


@app.post("/users", response_model=UserRead)
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    new_user = User(
        username=user.username,
        email=user.email,
        password_hash=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@app.post("/calculations", response_model=CalculationRead)
def create_calculation(
    calculation: CalculationCreate,
    db: Session = Depends(get_db)
):
    if calculation.type == CalculationType.ADD:
        result = calculation.a + calculation.b

    elif calculation.type == CalculationType.SUB:
        result = calculation.a - calculation.b

    elif calculation.type == CalculationType.MULTIPLY:
        result = calculation.a * calculation.b

    else:
        result = calculation.a / calculation.b

    new_calculation = Calculation(
        a=calculation.a,
        b=calculation.b,
        type=calculation.type,
        result=result
    )

    db.add(new_calculation)
    db.commit()
    db.refresh(new_calculation)

    return new_calculation


@app.get("/calculations", response_model=list[CalculationRead])
def get_calculations(
    db: Session = Depends(get_db)
):
    return db.query(Calculation).all()


@app.get(
    "/calculations/{calculation_id}",
    response_model=CalculationRead
)
def get_calculation(
    calculation_id: int,
    db: Session = Depends(get_db)
):
    return db.query(Calculation).filter(
        Calculation.id == calculation_id
    ).first()


@app.delete("/calculations/{calculation_id}")
def delete_calculation(
    calculation_id: int,
    db: Session = Depends(get_db)
):
    calculation = db.query(Calculation).filter(
        Calculation.id == calculation_id
    ).first()

    if calculation:
        db.delete(calculation)
        db.commit()

    return {"message": "Calculation deleted"}