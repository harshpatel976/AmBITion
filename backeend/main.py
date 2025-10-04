from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import resumes, jobs, feedback, dashboard, builder

app = FastAPI(title="NextHire MongoDB Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(resumes.router)
app.include_router(jobs.router)
app.include_router(feedback.router)
app.include_router(dashboard.router)
app.include_router(builder.router)