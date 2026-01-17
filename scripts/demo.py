#!/usr/bin/env python3
"""
Demo: YouTube Transcriber
Example: Transcribe and summarize YouTube videos
"""

import asyncio
from app.services.transcriber import YouTubeTranscriber
from app.config import settings

async def main():
    print("🎬 YouTube Transcriber Demo")
    print("=" * 50)
    
    try:
        transcriber = YouTubeTranscriber()
        print("✅ Transcriber initialized")
        
        # Example video (replace with actual video ID)
        video_id = "dQw4w9WgXcQ"  # Example ID
        
        print(f"\n📹 Processing video: {video_id}")
        
        # Transcribe
        transcript = transcriber.transcribe(video_id)
        print(f"✅ Transcription length: {len(transcript)} chars")
        print(f"📝 Preview: {transcript[:200]}...")
        
        # Summarize
        summary = transcriber.summarize(transcript)
        print(f"\n📊 Summary: {summary[:300]}...")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Tip: Ensure YouTube video is accessible")

if __name__ == "__main__":
    asyncio.run(main())
