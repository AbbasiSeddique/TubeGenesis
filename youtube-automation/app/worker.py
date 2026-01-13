from app.core.celery_app import celery_app
from app.services.factory import AgentFactory
from app.models.agents import (
    ResearchRequest, ScriptRequest, VoiceRequest, 
    VideoRequest, SubtitlesRequest
)
import logging
import os

# Setup Logging
logger = logging.getLogger(__name__)

@celery_app.task(bind=True)
@celery_app.task(bind=True)
def research_task(self, topic: str, job_id: str = None):
    logger.info(f"Starting research on: {topic} for Job: {job_id}")
    service = AgentFactory.get_research_service()
    result = service.research(ResearchRequest(topic=topic))
    return {**result.model_dump(), "job_id": job_id}

@celery_app.task(bind=True)
def script_task(self, research_data: dict):
    logger.info("Starting script generation")
    service = AgentFactory.get_script_service()
    # Pydantic allows passing dicts to models if keys match
    result = service.generate_script(ScriptRequest(
        title=research_data['title'],
        key_points=research_data['key_points']
    ))
    return {**research_data, "script": result.model_dump()}

@celery_app.task(bind=True)
def voice_task(self, pipeline_data: dict):
    logger.info("Starting voice generation")
    service = AgentFactory.get_voice_service()
    result = service.generate_voice(VoiceRequest(
        script_content=pipeline_data['script']['script_content']
    ))
    return {**pipeline_data, "voice": result.model_dump()}

@celery_app.task(bind=True)
def video_task(self, pipeline_data: dict):
    logger.info("Starting video generation")
    service = AgentFactory.get_video_service()
    result = service.generate_video(VideoRequest(
        script_content=pipeline_data['script']['script_content'],
        audio_url=pipeline_data['voice']['audio_url']
    ))
    return {**pipeline_data, "video": result.model_dump()}

@celery_app.task(bind=True)
@celery_app.task(bind=True)
def subtitles_task(self, pipeline_data: dict):
    logger.info("Starting subtitles generation")
    service = AgentFactory.get_subtitles_service()
    result = service.generate_subtitles(SubtitlesRequest(
        video_url=pipeline_data['video']['video_url']
    ))
    
    # OUTPUT: Save to local disk
    job_id = pipeline_data.get('job_id') or "unknown_job"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = f"{output_dir}/{job_id}.mp4"
    
    # In a real scenario, we would download the video from the URL.
    # For mock, we'll just create a dummy file or copy a placeholder.
    with open(output_path, "w") as f:
        f.write(f"Mock Video Content for Job {job_id}. Video URL: {result.video_with_subs_url}")

    logger.info(f"Saved final video to {output_path}")

    return {**pipeline_data, "subtitles": result.model_dump(), "output_path": output_path}
