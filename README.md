# Job Portal Backend
This project is a backend service for a job portal application.  
It handles user authentication, job creation and job applications using REST APIs.

The goal of this project was to build a clean backend architecture with proper authentication, authorization, and database design.

## What this project does
- Allows users to sign up and log in
- Uses JWT tokens for authentication
- Supports two user roles:
  - Recruiter
  - Candidate
- Recruiters can create job postings
- Candidates can apply for jobs
- Provides interactive API documentation using Swagger

## Tech stack
- Python
- FastAPI
- SQLAlchemy (async)
- SQLite (for development)
- JWT for authentication
- uv for dependency management
