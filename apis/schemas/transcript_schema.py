from pydantic import BaseModel

class TranscriptSchema(BaseModel):
    id: int
    video_id: str
    video_type: str = None
    transcript_text: str = None

    class Config:
        orm_mode = True
        from_attributes = True