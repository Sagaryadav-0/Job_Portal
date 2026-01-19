from fastapi import APIRouter, Depends
from app.auth.dependencies import get_current_user
from app.permissions.roles import candidate_only
from .database import AsyncSessionLocal
from .models import Application

router = APIRouter(prefix="/applications", tags=["Applications"])

@router.post("/{job_id}")
async def apply_job(
    job_id: int,
    current_user = Depends(get_current_user)
):
    candidate_only(current_user)

    async with AsyncSessionLocal() as session:
        application = Application(
            user_id=current_user.id,
            job_id=job_id
        )
        session.add(application)
        await session.commit()

    return {"message": "Applied successfully"}
