import sqlite3
import os

class LegacyERPClient:
    def __init__(self, db_path: str = "legacy_erp.db"):
        self.db_path = db_path
        self._bootstrap_db()

    def _bootstrap_db(self):
        """Initializes tables for Inventory, POs, and Secure Users."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 1. Inventory Table
        cursor.execute('''CREATE TABLE IF NOT EXISTS inventory 
                          (item_id TEXT PRIMARY KEY, 
                           stock_level INTEGER, 
                           original_cost REAL, 
                           revenue_per_unit REAL)''')
        
        # 2. Purchase Orders Table (Now with logistics_type)
        cursor.execute('''CREATE TABLE IF NOT EXISTS purchase_orders 
                          (po_id INTEGER PRIMARY KEY AUTOINCREMENT, 
                           item_id TEXT, 
                           vendor TEXT, 
                           amount REAL, 
                           logistics_type TEXT,
                           status TEXT)''')
        
        # 3. Users Table (for Signup/Signin)
        # 3. Users Table (Modified to include Email)
        cursor.execute('''CREATE TABLE IF NOT EXISTS users 
                  (username TEXT PRIMARY KEY, 
                   email TEXT, 
                   hashed_password TEXT)''')
        
        # Seed initial data
        cursor.execute("""
            INSERT OR IGNORE INTO inventory VALUES 
            ('SMARTPHONE_DISPLAY', 500, 150.0, 800.0)
        """)
        
        conn.commit()
        conn.close()
        print("[NOTIFICATION]: ERP Sidecar Database Initialized and Seeded.")

    def get_product_basics(self, item_id: str):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT original_cost, revenue_per_unit FROM inventory WHERE item_id = ?", (item_id,))
        row = cursor.fetchone()
        conn.close()
        return {"original_cost": row[0], "revenue_per_unit": row[1]} if row else None

    def create_purchase_order(self, item_id: str, vendor: str, amount: float, logistics: str = "standard"):
        """Creates a single PO."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO purchase_orders (item_id, vendor, amount, logistics_type, status) VALUES (?, ?, ?, ?, ?)",
            (item_id, vendor, amount, logistics, "APPROVED_BY_AI")
        )
        po_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return po_id

    # --- NEW: YOUR SPLIT SHIPMENT IDEA ---
    def create_split_purchase_orders(self, item_id: str, air_vendor: str, air_units: int, sea_vendor: str, sea_units: int):
        """
        Executes the 'Healer' Split Strategy by logging two distinct POs.
        One for immediate air relief, one for bulk sea replenishment.
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 1. Log the Air PO (Urgent)
        cursor.execute(
            "INSERT INTO purchase_orders (item_id, vendor, amount, logistics_type, status) VALUES (?, ?, ?, ?, ?)",
            (item_id, air_vendor, air_units, "AIR_URGENT", "LINE_SAVER")
        )
        air_id = cursor.lastrowid
        
        # 2. Log the Sea PO (Bulk)
        cursor.execute(
            "INSERT INTO purchase_orders (item_id, vendor, amount, logistics_type, status) VALUES (?, ?, ?, ?, ?)",
            (item_id, sea_vendor, sea_units, "SEA_BULK", "REPLENISHMENT")
        )
        sea_id = cursor.lastrowid
        
        conn.commit()
        conn.close()
        print(f"[SUCCESS]: Split POs Created: Air #{air_id} ({air_units} units) & Sea #{sea_id} ({sea_units} units)")
        return {"air_po": air_id, "sea_po": sea_id}

# Global instance
erp_client = LegacyERPClient()