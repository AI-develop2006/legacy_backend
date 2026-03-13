from app.infrastructure.erp.legacy_db_client import erp_client



def act_erp_node(state: dict):

    print("\n[AGENT NODE]: Executing Action in ERP...")

    

    # We take the AI's suggested action and "commit" it

    # In a real scenario, this happens after a human clicks 'Approve'

    res = state["analysis_result"]

    

    po_id = erp_client.create_purchase_order(

        item_id="SMARTPHONE_DISPLAY",

        vendor="Vietnam_Backup_Alt",

        amount=res["ai_profit"]

    )

    

    return {"erp_confirmation": f"PO #{po_id} Logged", "status": "executed"}