from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.deps import get_db

router = APIRouter()

@router.get("/")
async def get_profiles(db: AsyncSession = Depends(get_db)):
    return {"message": "Get profiles"}

@router.get("/recent-views")
async def get_recent_views():
    """
    최근 본 배우 목록을 반환합니다. (예시 데이터베이스/Mock)
    """
    return [
        {
            "id": 1,
            "name": "김제수",
            "age_range": "60대",
            "gender": "남성",
            "profile_image_url": "https://example.com/profiles/actor_1.jpg"
        },
        {
            "id": 2,
            "name": "김혜수",
            "age_range": "60대",
            "gender": "여성",
            "profile_image_url": "https://example.com/profiles/actor_2.jpg"
        },
        {
            "id": 3,
            "name": "김혜수",
            "age_range": "60대",
            "gender": "여성",
            "profile_image_url": "https://example.com/profiles/actor_2.jpg"
        },
        {
            "id": 4,
            "name": "김제수",
            "age_range": "60대",
            "gender": "남성",
            "profile_image_url": "https://example.com/profiles/actor_1.jpg"
        }
    ]

@router.get("/{slug}")
async def get_public_portfolio(slug: str, db: AsyncSession = Depends(get_db)):
    return {"message": f"Public portfolio for {slug}"}
