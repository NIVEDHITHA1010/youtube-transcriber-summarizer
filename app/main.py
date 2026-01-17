"""
YouTube Transcriber & Summarizer - Main entry point
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import logging
from app.config import settings
from app.services.transcriber import YouTubeTranscriber

logging.basicConfig(level=getattr(logging, settings.log_level))
logger = logging.getLogger(__name__)

app = FastAPI(
    title="YouTube Transcriber & Summarizer",
    description="Automated YouTube transcription and summarization",
    version="0.1.0"
)

transcriber = YouTubeTranscriber()

class TranscriptionRequest(BaseModel):
    url: str
    language: str = "en"
    generate_summary: bool = True

class TranscriptionResponse(BaseModel):
    video_id: str
    title: str
    transcript: str
    summary: dict
    topics: list
    processing_time_ms: float

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.post("/api/v1/transcribe", response_model=TranscriptionResponse)
async def transcribe(request: TranscriptionRequest):
    """Transcribe YouTube video"""
    try:
        result = transcriber.transcribe(
            url=request.url,
            language=request.language,
            generate_summary=request.generate_summary
        )
        return result
    except Exception as e:
        logger.error(f"Transcription failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/videos/{video_id}/transcript")
async def get_transcript(video_id: str):
    """Get transcript by video ID"""
    try:
        result = transcriber.get_transcript(video_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.get("/api/v1/search")
async def search(q: str, limit: int = 10):
    """Search transcripts"""
    try:
        results = transcriber.search(q, limit)
        return {"results": results}
    except Exception as e:
        logger.error(f"Search failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
