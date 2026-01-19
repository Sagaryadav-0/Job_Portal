from fastapi import FastAPI
from .jobs import router as jobs_router
from .users import router as auth_router
from .applications import router as applications_router

app = FastAPI(title="Job Portal")

app.include_router(auth_router)
app.include_router(jobs_router)
app.include_router(applications_router)
