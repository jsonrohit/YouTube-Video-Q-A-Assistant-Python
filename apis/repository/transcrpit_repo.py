
from pydantic import BaseModel
from apis.models.transcript_model import TranscriptModel
from apis.services.transcrpit_service import get_transcripts_service, fetch_and_save_transcript_service, question_answer_on_transcript_service
from sqlalchemy.orm import Session

class TranscriptRepository:
    
    def get_transcripts(self, db: Session):
        return get_transcripts_service(db)
    
    def fetch_and_save_transcript(self, db: Session, request):
        return fetch_and_save_transcript_service(request, db)
    
    def question_answer_on_transcript(self, db: Session, request):
        return question_answer_on_transcript_service(request, db)