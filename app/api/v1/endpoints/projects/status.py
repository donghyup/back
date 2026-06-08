from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

from app.api.deps import get_current_active_user
from app.models.user import User
from app.schemas.project import ProjectResponse
from app.api.v1.endpoints.projects.database import MOCK_PROJECTS, resolve_project_status

router = APIRouter()

class ProjectStatusUpdate(BaseModel):
    status: str = Field(..., description="planning(기획중), recruiting(진행중), closed(완료됨) 중 하나")

@router.patch("/{project_id}/status", response_model=ProjectResponse)
def update_project_status(
    project_id: int,
    status_in: ProjectStatusUpdate,
    current_user: User = Depends(get_current_active_user)
):
    """
    프로젝트의 캐스팅 진행 상태를 변경합니다. (예시 데이터베이스/Mock)
    - 상태에 따라 캐스팅 진행률(%)도 자동으로 함께 조절됩니다.
      - planning (기획중) -> 0%
      - closed (완료됨) -> 100%
      - recruiting (진행중) -> 기존에 0%이거나 100%였다면 32%로 기본조정 (그 외엔 기존 유지)
    """
    # 권한 검증
    allowed_roles = ["감독/작가", "제작사/제작팀"]
    if current_user.role_type not in allowed_roles:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="프로젝트 상태 변경 권한이 없습니다. 감독 또는 제작사 계정으로만 수정이 가능합니다."
        )
        
    for p in MOCK_PROJECTS:
        if p["id"] == project_id:
            # 상태 변경에 맞춰 진행도 강제 세팅
            new_status = status_in.status
            if new_status == "planning":
                p["casting_progress_percent"] = 0
            elif new_status == "closed":
                p["casting_progress_percent"] = 100
            elif new_status == "recruiting":
                if p["casting_progress_percent"] in [0, 100]:
                    p["casting_progress_percent"] = 32  # 진행중 기본값으로 설정
                    
            resolve_project_status(p)
            return p
            
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="요청하신 프로젝트를 찾을 수 없습니다."
    )
