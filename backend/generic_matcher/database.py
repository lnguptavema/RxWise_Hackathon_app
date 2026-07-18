import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

try:
    from backend.database.init_db import Base
except ModuleNotFoundError:  # pragma: no cover - fallback for local runs
    from database.init_db import Base

DB_PATH = os.getenv('RXWISE_DB_PATH', 'rxwise.db')
DB_PATH = os.path.abspath(DB_PATH)
ENGINE = create_engine(f'sqlite:///{DB_PATH}', connect_args={'check_same_thread': False})
SessionLocal = sessionmaker(bind=ENGINE, autoflush=False, autocommit=False)


def init_database() -> None:
    try:
        Base.metadata.create_all(bind=ENGINE)
    except Exception:
        # The database may already contain the tables from an earlier run.
        pass
