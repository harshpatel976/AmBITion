from fastapi import APIRouter
from database import db, serialize_doc

router = APIRouter(prefix="/jobs", tags=["jobs"])

@router.get("/search")
async def search_jobs(q: str):
    # Demo: In reality, scraping or API call here
    jobs = [
        {"title": "Backend Developer", "company": "XYZ", "location": "Bangalore"},
        {"title": "ML Engineer", "company": "ABC", "location": "Remote"},
    ]
    await db.jobs.insert_many(jobs)
    return jobs

@router.get("/insights")
async def job_insights():
    count = await db.jobs.count_documents({})
    skills = ["Python", "Django", "React"]
    return {"total_jobs": count, "most_demanded": skills}