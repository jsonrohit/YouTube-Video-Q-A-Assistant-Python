from youtube_transcript_api import YouTubeTranscriptApi
import os
from fastapi import FastAPI, Form
from pydantic import BaseModel
from fastapi import HTTPException
# from apis.models.transcript_model import TranscriptModel
# from database.database_connection import DBConnection

app = FastAPI(title="YouTube Transcript API")

# # Pydantic model for request body
class TranscriptRequest(BaseModel):
    video_id: str


def fetch_and_save_transcript(video_id: str, output_dir: str = "logs"):
    print(f"\033[92mFetching transcript for video ID: {video_id}\033[0m")
    transcript = YouTubeTranscriptApi().fetch(video_id,['hi'])
        # print(f"\033[92mFetchingtranscript------: {transcript}\033[0m")
    os.makedirs(output_dir, exist_ok=True)
    filename = f"{output_dir}/transcript_{video_id}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        for entry in transcript:
            start = getattr(entry, 'start', None)
            text = getattr(entry, 'text', None)
            f.write(f"{start}: {text}\n")
    print(f"Transcript saved to {filename}")
    return filename



# @app.post("/fetch-transcript")
# def fetch_and_save_transcript_api(request: TranscriptRequest):
#     video_id = request.video_id
#     if not video_id or not isinstance(video_id, str):
#         raise HTTPException(status_code=400, detail="Invalid or missing video_id")
#     try:
#         # filename = fetch_and_save_transcript(video_id)
#         user = TranscriptModel(video_id=video_id, video_type='singal', transcript_text="filename")
#         db_gen = DBConnection.get_db()
#         db = next(db_gen)
#         db.add(user)
#         db.commit()
#         db.refresh(user)
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))
#     return {"message": "Transcript saved successfully file_path"}