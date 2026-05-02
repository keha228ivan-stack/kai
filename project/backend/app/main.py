from datetime import timedelta

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from . import auth, models, schemas
from .database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Unified HR API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def seed_demo_data():
    db = next(get_db())
    try:
        if not db.query(models.User).filter(models.User.username == "manager").first():
            db.add(models.User(username="manager", hashed_password=auth.get_password_hash("manager123"), role="manager"))
            db.add(models.User(username="employee", hashed_password=auth.get_password_hash("employee123"), role="employee"))
            db.add(models.User(username="executive", hashed_password=auth.get_password_hash("executive123"), role="executive"))
            db.commit()
    finally:
        db.close()


@app.post("/auth/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = auth.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    access_token = auth.create_access_token(
        data={"sub": user.username, "role": user.role},
        expires_delta=timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/employees", response_model=list[schemas.EmployeeOut])
def list_employees(db: Session = Depends(get_db), user=Depends(auth.get_current_user)):
    return db.query(models.Employee).all()


@app.post("/employees", response_model=schemas.EmployeeOut)
def create_employee(
    payload: schemas.EmployeeCreate,
    db: Session = Depends(get_db),
    user=Depends(auth.require_roles("manager", "executive")),
):
    employee = models.Employee(**payload.model_dump())
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee


@app.get("/courses", response_model=list[schemas.CourseOut])
def list_courses(db: Session = Depends(get_db), user=Depends(auth.get_current_user)):
    return db.query(models.Course).all()


@app.post("/courses", response_model=schemas.CourseOut)
def create_course(
    payload: schemas.CourseCreate,
    db: Session = Depends(get_db),
    user=Depends(auth.require_roles("manager")),
):
    course = models.Course(**payload.model_dump())
    db.add(course)
    db.commit()
    db.refresh(course)
    return course


@app.get("/reports", response_model=list[schemas.ReportOut])
def list_reports(db: Session = Depends(get_db), user=Depends(auth.require_roles("manager", "executive"))):
    return db.query(models.Report).all()


@app.get("/dashboard", response_model=schemas.DashboardStats)
def dashboard(db: Session = Depends(get_db), user=Depends(auth.require_roles("executive"))):
    employees = db.query(models.Employee).all()
    departments = sorted(list({e.department for e in employees}))
    return schemas.DashboardStats(
        total_employees=len(employees),
        total_courses=db.query(models.Course).count(),
        total_reports=db.query(models.Report).count(),
        departments=departments,
    )
