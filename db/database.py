"""
db/database.py
Central database access layer for MatConCal.
All SQL lives here — no raw queries outside this file.
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'matconcal.db')


def _row_to_dict(cursor: sqlite3.Cursor, row: tuple) -> dict:
    return {col[0]: row[i] for i, col in enumerate(cursor.description)}


class Database:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.execute("PRAGMA foreign_keys = ON")
        conn.row_factory = sqlite3.Row
        return conn

    # ------------------------------------------------------------------
    # USERS
    # ------------------------------------------------------------------

    def create_user(self, username: str, hashed_password: str, role: str = "engineer") -> int:
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                (username, hashed_password, role)
            )
            conn.commit()
            return cur.lastrowid

    def get_user(self, username: str) -> dict | None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM users WHERE username = ? AND is_active = 1",
                (username,)
            ).fetchone()
            return dict(row) if row else None

    def get_all_users(self) -> list[dict]:
        with self._connect() as conn:
            rows = conn.execute("SELECT * FROM users ORDER BY created_at DESC").fetchall()
            return [dict(r) for r in rows]

    def deactivate_user(self, user_id: int) -> None:
        with self._connect() as conn:
            conn.execute("UPDATE users SET is_active = 0 WHERE id = ?", (user_id,))
            conn.commit()

    # ------------------------------------------------------------------
    # MATERIALS
    # ------------------------------------------------------------------

    def get_all_materials(self) -> list[dict]:
        with self._connect() as conn:
            rows = conn.execute("SELECT * FROM materials ORDER BY name").fetchall()
            return [dict(r) for r in rows]

    def upsert_material(self, name: str, unit: str, unit_price: float) -> int:
        with self._connect() as conn:
            cur = conn.execute(
                """INSERT INTO materials (name, unit, unit_price)
                   VALUES (?, ?, ?)
                   ON CONFLICT(name) DO UPDATE SET
                       unit = excluded.unit,
                       unit_price = excluded.unit_price,
                       updated_at = datetime('now')""",
                (name, unit, unit_price)
            )
            conn.commit()
            return cur.lastrowid

    def update_material_price(
        self,
        material_id: int,
        new_price: float,
        old_price: float,
        changed_by: str,
    ) -> None:
        """Update price and record audit trail in price_history."""
        with self._connect() as conn:
            conn.execute(
                "UPDATE materials SET unit_price = ?, updated_at = datetime('now') WHERE id = ?",
                (new_price, material_id)
            )
            conn.execute(
                """INSERT INTO price_history (material_id, old_price, new_price, changed_by)
                   VALUES (?, ?, ?, ?)""",
                (material_id, old_price, new_price, changed_by)
            )
            conn.commit()

    # ------------------------------------------------------------------
    # CABLE TYPES
    # ------------------------------------------------------------------

    def get_all_cable_types(self) -> list[dict]:
        with self._connect() as conn:
            rows = conn.execute("SELECT * FROM cable_types ORDER BY name").fetchall()
            return [dict(r) for r in rows]

    def add_cable_type(self, name: str, description: str = "") -> int:
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT OR IGNORE INTO cable_types (name, description) VALUES (?, ?)",
                (name, description)
            )
            conn.commit()
            return cur.lastrowid

    # ------------------------------------------------------------------
    # CALCULATIONS
    # ------------------------------------------------------------------

    def save_calculation(
        self,
        user_id: int,
        cable_type_id: int,
        cable_size: str,
        length_m: float,
        result_json: str,
        total_cost: float,
    ) -> int:
        with self._connect() as conn:
            cur = conn.execute(
                """INSERT INTO calculations
                   (user_id, cable_type_id, cable_size, length_m, result_json, total_cost)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (user_id, cable_type_id, cable_size, length_m, result_json, total_cost)
            )
            conn.commit()
            return cur.lastrowid

    def get_calculations(self, user_id: int | None = None) -> list[dict]:
        with self._connect() as conn:
            if user_id:
                rows = conn.execute(
                    "SELECT * FROM calculations WHERE user_id = ? ORDER BY created_at DESC",
                    (user_id,)
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM calculations ORDER BY created_at DESC"
                ).fetchall()
            return [dict(r) for r in rows]

    # ------------------------------------------------------------------
    # PRICE HISTORY
    # ------------------------------------------------------------------

    def get_price_history(self, material_id: int | None = None) -> list[dict]:
        with self._connect() as conn:
            if material_id:
                rows = conn.execute(
                    """SELECT ph.*, m.name as material_name
                       FROM price_history ph
                       JOIN materials m ON m.id = ph.material_id
                       WHERE ph.material_id = ?
                       ORDER BY ph.changed_at DESC""",
                    (material_id,)
                ).fetchall()
            else:
                rows = conn.execute(
                    """SELECT ph.*, m.name as material_name
                       FROM price_history ph
                       JOIN materials m ON m.id = ph.material_id
                       ORDER BY ph.changed_at DESC"""
                ).fetchall()
            return [dict(r) for r in rows]


# ---------------------------------------------------------------------------
# Smoke test
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    from db.schema import initialize_database
    initialize_database()
    db = Database()
    materials = db.get_all_materials()
    print(f"Database layer OK — {len(materials)} materials loaded")
    for m in materials:
        print(f"  {m['name']:12s} {m['unit_price']} ZMW/{m['unit']}")