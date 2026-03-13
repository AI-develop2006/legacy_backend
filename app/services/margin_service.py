from typing import Optional

class MarginService:
    """
    The Financial Engine of the Healer Project.
    Calculates the 'Recovered Profit' by accounting for hidden 
    contractual credits and logistics optimization.
    """

    def calculate_split_shipment(self, total_units: int, air_percent: float = 0.20):
        """
        Calculates the cost of splitting shipment to save production.
        This handles the 'Partial Air' strategy to avoid factory shutdown.
        """
        # --- FIXED INDENTATION START ---
        air_units = total_units * air_percent
        sea_units = total_units * (1 - air_percent)
        
        # Air is 3x more expensive ($15.0) but keeps line moving
        # Sea is cheaper ($3.0) for bulk replenishment
        air_freight_cost = air_units * 15.0  
        sea_freight_cost = sea_units * 3.0
        
        total_freight = air_freight_cost + sea_freight_cost
        
        return {
            "strategy": "Split-Shipment (Air/Sea)",
            "air_units": round(air_units, 0),
            "sea_units": round(sea_units, 0),
            "total_freight_cost": round(total_freight, 2),
            "production_status": "MAINTAINED (No Shutdown)"
        }
        # --- FIXED INDENTATION END ---

    def calculate_recovery_margin(
        self,
        revenue_per_unit: float,
        original_cost: float,
        new_vendor_cost: float,
        logistics_type: str,  # 'air' or 'hybrid'
        penalty_credit: float = 0.0,
        total_units: int = 1000 # Default unit count for bulk calc
    ) -> dict:
        
        print("\n[NOTIFICATION]: Starting Profit Recovery Calculation...")
        
        # 1. Standard Logistics Rates
        logistics_rates = {
            "air": 40.0,    # Panic Air Freight
            "hybrid": 25.0  # AI-Optimized Sea + Air
        }
        
        shipping_cost = logistics_rates.get(logistics_type, 40.0)

        # 2. Human/Manual Calculation (Panic Mode)
        # Managers usually pick 'air' and forget about the PDF penalty credits
        manual_total_cost = new_vendor_cost + logistics_rates["air"]
        manual_profit = revenue_per_unit - manual_total_cost

        # 3. AI Calculation (Optimization Mode)
        # Uses cheaper logistics + factors in the extracted Penalty Credit via RAG
        ai_total_cost = new_vendor_cost + shipping_cost - penalty_credit
        ai_profit = revenue_per_unit - ai_total_cost

        # 4. Result Comparison
        recovery_boost = ai_profit - manual_profit
        
        # 5. Integrate Split-Shipment Comparison
        # This provides the 'Alternative' solution you proposed
        split_data = self.calculate_split_shipment(total_units)

        print(f"[SUCCESS]: AI Profit (${round(ai_profit, 2)}) vs Manual Profit (${round(manual_profit, 2)})")
        
        return {
            "revenue": revenue_per_unit,
            "manual_profit": round(manual_profit, 2),
            "ai_profit": round(ai_profit, 2),
            "profit_recovery_boost": round(recovery_boost, 2),
            "split_strategy_alternative": split_data,
            "status": "Success" if ai_profit > 0 else "Critical Loss Warning",
            "logic_applied": f"Applied {logistics_type} logistics and ${penalty_credit} penalty credit found via RAG."
        }

# Instantiate the service so other files can import 'margin_service'
margin_service = MarginService()