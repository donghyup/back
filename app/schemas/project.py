from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field

# Shared properties
class ProjectBase(BaseModel):
    title: str = Field(..., description="작품 제목", min_length=1)
    genre: str = Field(..., description="장르 (드라마, 영화, ott, 광고, 로맨스 등 또는 직접 입력)")
    platform: str = Field(..., description="플랫폼 (유튜브, 넷플릭스 등 또는 직접 입력)")
    logline: Optional[str] = Field(None, description="로그라인")
    synopsis: Optional[str] = Field(None, description="시놉시스")

# Properties to receive via API on creation
class ProjectCreate(ProjectBase):
    pass

# Properties to receive via API on update
class ProjectUpdate(BaseModel):
    title: Optional[str] = Field(None, description="작품 제목")
    genre: Optional[str] = Field(None, description="장르")
    platform: Optional[str] = Field(None, description="플랫폼")
    logline: Optional[str] = Field(None, description="로그라인")
    synopsis: Optional[str] = Field(None, description="시놉시스")
    status: Optional[str] = Field(None, description="모집 상태 (recruiting, closed)")

# Properties to return via API
class ProjectResponse(ProjectBase):
    id: int
    owner_user_id: int
    status: str
    total_character_count: Optional[int] = 0
    casting_progress_percent: Optional[int] = 0
    poster_image_url: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

# Dropdown options response schema
class DropdownOptionsResponse(BaseModel):
    genres: List[str]
    platforms: List[str]

# Project card response schema for UI list
class ProjectCardResponse(BaseModel):
    id: int
    title: str
    genre: str
    platform: str
    status: str
    total_character_count: int
    casting_progress_percent: int
    poster_image_url: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True

# Character schemas
class CharacterBase(BaseModel):
    name: str = Field(..., description="역할명", min_length=1)
    age_range: str = Field(..., description="나이대")
    gender: str = Field(..., description="성별")
    description: Optional[str] = Field(None, description="한 줄 설명 (핵심 특징)")
    keyword_tags: List[str] = Field(default_factory=list, description="키워드 태그 리스트")

class CharacterCreate(CharacterBase):
    pass

class CharacterUpdate(BaseModel):
    name: Optional[str] = Field(None, description="역할명")
    age_range: Optional[str] = Field(None, description="나이대")
    gender: Optional[str] = Field(None, description="성별")
    description: Optional[str] = Field(None, description="한 줄 설명 (핵심 특징)")
    keyword_tags: Optional[List[str]] = Field(None, description="키워드 태그 리스트")
    status: Optional[str] = Field(None, description="모집 상태")

class CharacterResponse(CharacterBase):
    id: int
    project_id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

