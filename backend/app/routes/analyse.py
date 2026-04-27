from fastapi import APIRouter, HTTPException
from app.models.schemas import InputData
from app.services.matching_service import analyse_data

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