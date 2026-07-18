from sqlalchemy import Column, Integer, String, Float

try:
    from backend.database.init_db import Base
except ModuleNotFoundError:  # pragma: no cover - fallback for local runs
    from database.init_db import Base


class MedicineRecord(Base):
    __tablename__ = 'medicines'

    id = Column(Integer, primary_key=True, index=True)
    brand_name = Column(String, nullable=False, index=True)
    generic_name = Column(String, nullable=False, index=True)
    active_ingredient = Column(String, nullable=False)
    strength = Column(String, nullable=False)
    dosage_form = Column(String, nullable=False)
    estimated_brand_price = Column(Float, nullable=False)
    estimated_generic_price = Column(Float, nullable=False)
    manufacturer = Column(String, nullable=False)
    therapeutic_class = Column(String, nullable=False)
    description = Column(String, nullable=False)
