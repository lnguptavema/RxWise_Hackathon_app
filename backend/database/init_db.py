from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base

DATABASE_URL = 'sqlite:///./rxwise.db'
engine = create_engine(DATABASE_URL, connect_args={'check_same_thread': False})
Base = declarative_base()


def init_db() -> None:
    from backend.models.prescription import Prescription
    Base.metadata.create_all(bind=engine)
