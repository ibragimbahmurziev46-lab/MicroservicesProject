from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Notification Service")

class Notification(BaseModel):
    task_id: int
    message: str

@app.get("/health")
def health():
    return {"status": "ok", "service": "notifications"}

@app.post("/notify")
def send_notification(payload: Notification):
    # Имитация отправки уведомления (вывод в консоль/Docker logs)
    print(f"\n[NOTIFICATION RECEIVED] Task ID: {payload.task_id} | {payload.message}\n")
    return {"status": "sent", "received_message": payload.message}