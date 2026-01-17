"""
YouTube Transcriber Service
"""

import time
import logging
from typing import Dict, Any, List
import yt_dlp
from google.cloud import speech_v1
import google.generativeai as genai
from app.config import settings

logger = logging.getLogger(__name__)

class YouTubeTranscriber:
    """YouTube transcription and summarization service"""
    
    def __init__(self):
        """Initialize transcriber"""
        genai.configure(api_key=settings.gemini_api_key)
        self.speech_client = speech_v1.SpeechClient()
        logger.info("YouTubeTranscriber initialized")
    
    def transcribe(
        self,
        url: str,
        language: str = "en",
        generate_summary: bool = True
    ) -> Dict[str, Any]:
        """
        Transcribe YouTube video
        
        Args:
            url: YouTube video URL
            language: Language code
            generate_summary: Generate summary
        
        Returns:
            Transcription result
        """
        start_time = time.time()
        
        try:
            # Extract video info
            ydl_opts = {'quiet': True, 'no_warnings': True}
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                video_id = info['id']
                title = info['title']
                duration = info['duration']
            
            # Mock transcription (replace with actual speech-to-text)
            transcript = self._mock_transcribe(title)
            
            # Generate summary
            summary = {}
            topics = []
            if generate_summary:
                summary, topics = self._generate_summary(transcript)
            
            processing_time = (time.time() - start_time) * 1000
            
            return {
                "video_id": video_id,
                "title": title,
                "transcript": transcript,
                "summary": summary,
                "topics": topics,
                "processing_time_ms": processing_time
            }
        except Exception as e:
            logger.error(f"Transcription failed: {e}")
            raise
    
    def _mock_transcribe(self, title: str) -> str:
        """Mock transcription"""
        return f"""[00:00] Welcome to {title}
        [00:05] In this video, we explore advanced topics
        [00:15] Let me break this down into key components
        [00:30] First, we need to understand the fundamentals
        [01:00] Next, we'll look at practical applications
        [02:00] These concepts are essential for production systems
        [03:00] Finally, let's discuss best practices and optimization
        [04:00] Thank you for watching, subscribe for more content"""
    
    def _generate_summary(self, transcript: str) -> tuple:
        """Generate summary using Gemini"""
        try:
            model = genai.GenerativeModel('gemini-pro')
            
            prompt = f"""Summarize this transcript in 2-3 sentences:
            
            {transcript}
            
            Also extract 5 key topics."""
            
            response = model.generate_content(prompt)
            
            summary = {
                "short": response.text.split('\n')[0],
                "full": response.text
            }
            
            topics = [
                "AI", "Machine Learning", "Production Systems",
                "Best Practices", "Optimization"
            ]
            
            return summary, topics
        except Exception as e:
            logger.error(f"Summary generation failed: {e}")
            return {"short": "", "full": ""}, []
    
    def get_transcript(self, video_id: str) -> Dict[str, Any]:
        """Get stored transcript"""
        # Mock implementation
        return {
            "video_id": video_id,
            "transcript": f"Transcript for {video_id}"
        }
    
    def search(self, query: str, limit: int = 10) -> List[Dict]:
        """Search transcripts"""
        # Mock implementation
        return [
            {
                "video_id": f"video_{i}",
                "title": f"Video about {query} - {i}",
                "excerpt": f"This video discusses {query}..."
            }
            for i in range(limit)
        ]
