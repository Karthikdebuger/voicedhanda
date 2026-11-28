from __future__ import annotations

import json
import os
import re
from datetime import datetime, timedelta

INDIAN_FESTIVALS = {
    "2026-11-28": "Kartik Purnima / Guru Nanak Jayanti Weekend",
    "2026-12-25": "Christmas",
    "2027-01-13": "Lohri",
    "2027-01-14": "Makar Sankranti / Pongal",
    "2027-01-26": "Republic Day",
    "2027-03-14": "Holi",
    "2027-03-30": "Ugadi / Gudi Padwa",
    "2027-04-06": "Ram Navami",
    "2027-04-14": "Tamil New Year / Vishu",
    "2027-08-15": "Independence Day",
    "2027-08-16": "Janmashtami",
    "2027-09-21": "Ganesh Chaturthi",
    "2027-10-02": "Gandhi Jayanti",
    "2027-10-07": "Dussehra",
    "2027-10-26": "Diwali",
    "2027-11-01": "Chhath Puja",
    "2027-11-19": "Guru Nanak Jayanti",
    "2027-12-25": "Christmas",
}


def get_upcoming_festivals(days: int = 7) -> list[dict]:
    """Return Indian festivals occurring within the next N days."""
    today = datetime.now().date()
    upcoming = []
    for offset in range(0, days + 1):
        d = today + timedelta(days=offset)
        ds = d.strftime("%Y-%m-%d")
        if ds in INDIAN_FESTIVALS:
            upcoming.append(
                {
                    "date": ds,
                    "name": INDIAN_FESTIVALS[ds],
                    "days_away": offset,
                }
            )
    return upcoming


def _normalize_number_words(text: str) -> str:
    """Convert common English/Hindi/Tamil/Kannada spoken number words into digits."""
    word_map = {
        "one": "1", "two": "2", "three": "3", "four": "4", "five": "5",
        "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10",
        "ek": "1", "do": "2", "teen": "3", "char": "4", "paanch": "5", "panch": "5",
        "onnu": "1", "rendu": "2", "moonu": "3", "naalu": "4", "anju": "5",
        "ondu": "1", "eradu": "2", "mooru": "3", "nalku": "4", "aidu": "5",
    }
    words = text.split()
    return " ".join(word_map.get(w, w) for w in words)


def _keyword_parse_transcript(transcript: str, menu_items: list[dict]) -> dict:
    """
    Deterministic keyword/regex fallback parser when GEMINI_API_KEY is not set.
    Handles navigation, setup, ingredient/recipe creation, restock, billing, expense, and query.
    """
    text = _normalize_number_words(transcript.lower().strip())

    # 1. Navigation commands (only when no quantities/numbers are present)
    if not re.search(r"\d", text):
        nav_map = {
            "dashboard": ["dashboard", "home", "முகப்பு", "ಡ್ಯಾಶ್", "डॉशबोर्ड", "होम"],
            "billing": ["billing", "bill counter", "பில்லிங்", "ಬಿಲ್ಲಿಂಗ್", "बिलिंग"],
            "expenses": ["expenses", "expense", "history", "transactions", "செலவு", "ಖರ್ಚು", "खर्च"],
            "inventory": ["inventory", "stock", "சரக்கு", "ದಾಸ್ತಾನು", "स्टॉक"],
            "insights": ["insights", "procurement", "buying plan", "ஆலோசனை", "ಸಲಹೆ"],
            "reports": ["reports", "report", "அறிக்கை", "ವರದಿ", "रिपोर्ट"],
            "assistant": ["advisor", "assistant", "ai", "ஆலோசகர்", "ಸಲಹೆಗಾರ"],
            "settings": ["settings", "menu settings", "அமைப்புகள்", "ಸೆಟ್ಟಿಂಗ್", "सेटिंग"],
        }
        if any(p in text for p in ["open ", "go to ", "show ", "switch ", "திற", "ತೆರೆ", "खोलो", "दिखाओ"]) or len(text.split()) <= 2:
            for view_name, kws in nav_map.items():
                if any(kw in text for kw in kws):
                    return {"intent": "navigate", "view": view_name, "items": [], "source": "fallback"}

    # 2. Add Ingredient by voice: "add ingredient ginger 3 kg"
    if "ingredient" in text:
        m = re.search(r"(?:add|new)?\s*ingredient\s+([a-zA-Z_]+)\s+(\d+(?:\.\d+)?)\s*(kg|litre|liter|piece|l)?", text)
        if m:
            unit = m.group(3) or "kg"
            if unit in ("l", "liter"):
                unit = "litre"
            return {
                "intent": "add_ingredient",
                "items": [{"name": m.group(1), "current_stock": float(m.group(2)), "unit": unit}],
                "source": "fallback",
            }

    # 3. Add Recipe by voice: "add recipe chai jaggery 0.02"
    if "recipe" in text:
        m = re.search(r"(?:add|link)?\s*recipe\s+([a-zA-Z_]+)\s+([a-zA-Z_]+)\s+(\d+(?:\.\d+)?)", text)
        if m:
            return {
                "intent": "add_recipe",
                "items": [{"food": m.group(1), "ingredient": m.group(2), "qty_per_unit": float(m.group(3))}],
                "source": "fallback",
            }

    query_keywords = [
        "hisaab", "hisab", "profit", "kamaya", "kitna", "bata",
        "advice", "summary", "report", "kal", "tomorrow", "kya lena",
        "margin", "weather", "total", "aaj ka",
        "கணக்கு", "லாபம்", "இன்றைய",
        "ಲೆಕ್ಕ", "ಲಾಭ", "ಇಂದಿನ",
        "లెక్క", "లాభం", "ఈ రోజు",
    ]
    expense_keywords = [
        "kharida", "kharid", "liya", "liye", "mila", "mile",
        "bought", "cost", "expense", "kharcha", "doodh", "milk",
        "sugar", "cheeni", "oil", "tel", "maida", "potato", "aloo",
        "besan", "tea_leaves", "chai patti", "patti", "lemon", "nimbu",
    ]

    # Check if it's a voice setup command (e.g., "target 3000" or "add poha 25")
    if "target" in text and re.search(r"\d+", text):
        nums = [float(n) for n in re.findall(r"\d+(?:\.\d+)?", text)]
        return {
            "intent": "setup",
            "items": [{"type": "target", "daily_target": nums[0]}],
            "query_text": "",
            "source": "fallback",
        }
    if text.startswith("add ") and re.search(r"\d+", text):
        m = re.match(r"add\s+([a-zA-Z_\s]+?)\s+(\d+(?:\.\d+)?)", text)
        if m:
            return {
                "intent": "setup",
                "items": [{"type": "menu", "name": m.group(1).strip().replace(" ", "_"), "price": float(m.group(2))}],
                "query_text": "",
                "source": "fallback",
            }

    # Check if it's a restock command
    if "restock" in text or "stock add" in text or "bharo" in text:
        known_ings = {
            "doodh": "milk", "milk": "milk", "பால்": "milk",
            "cheeni": "sugar", "sugar": "sugar",
            "tel": "oil", "oil": "oil",
            "maida": "maida",
            "aloo": "potatoes", "potato": "potatoes", "potatoes": "potatoes",
            "besan": "besan",
            "patti": "tea_leaves", "tea": "tea_leaves",
            "nimbu": "lemons", "lemon": "lemons", "lemons": "lemons",
            "coffee": "coffee_powder",
        }
        nums = [float(n) for n in re.findall(r"\d+(?:\.\d+)?", text)]
        for kw, ing_name in known_ings.items():
            if kw in text:
                return {
                    "intent": "restock",
                    "items": [{"ingredient": ing_name, "qty": nums[0] if nums else 5.0}],
                    "query_text": "",
                    "source": "fallback",
                }

    # Check if it's a query
    if any(kw in text for kw in query_keywords) and not any(
        w in text for w in ["becha", "bika", "sold", "bill", "kharida", "liya", "mila"]
    ):
        return {
            "intent": "query",
            "items": [],
            "query_text": transcript,
            "source": "fallback",
        }

    # Check if it's an expense
    is_expense = any(kw in text for kw in expense_keywords)
    if is_expense and not any(w in text for w in ["becha", "bika", "sold", "bill"]):
        known_ingredients = {
            "doodh": ("milk", "litre", 60),
            "milk": ("milk", "litre", 60),
            "cheeni": ("sugar", "kg", 45),
            "sugar": ("sugar", "kg", 45),
            "tel": ("oil", "litre", 140),
            "oil": ("oil", "litre", 140),
            "maida": ("maida", "kg", 42),
            "aloo": ("potatoes", "kg", 30),
            "potato": ("potatoes", "kg", 30),
            "potatoes": ("potatoes", "kg", 30),
            "besan": ("besan", "kg", 80),
            "patti": ("tea_leaves", "kg", 320),
            "tea": ("tea_leaves", "kg", 320),
            "nimbu": ("lemons", "piece", 5),
            "lemon": ("lemons", "piece", 5),
            "coffee": ("coffee_powder", "kg", 450),
        }
        items = []
        numbers = [float(n) for n in re.findall(r"\d+(?:\.\d+)?", text)]
        matched_ing = None
        for kw, info in known_ingredients.items():
            if kw in text:
                matched_ing = info
                break

        if matched_ing:
            ing_name, unit, default_price = matched_ing
            qty = numbers[0] if len(numbers) >= 1 else 1
            price = numbers[1] if len(numbers) >= 2 else default_price
            items.append({"name": ing_name, "qty": qty, "unit": unit, "price": price})
        elif numbers:
            qty = numbers[0] if len(numbers) >= 2 else 1
            price = numbers[1] if len(numbers) >= 2 else numbers[0]
            items.append({"name": "supplies", "qty": qty, "unit": "unit", "price": price})

        if items:
            return {
                "intent": "expense",
                "items": items,
                "query_text": "",
                "source": "fallback",
            }

    # Otherwise parse as bill (sales)
    menu_lookup: dict[str, dict] = {}
    for m in menu_items:
        menu_lookup[m["name"].lower()] = m
        if m.get("hindi_name"):
            menu_lookup[m["hindi_name"].lower()] = m

    # Common aliases for street food items
    aliases = {
        "tea": "chai",
        "चाय": "chai",
        "कॉफी": "coffee",
        "समोसा": "samosa",
        "samosas": "samosa",
        "भज्जी": "bajji",
        "bhajji": "bajji",
        "वड़ा": "vada",
        "vadas": "vada",
        "டீ": "chai",
        "காபி": "coffee",
        "சமோசா": "samosa",
        "பஜ்ஜி": "bajji",
        "வடை": "vada",
        "ಚಹಾ": "chai",
        "ಟೀ": "chai",
        "ಕಾಫಿ": "coffee",
        "ಸಮೋಸಾ": "samosa",
        "ಬಜ್ಜಿ": "bajji",
        "ವಡೆ": "vada",
        "టీ": "chai",
        "కాఫీ": "coffee",
        "సమోసా": "samosa",
        "soda": "lemon_soda",
        "leamon": "lemon_soda",
        "leamon soda": "lemon_soda",
        "nimbu pani": "lemon_soda",
        "lemon soda": "lemon_soda",
        "லெமன் சோடா": "lemon_soda",
    }

    parsed_items = []
    # Split by comma, conjunctions, or before "<number> <word>" boundaries
    segments = re.split(r"[,&]|\band\b|\baur\b|\bமற்றும்\b|\bಮತ್ತು\b|(?=\d+\s+\S)", text)
    for seg in segments:
        seg = seg.strip()
        if not seg:
            continue

        matched_menu = None
        for key, m_obj in menu_lookup.items():
            if key in seg or key.replace("_", " ") in seg:
                matched_menu = m_obj
                break
        if not matched_menu:
            for alias, canonical in aliases.items():
                if alias in seg and canonical in menu_lookup:
                    matched_menu = menu_lookup[canonical]
                    break

        if matched_menu:
            nums = [float(n) for n in re.findall(r"\d+(?:\.\d+)?", seg)]
            qty = int(nums[0]) if nums else 1
            parsed_items.append(
                {
                    "name": matched_menu["name"],
                    "qty": qty,
                    "price": float(matched_menu["price"]),
                }
            )

    if parsed_items:
        return {
            "intent": "bill",
            "items": parsed_items,
            "query_text": "",
            "source": "fallback",
        }

    return {
        "intent": "unknown",
        "items": [],
        "query_text": transcript,
        "source": "fallback",
    }


async def parse_transcript(transcript: str, menu_items: list[dict]) -> dict:
    """
    Parse vendor speech into structured intent ('bill', 'expense', 'query', 'setup').
    Uses Gemini Flash if GEMINI_API_KEY is set; otherwise uses keyword fallback.
    """
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        return _keyword_parse_transcript(transcript, menu_items)

    try:
        from google import genai

        client = genai.Client(api_key=api_key)
        menu_context = ", ".join(f"{m['name']} (₹{m['price']})" for m in menu_items)
        system_prompt = (
            "You are a voice business parser for an Indian street food vendor. "
            "Extract intent and items from Hindi, Hinglish, Tamil, Telugu, Bengali, Marathi, or English speech.\n"
            f"Vendor menu: {menu_context}\n\n"
            "Respond ONLY with valid JSON matching one of these shapes:\n"
            '1. Bill (sale): {"intent": "bill", "items": [{"name": "chai", "qty": 5, "price": 15}]}\n'
            '2. Expense (purchase): {"intent": "expense", "items": [{"name": "milk", "qty": 2, "unit": "litre", "price": 60}]}\n'
            '3. Query (question/summary): {"intent": "query", "items": [], "query_text": "..."}\n'
            "Rules: If item price is not spoken, look it up from the vendor menu. Never invent items not mentioned."
        )

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=f"{system_prompt}\n\nTranscript: {transcript}",
            config={"response_mime_type": "application/json"},
        )
        parsed = json.loads(response.text)
        parsed["source"] = "gemini"
        return parsed
    except Exception:
        return _keyword_parse_transcript(transcript, menu_items)


async def generate_advice(
    summary: dict,
    weather: dict,
    festivals: list[dict],
    vendor: dict,
    top_items: list[dict] | None = None,
    price_changes: list[dict] | None = None,
) -> str:
    """
    Generate actionable business advice using Gemini if key is set,
    otherwise return deterministic rule-based advice in simple Hinglish.
    """
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    top_item_name = top_items[0]["name"] if top_items else "chai"

    if api_key:
        try:
            from google import genai

            client = genai.Client(api_key=api_key)
            prompt = (
                f"You are a friendly business advisor for {vendor.get('shop_name', 'an Indian street vendor')} "
                f"in {vendor.get('city', 'India')}.\n"
                f"Today's data: Sales ₹{summary.get('total_sales', 0)}, "
                f"Expenses ₹{summary.get('total_expenses', 0)}, "
                f"Profit ₹{summary.get('profit', 0)}, "
                f"Daily Target ₹{summary.get('daily_target', 2000)}.\n"
                f"Top item: {top_item_name}.\n"
                f"Weather: {weather.get('condition')} ({weather.get('temp')}°C).\n"
                f"Upcoming festivals: {json.dumps(festivals)}.\n"
                f"Recent ingredient price changes: {json.dumps(price_changes or [])}.\n\n"
                "Give 2-3 short, practical sentences of advice in simple Hinglish/Hindi. "
                "Include specific ₹ numbers and one clear action for tomorrow."
            )
            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt,
            )
            if response.text:
                return response.text.strip()
        except Exception:
            pass

    # Rule-based fallback localized by vendor language
    lang = (vendor.get("language") or "hi-IN").lower()
    profit = summary.get("profit", 0)
    target = summary.get("daily_target", 2000)
    sales = summary.get("total_sales", 0)
    tips = []

    if lang.startswith("ta"):
        if profit < 0:
            tips.append(f"இன்று ₹{abs(round(profit))} நஷ்டம். செலவுகளைச் சரிபார்க்கவும்.")
        elif sales >= target:
            tips.append(f"சபாஷ்! இன்றைய இலக்கு ₹{int(target)} தாண்டியது — லாபம் ₹{int(profit)}.")
        else:
            tips.append(f"இன்றைய லாபம் ₹{int(profit)}. {top_item_name} அதிகமாக விற்பனையானது.")
        if festivals:
            tips.append(f"விரைவில் {festivals[0]['name']} வருகிறது — கூடுதல் சரக்கு வைக்கவும்.")
        if weather.get("rain_likely"):
            tips.append("மழை வாய்ப்பு உள்ளது — சூடான டீ மற்றும் பஜ்ஜி தயாராக வைக்கவும்.")
        if price_changes and price_changes[0].get("change_pct", 0) > 0:
            latest = price_changes[0]
            tips.append(f"எச்சரிக்கை: {latest['ingredient_name']} விலை {latest['change_pct']}% உயர்ந்துள்ளது.")
        return " ".join(tips)


    if lang.startswith("en"):
        if profit < 0:
            tips.append(f"Today's net loss is ₹{abs(round(profit))}. Review ingredient expenses and wastage.")
        elif sales >= target:
            tips.append(f"Great job! You beat your ₹{int(target)} target with ₹{int(profit)} profit.")
        else:
            tips.append(f"Today's profit is ₹{int(profit)}. {top_item_name.title()} was your top seller.")
        if festivals:
            tips.append(f"Upcoming festival: {festivals[0]['name']} — stock up on tea and snacks.")
        if weather.get("rain_likely"):
            tips.append("Rain expected — prep extra hot chai and bajji, keep perishables lean.")
        if price_changes and price_changes[0].get("change_pct", 0) > 0:
            latest = price_changes[0]
            tips.append(f"Price alert: {latest['ingredient_name']} rose {latest['change_pct']}% (₹{latest['old_price']} to ₹{latest['new_price']}).")
        return " ".join(tips)


    if lang.startswith("te"):
        if profit < 0:
            tips.append(f"ఈ రోజు ₹{abs(round(profit))} నష్టం వచ్చింది. ఖర్చులు తనిఖీ చేయండి.")
        elif sales >= target:
            tips.append(f"అద్భుతం! ₹{int(target)} లక్ష్యం దాటింది — లాభం ₹{int(profit)}.")
        else:
            tips.append(f"ఈ రోజు లాభం ₹{int(profit)}. {top_item_name} ఎక్కువగా అమ్ముడైంది.")
        return " ".join(tips)


    if lang.startswith("kn"):
        if profit < 0:
            tips.append(f"ಇಂದು ₹{abs(round(profit))} ನಷ್ಟವಾಗಿದೆ. ಖರ್ಚುಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.")
        elif sales >= target:
            tips.append(f"ಅದ್ಭುತ! ₹{int(target)} ಗುರಿ ದಾಟಿದೆ — ಲಾಭ ₹{int(profit)}.")
        else:
            tips.append(f"ಇಂದಿನ ಲಾಭ ₹{int(profit)}. {top_item_name} ಹೆಚ್ಚು ಮಾರಾಟವಾಗಿದೆ.")
        return " ".join(tips)

    if lang.startswith("bn"):
        if profit < 0:
            tips.append(f"আজ ₹{abs(round(profit))} ক্ষতি হয়েছে। খরচ এবং অপচয় পরীক্ষা করুন।")
        elif sales >= target:
            tips.append(f"দারুণ! ₹{int(target)} লক্ষ্য ছাড়িয়ে আজকের লাভ ₹{int(profit)}।")
        else:
            tips.append(f"আজকের লাভ ₹{int(profit)}। {top_item_name} সবচেয়ে বেশি বিক্রি হয়েছে।")
        return " ".join(tips)

    if lang.startswith("mr"):
        if profit < 0:
            tips.append(f"आज ₹{abs(round(profit))} तोटा झाला. खर्च आणि नासाडी तपासा.")
        elif sales >= target:
            tips.append(f"छान! ₹{int(target)} चे लक्ष्य पार करून आज ₹{int(profit)} नफा झाला.")
        else:
            tips.append(f"आजचा नफा ₹{int(profit)} आहे. {top_item_name} सर्वाधिक विकला गेला.")
        return " ".join(tips)


    if profit < 0:
        tips.append(f"Aaj ₹{abs(round(profit))} ka loss hua. Expenses aur wastage check karo.")
    elif sales >= target:
        tips.append(f"Shabaash! Target ₹{int(target)} beat ho gaya — aaj ka profit ₹{int(profit)} raha.")
    else:
        tips.append(f"Aaj ka profit ₹{int(profit)} hai. {top_item_name.title()} sabse zyada bika.")

    if festivals:
        fest = festivals[0]
        tips.append(f"Aage {fest['name']} aa raha hai — chai aur snacks ka extra stock rakhna.")

    if weather.get("rain_likely"):
        tips.append("Baarish expected hai — garam chai aur bajji ki tayari rakho, perishables kam lena.")

    if price_changes:
        latest = price_changes[0]
        if latest.get("change_pct", 0) > 0:
            tips.append(
                f"Alert: {latest['ingredient_name']} ka rate {latest['change_pct']}% badha hai "
                f"(₹{latest['old_price']} → ₹{latest['new_price']})."
            )

    return " ".join(tips)



async def generate_procurement_plan(
    tomorrow_name: str,
    weekday_stats: dict,
    inventory: dict,
    weather: dict,
    festivals: list[dict],
    price_changes: list[dict],
    vendor: dict,
) -> dict:
    """
    Build a transparent, data-backed procurement recommendation for tomorrow.
    All quantities are calculated in Python from weekday averages + recipes + current stock.
    """
    days_sampled = weekday_stats.get("days_sampled", 0)
    averages = weekday_stats.get("averages", {})
    stock_list = inventory.get("stock", [])
    recipes = {r["food"]: r["ingredients"] for r in inventory.get("recipes", [])}

    if days_sampled == 0:
        return {
            "tomorrow": tomorrow_name,
            "days_sampled": 0,
            "has_enough_history": False,
            "summary": "Not enough business history yet. Continue recording sales to unlock personalized insights.",
            "recommendations": [
                {
                    "ingredient": s["ingredient"],
                    "unit": s["unit"],
                    "current_stock": s["current_stock"],
                    "needed_for_tomorrow": 0.0,
                    "recommended_buy": s["recommended_buy"],
                    "reason": "Low-stock threshold rule (no historical weekday sales yet)" if s["needs_restock"] else "Stock above minimum threshold",
                }
                for s in stock_list
                if s["needs_restock"]
            ],
            "weather": weather,
            "festivals": festivals,
        }

    needed_map: dict[str, float] = {}
    for food_name, avg_qty in averages.items():
        for rec in recipes.get(food_name, []):
            ing = rec["ingredient"]
            needed_map[ing] = round(needed_map.get(ing, 0.0) + avg_qty * float(rec["qty_per_unit"]), 2)

    price_map = {p["ingredient_name"]: p for p in (price_changes or [])}
    recs = []
    for s in stock_list:
        ing = s["ingredient"]
        curr = float(s["current_stock"])
        needed = needed_map.get(ing, 0.0)
        min_stk = float(s["min_stock"])
        target_level = max(needed * 1.1, min_stk)
        to_buy = round(max(0.0, target_level - curr), 1)
        if to_buy > 0 or s["needs_restock"]:
            reason_parts = [f"Need ~{needed} {s['unit']} for avg {tomorrow_name} sales"] if needed > 0 else []
            reason_parts.append(f"Current stock: {curr} {s['unit']} (Min: {min_stk})")
            if ing in price_map and price_map[ing].get("change_pct", 0) > 0:
                reason_parts.append(f"Price up {price_map[ing]['change_pct']}% recently")
            recs.append(
                {
                    "ingredient": ing,
                    "unit": s["unit"],
                    "current_stock": curr,
                    "needed_for_tomorrow": needed,
                    "recommended_buy": to_buy,
                    "reason": " • ".join(reason_parts),
                }
            )

    top_foods = sorted(averages.items(), key=lambda x: x[1], reverse=True)[:3]
    avg_desc = ", ".join(f"{int(round(q))} {f}" for f, q in top_foods)
    low_names = ", ".join(f"{r['recommended_buy']} {r['unit']} {r['ingredient']}" for r in recs[:3])

    lang = (vendor.get("language") or "en-IN").lower()
    if lang.startswith("ta"):
        summary = (
            f"நாளை {tomorrow_name}. கடந்த {days_sampled} {tomorrow_name} நாட்களில் சராசரி விற்பனை: {avg_desc}. "
            + (f"சுமார் {low_names} வாங்கவும்." if low_names else "நாளைய தேவைக்கு தற்போதைய சரக்கு போதுமானது.")
        )
    elif lang.startswith("kn"):
        summary = (
            f"ನಾಳೆ {tomorrow_name}. ಕಳೆದ {days_sampled} {tomorrow_name} ಸರಾಸರಿ ಮಾರಾಟ: {avg_desc}. "
            + (f"ಸುಮಾರು {low_names} ಖರೀದಿಸಿ." if low_names else "ನಾಳೆಯ ಬೇಡಿಕೆಗೆ ಪ್ರಸ್ತುತ ದಾಸ್ತಾನು ಸಾಕಾಗುತ್ತದೆ.")
        )
    elif lang.startswith("te"):
        summary = (
            f"రేపు {tomorrow_name}. గత {days_sampled} {tomorrow_name} సగటు అమ్మకాలు: {avg_desc}. "
            + (f"సుమారు {low_names} కొనండి." if low_names else "రేపటి అవసరానికి ప్రస్తుత స్టాక్ సరిపోతుంది.")
        )
    elif lang.startswith("bn"):
        summary = (
            f"আগামীকাল {tomorrow_name}। গত {days_sampled}টি {tomorrow_name}-এ গড় বিক্রি: {avg_desc}। "
            + (f"প্রায় {low_names} কিনুন।" if low_names else "আগামীকালের চাহিদার জন্য বর্তমান স্টক যথেষ্ট।")
        )
    elif lang.startswith("mr"):
        summary = (
            f"उद्या {tomorrow_name} आहे. मागील {days_sampled} {tomorrow_name} ची सरासरी विक्री: {avg_desc}. "
            + (f"सुमारे {low_names} खरेदी करा." if low_names else "उद्याच्या मागणीसाठी सध्याचा साठा पुरेसा आहे.")
        )
    elif lang.startswith("hi"):
        summary = (
            f"Kal {tomorrow_name} hai. Pichle {days_sampled} {tomorrow_name} ka average: {avg_desc}. "
            + (f"Lagbhag {low_names} kharidein." if low_names else "Kal ke liye aapka current stock kaafi hai.")
        )
    else:
        summary = (
            f"Tomorrow is {tomorrow_name}. Your last {days_sampled} {tomorrow_name}(s) averaged {avg_desc}. "
            + (f"Buy approximately {low_names}." if low_names else "Your current stock covers tomorrow's expected demand.")
        )
        if festivals:
            summary += f" Note: {festivals[0]['name']} is upcoming — consider keeping a small buffer."
        if weather.get("available"):
            summary += f" Weather forecast: {weather.get('condition')} ({weather.get('temp')}°C)."

    return {
        "tomorrow": tomorrow_name,
        "days_sampled": days_sampled,
        "has_enough_history": True,
        "expected_sales": averages,
        "summary": summary,
        "recommendations": recs,
        "weather": weather,
        "festivals": festivals,
    }


async def answer_assistant_question(question: str, context: dict) -> dict:
    """
    Dedicated Business Advisor Q&A using vendor's actual observed/calculated data.
    Never exposes personal details; falls back to deterministic answers if no Gemini key.
    """
    q = (question or "").lower().strip()
    summary = context.get("summary", {})
    top_items = context.get("top_items", [])
    inventory = context.get("inventory", {}).get("stock", [])
    procurement = context.get("procurement", {})
    weekly = context.get("weekly", {})
    price_changes = context.get("price_changes", [])

    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if api_key:
        try:
            from google import genai

            client = genai.Client(api_key=api_key)
            safe_ctx = {
                "today": {
                    "sales": summary.get("total_sales"),
                    "expenses": summary.get("total_expenses"),
                    "profit": summary.get("profit"),
                    "target": summary.get("daily_target"),
                },
                "weekly": {
                    "sales": weekly.get("total_sales"),
                    "expenses": weekly.get("total_expenses"),
                    "profit": weekly.get("profit"),
                },
                "top_items": top_items[:5],
                "low_stock": [s for s in inventory if s.get("needs_restock")],
                "procurement_summary": procurement.get("summary"),
                "price_changes": price_changes[:3],
                "language": context.get("language", "en-IN"),
            }
            prompt = (
                "You are VoiceDhanda, a practical business advisor for a small food/drink vendor. "
                "Answer ONLY using the provided JSON data. Never invent numbers. Keep it to 2-3 short, spoken-friendly sentences "
                f"in language {safe_ctx['language']}.\n\nDATA: {json.dumps(safe_ctx)}\n\nQUESTION: {question}"
            )
            resp = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
            if resp.text:
                return {"answer": resp.text.strip(), "source": "AI Suggestion (Gemini + Observed Data)"}
        except Exception:
            pass

    lang = (context.get("language") or "en-IN").lower()
    sales = int(summary.get("total_sales", 0))
    expenses = int(summary.get("total_expenses", 0))
    profit = int(summary.get("profit", 0))
    target = int(summary.get("daily_target", 2000))
    bills_cnt = int(summary.get("bills_count", 0))

    def _loc(topic: str) -> tuple[str, str]:
        if topic == "tomorrow":
            base = procurement.get("summary", "Check your stock list for restock items.")
            if lang.startswith("ta"):
                return f"நாளைய கொள்முதல்: {base}", "Calculated Procurement Rule"
            if lang.startswith("kn"):
                return f"ನಾಳೆಯ ಖರೀದಿ ಯೋಜನೆ: {base}", "Calculated Procurement Rule"
            if lang.startswith("te"):
                return f"రేపటి కొనుగోలు ప్రణాళిక: {base}", "Calculated Procurement Rule"
            if lang.startswith("bn"):
                return f"আগামীকালের কেনার পরিকল্পনা: {base}", "Calculated Procurement Rule"
            if lang.startswith("mr"):
                return f"उद्याची खरेदी योजना: {base}", "Calculated Procurement Rule"
            if lang.startswith("hi"):
                return f"Kal ki kharidari: {base}", "Calculated Procurement Rule"
            return base, "Calculated Procurement Rule"

        if topic == "top":
            if not top_items:
                return "Not enough sales recorded yet to determine a top seller.", "Observed Sales Data"
            t = top_items[0]
            if lang.startswith("ta"):
                return f"கடந்த 7 நாட்களில் அதிகம் விற்பனையானது {t['name']} ({t['qty']} எண்ணிக்கை, ₹{int(t['revenue'])}).", "Observed Sales Data"
            if lang.startswith("kn"):
                return f"ಕಳೆದ 7 ದಿನಗಳಲ್ಲಿ ಅತಿ ಹೆಚ್ಚು ಮಾರಾಟವಾದದ್ದು {t['name']} ({t['qty']} ಯೂನಿಟ್, ₹{int(t['revenue'])}).", "Observed Sales Data"
            if lang.startswith("te"):
                return f"గత 7 రోజుల్లో ఎక్కువగా అమ్ముడైంది {t['name']} ({t['qty']} యూనిట్లు, ₹{int(t['revenue'])}).", "Observed Sales Data"
            if lang.startswith("bn"):
                return f"গত ৭ দিনে সবচেয়ে বেশি বিক্রি হয়েছে {t['name']} ({t['qty']} টি, ₹{int(t['revenue'])})।", "Observed Sales Data"
            if lang.startswith("mr"):
                return f"गेल्या 7 दिवसांत सर्वाधिक विक्री {t['name']} ची झाली ({t['qty']} नग, ₹{int(t['revenue'])}).", "Observed Sales Data"
            if lang.startswith("hi"):
                return f"Pichle 7 din mein sabse zyada {t['name']} bika ({t['qty']} units, ₹{int(t['revenue'])}).", "Observed Sales Data"
            return f"Your top-selling item over the last 7 days is {t['name']} ({t['qty']} units, ₹{int(t['revenue'])} revenue).", "Observed Sales Data"

        if topic == "stock":
            low = [s for s in inventory if s.get("needs_restock")]
            milk_row = next((s for s in inventory if s["ingredient"] == "milk"), None)
            if "milk" in q or "பால்" in q or "ಹಾಲು" in q or "doodh" in q:
                if milk_row:
                    if lang.startswith("ta"):
                        return f"பால் இருப்பு: {milk_row['current_stock']} {milk_row['unit']} (குறைந்தபட்சம்: {milk_row['min_stock']} {milk_row['unit']}).", "Calculated Inventory"
                    if lang.startswith("kn"):
                        return f"ಹಾಲು ದಾಸ್ತಾನು: {milk_row['current_stock']} {milk_row['unit']} (ಕನಿಷ್ಠ: {milk_row['min_stock']} {milk_row['unit']}).", "Calculated Inventory"
                    if lang.startswith("bn"):
                        return f"দুধের স্টক: {milk_row['current_stock']} {milk_row['unit']} (সর্বনিম্ন: {milk_row['min_stock']} {milk_row['unit']})।", "Calculated Inventory"
                    if lang.startswith("mr"):
                        return f"दुधाचा साठा: {milk_row['current_stock']} {milk_row['unit']} (किमान: {milk_row['min_stock']} {milk_row['unit']}).", "Calculated Inventory"
                    return f"You have {milk_row['current_stock']} {milk_row['unit']} of milk left (minimum threshold: {milk_row['min_stock']} {milk_row['unit']}).", "Calculated Inventory"
            if low:
                names = ", ".join(f"{s['ingredient']} ({s['current_stock']} {s['unit']})" for s in low[:3])
                if lang.startswith("ta"):
                    return f"குறைந்த இருப்பு: {names}.", "Calculated Inventory"
                if lang.startswith("kn"):
                    return f"ಕಡಿಮೆ ದಾಸ್ತಾನು: {names}.", "Calculated Inventory"
                return f"Low stock items right now: {names}.", "Calculated Inventory"
            return "All tracked ingredients are currently above their minimum stock thresholds.", "Calculated Inventory"

        if topic == "price":
            if not price_changes:
                return "No recent ingredient price hikes detected.", "Observed Price History"
            pc = price_changes[0]
            if lang.startswith("ta"):
                return f"விலை எச்சரிக்கை: {pc['ingredient_name']} {pc['change_pct']}% உயர்ந்துள்ளது (₹{pc['old_price']} → ₹{pc['new_price']}).", "Observed Price History"
            if lang.startswith("kn"):
                return f"ಬೆಲೆ ಎಚ್ಚರಿಕೆ: {pc['ingredient_name']} {pc['change_pct']}% ಹೆಚ್ಚಾಗಿದೆ (₹{pc['old_price']} → ₹{pc['new_price']}).", "Observed Price History"
            return f"Recent price change: {pc['ingredient_name']} moved {pc['change_pct']}% (₹{pc['old_price']} to ₹{pc['new_price']}).", "Observed Price History"

        if topic == "profit_why":
            extra = f" ({price_changes[0]['ingredient_name']} +{price_changes[0]['change_pct']}%)" if price_changes else ""
            if lang.startswith("ta"):
                return f"இன்றைய விற்பனை ₹{sales}, செலவு ₹{expenses}, மதிப்பிடப்பட்ட லாபம் ₹{profit}{extra}.", "Calculated Profit & Price History"
            if lang.startswith("kn"):
                return f"ಇಂದಿನ ಮಾರಾಟ ₹{sales}, ಖರ್ಚು ₹{expenses}, ಅಂದಾಜು ಲಾಭ ₹{profit}{extra}.", "Calculated Profit & Price History"
            if lang.startswith("te"):
                return f"ఈ రోజు అమ్మకాలు ₹{sales}, ఖర్చు ₹{expenses}, లాభం ₹{profit}{extra}.", "Calculated Profit & Price History"
            if lang.startswith("bn"):
                return f"আজকের বিক্রি ₹{sales}, খরচ ₹{expenses}, আনুমানিক লাভ ₹{profit}{extra}।", "Calculated Profit & Price History"
            if lang.startswith("mr"):
                return f"आजची विक्री ₹{sales}, खर्च ₹{expenses}, अंदाजे नफा ₹{profit}{extra}.", "Calculated Profit & Price History"
            if lang.startswith("hi"):
                return f"Aaj ki bikri ₹{sales}, kharcha ₹{expenses}, aur munafa ₹{profit} hai{extra}.", "Calculated Profit & Price History"
            return f"Today's sales are ₹{sales} and expenses are ₹{expenses}, giving an estimated profit of ₹{profit}{extra}.", "Calculated Profit & Price History"

        if topic == "week":
            ws, we, wp = int(weekly.get("total_sales", 0)), int(weekly.get("total_expenses", 0)), int(weekly.get("profit", 0))
            if lang.startswith("ta"):
                return f"இந்த வாரம்: விற்பனை ₹{ws}, செலவு ₹{we}, லாபம் ₹{wp}.", "Observed 7-Day Data"
            if lang.startswith("kn"):
                return f"ಈ ವಾರ: ಮಾರಾಟ ₹{ws}, ಖರ್ಚು ₹{we}, ಲಾಭ ₹{wp}.", "Observed 7-Day Data"
            if lang.startswith("bn"):
                return f"এই সপ্তাহে: বিক্রি ₹{ws}, খরচ ₹{we}, লাভ ₹{wp}।", "Observed 7-Day Data"
            if lang.startswith("mr"):
                return f"या आठवड्यात: विक्री ₹{ws}, खर्च ₹{we}, नफा ₹{wp}.", "Observed 7-Day Data"
            return f"This week: ₹{ws} sales, ₹{we} expenses, and ₹{wp} estimated profit.", "Observed 7-Day Data"

        # Default today summary
        if lang.startswith("ta"):
            return f"இன்று {bills_cnt} பில்களில் ₹{sales} விற்பனை, ₹{expenses} செலவு (லாபம்: ₹{profit} / இலக்கு ₹{target}).", "Observed Today Data"
        if lang.startswith("kn"):
            return f"ಇಂದು {bills_cnt} ಬಿಲ್‌ಗಳಲ್ಲಿ ₹{sales} ಮಾರಾಟ, ₹{expenses} ಖರ್ಚು (ಲಾಭ: ₹{profit} / ಗುರಿ ₹{target}).", "Observed Today Data"
        if lang.startswith("te"):
            return f"ఈ రోజు {bills_cnt} బిల్లులలో ₹{sales} అమ్మకాలు, ₹{expenses} ఖర్చు (లాభం: ₹{profit} / లక్ష్యం ₹{target}).", "Observed Today Data"
        if lang.startswith("bn"):
            return f"আজ {bills_cnt}টি বিলে ₹{sales} বিক্রি, ₹{expenses} খরচ (লাভ: ₹{profit} / লক্ষ্য ₹{target})।", "Observed Today Data"
        if lang.startswith("mr"):
            return f"आज {bills_cnt} बिलांत ₹{sales} विक्री, ₹{expenses} खर्च (नफा: ₹{profit} / लक्ष्य ₹{target}).", "Observed Today Data"
        if lang.startswith("hi"):
            return f"Aaj {bills_cnt} bills mein ₹{sales} bikri aur ₹{expenses} kharcha hua (Munafa: ₹{profit} vs Target ₹{target}).", "Observed Today Data"
        return f"Today you earned ₹{sales} across {bills_cnt} bills with ₹{expenses} in expenses (estimated profit: ₹{profit} vs ₹{target} target).", "Observed Today Data"

    if any(w in q for w in ["tomorrow", "buy", "kal", "lena", "procurement", "stock up", "நாளை", "ನಾಳೆ", "రేపు"]):
        ans, src = _loc("tomorrow")
        return {"answer": ans, "source": src}
    if any(w in q for w in ["most", "top", "best", "zyada", "sell", "அதிகம்", "ಹೆಚ್ಚು"]):
        ans, src = _loc("top")
        return {"answer": ans, "source": src}
    if any(w in q for w in ["milk", "stock", "left", "inventory", "kitna bacha", "பால்", "ಹಾಲು", "இருப்பு", "ದಾಸ್ತಾನು"]):
        ans, src = _loc("stock")
        return {"answer": ans, "source": src}
    if any(w in q for w in ["price", "hike", "cost", "expensive", "விலை", "ಬೆಲೆ"]):
        ans, src = _loc("price")
        return {"answer": ans, "source": src}
    if any(w in q for w in ["why", "lower", "loss", "margin", "profit", "earn", "sales", "today", "லாபம்", "ಲಾಭ", "இன்று", "ಇಂದು", "आज", "लाभ"]):
        ans, src = _loc("profit_why") if any(w in q for w in ["why", "lower", "loss", "margin"]) else _loc("today")
        return {"answer": ans, "source": src}
    if any(w in q for w in ["week", "hafte", "7 day", "வாரம்", "ವಾರ"]):
        ans, src = _loc("week")
        return {"answer": ans, "source": src}
    if any(w in q for w in ["tip", "advice", "improve", "grow", "increase", "help", "idea", "யோசனை", "ಸಲಹೆ"]):
        ans, src = _loc("tomorrow")
        return {"answer": ans, "source": src}

    # If question is outside offline keyword topics, be transparent instead of pretending
    if lang.startswith("ta"):
        return {
            "answer": "இந்தக் கேள்விக்கு முழு AI பதில் பெற GEMINI_API_KEY சேர்க்கவும். தற்போது இன்றைய விற்பனை, லாபம், பால் இருப்பு, அல்லது நாளைய கொள்முதல் பற்றி கேட்கலாம்.",
            "source": "Offline Rule Advisor (Add GEMINI_API_KEY for open Q&A)",
        }
    if lang.startswith("kn"):
        return {
            "answer": "ಈ ಪ್ರಶ್ನೆಗೆ ಮುಕ್ತ AI ಉತ್ತರಕ್ಕಾಗಿ GEMINI_API_KEY ಸೇರಿಸಿ. ಸದ್ಯಕ್ಕೆ ಇಂದಿನ ಮಾರಾಟ, ಲಾಭ, ಹಾಲು ದಾಸ್ತಾನು ಅಥವಾ ನಾಳೆಯ ಖರೀದಿ ಬಗ್ಗೆ ಕೇಳಿ.",
            "source": "Offline Rule Advisor (Add GEMINI_API_KEY for open Q&A)",
        }
    if lang.startswith("hi"):
        return {
            "answer": "Is sawal ke open-ended AI jawab ke liye .env mein free GEMINI_API_KEY add karein. Abhi aap aaj ki bikri, munafa, milk stock, ya kal ki kharidari pooch sakte hain.",
            "source": "Offline Rule Advisor (Add GEMINI_API_KEY for open Q&A)",
        }
    return {
        "answer": "To answer open-ended custom questions, add your free GEMINI_API_KEY in .env. Without a key, ask me about today's earnings, profit, top seller, milk/stock left, price hikes, or tomorrow's buying plan.",
        "source": "Offline Rule Advisor (Add GEMINI_API_KEY for open Q&A)",
    }
