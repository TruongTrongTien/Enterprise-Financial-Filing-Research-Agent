from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db.session import get_session
from app.services.seed import seed_sample_filings

router = APIRouter(prefix="/admin", tags=["admin"])


class SeedSampleFilingsResponse(BaseModel):
    inserted: list[str]
    skipped: list[str]


@router.post("/seed/sample-filings", response_model=SeedSampleFilingsResponse)
def post_seed_sample_filings(
    session: Session = Depends(get_session),
) -> SeedSampleFilingsResponse:
    result = seed_sample_filings(session)
    session.commit()
    return SeedSampleFilingsResponse(inserted=result.inserted, skipped=result.skipped)
