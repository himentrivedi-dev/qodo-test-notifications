from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Notifications Service", version="1.0.0")
EVENTS = []

class NotificationRequest(BaseModel):
    customer_id: str
    event: str
    reference: str

@app.get("/health")
def health():
    return {"service": "notifications", "status": "ok"}

@app.post("/notifications")
def publish(payload: NotificationRequest):
    event = {"customer_id": payload.customer_id, "event": payload.event, "reference": payload.reference}
    EVENTS.append(event)
    return {"accepted": True, "event_id": len(EVENTS)}

@app.get("/notifications")
def list_notifications():
    return {"items": EVENTS}
