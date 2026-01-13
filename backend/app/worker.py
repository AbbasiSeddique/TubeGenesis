from celery import Celery
from app.core.config import settings

celery_app = Celery(
    "worker",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL
)

celery_app.conf.task_routes = {
    "app.worker.create_video_task": "main-queue",
}

@celery_app.task(name="create_video_task")
def create_video_task(topic: str):
    # This is a placeholder for the actual logic
    if settings.USE_MOCK:
        return {"status": "completed", "video_url": "http://mock.url/video.mp4", "mock": True}
    
    return {"status": "processing", "topic": topic}
