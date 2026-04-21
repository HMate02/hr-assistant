from pydantic import BaseModel

class InputData(BaseModel):
    resume: str
    job: str