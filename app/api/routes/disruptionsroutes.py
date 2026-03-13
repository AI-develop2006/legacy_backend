from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from app.agents.graph import healer_agent
from app.api.deps import get_current_user 
import sqlite3

router = APIRouter()

# Schema for incoming request from React
class DisruptionRequest(BaseModel):
    new_vendor_cost: float = 200.0
    logistics_choice: str = "hybrid"

@router.post("/run-diagnostic") # Aligned with React Dashboard call
async def run_diagnostic(
    request: DisruptionRequest, 
    current_user: dict = Depends(get_current_user)
):
    """
    Triggers the LangGraph Agent flow and returns insights to the Dashboard.
    """
    initial_state = {
        "user_input_new_cost": request.new_vendor_cost,
        "user_input_logistics": request.logistics_choice,
        "current_crisis": {},
        "penalty_credit": 0.0,
        "analysis_result": {},
        "status": "starting"
    }

    try:
        print(f"\n[SECURE ACCESS]: {current_user['username']} initiated scan.")
        
        # Run the full LangGraph (Sense -> Reason -> Calculate -> Act)
        final_state = healer_agent.invoke(initial_state)
        
        res = final_state.get("analysis_result", {})
        crisis = final_state.get("current_crisis", {})
        penalty = final_state.get("penalty_credit", 0.0)

        # Updated return keys to match your React 'CrisisCard' expectations
        return {
            "disruption_summary": crisis.get("headline", "Global Logistics Bottleneck"),
            "risk_level": "High",
            "impact_math": {
                "at_risk": res.get("manual_profit", 0.0),
                "delay_cost": 12000,
                "recovery": res.get("profit_recovery_boost", 0.0)
            },
            "recommendation": (
                f"AI identified a ${penalty} contract penalty. "
                f"Strategy: Split-Shipment executed in ERP by {current_user['username']}."
            ),
            "ai_recovered_profit": res.get("ai_profit", 0.0)
        }

    except Exception as e:
        print(f"Agent Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/inventory") # Added this for your Inventory Page
async def get_inventory(current_user: dict = Depends(get_current_user)):
    try:
        # Connect to your SQLite sidecar
        conn = sqlite3.connect("legacy_erp.db")
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM inventory")
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail="ERP Sync Failed")