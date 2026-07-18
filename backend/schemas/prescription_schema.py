from pydantic import BaseModel


class PrescriptionCreate(BaseModel):
    filename: str
    extracted_text: str
    normalized_name: str
