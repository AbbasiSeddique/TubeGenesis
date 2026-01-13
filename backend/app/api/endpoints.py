from fastapi import APIRouter
from app.worker import create_video_task
from pydantic import BaseModel

router = APIRouter()

class VideoRequest(BaseModel):
    topic: str

@router.post("/jobs")
def create_job(request: VideoRequest):
    task = create_video_task.delay(request.topic)
    return {"job_id": task.id, "status": "submitted"}

@router.get("/jobs/{job_id}")
def get_job_status(job_id: str):
    # In a real app, you'd check AsyncResult(job_id)
    # For now, we return a mock response or implement the check later
    return {"job_id": job_id, "status": "pending"}
