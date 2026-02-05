from sqlalchemy.orm import Session
import models, schemas

# User operations
def create_user(db: Session, user: schemas.UserRegister):
    db_user = models.User(
        name=user.name,
        email=user.email,
        password=user.password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def login_user(db: Session, email: str, password: str):
    return db.query(models.User).filter(
        models.User.email == email,
        models.User.password == password
    ).first()

# Complaint operations
def create_complaint(db: Session, complaint: schemas.ComplaintCreate):
    db_complaint = models.Complaint(
        user_id=complaint.user_id,
        title=complaint.title,
        description=complaint.description
    )
    db.add(db_complaint)
    db.commit()
    db.refresh(db_complaint)
    return db_complaint
