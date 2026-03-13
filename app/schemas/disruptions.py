from pydantic import BaseModel
from typing import Optional

class DisruptionResponse(BaseModel):
    crisis_id: str
    headline: str
    impact_level: str
    status: str
    manual_profit: float
    ai_recovered_profit: float
    recovery_boost: float
    suggested_action: str