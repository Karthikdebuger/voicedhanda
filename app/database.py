from __future__ import annotations

import json
import os
import time
from datetime import datetime, timedelta
from typing import Optional
import aiosqlite

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "voicedhanda.db")
STALLS_FILE = os.path.join(DATA_DIR, "stalls.json")


def _load_stalls_registry() -> dict:
    """Load or initialize the multi-stall registry (always preserving the built-in Demo stall)."""
    os.makedirs(DATA_DIR, exist_ok=True)
    if os.path.exists(STALLS_FILE):
        try:
            with open(STALLS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict) and data.get("stalls"):
                return data
        except Exception:
            pass
    default_reg = {
        "active_id": "demo",
        "stalls": [
            {
                "id": "demo",
                "shop_name": "Raju Tea Stall (Demo)",
                "city": "Chennai",
                "is_demo": True,
                "db_file": "voicedhanda.db",
            }
        ],
    }
    _save_stalls_registry(default_reg)
    return default_reg


def _save_stalls_registry(reg: dict) -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(STALLS_FILE, "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=2)


def get_active_db_path() -> str:
    """Return the SQLite database path for the currently active stall."""
    reg = _load_stalls_registry()
    active_id = reg.get("active_id", "demo")
    for s in reg.get("stalls", []):
        if s["id"] == active_id:
            return os.path.join(DATA_DIR, s["db_file"])
    return DB_PATH


def _db(db_path: Optional[str]) -> str:
    return db_path or get_active_db_path()


def list_stalls() -> dict:
    """Return all registered stalls and the active stall ID."""
    return _load_stalls_registry()


async def create_stall(
    shop_name: str,
    city: str = "Chennai",
    language: str = "hi-IN",
    daily_target: float = 2000.0,
    fresh: bool = True,
) -> dict:
    """Create a new isolated live stall database, pre-load menu/ingredients/recipes, and activate it."""
    from app.seed_data import seed_demo_data

    reg = _load_stalls_registry()
    stall_id = f"stall_{int(time.time() * 1000)}"
    db_file = f"{stall_id}.db"
    new_db_path = os.path.join(DATA_DIR, db_file)

    await init_db(new_db_path)
    await seed_demo_data(new_db_path)
    if fresh:
        await clear_demo_transactions(new_db_path)
    await update_vendor(
        {
            "shop_name": shop_name or "My Tea Stall",
            "city": city or "Chennai",
            "language": language or "hi-IN",
            "daily_target": float(daily_target or 2000.0),
            "is_demo": 0,
        },
        db_path=new_db_path,
    )

    stall_meta = {
        "id": stall_id,
        "shop_name": shop_name or "My Tea Stall",
        "city": city or "Chennai",
        "is_demo": False,
        "db_file": db_file,
    }
    reg["stalls"].append(stall_meta)
    reg["active_id"] = stall_id
    _save_stalls_registry(reg)
    return {"active_id": stall_id, "stall": stall_meta, "stalls": reg["stalls"]}


async def switch_stall(stall_id: str) -> Optional[dict]:
    """Switch the active stall (e.g., back to 'demo' or any live stall)."""
    from app.seed_data import seed_demo_data

    reg = _load_stalls_registry()
    target = next((s for s in reg["stalls"] if s["id"] == stall_id), None)
    if not target:
        return None
    target_db = os.path.join(DATA_DIR, target["db_file"])
    await init_db(target_db)
    if target.get("is_demo"):
        await seed_demo_data(target_db)
    reg["active_id"] = stall_id
    _save_stalls_registry(reg)
    return {"active_id": stall_id, "stall": target, "stalls": reg["stalls"]}


def delete_stall(stall_id: str) -> Optional[dict]:
    """Delete a live stall (never deletes the built-in Demo stall)."""
    if stall_id == "demo":
        return None
    reg = _load_stalls_registry()
    target = next((s for s in reg["stalls"] if s["id"] == stall_id), None)
    if not target:
        return None
    reg["stalls"] = [s for s in reg["stalls"] if s["id"] != stall_id]
    if reg.get("active_id") == stall_id:
        reg["active_id"] = "demo"
    _save_stalls_registry(reg)
    db_path = os.path.join(DATA_DIR, target["db_file"])
    if os.path.exists(db_path):
        try:
            os.remove(db_path)
        except Exception:
            pass
    return reg


async def init_db(db_path: Optional[str] = None) -> None:
    """Create all SQLite tables if they do not exist."""
    db_path = _db(db_path)
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        await db.executescript(
            """
            CREATE TABLE IF NOT EXISTS vendor_config (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                shop_name TEXT NOT NULL DEFAULT 'Raju Tea Stall',
                city TEXT NOT NULL DEFAULT 'Chennai',
                lat REAL DEFAULT 13.0827,
                lon REAL DEFAULT 80.2707,
                daily_target REAL DEFAULT 2000.0,
                language TEXT NOT NULL DEFAULT 'hi-IN',
                is_demo INTEGER NOT NULL DEFAULT 1,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS menu_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                hindi_name TEXT DEFAULT '',
                price REAL NOT NULL,
                category TEXT DEFAULT 'snack',
                active INTEGER DEFAULT 1,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS ingredients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                unit TEXT NOT NULL DEFAULT 'kg',
                last_price REAL DEFAULT 0.0,
                current_stock REAL DEFAULT 10.0,
                min_stock REAL DEFAULT 2.0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS recipes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                menu_item_id INTEGER NOT NULL,
                ingredient_id INTEGER NOT NULL,
                qty_per_unit REAL NOT NULL,
                FOREIGN KEY (menu_item_id) REFERENCES menu_items(id),
                FOREIGN KEY (ingredient_id) REFERENCES ingredients(id)
            );

            CREATE TABLE IF NOT EXISTS bills (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                items_json TEXT NOT NULL,
                grand_total REAL NOT NULL,
                transcript TEXT DEFAULT '',
                confirmed INTEGER DEFAULT 0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                items_json TEXT NOT NULL,
                grand_total REAL NOT NULL,
                transcript TEXT DEFAULT '',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS price_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ingredient_id INTEGER NOT NULL,
                old_price REAL NOT NULL,
                new_price REAL NOT NULL,
                changed_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (ingredient_id) REFERENCES ingredients(id)
            );
            """
        )
        await db.commit()
        for col_sql in (
            "ALTER TABLE ingredients ADD COLUMN current_stock REAL DEFAULT 10.0",
            "ALTER TABLE ingredients ADD COLUMN min_stock REAL DEFAULT 2.0",
            "ALTER TABLE vendor_config ADD COLUMN is_demo INTEGER NOT NULL DEFAULT 1",
        ):
            try:
                await db.execute(col_sql)
                await db.commit()
            except Exception:
                pass


async def get_or_create_vendor(db_path: Optional[str] = None) -> dict:
    """Return the vendor config, creating a default row if none exists."""
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("SELECT * FROM vendor_config ORDER BY id ASC LIMIT 1")
        row = await cursor.fetchone()
        if row:
            return dict(row)

        await db.execute(
            """
            INSERT INTO vendor_config (shop_name, city, lat, lon, daily_target, language)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            ("Raju Tea Stall", "Chennai", 13.0827, 80.2707, 2000.0, "hi-IN"),
        )
        await db.commit()
        cursor = await db.execute("SELECT * FROM vendor_config ORDER BY id ASC LIMIT 1")
        row = await cursor.fetchone()
        return dict(row)


async def update_vendor(data: dict, db_path: Optional[str] = None) -> dict:
    """Update vendor configuration."""
    vendor = await get_or_create_vendor(db_path)
    shop_name = data.get("shop_name", vendor["shop_name"])
    city = data.get("city", vendor["city"])
    lat = float(data.get("lat", vendor["lat"]))
    lon = float(data.get("lon", vendor["lon"]))
    daily_target = float(data.get("daily_target", vendor["daily_target"]))
    language = data.get("language", vendor["language"])
    is_demo = int(data.get("is_demo", vendor.get("is_demo", 1)))

    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        await db.execute(
            """
            UPDATE vendor_config
            SET shop_name = ?, city = ?, lat = ?, lon = ?, daily_target = ?, language = ?, is_demo = ?
            WHERE id = ?
            """,
            (shop_name, city, lat, lon, daily_target, language, is_demo, vendor["id"]),
        )
        await db.commit()
        cursor = await db.execute("SELECT * FROM vendor_config WHERE id = ?", (vendor["id"],))
        row = await cursor.fetchone()
        return dict(row)


async def clear_demo_transactions(db_path: Optional[str] = None) -> None:
    """Clear sample demo bills, expenses, and price history while keeping menu, ingredients, and recipes."""
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        await db.execute("DELETE FROM bills")
        await db.execute("DELETE FROM expenses")
        await db.execute("DELETE FROM price_history")
        await db.execute("UPDATE vendor_config SET is_demo = 0")
        await db.commit()


async def get_menu_items(db_path: Optional[str] = None) -> list[dict]:
    """Fetch all active menu items."""
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("SELECT * FROM menu_items WHERE active = 1 ORDER BY id ASC")
        rows = await cursor.fetchall()
        return [dict(r) for r in rows]


async def add_menu_item(
    name: str,
    price: float,
    hindi_name: str = "",
    category: str = "snack",
    db_path: Optional[str] = None,
) -> dict:
    """Add or update a menu item."""
    clean_name = name.strip().lower()
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        await db.execute(
            """
            INSERT INTO menu_items (name, hindi_name, price, category, active)
            VALUES (?, ?, ?, ?, 1)
            ON CONFLICT(name) DO UPDATE SET
                price = excluded.price,
                hindi_name = CASE WHEN excluded.hindi_name != '' THEN excluded.hindi_name ELSE menu_items.hindi_name END,
                category = excluded.category,
                active = 1
            """,
            (clean_name, hindi_name, float(price), category),
        )
        await db.commit()
        cursor = await db.execute("SELECT * FROM menu_items WHERE name = ?", (clean_name,))
        row = await cursor.fetchone()
        return dict(row)


async def update_menu_item(item_id: int, name: str, price: float, category: str = "snack", db_path: Optional[str] = None) -> dict | None:
    """Update a menu item's name, price, and category."""
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        await db.execute(
            "UPDATE menu_items SET name = ?, price = ?, category = ? WHERE id = ?",
            (name.strip().lower(), float(price), category, item_id),
        )
        await db.commit()
        cur = await db.execute("SELECT * FROM menu_items WHERE id = ?", (item_id,))
        row = await cur.fetchone()
        return dict(row) if row else None


async def delete_menu_item(item_id: int, db_path: Optional[str] = None) -> bool:
    """Soft-delete a menu item."""
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        cur = await db.execute("UPDATE menu_items SET active = 0 WHERE id = ?", (item_id,))
        await db.commit()
        return cur.rowcount > 0


async def get_ingredients(db_path: Optional[str] = None) -> list[dict]:
    """Fetch all tracked ingredients."""
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("SELECT * FROM ingredients ORDER BY id ASC")
        rows = await cursor.fetchall()
        return [dict(r) for r in rows]


async def add_ingredient(
    name: str,
    unit: str = "kg",
    last_price: float = 0.0,
    current_stock: float = 5.0,
    min_stock: float = 2.0,
    db_path: Optional[str] = None,
) -> dict:
    """Add or update an ingredient."""
    clean_name = name.strip().lower().replace(" ", "_")
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        await db.execute(
            """
            INSERT INTO ingredients (name, unit, last_price, current_stock, min_stock)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(name) DO UPDATE SET
                unit = excluded.unit,
                last_price = CASE WHEN excluded.last_price > 0 THEN excluded.last_price ELSE ingredients.last_price END,
                current_stock = excluded.current_stock,
                min_stock = excluded.min_stock
            """,
            (clean_name, unit.strip(), float(last_price), float(current_stock), float(min_stock)),
        )
        await db.commit()
        cur = await db.execute("SELECT * FROM ingredients WHERE name = ?", (clean_name,))
        return dict(await cur.fetchone())


async def add_recipe(menu_item_name: str, ingredient_name: str, qty_per_unit: float, db_path: Optional[str] = None) -> dict | None:
    """Link a menu item to an ingredient with quantity consumed per unit sold."""
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        m_cur = await db.execute("SELECT id FROM menu_items WHERE LOWER(name) = ? AND active = 1", (menu_item_name.strip().lower(),))
        m_row = await m_cur.fetchone()
        i_cur = await db.execute("SELECT id FROM ingredients WHERE LOWER(name) = ?", (ingredient_name.strip().lower(),))
        i_row = await i_cur.fetchone()
        if not m_row or not i_row:
            return None
        existing = await (
            await db.execute(
                "SELECT id FROM recipes WHERE menu_item_id = ? AND ingredient_id = ?",
                (m_row["id"], i_row["id"]),
            )
        ).fetchone()
        if existing:
            await db.execute(
                "UPDATE recipes SET qty_per_unit = ? WHERE id = ?",
                (float(qty_per_unit), existing["id"]),
            )
        else:
            await db.execute(
                "INSERT INTO recipes (menu_item_id, ingredient_id, qty_per_unit) VALUES (?, ?, ?)",
                (m_row["id"], i_row["id"], float(qty_per_unit)),
            )
        await db.commit()
        return {"food": menu_item_name.strip().lower(), "ingredient": ingredient_name.strip().lower(), "qty_per_unit": float(qty_per_unit)}


async def remove_recipe(menu_item_name: str, ingredient_name: str, db_path: Optional[str] = None) -> bool:
    """Remove an ingredient link from a menu item's recipe."""
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        m_row = await (
            await db.execute("SELECT id FROM menu_items WHERE LOWER(name) = ? AND active = 1", (menu_item_name.strip().lower(),))
        ).fetchone()
        i_row = await (
            await db.execute("SELECT id FROM ingredients WHERE LOWER(name) = ?", (ingredient_name.strip().lower(),))
        ).fetchone()
        if not m_row or not i_row:
            return False
        cur = await db.execute(
            "DELETE FROM recipes WHERE menu_item_id = ? AND ingredient_id = ?",
            (m_row["id"], i_row["id"]),
        )
        await db.commit()
        return cur.rowcount > 0


def _normalize_bill_items(items: list[dict]) -> tuple[list[dict], float]:
    """Compute per-item totals and grand_total deterministically in Python code."""
    normalized = []
    grand_total = 0.0
    for item in items:
        qty = float(item.get("qty", 1) or 1)
        price = float(item.get("price", 0) or 0)
        line_total = round(qty * price, 2)
        grand_total += line_total
        normalized.append(
            {
                "name": str(item.get("name", "item")).strip(),
                "qty": int(qty) if qty.is_integer() else qty,
                "price": price,
                "total": line_total,
            }
        )
    return normalized, round(grand_total, 2)


async def save_bill(
    items: list[dict],
    transcript: str = "",
    confirmed: bool = False,
    created_at: str | None = None,
    db_path: Optional[str] = None,
) -> dict:
    """Save a bill. grand_total is ALWAYS computed in code."""
    normalized_items, grand_total = _normalize_bill_items(items)
    ts = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            """
            INSERT INTO bills (items_json, grand_total, transcript, confirmed, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (json.dumps(normalized_items), grand_total, transcript, 1 if confirmed else 0, ts),
        )
        await db.commit()
        bill_id = cursor.lastrowid
        if confirmed:
            await _deduct_stock_for_items(db, normalized_items)
            await db.commit()
        cursor = await db.execute("SELECT * FROM bills WHERE id = ?", (bill_id,))
        row = await cursor.fetchone()
        res = dict(row)
        res["items"] = json.loads(res["items_json"])
        return res


async def _deduct_stock_for_items(db: aiosqlite.Connection, items: list[dict]) -> None:
    """Deduct recipe ingredients from current_stock when a bill is confirmed."""
    for item in items:
        m_name = str(item.get("name", "")).strip().lower()
        qty_sold = float(item.get("qty", 0) or 0)
        if qty_sold <= 0:
            continue
        cur = await db.execute(
            """
            SELECT r.ingredient_id, r.qty_per_unit
            FROM recipes r
            JOIN menu_items m ON m.id = r.menu_item_id
            WHERE LOWER(m.name) = ?
            """,
            (m_name,),
        )
        for row in await cur.fetchall():
            deduct = qty_sold * float(row["qty_per_unit"])
            await db.execute(
                "UPDATE ingredients SET current_stock = MAX(0, COALESCE(current_stock, 0) - ?) WHERE id = ?",
                (round(deduct, 3), row["ingredient_id"]),
            )


async def confirm_bill(bill_id: int, db_path: Optional[str] = None) -> dict | None:
    """Mark a pending bill as confirmed and deduct recipe stock."""
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("SELECT * FROM bills WHERE id = ?", (bill_id,))
        existing = await cursor.fetchone()
        if not existing:
            return None
        if not existing["confirmed"]:
            await db.execute("UPDATE bills SET confirmed = 1 WHERE id = ?", (bill_id,))
            await _deduct_stock_for_items(db, json.loads(existing["items_json"]))
            await db.commit()
        cursor = await db.execute("SELECT * FROM bills WHERE id = ?", (bill_id,))
        row = await cursor.fetchone()
        res = dict(row)
        res["items"] = json.loads(res["items_json"])
        return res


async def save_expense(
    items: list[dict],
    transcript: str = "",
    created_at: str | None = None,
    db_path: Optional[str] = None,
) -> dict:
    """Save an expense and record any ingredient price changes."""
    normalized = []
    grand_total = 0.0
    ts = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    price_alerts = []

    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        for item in items:
            name = str(item.get("name", "ingredient")).strip().lower()
            qty = float(item.get("qty", 1) or 1)
            unit = str(item.get("unit", "kg")).strip()
            price = float(item.get("price", 0) or 0)
            line_total = round(qty * price, 2)
            grand_total += line_total

            normalized.append(
                {
                    "name": name,
                    "qty": int(qty) if qty.is_integer() else qty,
                    "unit": unit,
                    "price": price,
                    "total": line_total,
                }
            )

            # Track ingredient price changes
            cursor = await db.execute("SELECT * FROM ingredients WHERE name = ?", (name,))
            ing = await cursor.fetchone()
            if ing:
                old_price = float(ing["last_price"] or 0)
                if price > 0 and old_price > 0 and abs(price - old_price) >= 0.01:
                    await db.execute(
                        """
                        INSERT INTO price_history (ingredient_id, old_price, new_price, changed_at)
                        VALUES (?, ?, ?, ?)
                        """,
                        (ing["id"], old_price, price, ts),
                    )
                    pct = round(((price - old_price) / old_price) * 100, 1)
                    price_alerts.append(
                        {
                            "ingredient": name,
                            "old_price": old_price,
                            "new_price": price,
                            "change_pct": pct,
                        }
                    )
                if price > 0:
                    await db.execute(
                        "UPDATE ingredients SET last_price = ?, unit = ?, current_stock = COALESCE(current_stock, 0) + ? WHERE id = ?",
                        (price, unit, qty, ing["id"]),
                    )
                else:
                    await db.execute(
                        "UPDATE ingredients SET current_stock = COALESCE(current_stock, 0) + ? WHERE id = ?",
                        (qty, ing["id"]),
                    )
            else:
                await db.execute(
                    "INSERT INTO ingredients (name, unit, last_price, current_stock, min_stock) VALUES (?, ?, ?, ?, ?)",
                    (name, unit, price, qty, 2.0),
                )

        grand_total = round(grand_total, 2)
        cursor = await db.execute(
            """
            INSERT INTO expenses (items_json, grand_total, transcript, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (json.dumps(normalized), grand_total, transcript, ts),
        )
        await db.commit()
        exp_id = cursor.lastrowid
        cursor = await db.execute("SELECT * FROM expenses WHERE id = ?", (exp_id,))
        row = await cursor.fetchone()
        res = dict(row)
        res["items"] = json.loads(res["items_json"])
        res["price_alerts"] = price_alerts
        return res


async def get_today_bills(db_path: Optional[str] = None) -> list[dict]:
    """Get all confirmed bills from today."""
    today_str = datetime.now().strftime("%Y-%m-%d")
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            """
            SELECT * FROM bills
            WHERE DATE(created_at) = ? AND confirmed = 1
            ORDER BY created_at DESC
            """,
            (today_str,),
        )
        rows = await cursor.fetchall()
        result = []
        for r in rows:
            d = dict(r)
            d["items"] = json.loads(d["items_json"])
            result.append(d)
        return result


async def get_today_expenses(db_path: Optional[str] = None) -> list[dict]:
    """Get all expenses from today."""
    today_str = datetime.now().strftime("%Y-%m-%d")
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            """
            SELECT * FROM expenses
            WHERE DATE(created_at) = ?
            ORDER BY created_at DESC
            """,
            (today_str,),
        )
        rows = await cursor.fetchall()
        result = []
        for r in rows:
            d = dict(r)
            d["items"] = json.loads(d["items_json"])
            result.append(d)
        return result


async def get_today_summary(db_path: Optional[str] = None) -> dict:
    """Compute today's sales, expenses, profit, item count, and target verdict."""
    bills = await get_today_bills(db_path)
    expenses = await get_today_expenses(db_path)
    vendor = await get_or_create_vendor(db_path)

    total_sales = round(sum(b["grand_total"] for b in bills), 2)
    total_expenses = round(sum(e["grand_total"] for e in expenses), 2)
    profit = round(total_sales - total_expenses, 2)
    item_count = sum(sum(int(i.get("qty", 0)) for i in b["items"]) for b in bills)
    daily_target = float(vendor.get("daily_target", 2000.0))

    return {
        "total_sales": total_sales,
        "total_expenses": total_expenses,
        "profit": profit,
        "item_count": item_count,
        "bills_count": len(bills),
        "daily_target": daily_target,
        "target_met": total_sales >= daily_target,
        "target_pct": round((total_sales / daily_target * 100), 1) if daily_target > 0 else 0.0,
    }


async def get_weekly_summary(db_path: Optional[str] = None) -> dict:
    """Get last 7 days revenue, expenses, profit, and daily breakdown."""
    today = datetime.now().date()
    start_date = (today - timedelta(days=6)).strftime("%Y-%m-%d")

    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            """
            SELECT DATE(created_at) as dt, SUM(grand_total) as total
            FROM bills
            WHERE DATE(created_at) >= ? AND confirmed = 1
            GROUP BY DATE(created_at)
            """,
            (start_date,),
        )
        sales_rows = {r["dt"]: float(r["total"] or 0) for r in await cursor.fetchall()}

        cursor = await db.execute(
            """
            SELECT DATE(created_at) as dt, SUM(grand_total) as total
            FROM expenses
            WHERE DATE(created_at) >= ?
            GROUP BY DATE(created_at)
            """,
            (start_date,),
        )
        exp_rows = {r["dt"]: float(r["total"] or 0) for r in await cursor.fetchall()}

    days = []
    total_sales = 0.0
    total_expenses = 0.0
    for offset in range(6, -1, -1):
        d = today - timedelta(days=offset)
        ds = d.strftime("%Y-%m-%d")
        s = round(sales_rows.get(ds, 0.0), 2)
        e = round(exp_rows.get(ds, 0.0), 2)
        total_sales += s
        total_expenses += e
        days.append(
            {
                "date": ds,
                "label": d.strftime("%a"),
                "sales": s,
                "expenses": e,
                "profit": round(s - e, 2),
            }
        )

    return {
        "total_sales": round(total_sales, 2),
        "total_expenses": round(total_expenses, 2),
        "profit": round(total_sales - total_expenses, 2),
        "days": days,
    }


async def get_top_items(days: int = 7, db_path: Optional[str] = None) -> list[dict]:
    """Aggregate top selling menu items over the last N days."""
    start_date = (datetime.now().date() - timedelta(days=days - 1)).strftime("%Y-%m-%d")
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            """
            SELECT items_json FROM bills
            WHERE DATE(created_at) >= ? AND confirmed = 1
            """,
            (start_date,),
        )
        rows = await cursor.fetchall()

    totals: dict[str, dict] = {}
    for row in rows:
        for item in json.loads(row["items_json"]):
            name = item.get("name", "unknown")
            if name not in totals:
                totals[name] = {"name": name, "qty": 0, "revenue": 0.0}
            totals[name]["qty"] += int(item.get("qty", 0))
            totals[name]["revenue"] = round(totals[name]["revenue"] + float(item.get("total", 0)), 2)

    return sorted(totals.values(), key=lambda x: x["revenue"], reverse=True)


async def get_sales_by_day(days: int = 30, db_path: Optional[str] = None) -> list[dict]:
    """Return daily sales totals for the last N days."""
    start_date = (datetime.now().date() - timedelta(days=days - 1)).strftime("%Y-%m-%d")
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            """
            SELECT DATE(created_at) as date, SUM(grand_total) as total
            FROM bills
            WHERE DATE(created_at) >= ? AND confirmed = 1
            GROUP BY DATE(created_at)
            ORDER BY date ASC
            """,
            (start_date,),
        )
        rows = await cursor.fetchall()
        return [{"date": r["date"], "total": round(float(r["total"] or 0), 2)} for r in rows]


async def get_price_changes(days: int = 30, db_path: Optional[str] = None) -> list[dict]:
    """Return recent ingredient price changes."""
    start_date = (datetime.now().date() - timedelta(days=days - 1)).strftime("%Y-%m-%d")
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            """
            SELECT ph.id, i.name as ingredient_name, i.unit,
                   ph.old_price, ph.new_price, ph.changed_at
            FROM price_history ph
            JOIN ingredients i ON i.id = ph.ingredient_id
            WHERE DATE(ph.changed_at) >= ?
            ORDER BY ph.changed_at DESC
            """,
            (start_date,),
        )
        rows = await cursor.fetchall()
        result = []
        for r in rows:
            d = dict(r)
            old_p = float(d["old_price"] or 0)
            new_p = float(d["new_price"] or 0)
            d["change_pct"] = round(((new_p - old_p) / old_p) * 100, 1) if old_p > 0 else 0.0
            result.append(d)
        return result


async def get_today_ingredient_usage(db_path: Optional[str] = None) -> dict:
    """Compute today's recipe-based ingredient consumption, restock alerts, and menu recipes."""
    bills = await get_today_bills(db_path)
    sold_counts: dict[str, float] = {}
    for b in bills:
        for item in b["items"]:
            name = str(item.get("name", "")).strip().lower()
            sold_counts[name] = sold_counts.get(name, 0.0) + float(item.get("qty", 0))

    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        ing_cur = await db.execute("SELECT * FROM ingredients ORDER BY name ASC")
        all_ings = [dict(r) for r in await ing_cur.fetchall()]

        cursor = await db.execute(
            """
            SELECT m.name as menu_name, i.name as ingredient_name, i.unit,
                   i.last_price, r.qty_per_unit
            FROM recipes r
            JOIN menu_items m ON m.id = r.menu_item_id
            JOIN ingredients i ON i.id = r.ingredient_id
            ORDER BY m.name ASC
            """
        )
        recipe_rows = [dict(r) for r in await cursor.fetchall()]

    used_map: dict[str, float] = {}
    recipes_by_food: dict[str, list[dict]] = {}
    for row in recipe_rows:
        m_name = row["menu_name"].lower()
        recipes_by_food.setdefault(m_name, []).append(
            {
                "ingredient": row["ingredient_name"],
                "qty_per_unit": row["qty_per_unit"],
                "unit": row["unit"],
            }
        )
        qty_sold = sold_counts.get(m_name, 0.0)
        if qty_sold > 0:
            ing_name = row["ingredient_name"]
            used_map[ing_name] = round(used_map.get(ing_name, 0.0) + qty_sold * float(row["qty_per_unit"]), 2)

    stock_items = []
    for ing in all_ings:
        name = ing["name"]
        current_stock = round(float(ing.get("current_stock") or 0), 2)
        min_stock = round(float(ing.get("min_stock") or 2.0), 2)
        used_today = used_map.get(name, 0.0)
        needs_restock = current_stock <= min_stock
        recommended_buy = round(max(0.0, (min_stock * 2) - current_stock), 1) if needs_restock else 0.0
        stock_items.append(
            {
                "ingredient": name,
                "unit": ing["unit"],
                "used_today": used_today,
                "current_stock": current_stock,
                "min_stock": min_stock,
                "needs_restock": needs_restock,
                "recommended_buy": recommended_buy,
                "last_price": float(ing.get("last_price") or 0),
            }
        )

    stock_items.sort(key=lambda x: (not x["needs_restock"], -x["used_today"]))
    return {
        "stock": stock_items,
        "recipes": [{"food": k, "ingredients": v} for k, v in recipes_by_food.items()],
    }


async def restock_ingredient(
    name: str,
    qty: float,
    price: float | None = None,
    db_path: Optional[str] = None,
) -> dict | None:
    """Add stock to an ingredient (and optionally log an expense if price > 0)."""
    clean_name = name.strip().lower()
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        cur = await db.execute("SELECT * FROM ingredients WHERE LOWER(name) = ?", (clean_name,))
        ing = await cur.fetchone()
        if not ing:
            return None
        new_stock = round(float(ing["current_stock"] or 0) + float(qty), 2)
        unit_price = float(price) if (price is not None and price > 0) else float(ing["last_price"] or 0)
        await db.execute(
            "UPDATE ingredients SET current_stock = ?, last_price = ? WHERE id = ?",
            (new_stock, unit_price, ing["id"]),
        )
        await db.commit()

    if price is not None and price > 0:
        await save_expense(
            items=[{"name": clean_name, "qty": qty, "unit": ing["unit"], "price": price}],
            transcript=f"Restocked {qty} {ing['unit']} {clean_name}",
            db_path=db_path,
        )

    return {
        "ingredient": clean_name,
        "added": qty,
        "current_stock": new_stock,
        "unit": ing["unit"],
    }


async def get_day_summary(date_str: str, db_path: Optional[str] = None) -> dict:
    """Get full sales, expenses, profit, bills, and advice context for a particular date (YYYY-MM-DD)."""
    vendor = await get_or_create_vendor(db_path)
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        b_cur = await db.execute(
            "SELECT * FROM bills WHERE DATE(created_at) = ? AND confirmed = 1 ORDER BY created_at DESC",
            (date_str,),
        )
        bills = []
        for r in await b_cur.fetchall():
            d = dict(r)
            d["items"] = json.loads(d["items_json"])
            bills.append(d)

        e_cur = await db.execute(
            "SELECT * FROM expenses WHERE DATE(created_at) = ? ORDER BY created_at DESC",
            (date_str,),
        )
        expenses = []
        for r in await e_cur.fetchall():
            d = dict(r)
            d["items"] = json.loads(d["items_json"])
            expenses.append(d)

    total_sales = round(sum(b["grand_total"] for b in bills), 2)
    total_expenses = round(sum(e["grand_total"] for e in expenses), 2)
    profit = round(total_sales - total_expenses, 2)
    daily_target = float(vendor.get("daily_target", 2000.0))

    item_totals: dict[str, dict] = {}
    for b in bills:
        for it in b["items"]:
            nm = it.get("name", "item")
            if nm not in item_totals:
                item_totals[nm] = {"name": nm, "qty": 0, "revenue": 0.0}
            item_totals[nm]["qty"] += int(it.get("qty", 0))
            item_totals[nm]["revenue"] = round(item_totals[nm]["revenue"] + float(it.get("total", 0)), 2)

    top_items = sorted(item_totals.values(), key=lambda x: x["revenue"], reverse=True)
    return {
        "date": date_str,
        "total_sales": total_sales,
        "total_expenses": total_expenses,
        "profit": profit,
        "bills_count": len(bills),
        "expenses_count": len(expenses),
        "daily_target": daily_target,
        "target_met": total_sales >= daily_target,
        "target_pct": round((total_sales / daily_target * 100), 1) if daily_target > 0 else 0.0,
        "bills": bills,
        "expenses": expenses,
        "top_items": top_items,
    }


async def get_transactions(
    tx_type: str = "all",
    date_str: str | None = None,
    product: str | None = None,
    limit: int = 100,
    db_path: Optional[str] = None,
) -> list[dict]:
    """Return unified, filterable transaction history (sales & expenses)."""
    results = []
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        if tx_type in ("all", "sale"):
            q = "SELECT * FROM bills WHERE confirmed = 1"
            params: list = []
            if date_str:
                q += " AND DATE(created_at) = ?"
                params.append(date_str)
            q += " ORDER BY created_at DESC LIMIT ?"
            params.append(limit)
            cur = await db.execute(q, params)
            for r in await cur.fetchall():
                items = json.loads(r["items_json"])
                if product and not any(product.lower() in it["name"].lower() for it in items):
                    continue
                results.append(
                    {
                        "id": r["id"],
                        "type": "sale",
                        "items": items,
                        "grand_total": float(r["grand_total"]),
                        "transcript": r["transcript"],
                        "created_at": r["created_at"],
                    }
                )
        if tx_type in ("all", "expense"):
            q = "SELECT * FROM expenses WHERE 1=1"
            params = []
            if date_str:
                q += " AND DATE(created_at) = ?"
                params.append(date_str)
            q += " ORDER BY created_at DESC LIMIT ?"
            params.append(limit)
            cur = await db.execute(q, params)
            for r in await cur.fetchall():
                items = json.loads(r["items_json"])
                if product and not any(product.lower() in it["name"].lower() for it in items):
                    continue
                results.append(
                    {
                        "id": r["id"],
                        "type": "expense",
                        "items": items,
                        "grand_total": float(r["grand_total"]),
                        "transcript": r["transcript"],
                        "created_at": r["created_at"],
                    }
                )
    results.sort(key=lambda x: x["created_at"] or "", reverse=True)
    return results[:limit]


async def delete_transaction(tx_type: str, tx_id: int, db_path: Optional[str] = None) -> bool:
    """Delete a confirmed bill or expense by ID."""
    table = "bills" if tx_type == "sale" else "expenses"
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        cur = await db.execute(f"DELETE FROM {table} WHERE id = ?", (tx_id,))
        await db.commit()
        return cur.rowcount > 0


async def get_range_report(start_date: str, end_date: str, db_path: Optional[str] = None) -> dict:
    """Compute sales, expenses, profit, top items, and daily breakdown for a date range."""
    vendor = await get_or_create_vendor(db_path)
    daily_target = float(vendor.get("daily_target", 2000.0))
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        b_cur = await db.execute(
            """
            SELECT DATE(created_at) as dt, items_json, grand_total
            FROM bills
            WHERE confirmed = 1 AND DATE(created_at) BETWEEN ? AND ?
            ORDER BY dt ASC
            """,
            (start_date, end_date),
        )
        bills = await b_cur.fetchall()

        e_cur = await db.execute(
            """
            SELECT DATE(created_at) as dt, grand_total
            FROM expenses
            WHERE DATE(created_at) BETWEEN ? AND ?
            ORDER BY dt ASC
            """,
            (start_date, end_date),
        )
        exps = await e_cur.fetchall()

    daily_map: dict[str, dict] = {}
    item_totals: dict[str, dict] = {}
    total_sales = 0.0
    total_expenses = 0.0

    for b in bills:
        dt = b["dt"]
        amt = float(b["grand_total"] or 0)
        total_sales += amt
        daily_map.setdefault(dt, {"date": dt, "sales": 0.0, "expenses": 0.0, "profit": 0.0})
        daily_map[dt]["sales"] = round(daily_map[dt]["sales"] + amt, 2)
        for it in json.loads(b["items_json"]):
            nm = it.get("name", "item")
            item_totals.setdefault(nm, {"name": nm, "qty": 0, "revenue": 0.0})
            item_totals[nm]["qty"] += int(it.get("qty", 0))
            item_totals[nm]["revenue"] = round(item_totals[nm]["revenue"] + float(it.get("total", 0)), 2)

    for e in exps:
        dt = e["dt"]
        amt = float(e["grand_total"] or 0)
        total_expenses += amt
        daily_map.setdefault(dt, {"date": dt, "sales": 0.0, "expenses": 0.0, "profit": 0.0})
        daily_map[dt]["expenses"] = round(daily_map[dt]["expenses"] + amt, 2)

    days_list = []
    target_met_days = 0
    for dt in sorted(daily_map.keys()):
        row = daily_map[dt]
        row["profit"] = round(row["sales"] - row["expenses"], 2)
        if row["sales"] >= daily_target:
            target_met_days += 1
        days_list.append(row)

    return {
        "start_date": start_date,
        "end_date": end_date,
        "total_sales": round(total_sales, 2),
        "total_expenses": round(total_expenses, 2),
        "profit": round(total_sales - total_expenses, 2),
        "days_count": len(days_list),
        "target_met_days": target_met_days,
        "daily_target": daily_target,
        "days": days_list,
        "top_items": sorted(item_totals.values(), key=lambda x: x["revenue"], reverse=True),
        "price_changes": await get_price_changes(days=30, db_path=db_path),
    }


async def get_weekday_averages(weekday_num: int, db_path: Optional[str] = None) -> dict:
    """
    Compute average item quantities sold on a given Python weekday (0=Mon .. 6=Sun).
    SQLite strftime('%w') uses 0=Sun, 1=Mon .. 6=Sat.
    """
    sqlite_w = str((weekday_num + 1) % 7)
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        db.row_factory = aiosqlite.Row
        cur = await db.execute(
            """
            SELECT DATE(created_at) as dt, items_json
            FROM bills
            WHERE confirmed = 1 AND strftime('%w', created_at) = ?
            """,
            (sqlite_w,),
        )
        rows = await cur.fetchall()

    dates_seen = set()
    totals: dict[str, float] = {}
    for r in rows:
        dates_seen.add(r["dt"])
        for it in json.loads(r["items_json"]):
            nm = str(it.get("name", "")).lower()
            totals[nm] = totals.get(nm, 0.0) + float(it.get("qty", 0))

    num_days = len(dates_seen)
    if num_days == 0:
        return {"days_sampled": 0, "averages": {}}
    return {
        "days_sampled": num_days,
        "averages": {k: round(v / num_days, 1) for k, v in totals.items()},
    }


async def reset_demo_database(db_path: Optional[str] = None) -> None:
    """Wipe all tables so seed_demo_data() can restore clean demo data."""
    db_path = _db(db_path)
    async with aiosqlite.connect(db_path) as db:
        await db.executescript(
            """
            DELETE FROM price_history;
            DELETE FROM recipes;
            DELETE FROM bills;
            DELETE FROM expenses;
            DELETE FROM ingredients;
            DELETE FROM menu_items;
            DELETE FROM vendor_config;
            """
        )
        await db.commit()

