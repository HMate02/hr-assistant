from fastapi import APIRouter, HTTPException
from app.models.schemas import InputData
from app.services.matching_service import analyse_data

router = APIRouter()

from fastapi import APIRouter, HTTPException, UploadFile, File
from app.models.schemas import InputData
from app.services.matching_service import analyse_data
from app.utils.pdf_reader import extract_text_from_pdf

router = APIRouter()

@router.post("/analyse")
def analyse(data: InputData):
    try:
        result = analyse_data(data.resume, data.job)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal error occurred during analysis.")
    
@router.post("/extract_pdf")
async def extract_pdf(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files can be uploaded.")
    
    try:
        contents = await file.read()
        text = extract_text_from_pdf(contents)

        return {"text" : text}
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error loading PDF")