from fastapi import APIRouter
from database import db

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

@router.get("/metrics")
async def metrics():
    resumes = await db.resumes.count_documents({})
    feedbacks = await db.feedback.count_documents({})
    jobs = await db.jobs.count_documents({})
    return {
        "resumesAnalyzed": resumes,
        "feedbackCount": feedbacks,
        "jobsScraped": jobs,
    }