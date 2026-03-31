"""
core/prices.py
Admin price management logic for MatConCal.
"""

from db.database import Database


class PriceManager:
    def __init__(self):
        self.db = Database()

    # ------------------------------------------------------------------
    # READ
    # ------------------------------------------------------------------

    def get_all_materials(self) -> list[dict]:
        return self.db.get_all_materials()

    def get_material_by_name(self, name: str) -> dict | None:
        for m in self.db.get_all_materials():
            if m["name"].lower() == name.lower():
                return m
        return None

    def get_price_history(self, material_id: int | None = None) -> list[dict]:
        return self.db.get_price_history(material_id)

    # ------------------------------------------------------------------
    # UPDATE
    # ------------------------------------------------------------------

    def update_price(self, material_id: int, new_price: float, changed_by: str) -> dict:
        if new_price < 0:
            return {"success": False, "message": "Price cannot be negative.", "old_price": None}

        target = next((m for m in self.db.get_all_materials() if m["id"] == material_id), None)
        if target is None:
            return {"success": False, "message": f"Material ID {material_id} not found.", "old_price": None}

        old_price = target["unit_price"]
        try:
            self.db.update_material_price(
                material_id=material_id,
                new_price=new_price,
                old_price=old_price,
                changed_by=changed_by,
            )
            return {
                "success":   True,
                "message":   f"{target['name']}: {old_price} -> {new_price} ZMW/{target['unit']}",
                "old_price": old_price,
            }
        except Exception as e:
            return {"success": False, "message": str(e), "old_price": old_price}

    def bulk_update_prices(self, updates: list[dict], changed_by: str) -> list[dict]:
        results = []
        for item in updates:
            r = self.update_price(item["material_id"], item["new_price"], changed_by)
            r["material_id"] = item["material_id"]
            results.append(r)
        return results

    # ------------------------------------------------------------------
    # SUMMARY
    # ------------------------------------------------------------------

    def price_summary(self) -> dict:
        materials = self.db.get_all_materials()
        history   = self.db.get_price_history()
        dates     = [h.get("changed_at") for h in history if h.get("changed_at")]
        return {
            "total_materials": len(materials),
            "materials":       materials,
            "last_updated":    max(dates) if dates else None,
        }


# ---------------------------------------------------------------------------
# Smoke test
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    from db.schema import initialize_database
    initialize_database()

    pm = PriceManager()
    print("=== PriceManager smoke test ===")

    materials = pm.get_all_materials()
    print(f"Materials: {len(materials)}")
    for m in materials:
        print(f"  [{m['id']}] {m['name']:12s} {m['unit_price']} ZMW/{m['unit']}")

    print("\n=== Updating Copper price to 90.00 ===")
    r = pm.update_price(material_id=1, new_price=90.00, changed_by="admin")
    print(r["message"] if r["success"] else f"ERROR: {r['message']}")

    history = pm.get_price_history(material_id=1)
    print(f"\nPrice history for Copper: {len(history)} record(s)")
    for h in history:
        print(f"  {h['old_price']} -> {h['new_price']} by {h['changed_by']} at {h['changed_at']}")

    print("\ncore/prices.py OK")