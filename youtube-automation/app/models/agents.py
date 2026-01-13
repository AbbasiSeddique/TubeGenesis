from pydantic import BaseModel
from typing import List, Optional
from enum import Enum
from datetime import datetime

class AgentStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"

class ResearchRequest(BaseModel):
    topic: str

class ResearchResult(BaseModel):
    title: str
    summary: str
    key_points: List[str]
    status: AgentStatus = AgentStatus.COMPLETED

class ScriptRequest(BaseModel):
    title: str
    key_points: List[str]

class ScriptResult(BaseModel):
    script_content: str
    status: AgentStatus = AgentStatus.COMPLETED

class VoiceRequest(BaseModel):
    script_content: str
    voice_id: str = "default_voice"

class VoiceResult(BaseModel):
    audio_url: str
    duration_seconds: float
    status: AgentStatus = AgentStatus.COMPLETED

class VideoRequest(BaseModel):
    script_content: str
    audio_url: str

class VideoResult(BaseModel):
    video_url: str
    status: AgentStatus = AgentStatus.COMPLETED

class SubtitlesRequest(BaseModel):
    video_url: str

class SubtitlesResult(BaseModel):
    video_with_subs_url: str
    srt_content: str
    status: AgentStatus = AgentStatus.COMPLETED

class PipelineStatus(BaseModel):
    job_id: str
    status: AgentStatus
    current_step: Optional[str] = None
    research: Optional[ResearchResult] = None
    script: Optional[ScriptResult] = None
    voice: Optional[VoiceResult] = None
    video: Optional[VideoResult] = None
    subtitles: Optional[SubtitlesResult] = None
    created_at: datetime = datetime.utcnow()
