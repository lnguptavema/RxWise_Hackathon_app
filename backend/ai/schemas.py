from pydantic import BaseModel, Field


class PrescriptionExtraction(BaseModel):
    medicine_name: str = Field(default="")
    dosage: str = Field(default="")
    frequency: str = Field(default="")
    duration: str = Field(default="")
    notes: str = Field(default="")
