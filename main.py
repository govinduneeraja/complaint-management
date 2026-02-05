from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, crud
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Complaint Management System")

# DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Register User
@app.post("/users/register")
def register(user: schemas.UserRegister, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already exists")
    return crud.create_user(db, user)

# Login User
@app.post("/users/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    db_user = crud.login_user(db, user.email, user.password)
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"message": "Login successful", "user_id": db_user.id}

# Create Complaint
@app.post("/complaints")
def create_complaint(complaint: schemas.ComplaintCreate, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == complaint.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return crud.create_complaint(db, complaint)

# Get complaints by user
@app.get("/complaints/user/{user_id}")
def get_user_complaints(user_id: int, db: Session = Depends(get_db)):
    return db.query(models.Complaint).filter(models.Complaint.user_id == user_id).all()

# Get all complaints (Admin)
@app.get("/complaints")
def get_all_complaints(db: Session = Depends(get_db)):
    return db.query(models.Complaint).all()

# Update complaint status (Admin)
@app.put("/complaints/{complaint_id}")
def update_status(complaint_id: int, status: schemas.ComplaintUpdate, db: Session = Depends(get_db)):
    complaint = db.query(models.Complaint).filter(models.Complaint.id == complaint_id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")

    complaint.status = status.status
    db.commit()
    return {"message": "Status updated successfully"}
