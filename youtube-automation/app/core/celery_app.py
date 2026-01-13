from celery import Celery
from app.core.config import settings

celery_app = Celery("worker", broker=settings.CELERY_BROKER_URL, backend=settings.CELERY_RESULT_BACKEND)

celery_app.conf.task_routes = {
    "app.worker.research_task": "main-queue",
    "app.worker.script_task": "main-queue",
    "app.worker.voice_task": "media-queue",
    "app.worker.video_task": "media-queue",
}

celery_app.conf.update(task_track_started=True)
