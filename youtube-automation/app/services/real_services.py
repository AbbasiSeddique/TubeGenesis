import os
import requests
import google.generativeai as genai
from gtts import gTTS
from moviepy.editor import VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip
from app.models.agents import (
    ResearchRequest, ResearchResult,
    ScriptRequest, ScriptResult,
    VoiceRequest, VoiceResult,
    VideoRequest, VideoResult,
    SubtitlesRequest, SubtitlesResult
)
from app.services.base import ResearchService, ScriptService, VoiceService, VideoService, SubtitlesService
from app.core.config import settings
import uuid

# --- 1. Research Service (Gemini) ---
class RealResearchService(ResearchService):
    def research(self, request: ResearchRequest) -> ResearchResult:
        genai.configure(api_key=settings.GOOGLE_API_KEY)
        model = genai.GenerativeModel('gemini-pro')
        
        prompt = f"Research the following topic to create a viral YouTube Short: '{request.topic}'. Provide a catchy Title, a 1-sentence Summary, and 3-5 Key Points that are interesting."
        response = model.generate_content(prompt)
        text = response.text
        
        # Simple parsing (Improve this with JSON mode if available or robust parsing)
        # For simplicity, we just put the whole text in summary if parsing fails
        return ResearchResult(
            title=f"Viral Video: {request.topic}",
            summary=text[:500],
            key_points=[text] # Simplify mapping for now
        )

# --- 2. Script Service (Gemini) ---
class RealScriptService(ScriptService):
    def generate_script(self, request: ScriptRequest) -> ScriptResult:
        genai.configure(api_key=settings.GOOGLE_API_KEY)
        model = genai.GenerativeModel('gemini-pro')
        
        prompt = f"Write a 30-45 second engaging YouTube Shorts script based on this data: {request.key_points}. The script should be continuous text suitable for reading aloud. Do not include scene directions, just the spoken words."
        response = model.generate_content(prompt)
        
        return ScriptResult(
            script_content=response.text.replace("*", "").strip()
        )

# --- 3. Voice Service (gTTS - Free) ---
class RealVoiceService(VoiceService):
    def generate_voice(self, request: VoiceRequest) -> VoiceResult:
        # Generate audio file
        tts = gTTS(text=request.script_content, lang='en')
        filename = f"{uuid.uuid4()}.mp3"
        output_dir = "/output/temp"
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, filename)
        tts.save(path)
        
        # Get duration using MoviePy (or eyed3 if lightweight preferred, but moviepy is already here)
        clip = AudioFileClip(path)
        duration = clip.duration
        clip.close()
        
        return VoiceResult(
            audio_url=path, # Local path for now
            duration_seconds=duration
        )

# --- 4. Video Service (Pexels - Stock) ---
class RealVideoService(VideoService):
    def generate_video(self, request: VideoRequest) -> VideoResult:
        # 1. Search Pexels
        query = "nature" # Default fallback
        # Try to extract keywords from script? For now, simple.
        headers = {"Authorization": settings.PEXELS_API_KEY}
        url = f"https://api.pexels.com/videos/search?query={query}&per_page=1&orientation=portrait"
        
        response = requests.get(url, headers=headers)
        if response.status_code == 200 and response.json()['videos']:
            video_url = response.json()['videos'][0]['video_files'][0]['link']
            
            # Download the video
            filename = f"{uuid.uuid4()}.mp4"
            output_dir = "/output/temp"
            os.makedirs(output_dir, exist_ok=True)
            local_path = os.path.join(output_dir, filename)
            
            with requests.get(video_url, stream=True) as r:
                r.raise_for_status()
                with open(local_path, 'wb') as f:
                    for chunk in r.iter_content(chunk_size=8192):
                        f.write(chunk)
            
            # 2. Combine Audio and Video using MoviePy
            # Load Video
            video_clip = VideoFileClip(local_path)
            # Load Audio
            audio_path = request.audio_url # It's a local path from VoiceService
            audio_clip = AudioFileClip(audio_path)
            
            # Loop video if shorter than audio
            if video_clip.duration < audio_clip.duration:
               video_clip = video_clip.loop(duration=audio_clip.duration)
            else:
               video_clip = video_clip.subclip(0, audio_clip.duration)
            
            final_clip = video_clip.set_audio(audio_clip)
            
            output_filename = f"final_{uuid.uuid4()}.mp4"
            final_path = os.path.join(output_dir, output_filename)
            final_clip.write_videofile(final_path, codec="libx264", audio_codec="aac")
            
            return VideoResult(video_url=final_path)
        else:
             # Fallback if no API key or no results
             return VideoResult(video_url="http://mock-storage/error_no_video.mp4")

# --- 5. Subtitles Service (Simple Overlay) ---
class RealSubtitlesService(SubtitlesService):
    def generate_subtitles(self, request: SubtitlesRequest) -> SubtitlesResult:
        # Since we don't have word-timestamps from gTTS, we won't burn fancy subtitles.
        # We will just return the video as is, or maybe add a "Title" overlay effectively.
        # For this "Simple App" request, returning the video is the critical part.
        
        return SubtitlesResult(
            video_with_subs_url=request.video_url,
            srt_content=""
        )
