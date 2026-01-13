from app.core.config import settings
from app.models.agents import (
    ResearchRequest, ResearchResult,
    ScriptRequest, ScriptResult,
    VoiceRequest, VoiceResult,
    VideoRequest, VideoResult,
    SubtitlesRequest, SubtitlesResult
)
from app.services.base import ResearchService, ScriptService, VoiceService, VideoService, SubtitlesService
from app.services.real_services import (
    RealResearchService, RealScriptService, 
    RealVoiceService, RealVideoService, RealSubtitlesService
)
import time

# --- Mock Implementations ---

class MockResearchService(ResearchService):
    def research(self, request: ResearchRequest) -> ResearchResult:
        time.sleep(2) # Simulate work
        return ResearchResult(
            title=f"The Future of {request.topic}",
            summary=f"A deep dive into {request.topic} and its impact.",
            key_points=["Innovation 1", "Market Trend 2", "Risk Factor 3"]
        )

class MockScriptService(ScriptService):
    def generate_script(self, request: ScriptRequest) -> ScriptResult:
        time.sleep(2)
        return ScriptResult(
            script_content=f"Intro: Welcome to the video about {request.title}. Top 3 points: {', '.join(request.key_points)}."
        )

# --- Factory ---



class MockVoiceService(VoiceService):
    def generate_voice(self, request: VoiceRequest) -> VoiceResult:
        time.sleep(1)
        return VoiceResult(
            audio_url="http://mock-storage/audio.mp3",
            duration_seconds=120.5
        )

class MockVideoService(VideoService):
    def generate_video(self, request: VideoRequest) -> VideoResult:
        time.sleep(3)
        return VideoResult(video_url="http://mock-storage/video.mp4")

class MockSubtitlesService(SubtitlesService):
    def generate_subtitles(self, request: SubtitlesRequest) -> SubtitlesResult:
        time.sleep(1)
        return SubtitlesResult(
            video_with_subs_url="http://mock-storage/video_subs.mp4",
            srt_content="1\n00:00:01,000 --> 00:00:04,000\nHello World"
        )

class AgentFactory:
    @staticmethod
    def get_research_service() -> ResearchService:
        if settings.USE_MOCK:
            return MockResearchService()
        return RealResearchService()

    @staticmethod
    def get_script_service() -> ScriptService:
        if settings.USE_MOCK:
            return MockScriptService()
        return RealScriptService()

    @staticmethod
    def get_voice_service() -> VoiceService:
        if settings.USE_MOCK:
            return MockVoiceService()
        return RealVoiceService()

    @staticmethod
    def get_video_service() -> VideoService:
        if settings.USE_MOCK:
            return MockVideoService()
        return RealVideoService()

    @staticmethod
    def get_subtitles_service() -> SubtitlesService:
        if settings.USE_MOCK:
            return MockSubtitlesService()
        return RealSubtitlesService()

