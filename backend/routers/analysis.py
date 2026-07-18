from fastapi import APIRouter, Depends, File, HTTPException, UploadFile

try:
    from backend.services.analysis_service import AnalysisService, analysis_service
except ModuleNotFoundError:  # pragma: no cover - fallback for local runs
    from services.analysis_service import AnalysisService, analysis_service

router = APIRouter(tags=['analysis'])


def get_analysis_service() -> AnalysisService:
    return analysis_service


@router.post('/analyze')
async def analyze(
    file: UploadFile = File(...),
    service: AnalysisService = Depends(get_analysis_service),
):
    try:
        return await service.analyze_prescription(file)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
