from fastapi import APIRouter
from pydantic import BaseModel
from database import db, serialize_doc

router = APIRouter(prefix="/builder", tags=["builder"])

class ResumeReq(BaseModel):
    name: str
    email: str
    skills: list[str]
    template: str

@router.post("/")
async def build_resume(req: ResumeReq):
    doc = req.dict()
    res = await db.built_resumes.insert_one(doc)
    return {"status": "success", "id": str(res.inserted_id), "download_url": f"/files/{res.inserted_id}.pdf"}