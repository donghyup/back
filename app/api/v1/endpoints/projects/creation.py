from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_current_active_user
from app.models.user import User
from app.schemas.project import ProjectCreate, ProjectResponse
from app.api.v1.endpoints.projects.database import MOCK_PROJECTS

router = APIRouter()

@router.post("/", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
def create_project(
    *,
    project_in: ProjectCreate,
    current_user: User = Depends(get_current_active_user)
):
    """
    감독/제작자 역할을 기준으로 새로운 프로젝트를 생성합니다. (예시 데이터베이스/Mock)
    - 권한 제한: "감독/작가" 또는 "제작사/제작팀" 역할만 생성 가능합니다.
    """
    # 권한 검증
    allowed_roles = ["감독/작가", "제작사/제작팀"]
    if current_user.role_type not in allowed_roles:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="프로젝트 생성 권한이 없습니다. 감독 또는 제작사 계정으로만 생성이 가능합니다."
        )
    
    new_id = len(MOCK_PROJECTS) + 1
    new_project = {
        "id": new_id,
        "owner_user_id": current_user.id,
        "title": project_in.title,
        "genre": project_in.genre,
        "platform": project_in.platform,
        "logline": project_in.logline,
        "synopsis": project_in.synopsis,
        "status": "planning",  # 초기 상태는 기획중(planning)으로 시작
        "total_character_count": 0,
        "casting_progress_percent": 0,
        "poster_image_url": None,
        "created_at": datetime.now(),
        "updated_at": None
    }
    MOCK_PROJECTS.append(new_project)
    return new_project
