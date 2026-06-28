from fastapi import APIRouter

from app.schemas.comparisons import RiskComparisonRequest, RiskComparisonResponse

router = APIRouter(tags=["comparisons"])


@router.post("/comparisons/risk-factors", response_model=RiskComparisonResponse)
def compare_risk_factors_endpoint(request: RiskComparisonRequest) -> RiskComparisonResponse:
    return RiskComparisonResponse(
        themes=[],
        limitations=[
            f"Comparison retrieval for ticker {request.ticker.upper()} is not connected to the database in this task."
        ],
    )
