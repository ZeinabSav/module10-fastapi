from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from database import Base, engine, get_db
from models.user import User
from models.calculation import Calculation

from schemas.user import UserCreate
from schemas.calculation import (
    CalculationCreate,
    CalculationRead,
    CalculationType
)

from security import (
    hash_password,
    verify_password,
    create_token
)

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "Module 10 API Running"}


@app.post("/users")
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    existing_email = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_email:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    new_user = User(
        username=user.email,
        email=user.email,
        password_hash=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    token = create_token(user.email)

    return {
        "message": "Registration successful",
        "token": token
    }


class LoginRequest(BaseModel):
    email: str
    password: str


@app.post("/users/login")
def login_user(
    login: LoginRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.email == login.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    if not verify_password(
        login.password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    token = create_token(user.email)

    return {
        "message": "Login successful",
        "token": token
    }


@app.post(
    "/calculations",
    response_model=CalculationRead
)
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

    elif calculation.type == CalculationType.DIVIDE:
        if calculation.b == 0:
            raise HTTPException(
                status_code=400,
                detail="Cannot divide by zero"
            )
        result = calculation.a / calculation.b

    elif calculation.type == CalculationType.POWER:
        result = calculation.a ** calculation.b

    elif calculation.type == CalculationType.MODULUS:
        if calculation.b == 0:
            raise HTTPException(
                status_code=400,
                detail="Cannot modulus by zero"
            )
        result = calculation.a % calculation.b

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
# BROWSE
@app.get(
    "/calculations",
    response_model=list[CalculationRead]
)
def get_calculations(
    db: Session = Depends(get_db)
):
    return db.query(Calculation).all()


# READ
@app.get(
    "/calculations/{calculation_id}",
    response_model=CalculationRead
)
def get_calculation(
    calculation_id: int,
    db: Session = Depends(get_db)
):
    calculation = db.query(Calculation).filter(
        Calculation.id == calculation_id
    ).first()

    if not calculation:
        raise HTTPException(
            status_code=404,
            detail="Calculation not found"
        )

    return calculation
@app.put(
    "/calculations/{calculation_id}",
    response_model=CalculationRead
)
def update_calculation(
    calculation_id: int,
    updated: CalculationCreate,
    db: Session = Depends(get_db)
):

    calculation = db.query(Calculation).filter(
        Calculation.id == calculation_id
    ).first()

    if not calculation:
        raise HTTPException(
            status_code=404,
            detail="Calculation not found"
        )

    if updated.type == CalculationType.ADD:
        result = updated.a + updated.b

    elif updated.type == CalculationType.SUB:
        result = updated.a - updated.b

    elif updated.type == CalculationType.MULTIPLY:
        result = updated.a * updated.b

    elif updated.type == CalculationType.DIVIDE:
        if updated.b == 0:
            raise HTTPException(
                status_code=400,
                detail="Cannot divide by zero"
            )
        result = updated.a / updated.b

    elif updated.type == CalculationType.POWER:
        result = updated.a ** updated.b

    elif updated.type == CalculationType.MODULUS:
        if updated.b == 0:
            raise HTTPException(
                status_code=400,
                detail="Cannot modulus by zero"
            )
        result = updated.a % updated.b

    calculation.a = updated.a
    calculation.b = updated.b
    calculation.type = updated.type
    calculation.result = result

    db.commit()
    db.refresh(calculation)

    return calculation



# DELETE
@app.delete("/calculations/{calculation_id}")
def delete_calculation(
    calculation_id: int,
    db: Session = Depends(get_db)
):
    calculation = db.query(Calculation).filter(
        Calculation.id == calculation_id
    ).first()

    if not calculation:
        raise HTTPException(
            status_code=404,
            detail="Calculation not found"
        )

    db.delete(calculation)
    db.commit()

    return {
        "message": "Calculation deleted"
    }


from pathlib import Path
from fastapi.responses import FileResponse

@app.get("/calculator")
def calculator_page():
    html_file = Path(__file__).resolve().parent / "calculator.html"
    return FileResponse(html_file, media_type="text/html")