from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

try:
    from backend.database.init_db import Base
except ModuleNotFoundError:  # pragma: no cover - fallback for local runs
    from database.init_db import Base


class Prescription(Base):
    __tablename__ = 'prescriptions'

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    extracted_text = Column(String, nullable=False)
    normalized_name = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
