from __future__ import annotations

from datetime import datetime, timedelta
import csv
import io
import os
import sys
from contextlib import asynccontextmanager
from typing import Any, Dict, List, Optional

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, File, HTTPException, Request, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.database import (
    add_ingredient,
    add_menu_item,
    add_recipe,
    clear_demo_transactions,
    confirm_bill,
    create_stall,
    delete_menu_item,
    delete_stall,
    delete_transaction,
    get_day_summary,
    get_menu_items,
    get_or_create_vendor,
    get_price_changes,
    get_range_report,
    get_sales_by_day,
    get_today_bills,
    get_today_expenses,
    get_today_ingredient_usage,
    get_today_summary,
    get_top_items,
    get_transactions,
    get_weekday_averages,
    get_weekly_summary,
    init_db,
    list_stalls,
    remove_recipe,
    reset_demo_database,
    restock_ingredient,
    save_bill,
    save_expense,
    switch_stall,
    update_menu_item,
    update_vendor,
)
from app.intelligence import (
    answer_assistant_question,
    generate_advice,
    generate_procurement_plan,
    get_upcoming_festivals,
    parse_transcript,
)
from app.seed_data import seed_demo_data
from app.tts_client import synthesize_speech
from app.weather import get_weather
from app.wispr_client import transcribe_with_wispr

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    await seed_demo_data()
    yield


app = FastAPI(title="VoiceDhanda API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


class ParseRequest(BaseModel):
    transcript: str
    language: Optional[str] = None


class BillRequest(BaseModel):
    items: List[Dict[str, Any]]
    transcript: str = ""
    confirmed: bool = False


class ExpenseRequest(BaseModel):
    items: List[Dict[str, Any]]
    transcript: str = ""


class MenuItemRequest(BaseModel):
    name: str
    price: float
    hindi_name: str = ""
    category: str = "snack"


class RestockRequest(BaseModel):
    ingredient: str
    qty: float
    price: float = 0.0


class AssistantRequest(BaseModel):
    question: str
    language: Optional[str] = None


class IngredientRequest(BaseModel):
    name: str
    unit: str = "kg"
    last_price: float = 0.0
    current_stock: float = 5.0
    min_stock: float = 2.0


class RecipeRequest(BaseModel):
    food: str
    ingredient: str
    qty_per_unit: float


@app.get("/api/health")
async def api_health():
    return {
        "status": "ok",
        "gemini": bool(os.getenv("GEMINI_API_KEY", "").strip()),
        "weather": bool(os.getenv("OPENWEATHER_API_KEY", "").strip()),
        "sarvam": bool(os.getenv("SARVAM_API_KEY", "").strip()),
        "wispr": bool(os.getenv("WISPR_API_KEY", "").strip()),
    }


@app.get("/api/setup")
async def api_get_setup():
    return await get_or_create_vendor()


@app.post("/api/setup")
async def api_post_setup(request: Request):
    data = await request.json()
    return await update_vendor(data)


@app.post("/api/transcribe")
async def api_transcribe(file: UploadFile = File(...), language: str = "auto"):
    audio_bytes = await file.read()
    return await transcribe_with_wispr(audio_bytes, language=language)


@app.get("/api/tts")
async def api_tts(text: str, lang: str = "hi-IN"):
    audio_bytes = await synthesize_speech(text, language=lang)
    if not audio_bytes:
        raise HTTPException(status_code=503, detail="TTS unavailable")
    return Response(content=audio_bytes, media_type="audio/mpeg")


@app.post("/api/parse")
async def api_parse(payload: ParseRequest):
    menu_items = await get_menu_items()
    parsed = await parse_transcript(payload.transcript, menu_items)
    if parsed.get("intent") == "query":
        summary = await get_today_summary()
        vendor = await get_or_create_vendor()
        if payload.language:
            vendor["language"] = payload.language
        weather = await get_weather(vendor.get("lat"), vendor.get("lon"))
        festivals = get_upcoming_festivals()
        top_items = await get_top_items()
        price_changes = await get_price_changes()
        advice = await generate_advice(
            summary, weather, festivals, vendor, top_items, price_changes
        )
        parsed["response_text"] = advice
    return parsed


@app.post("/api/bill")
async def api_create_bill(payload: BillRequest):
    if not payload.items:
        raise HTTPException(status_code=400, detail="Bill must include at least one item")
    return await save_bill(payload.items, payload.transcript, payload.confirmed)


@app.post("/api/bill/{bill_id}/confirm")
async def api_confirm_bill(bill_id: int):
    bill = await confirm_bill(bill_id)
    if not bill:
        raise HTTPException(status_code=404, detail="Bill not found")
    return bill


@app.get("/api/bills/today")
async def api_bills_today():
    return await get_today_bills()


@app.post("/api/expense")
async def api_create_expense(payload: ExpenseRequest):
    if not payload.items:
        raise HTTPException(status_code=400, detail="Expense must include at least one item")
    return await save_expense(payload.items, payload.transcript)


@app.get("/api/expenses/today")
async def api_expenses_today():
    return await get_today_expenses()


@app.get("/api/summary/today")
async def api_summary_today():
    return await get_today_summary()


@app.get("/api/summary/weekly")
async def api_summary_weekly():
    return await get_weekly_summary()


@app.get("/api/summary/top-items")
async def api_summary_top_items():
    return await get_top_items()


@app.get("/api/summary/by-day")
async def api_summary_by_day():
    return await get_sales_by_day()


@app.get("/api/prices")
async def api_prices():
    return await get_price_changes()


@app.get("/api/inventory")
async def api_inventory():
    return await get_today_ingredient_usage()


@app.post("/api/ingredients")
async def api_add_ingredient(payload: IngredientRequest):
    return await add_ingredient(
        name=payload.name,
        unit=payload.unit,
        last_price=payload.last_price,
        current_stock=payload.current_stock,
        min_stock=payload.min_stock,
    )


@app.post("/api/recipes")
async def api_add_recipe(payload: RecipeRequest):
    if payload.qty_per_unit <= 0:
        raise HTTPException(status_code=400, detail="Quantity per unit must be positive")
    res = await add_recipe(payload.food, payload.ingredient, payload.qty_per_unit)
    if not res:
        raise HTTPException(status_code=404, detail="Menu item or ingredient not found")
    return res


@app.delete("/api/recipes")
async def api_remove_recipe(food: str, ingredient: str):
    ok = await remove_recipe(food, ingredient)
    if not ok:
        raise HTTPException(status_code=404, detail="Recipe link not found")
    return {"deleted": True, "food": food, "ingredient": ingredient}


@app.post("/api/restock")
async def api_restock(payload: RestockRequest):
    if payload.qty <= 0:
        raise HTTPException(status_code=400, detail="Restock quantity must be positive")
    updated = await restock_ingredient(
        name=payload.ingredient,
        qty=payload.qty,
        price=payload.price if payload.price > 0 else None,
    )
    if not updated:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    return updated


@app.get("/api/summary/date")
async def api_summary_by_date(date: str):
    day_data = await get_day_summary(date)
    vendor = await get_or_create_vendor()
    weather = await get_weather(vendor.get("lat"), vendor.get("lon"))
    festivals = get_upcoming_festivals()
    price_changes = await get_price_changes()
    advice_text = await generate_advice(
        day_data, weather, festivals, vendor, day_data.get("top_items"), price_changes
    )
    day_data["advice"] = advice_text
    return day_data


@app.get("/api/festivals")
async def api_festivals():
    return get_upcoming_festivals(days=30)


@app.get("/api/advice")
async def api_advice():
    summary = await get_today_summary()
    vendor = await get_or_create_vendor()
    weather = await get_weather(vendor.get("lat"), vendor.get("lon"))
    festivals = get_upcoming_festivals()
    top_items = await get_top_items()
    price_changes = await get_price_changes()
    advice_text = await generate_advice(
        summary, weather, festivals, vendor, top_items, price_changes
    )
    return {
        "advice": advice_text,
        "weather": weather,
        "festivals": festivals,
        "gemini_enabled": bool(os.getenv("GEMINI_API_KEY", "").strip()),
    }


@app.get("/api/menu")
async def api_get_menu():
    return await get_menu_items()


@app.post("/api/menu")
async def api_add_menu(payload: MenuItemRequest):
    return await add_menu_item(
        name=payload.name,
        price=payload.price,
        hindi_name=payload.hindi_name,
        category=payload.category,
    )


@app.put("/api/menu/{item_id}")
async def api_update_menu(item_id: int, payload: MenuItemRequest):
    updated = await update_menu_item(item_id, payload.name, payload.price, payload.category)
    if not updated:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return updated


@app.delete("/api/menu/{item_id}")
async def api_delete_menu(item_id: int):
    ok = await delete_menu_item(item_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return {"deleted": True}


@app.get("/api/transactions")
async def api_transactions(
    type: str = "all",
    date: Optional[str] = None,
    product: Optional[str] = None,
):
    return await get_transactions(tx_type=type, date_str=date, product=product)


@app.delete("/api/transactions/{tx_type}/{tx_id}")
async def api_delete_transaction(tx_type: str, tx_id: int):
    if tx_type not in ("sale", "expense"):
        raise HTTPException(status_code=400, detail="Invalid transaction type")
    ok = await delete_transaction(tx_type, tx_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return {"deleted": True}


@app.get("/api/reports")
async def api_reports(start: Optional[str] = None, end: Optional[str] = None):
    today = datetime.now().date()
    end_dt = end or today.strftime("%Y-%m-%d")
    start_dt = start or (today - timedelta(days=6)).strftime("%Y-%m-%d")
    return await get_range_report(start_dt, end_dt)


@app.get("/api/reports/export.csv")
async def api_reports_csv(start: Optional[str] = None, end: Optional[str] = None):
    today = datetime.now().date()
    end_dt = end or today.strftime("%Y-%m-%d")
    start_dt = start or (today - timedelta(days=6)).strftime("%Y-%m-%d")
    report = await get_range_report(start_dt, end_dt)
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["Date", "Sales (INR)", "Expenses (INR)", "Estimated Profit (INR)"])
    for d in report["days"]:
        writer.writerow([d["date"], d["sales"], d["expenses"], d["profit"]])
    return Response(
        content=buf.getvalue(),
        media_type="text/csv",
        headers={"Content-Disposition": f'attachment; filename="voicedhanda-report-{start_dt}-to-{end_dt}.csv"'},
    )


@app.get("/api/procurement")
async def api_procurement(language: Optional[str] = None):
    tomorrow = datetime.now() + timedelta(days=1)
    tomorrow_name = tomorrow.strftime("%A")
    weekday_stats = await get_weekday_averages(tomorrow.weekday())
    inventory = await get_today_ingredient_usage()
    vendor = await get_or_create_vendor()
    if language:
        vendor["language"] = language
    weather = await get_weather(vendor.get("lat"), vendor.get("lon"))
    festivals = get_upcoming_festivals()
    price_changes = await get_price_changes()
    return await generate_procurement_plan(
        tomorrow_name, weekday_stats, inventory, weather, festivals, price_changes, vendor
    )


@app.post("/api/assistant")
async def api_assistant(payload: AssistantRequest):
    summary = await get_today_summary()
    weekly = await get_weekly_summary()
    top_items = await get_top_items()
    inventory = await get_today_ingredient_usage()
    price_changes = await get_price_changes()
    vendor = await get_or_create_vendor()
    if payload.language:
        vendor["language"] = payload.language
    tomorrow = datetime.now() + timedelta(days=1)
    weekday_stats = await get_weekday_averages(tomorrow.weekday())
    weather = await get_weather(vendor.get("lat"), vendor.get("lon"))
    festivals = get_upcoming_festivals()
    procurement = await generate_procurement_plan(
        tomorrow.strftime("%A"), weekday_stats, inventory, weather, festivals, price_changes, vendor
    )
    return await answer_assistant_question(
        payload.question,
        {
            "summary": summary,
            "weekly": weekly,
            "top_items": top_items,
            "inventory": inventory,
            "procurement": procurement,
            "price_changes": price_changes,
            "language": payload.language or vendor.get("language", "en-IN"),
        },
    )


@app.post("/api/demo/reset")
async def api_demo_reset():
    await reset_demo_database()
    await seed_demo_data()
    return {"reset": True}


@app.post("/api/stall/fresh")
async def api_stall_fresh():
    await clear_demo_transactions()
    return {"fresh": True}


class CreateStallRequest(BaseModel):
    shop_name: str
    city: str = "Chennai"
    language: str = "hi-IN"
    daily_target: float = 2000.0
    fresh: bool = True


@app.get("/api/stalls")
async def api_list_stalls():
    return list_stalls()


@app.post("/api/stalls")
async def api_create_stall(payload: CreateStallRequest):
    return await create_stall(
        shop_name=payload.shop_name,
        city=payload.city,
        language=payload.language,
        daily_target=payload.daily_target,
        fresh=payload.fresh,
    )


@app.post("/api/stalls/{stall_id}/activate")
async def api_activate_stall(stall_id: str):
    res = await switch_stall(stall_id)
    if not res:
        raise HTTPException(status_code=404, detail="Stall not found")
    return res


@app.delete("/api/stalls/{stall_id}")
async def api_delete_stall(stall_id: str):
    if stall_id == "demo":
        raise HTTPException(status_code=400, detail="Built-in Demo stall cannot be deleted")
    res = delete_stall(stall_id)
    if not res:
        raise HTTPException(status_code=404, detail="Stall not found")
    return res


@app.get("/")
async def serve_index():
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))


@app.get("/{full_path:path}")
async def serve_spa(full_path: str):
    if full_path.startswith("api/") or full_path.startswith("static/"):
        raise HTTPException(status_code=404, detail="Not found")
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("APP_PORT", "3000"))
    uvicorn.run(app, host="0.0.0.0", port=port)
