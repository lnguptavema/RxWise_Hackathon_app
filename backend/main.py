import logging
import os
import sys

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

BACKEND_ROOT = os.path.dirname(os.path.abspath(__file__))
if BACKEND_ROOT not in sys.path:
    sys.path.insert(0, BACKEND_ROOT)

try:
    from backend.routers import analysis
except ModuleNotFoundError:  # pragma: no cover - fallback for local runs
    from routers import analysis

logging.basicConfig(level=logging.INFO)

app = FastAPI(title='RxWise AI API', version='1.0.0')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(analysis.router, prefix='/api')

@app.get('/health')
def health_check():
    return {'status': 'ok'}
