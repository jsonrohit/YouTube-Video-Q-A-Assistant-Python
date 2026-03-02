from fastapi import Depends
from langchain_openai import ChatOpenAI
from youtube_transcript_api import YouTubeTranscriptApi
from apis.models.transcript_model import TranscriptModel
from src.models.openai_model import OpenAIModel
from src.services.fetch_transcript import TranscriptRequest
from apis.dependencies import get_db
from requests import Session
from fastapi import HTTPException
import json

def get_transcripts_service(db):
    return db.query(TranscriptModel).all()

def fetch_and_save_transcript_service(request, db):
    video_id = request.video_id
    if not video_id or not isinstance(video_id, str):
        raise HTTPException(status_code=400, detail="Invalid or missing video_id")
    try:
        transcript = YouTubeTranscriptApi().fetch(video_id, ['hi'])
        # Convert each FetchedTranscript object to dict if needed
        transcript_dicts = [t if isinstance(t, dict) else t.__dict__ for t in transcript]
        user = TranscriptModel(video_id=video_id, video_type='singal', transcript_text=json.dumps(transcript_dicts))
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
def question_answer_on_transcript_service(request, db):
    video_id = request.video_id
    prompt = request.prompt
    question = prompt
    data = db.query(TranscriptModel).filter_by(video_id=video_id).first()
    if not data:
        raise HTTPException(status_code=404, detail="Transcript not found")
    context = data.transcript_text
    response = OpenAIModel(context, question)
    return {"response": response, 'status':200}