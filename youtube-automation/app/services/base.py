from abc import ABC, abstractmethod
from app.models.agents import (
    ResearchRequest, ResearchResult,
    ScriptRequest, ScriptResult,
    VoiceRequest, VoiceResult,
    VideoRequest, VideoResult,
    SubtitlesRequest, SubtitlesResult
)

class ResearchService(ABC):
    @abstractmethod
    def research(self, request: ResearchRequest) -> ResearchResult:
        pass

class ScriptService(ABC):
    @abstractmethod
    def generate_script(self, request: ScriptRequest) -> ScriptResult:
        pass

class VoiceService(ABC):
    @abstractmethod
    def generate_voice(self, request: VoiceRequest) -> VoiceResult:
        pass

class VideoService(ABC):
    @abstractmethod
    def generate_video(self, request: VideoRequest) -> VideoResult:
        pass

class SubtitlesService(ABC):
    @abstractmethod
    def generate_subtitles(self, request: SubtitlesRequest) -> SubtitlesResult:
        pass
