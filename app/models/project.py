from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.db.base import Base

class Project(Base):
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True, index=True)
    owner_user_id = Column(Integer, index=True, nullable=False) # 감독/제작자
    
    title = Column(String, nullable=False)
    genre = Column(String, nullable=True)
    platform = Column(String, nullable=True) # 플랫폼 (유튜브, 넷플릭스 등)
    logline = Column(String, nullable=True) # 로그라인
    synopsis = Column(String, nullable=True)
    status = Column(String, default="recruiting") # recruiting, closed
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class Character(Base):
    __tablename__ = "characters"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, index=True, nullable=False)
    
    name = Column(String, nullable=False)
    age_range = Column(String, nullable=True)
    gender = Column(String, nullable=True)
    description = Column(String, nullable=True) # 한 줄 설명 (핵심 특징)
    keyword_tags = Column(String, nullable=True) # 키워드 태그 (예: 차분함,유머러스)
    appearance_keywords = Column(String, nullable=True)
    personality = Column(String, nullable=True)
    story = Column(String, nullable=True)
    special_skills = Column(String, nullable=True)
    status = Column(String, default="recruiting")
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
