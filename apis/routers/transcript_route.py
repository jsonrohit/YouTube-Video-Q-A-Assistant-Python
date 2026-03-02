from pydantic import BaseModel
from requests import Session
from fastapi import APIRouter, Depends, HTTPException
from apis.models.transcript_model import TranscriptModel
from apis.dependencies import get_db
from apis.schemas.transcript_schema import TranscriptSchema
from typing import List
from apis.repository.transcrpit_repo import TranscriptRepository
from fastapi import Body

class TranscriptRequest(BaseModel):
    video_id: str

class TranscriptQusAnsRequest(BaseModel):
    video_id: str
    prompt: str


router = APIRouter()

@router.get("/get-transcripts", response_model=List[TranscriptSchema])
def get_transcripts(db: Session = Depends(get_db)):
    transcript_repo = TranscriptRepository()
    transcripts = transcript_repo.get_transcripts(db)
    return [TranscriptSchema.from_orm(t) for t in transcripts]

@router.post("/fetch_and_save_video_transcripts", response_model=TranscriptSchema)
def get_payload(
    payload: TranscriptRequest,
    db: Session = Depends(get_db)
):
    transcript_repo = TranscriptRepository()
    result = transcript_repo.fetch_and_save_transcript(db, payload)
    # Always return a TranscriptSchema from ORM
    if isinstance(result, TranscriptModel):
        return TranscriptSchema.from_orm(result)
    raise HTTPException(status_code=500, detail="Unexpected response type from service layer.")


@router.post("/question_answer_on_transcripts")
def question_answer_on_transcripts(
    payload: TranscriptQusAnsRequest,
    db: Session = Depends(get_db)
):
    transcript_repo = TranscriptRepository()
    result = transcript_repo.question_answer_on_transcript(db, payload)
    return result