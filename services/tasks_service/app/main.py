from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import time
import httpx
from .database import Base, engine, get_db
from . import models, schemas

app = FastAPI(title="Tasks Service")

@app.on_event("startup")
def on_startup():
    for i in range(10):
        try:
            Base.metadata.create_all(bind=engine)
            break
        except Exception as e:
            print(f"DB not ready, retry {i}: {e}")
            time.sleep(2)

@app.get("/health")
def health():
    return {"status": "ok", "service": "tasks"}

@app.post("/tasks", response_model=schemas.TaskOut)
async def create_task(payload: schemas.TaskCreate, db: Session = Depends(get_db)):
    # 1. Проверяем пользователя (межсервисное взаимодействие)
    async with httpx.AsyncClient() as client:
        try:
            # Обращаемся по имени контейнера (users_service)
            response = await client.get(f"http://users_service:8000/users/{payload.user_id}")
            if response.status_code == 404:
                raise HTTPException(status_code=400, detail="User does not exist")
        except httpx.RequestError:
            raise HTTPException(status_code=503, detail="Users service unavailable")

    # 2. Сохраняем в БД
    task = models.Task(title=payload.title, user_id=payload.user_id)
    db.add(task)
    db.commit()
    db.refresh(task)

    # 3. Отправляем уведомление (межсервисное взаимодействие)
    async with httpx.AsyncClient() as client:
        try:
            await client.post(
                "http://notification_service:8000/notify",
                json={"task_id": task.id, "message": f"Created task: {task.title}"}
            )
        except Exception as e:
            print(f"[tasks_service] Failed to send notification: {e}")

    return task

@app.get("/tasks/{task_id}", response_model=schemas.TaskOut)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task