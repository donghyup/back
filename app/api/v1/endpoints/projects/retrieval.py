from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_current_active_user
from app.models.user import User
from app.schemas.project import ProjectResponse, ProjectCardResponse
from app.api.v1.endpoints.projects.database import MOCK_PROJECTS, resolve_project_status

router = APIRouter()

@router.get("/", response_model=List[ProjectCardResponse])
def get_projects(
    status_filter: Optional[str] = None,
    current_user: User = Depends(get_current_active_user)
):
    """
    프로젝트 목록을 조회합니다. (예시 데이터베이스/Mock)
    - status_filter: 전체(None/all), 진행중(recruiting), 기획중(planning), 완료됨(closed)
    """
    # 모든 프로젝트의 상태를 진행도에 맞춰 동적으로 계산
    for p in MOCK_PROJECTS:
        resolve_project_status(p)
        
    if not status_filter or status_filter == "all":
        return MOCK_PROJECTS
    
    filtered = [p for p in MOCK_PROJECTS if p["status"] == status_filter]
    return filtered

@router.get("/{project_id}", response_model=ProjectResponse)
def get_project(
    project_id: int,
    current_user: User = Depends(get_current_active_user)
):
    """
    프로젝트 ID로 특정 프로젝트 상세 정보를 조회합니다. (예시 데이터베이스/Mock)
    """
    for p in MOCK_PROJECTS:
        if p["id"] == project_id:
            resolve_project_status(p)
            return p
            
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="요청하신 프로젝트를 찾을 수 없습니다."
    )
