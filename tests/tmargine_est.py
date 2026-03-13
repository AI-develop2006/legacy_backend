from backend_ai.app.services.margin_service import margin_service

# Using our Smartphone Example Data
result = margin_service.calculate_recovery_margin(
    revenue_per_unit=800,
    original_cost=150,
    new_vendor_cost=210,
    logistics_type="hybrid",
    penalty_credit=30.0  # Found by our RAG from the PDF!
)

print(f"--- Profit Comparison ---")
print(f"Manual Decision Profit: ${result['manual_profit']}")
print(f"AI Decision Profit:     ${result['ai_profit']}")
print(f"Total Recovery Boost:   ${result['profit_recovery_boost']}")