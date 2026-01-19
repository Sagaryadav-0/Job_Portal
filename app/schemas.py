from pydantic import BaseModel, EmailStr

# ---------- USER SCHEMAS ----------
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: str  # recruiter / candidate


class UserLogin(BaseModel):
    email: EmailStr
    password: str


# ---------- JOB SCHEMAS ----------
class JobCreate(BaseModel):
    title: str
    description: str
    company: str


class JobResponse(JobCreate):
    id: int