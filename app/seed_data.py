import json
import random
from datetime import datetime, timedelta
import aiosqlite
from app.database import DB_PATH


async def seed_demo_data(db_path: str = DB_PATH) -> None:
    """
    Seed 14 days of realistic street vendor demo data if the database is empty.
    Uses a fixed random seed (42) for reproducible hackathon demos.
    """
    async with aiosqlite.connect(db_path) as db:
        cursor = await db.execute("SELECT COUNT(*) FROM bills")
        count = (await cursor.fetchone())[0]
        if count > 0:
            return

        rng = random.Random(42)

        # 1. Vendor config
        await db.execute(
            """
            INSERT INTO vendor_config (shop_name, city, lat, lon, daily_target, language)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            ("Raju Tea Stall", "Chennai", 13.0827, 80.2707, 2000.0, "hi-IN"),
        )

        # 2. Menu items
        menu_seed = [
            ("chai", "चाय", 15.0, "beverage"),
            ("coffee", "कॉफी", 20.0, "beverage"),
            ("samosa", "समोसा", 15.0, "snack"),
            ("bajji", "भज्जी", 10.0, "snack"),
            ("vada", "वड़ा", 12.0, "snack"),
            ("lemon_soda", "नींबू सोडा", 15.0, "beverage"),
        ]
        menu_ids = {}
        for name, hindi, price, cat in menu_seed:
            cur = await db.execute(
                "INSERT INTO menu_items (name, hindi_name, price, category, active) VALUES (?, ?, ?, ?, 1)",
                (name, hindi, price, cat),
            )
            menu_ids[name] = cur.lastrowid

        # 3. Ingredients (name, unit, last_price, current_stock, min_stock)
        ing_seed = [
            ("tea_leaves", "kg", 320.0, 2.5, 1.0),
            ("milk", "litre", 60.0, 1.5, 3.0),
            ("sugar", "kg", 45.0, 4.0, 2.0),
            ("coffee_powder", "kg", 450.0, 1.2, 0.5),
            ("oil", "litre", 140.0, 3.5, 2.0),
            ("maida", "kg", 42.0, 5.0, 2.0),
            ("potatoes", "kg", 30.0, 1.8, 3.0),
            ("besan", "kg", 80.0, 3.0, 1.5),
            ("lemons", "piece", 5.0, 8.0, 15.0),
        ]
        ing_ids = {}
        for name, unit, price, stock, min_stk in ing_seed:
            cur = await db.execute(
                "INSERT INTO ingredients (name, unit, last_price, current_stock, min_stock) VALUES (?, ?, ?, ?, ?)",
                (name, unit, price, stock, min_stk),
            )
            ing_ids[name] = cur.lastrowid

        # 4. Recipes linking menu items to ingredients
        recipes_seed = [
            ("chai", "tea_leaves", 0.005),
            ("chai", "milk", 0.1),
            ("chai", "sugar", 0.015),
            ("coffee", "coffee_powder", 0.006),
            ("coffee", "milk", 0.12),
            ("coffee", "sugar", 0.015),
            ("samosa", "maida", 0.04),
            ("samosa", "potatoes", 0.06),
            ("samosa", "oil", 0.02),
            ("bajji", "besan", 0.03),
            ("bajji", "oil", 0.02),
            ("vada", "besan", 0.04),
            ("vada", "oil", 0.02),
            ("lemon_soda", "lemons", 1.0),
            ("lemon_soda", "sugar", 0.02),
        ]
        for m_name, i_name, qty in recipes_seed:
            await db.execute(
                "INSERT INTO recipes (menu_item_id, ingredient_id, qty_per_unit) VALUES (?, ?, ?)",
                (menu_ids[m_name], ing_ids[i_name], qty),
            )

        # 5. 14 days of bills and expenses
        today = datetime.now()
        menu_prices = {m[0]: m[2] for m in menu_seed}
        item_names = list(menu_prices.keys())

        for days_ago in range(13, -1, -1):
            day_dt = today - timedelta(days=days_ago)
            is_weekend = day_dt.weekday() >= 5
            num_bills = rng.randint(11, 15) if is_weekend else rng.randint(8, 12)
            # Keep today slightly lighter before live demo adds bills
            if days_ago == 0:
                num_bills = 8

            for b_idx in range(num_bills):
                hour = rng.randint(7, 20)
                minute = rng.randint(0, 59)
                bill_time = day_dt.replace(hour=hour, minute=minute, second=0).strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
                num_items = rng.randint(1, 3)
                chosen = rng.sample(item_names, num_items)
                items_list = []
                grand_total = 0.0
                for cname in chosen:
                    qty = rng.randint(2, 10)
                    price = menu_prices[cname]
                    line_total = round(qty * price, 2)
                    grand_total += line_total
                    items_list.append(
                        {"name": cname, "qty": qty, "price": price, "total": line_total}
                    )
                transcript = ", ".join(f"{it['qty']} {it['name']}" for it in items_list) + " becha"
                await db.execute(
                    """
                    INSERT INTO bills (items_json, grand_total, transcript, confirmed, created_at)
                    VALUES (?, ?, ?, 1, ?)
                    """,
                    (json.dumps(items_list), round(grand_total, 2), transcript, bill_time),
                )

            # 1-2 expenses per day
            num_exp = rng.randint(1, 2)
            for e_idx in range(num_exp):
                exp_time = day_dt.replace(hour=6 + e_idx * 2, minute=30, second=0).strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
                ing_choice = rng.sample(ing_seed, rng.randint(1, 3))
                exp_items = []
                exp_total = 0.0
                for ing_name, unit, base_price, _, _ in ing_choice:
                    qty = rng.randint(2, 6) if unit != "piece" else rng.randint(20, 40)
                    line_total = round(qty * base_price, 2)
                    exp_total += line_total
                    exp_items.append(
                        {
                            "name": ing_name,
                            "qty": qty,
                            "unit": unit,
                            "price": base_price,
                            "total": line_total,
                        }
                    )
                exp_transcript = ", ".join(
                    f"{it['qty']} {it['unit']} {it['name']}" for it in exp_items
                ) + " kharida"
                await db.execute(
                    """
                    INSERT INTO expenses (items_json, grand_total, transcript, created_at)
                    VALUES (?, ?, ?, ?)
                    """,
                    (json.dumps(exp_items), round(exp_total, 2), exp_transcript, exp_time),
                )

        # 6. Price history alerts
        milk_change_dt = (today - timedelta(days=2)).strftime("%Y-%m-%d 07:15:00")
        potato_change_dt = (today - timedelta(days=4)).strftime("%Y-%m-%d 06:45:00")
        await db.execute(
            "INSERT INTO price_history (ingredient_id, old_price, new_price, changed_at) VALUES (?, ?, ?, ?)",
            (ing_ids["milk"], 55.0, 60.0, milk_change_dt),
        )
        await db.execute(
            "INSERT INTO price_history (ingredient_id, old_price, new_price, changed_at) VALUES (?, ?, ?, ?)",
            (ing_ids["potatoes"], 25.0, 30.0, potato_change_dt),
        )

        await db.commit()
