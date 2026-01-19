from fastapi import APIRouter, Depends
from .schemas import JobCreate
from .database import AsyncSessionLocal
from .models import Job
from app.auth.dependencies import get_current_user
from app.permissions.roles import recruiter_only

router = APIRouter(prefix="/jobs", tags=["Jobs"])

@router.post("/")
async def create_job(
    job: JobCreate,
    current_user = Depends(get_current_user)
):
    recruiter_only(current_user)

    async with AsyncSessionLocal() as session:
        new_job = Job(
            title=job.title,
            description=job.description,
            company=job.company,
            recruiter_id=current_user.id
        )
        session.add(new_job)
        await session.commit()

    return {"message": "Job created successfully"}
