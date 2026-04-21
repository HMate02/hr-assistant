from fastapi import APIRouter
from app.models.schemas import InputData
from app.services.matching_service import analyse_data

router = APIRouter()

@router.post("/analyse")
def analyse(data: InputData):
    return analyse_data(data)