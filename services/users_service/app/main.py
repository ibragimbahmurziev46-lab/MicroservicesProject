from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import time
from .database import Base, engine, get_db
from . import models, schemas

app = FastAPI(title="Users Service")

@app.on_event("startup")
def on_startup():
    # Ждем, пока база данных запустится
    for i in range(10):
        try:
            Base.metadata.create_all(bind=engine)
            break
        except Exception as e:
            print(f"DB not ready, retry {i}: {e}")
            time.sleep(2)

@app.get("/health")
def health():
    return {"status": "ok", "service": "users"}

@app.post("/users", response_model=schemas.UserOut)
def create_user(payload: schemas.UserCreate, db: Session = Depends(get_db)):
    user = models.User(name=payload.name)
    db.add(user)
    db.commit()
    db.refresh(user)
    print(f"[users_service] created user: {user.name}")
    return user

@app.get("/users/{user_id}", response_model=schemas.UserOut)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user