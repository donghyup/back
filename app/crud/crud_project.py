from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.project import Project
from app.schemas.project import ProjectCreate

async def create_project(db: AsyncSession, obj_in: ProjectCreate, owner_user_id: int) -> Project:
    db_obj = Project(
        owner_user_id=owner_user_id,
        title=obj_in.title,
        genre=obj_in.genre,
        platform=obj_in.platform,
        logline=obj_in.logline,
        synopsis=obj_in.synopsis,
        status="recruiting"
    )
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

async def get_project_by_id(db: AsyncSession, project_id: int) -> Optional[Project]:
    result = await db.execute(select(Project).where(Project.id == project_id))
    return result.scalars().first()

async def get_projects_by_owner(db: AsyncSession, owner_user_id: int) -> List[Project]:
    result = await db.execute(select(Project).where(Project.owner_user_id == owner_user_id))
    return list(result.scalars().all())
