from datetime import datetime
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_current_active_user
from app.models.user import User
from app.schemas.project import CharacterCreate, CharacterResponse, CharacterUpdate
from app.api.v1.endpoints.projects.database import MOCK_PROJECTS, MOCK_CHARACTERS, resolve_project_status

router = APIRouter()

def get_project_or_404(project_id: int, user_id: int) -> dict:
    for p in MOCK_PROJECTS:
        if p["id"] == project_id:
            # 프로젝트 소유주 확인
            if p["owner_user_id"] != user_id:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="해당 프로젝트에 대한 접근 권한이 없습니다."
                )
            return p
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="해당 프로젝트를 찾을 수 없습니다."
    )

@router.get("/{project_id}/characters", response_model=List[CharacterResponse])
def get_project_characters(
    project_id: int,
    current_user: User = Depends(get_current_active_user)
):
    """
    특정 프로젝트에 등록된 캐릭터 목록을 조회합니다. (예시 데이터베이스/Mock)
    - 캐릭터 설정_default(목록 비어있음) 및 캐릭터 설정_enable 화면 연동
    """
    # 프로젝트 권한/존재 확인
    get_project_or_404(project_id, current_user.id)
    
    project_characters = [c for c in MOCK_CHARACTERS if c["project_id"] == project_id]
    return project_characters

@router.post("/{project_id}/characters", response_model=CharacterResponse, status_code=status.HTTP_201_CREATED)
def create_project_character(
    project_id: int,
    character_in: CharacterCreate,
    current_user: User = Depends(get_current_active_user)
):
    """
    프로젝트에 새로운 인물(캐릭터)을 추가합니다. (예시 데이터베이스/Mock)
    - 역할명, 나이대, 성별, 한 줄 설명, 키워드 태그 목록을 수신합니다.
    """
    # 프로젝트 존재 및 권한 확인
    p = get_project_or_404(project_id, current_user.id)
    
    new_id = len(MOCK_CHARACTERS) + 1
    new_char = {
        "id": new_id,
        "project_id": project_id,
        "name": character_in.name,
        "age_range": character_in.age_range,
        "gender": character_in.gender,
        "description": character_in.description,
        "keyword_tags": character_in.keyword_tags,
        "status": "recruiting",
        "created_at": datetime.now()
    }
    MOCK_CHARACTERS.append(new_char)
    
    # 프로젝트 인물 수 동적 업데이트
    resolve_project_status(p)
    return new_char

@router.put("/{project_id}/characters/{character_id}", response_model=CharacterResponse)
def update_project_character(
    project_id: int,
    character_id: int,
    character_in: CharacterUpdate,
    current_user: User = Depends(get_current_active_user)
):
    """
    등록된 인물(캐릭터)의 정보를 수정합니다. (예시 데이터베이스/Mock)
    """
    get_project_or_404(project_id, current_user.id)
    
    for c in MOCK_CHARACTERS:
        if c["id"] == character_id and c["project_id"] == project_id:
            if character_in.name is not None:
                c["name"] = character_in.name
            if character_in.age_range is not None:
                c["age_range"] = character_in.age_range
            if character_in.gender is not None:
                c["gender"] = character_in.gender
            if character_in.description is not None:
                c["description"] = character_in.description
            if character_in.keyword_tags is not None:
                c["keyword_tags"] = character_in.keyword_tags
            if character_in.status is not None:
                c["status"] = character_in.status
            return c
            
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="해당 캐릭터를 찾을 수 없습니다."
    )

@router.delete("/{project_id}/characters/{character_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project_character(
    project_id: int,
    character_id: int,
    current_user: User = Depends(get_current_active_user)
):
    """
    등록된 인물(캐릭터)을 삭제합니다. (예시 데이터베이스/Mock)
    """
    p = get_project_or_404(project_id, current_user.id)
    
    char_index = -1
    for idx, c in enumerate(MOCK_CHARACTERS):
        if c["id"] == character_id and c["project_id"] == project_id:
            char_index = idx
            break
            
    if char_index == -1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="해당 캐릭터를 찾을 수 없습니다."
        )
        
    MOCK_CHARACTERS.pop(char_index)
    
    # 프로젝트 인물 수 동적 업데이트
    resolve_project_status(p)
    return
