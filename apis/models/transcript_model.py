from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from apis.database import Base

class TranscriptModel(Base):
    __tablename__ = "transcripts"
    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(String(255), unique=True, index=True, nullable=False)
    video_type = Column(String(50), nullable=True)
    transcript_text = Column(String, nullable=True)