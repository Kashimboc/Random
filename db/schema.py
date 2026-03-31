"""
db/schema.py
SQLite database schema for MatConCal.
Run directly to initialise a fresh database: python db/schema.py
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'matconcal.db')


def initialize_database(db_path: str = DB_PATH) -> None:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    c = conn.cursor()

    c.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            username    TEXT    NOT NULL UNIQUE,
            password    TEXT    NOT NULL,
            role        TEXT    NOT NULL DEFAULT 'engineer',
            created_at  TEXT    NOT NULL DEFAULT (datetime('now')),
            is_active   INTEGER NOT NULL DEFAULT 1
        );

        CREATE TABLE IF NOT EXISTS materials (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT    NOT NULL UNIQUE,
            unit        TEXT    NOT NULL DEFAULT 'kg',
            unit_price  REAL    NOT NULL DEFAULT 0.0,
            updated_at  TEXT    NOT NULL DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS cable_types (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT    NOT NULL UNIQUE,
            description TEXT
        );

        CREATE TABLE IF NOT EXISTS calculations (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id         INTEGER NOT NULL REFERENCES users(id),
            cable_type_id   INTEGER NOT NULL REFERENCES cable_types(id),
            cable_size      TEXT    NOT NULL,
            length_m        REAL    NOT NULL,
            result_json     TEXT    NOT NULL,
            total_cost      REAL    NOT NULL,
            created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS price_history (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            material_id INTEGER NOT NULL REFERENCES materials(id),
            old_price   REAL    NOT NULL,
            new_price   REAL    NOT NULL,
            changed_by  TEXT    NOT NULL,
            changed_at  TEXT    NOT NULL DEFAULT (datetime('now'))
        );
    """)

    # Seed materials
    c.executemany(
        "INSERT OR IGNORE INTO materials (name, unit, unit_price) VALUES (?, ?, ?)",
        [
            ("Copper",     "kg", 85.50),
            ("PVC",        "kg", 22.00),
            ("XLPE",       "kg", 28.00),
            ("Steel Wire", "kg", 18.00),
        ]
    )

    # Seed cable types
    c.executemany(
        "INSERT OR IGNORE INTO cable_types (name, description) VALUES (?, ?)",
        [
            ("PVC Insulated",    "Single/multi-core PVC insulated cable"),
            ("XLPE Insulated",   "Single/multi-core XLPE insulated cable"),
            ("Armoured PVC",     "Steel wire armoured, PVC insulated"),
            ("Armoured XLPE",    "Steel wire armoured, XLPE insulated"),
        ]
    )

    conn.commit()
    conn.close()
    print("Database initialized successfully.")


if __name__ == "__main__":
    initialize_database()