from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
import spacy, PyPDF2
from database import db, serialize_doc

router = APIRouter(prefix="/resumes", tags=["resumes"])
nlp = spacy.load("en_core_web_sm")

class AnalyzeReq(BaseModel):
    text: str
    targetRole: str | None = None

@router.post("/parse")
async def parse_resume(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(400, "Only PDFs supported for now")
    reader = PyPDF2.PdfReader(file.file)
    text = "".join([page.extract_text() or "" for page in reader.pages])
    return {"text": text}

@router.post("/analyze")
async def analyze_resume(req: AnalyzeReq):
    keywords_required = ["Python", "SQL", "Machine Learning", "Django"]
    present = [k for k in keywords_required if k.lower() in req.text.lower()]
    missing = [k for k in keywords_required if k.lower() not in req.text.lower()]

    doc = {
        "text": req.text,
        "atsScore": 75,
        "keywordsFound": present,
        "keywordGaps": missing,
        "targetRole": req.targetRole or "General"
    }
    res = await db.resumes.insert_one(doc)
    return serialize_doc(doc)