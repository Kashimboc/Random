"""
core/calculator.py
Material consumption calculator engine for MatConCal.
Calculates kg of each material needed per metre of cable, then costs it.
"""

import json
from db.database import Database

# ------------------------------------------------------------------
# Consumption factors: kg per metre per core
# Format: {cable_type: {cable_size_mm2: {material: kg_per_m_per_core}}}
# ------------------------------------------------------------------
CONSUMPTION_FACTORS = {
    "PVC Insulated": {
        "1.5":  {"Copper": 0.01337, "PVC": 0.00350},
        "2.5":  {"Copper": 0.02228, "PVC": 0.00420},
        "4":    {"Copper": 0.03560, "PVC": 0.00490},
        "6":    {"Copper": 0.05340, "PVC": 0.00560},
        "10":   {"Copper": 0.08900, "PVC": 0.00700},
        "16":   {"Copper": 0.14240, "PVC": 0.00840},
        "25":   {"Copper": 0.22250, "PVC": 0.01050},
        "35":   {"Copper": 0.31150, "PVC": 0.01190},
        "50":   {"Copper": 0.44500, "PVC": 0.01400},
        "70":   {"Copper": 0.62300, "PVC": 0.01610},
        "95":   {"Copper": 0.84550, "PVC": 0.01890},
        "120":  {"Copper": 1.06800, "PVC": 0.02100},
        "150":  {"Copper": 1.33500, "PVC": 0.02380},
        "185":  {"Copper": 1.64650, "PVC": 0.02660},
        "240":  {"Copper": 2.13600, "PVC": 0.03010},
        "300":  {"Copper": 2.67000, "PVC": 0.03360},
    },
    "XLPE Insulated": {
        "1.5":  {"Copper": 0.01337, "XLPE": 0.00280},
        "2.5":  {"Copper": 0.02228, "XLPE": 0.00336},
        "4":    {"Copper": 0.03560, "XLPE": 0.00392},
        "6":    {"Copper": 0.05340, "XLPE": 0.00448},
        "10":   {"Copper": 0.08900, "XLPE": 0.00560},
        "16":   {"Copper": 0.14240, "XLPE": 0.00672},
        "25":   {"Copper": 0.22250, "XLPE": 0.00840},
        "35":   {"Copper": 0.31150, "XLPE": 0.00952},
        "50":   {"Copper": 0.44500, "XLPE": 0.01120},
        "70":   {"Copper": 0.62300, "XLPE": 0.01288},
        "95":   {"Copper": 0.84550, "XLPE": 0.01512},
        "120":  {"Copper": 1.06800, "XLPE": 0.01680},
        "150":  {"Copper": 1.33500, "XLPE": 0.01904},
        "185":  {"Copper": 1.64650, "XLPE": 0.02128},
        "240":  {"Copper": 2.13600, "XLPE": 0.02408},
        "300":  {"Copper": 2.67000, "XLPE": 0.02688},
    },
    "Armoured PVC": {
        "1.5":  {"Copper": 0.01337, "PVC": 0.00350, "Steel Wire": 0.05500},
        "2.5":  {"Copper": 0.02228, "PVC": 0.00420, "Steel Wire": 0.06200},
        "4":    {"Copper": 0.03560, "PVC": 0.00490, "Steel Wire": 0.07000},
        "6":    {"Copper": 0.05340, "PVC": 0.00560, "Steel Wire": 0.07800},
        "10":   {"Copper": 0.08900, "PVC": 0.00700, "Steel Wire": 0.09500},
        "16":   {"Copper": 0.14240, "PVC": 0.00840, "Steel Wire": 0.11200},
        "25":   {"Copper": 0.22250, "PVC": 0.01050, "Steel Wire": 0.13500},
        "35":   {"Copper": 0.31150, "PVC": 0.01190, "Steel Wire": 0.15500},
        "50":   {"Copper": 0.44500, "PVC": 0.01400, "Steel Wire": 0.18500},
        "70":   {"Copper": 0.62300, "PVC": 0.01610, "Steel Wire": 0.22000},
        "95":   {"Copper": 0.84550, "PVC": 0.01890, "Steel Wire": 0.26000},
        "120":  {"Copper": 1.06800, "PVC": 0.02100, "Steel Wire": 0.29500},
        "150":  {"Copper": 1.33500, "PVC": 0.02380, "Steel Wire": 0.33500},
        "185":  {"Copper": 1.64650, "PVC": 0.02660, "Steel Wire": 0.38000},
        "240":  {"Copper": 2.13600, "PVC": 0.03010, "Steel Wire": 0.44000},
        "300":  {"Copper": 2.67000, "PVC": 0.03360, "Steel Wire": 0.50000},
    },
    "Armoured XLPE": {
        "1.5":  {"Copper": 0.01337, "XLPE": 0.00280, "Steel Wire": 0.05500},
        "2.5":  {"Copper": 0.02228, "XLPE": 0.00336, "Steel Wire": 0.06200},
        "4":    {"Copper": 0.03560, "XLPE": 0.00392, "Steel Wire": 0.07000},
        "6":    {"Copper": 0.05340, "XLPE": 0.00448, "Steel Wire": 0.07800},
        "10":   {"Copper": 0.08900, "XLPE": 0.00560, "Steel Wire": 0.09500},
        "16":   {"Copper": 0.14240, "XLPE": 0.00672, "Steel Wire": 0.11200},
        "25":   {"Copper": 0.22250, "XLPE": 0.00840, "Steel Wire": 0.13500},
        "35":   {"Copper": 0.31150, "XLPE": 0.00952, "Steel Wire": 0.15500},
        "50":   {"Copper": 0.44500, "XLPE": 0.01120, "Steel Wire": 0.18500},
        "70":   {"Copper": 0.62300, "XLPE": 0.01288, "Steel Wire": 0.22000},
        "95":   {"Copper": 0.84550, "XLPE": 0.01512, "Steel Wire": 0.26000},
        "120":  {"Copper": 1.06800, "XLPE": 0.01680, "Steel Wire": 0.29500},
        "150":  {"Copper": 1.33500, "XLPE": 0.01904, "Steel Wire": 0.33500},
        "185":  {"Copper": 1.64650, "XLPE": 0.02128, "Steel Wire": 0.38000},
        "240":  {"Copper": 2.13600, "XLPE": 0.02408, "Steel Wire": 0.44000},
        "300":  {"Copper": 2.67000, "XLPE": 0.02688, "Steel Wire": 0.50000},
    },
}

CABLE_TYPES   = list(CONSUMPTION_FACTORS.keys())
CABLE_SIZES   = ["1.5", "2.5", "4", "6", "10", "16", "25", "35",
                 "50", "70", "95", "120", "150", "185", "240", "300"]


class Calculator:
    def __init__(self):
        self.db = Database()

    def _get_prices(self) -> dict[str, float]:
        """Return {material_name: unit_price} from live DB."""
        return {m["name"]: m["unit_price"] for m in self.db.get_all_materials()}

    def calculate(
        self,
        cable_type: str,
        cable_size: str,
        length_m: float,
        cores: int = 1,
    ) -> dict:
        """
        Calculate material consumption and cost.

        Returns dict:
          cable_type, cable_size, length_m, cores,
          breakdown: [{material, kg_per_m, total_kg, unit_price, total_cost}],
          total_cost (ZMW),
          result_json (str — for DB storage)
        """
        if cable_type not in CONSUMPTION_FACTORS:
            raise ValueError(f"Unknown cable type: '{cable_type}'. Choose from {CABLE_TYPES}")
        if cable_size not in CONSUMPTION_FACTORS[cable_type]:
            raise ValueError(f"Unknown cable size: '{cable_size}mm²'. Choose from {CABLE_SIZES}")

        factors = CONSUMPTION_FACTORS[cable_type][cable_size]
        prices  = self._get_prices()
        breakdown = []
        total_cost = 0.0

        for material, kg_per_m_per_core in factors.items():
            unit_price = prices.get(material, 0.0)
            total_kg   = kg_per_m_per_core * cores * length_m
            cost       = total_kg * unit_price
            total_cost += cost
            breakdown.append({
                "material":    material,
                "kg_per_m":    round(kg_per_m_per_core * cores, 6),
                "total_kg":    round(total_kg, 4),
                "unit_price":  unit_price,
                "total_cost":  round(cost, 2),
            })

        result = {
            "cable_type": cable_type,
            "cable_size": cable_size,
            "length_m":   length_m,
            "cores":      cores,
            "breakdown":  breakdown,
            "total_cost": round(total_cost, 2),
        }
        result["result_json"] = json.dumps(result)
        return result

    def get_cable_type_id(self, cable_type_name: str) -> int | None:
        """Return DB id for a cable type name."""
        types = self.db.get_all_cable_types()
        for t in types:
            if t["name"] == cable_type_name:
                return t["id"]
        return None


# ---------------------------------------------------------------------------
# Smoke test
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    from db.schema import initialize_database
    initialize_database()

    calc = Calculator()
    print("=== Calculator smoke test ===")

    result = calc.calculate(
        cable_type="Armoured XLPE",
        cable_size="95",
        length_m=1000,
        cores=3,
    )
    print(f"\nArmoured XLPE 95mm² 3-core 1000m:")
    for b in result["breakdown"]:
        print(f"  {b['material']:12s}  {b['total_kg']:8.2f} kg  @ {b['unit_price']:.2f} ZMW/kg  = {b['total_cost']:,.2f} ZMW")
    print(f"  {'TOTAL':12s}  {'':8s}     {'':18s}   {result['total_cost']:,.2f} ZMW")
    print("\ncore/calculator.py OK")