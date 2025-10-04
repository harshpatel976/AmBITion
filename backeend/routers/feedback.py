from fastapi import APIRouter
from pydantic import BaseModel
from database import db, serialize_doc

router = APIRouter(prefix="/feedback", tags=["feedback"])

class FeedbackReq(BaseModel):
    user: str
    message: str

@router.post("/")
async def submit_feedback(req: FeedbackReq):
    res = await db.feedback.insert_one(req.dict())
    return {"status": "ok", "id": str(res.inserted_id)}

@router.get("/")
async def get_feedback():
    feedbacks = await db.feedback.find().to_list(100)
    return [serialize_doc(f) for f in feedbacks]