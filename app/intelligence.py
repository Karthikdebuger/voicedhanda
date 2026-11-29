from __future__ import annotations

import json
import os
import re
from datetime import datetime, timedelta
from typing import Optional


def _levenshtein(s1: str, s2: str) -> int:
    """Compute Levenshtein edit distance between two strings."""
    if len(s1) < len(s2):
        return _levenshtein(s2, s1)
    if len(s2) == 0:
        return len(s1)
    prev_row = list(range(len(s2) + 1))
    for i, c1 in enumerate(s1):
        curr_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = prev_row[j + 1] + 1
            deletions = curr_row[j] + 1
            substitutions = prev_row[j] + (c1 != c2)
            curr_row.append(min(insertions, deletions, substitutions))
        prev_row = curr_row
    return prev_row[-1]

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
    """Convert Unicode digits and English/Hindi/Tamil/Kannada/Telugu/Bengali/Marathi spoken number words into ASCII digits."""
    # Convert Unicode digits (Devanagari, Tamil, Kannada, Telugu, Bengali) to ASCII 0-9
    unicode_digit_ranges = [
        0x0966,  # Devanagari ०-९
        0x0BE6,  # Tamil ௦-௯
        0x0CE6,  # Kannada ೦-೯
        0x0C66,  # Telugu ౦-౯
        0x09E6,  # Bengali ০-৯
    ]
    trans = {}
    for base in unicode_digit_ranges:
        for d in range(10):
            trans[chr(base + d)] = str(d)
    for k, v in trans.items():
        text = text.replace(k, v)

    # Separate punctuation (preserving decimal points like 0.01) and attached numbers like "5chai" -> "5 chai"
    text = re.sub(r"[,!?।]+", " ", text)
    text = re.sub(r"(?<!\d)\.|\.(?!\d)", " ", text)
    text = re.sub(r"(\d+(?:\.\d+)?)([^\d\s.,]+)", r"\1 \2", text)
    text = re.sub(r"([^\d\s.,]+)(\d+(?:\.\d+)?)", r"\1 \2", text)

    word_map = {
        # English
        "one": "1", "two": "2", "three": "3", "four": "4", "five": "5",
        "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10",
        # Hindi / Marathi Romanized + Devanagari (literary + colloquial)
        "ek": "1", "do": "2", "teen": "3", "char": "4", "paanch": "5", "panch": "5",
        "chhah": "6", "saat": "7", "aath": "8", "nau": "9", "das": "10",
        "don": "2", "pach": "5",
        "एक": "1", "दो": "2", "तीन": "3", "चार": "4", "पांच": "5", "पाँच": "5",
        "छह": "6", "सात": "7", "आठ": "8", "नौ": "9", "दस": "10",
        "दोन": "2", "पाच": "5", "सहा": "6", "नऊ": "9", "दहा": "10",
        # Tamil Romanized + Literary + Colloquial Spoken Script
        "oru": "1", "onnu": "1", "rendu": "2", "moonu": "3", "naalu": "4", "anju": "5",
        "ஒரு": "1", "ஒண்ணு": "1", "ஒன்னு": "1", "ஒன்று": "1",
        "ரெண்டு": "2", "இரண்டு": "2",
        "மூணு": "3", "மூன்று": "3",
        "நாலு": "4", "நான்கு": "4",
        "அஞ்சு": "5", "ஐந்து": "5",
        "ஆறு": "6", "ஏழு": "7", "எட்டு": "8", "ஒன்பது": "9", "ஒம்போது": "9", "பத்து": "10",
        # Kannada Romanized + Script
        "ondu": "1", "eradu": "2", "mooru": "3", "nalku": "4", "aidu": "5",
        "ಒಂದು": "1", "ಎರಡು": "2", "ಮೂರು": "3", "ನಾಲ್ಕು": "4", "ಐದು": "5",
        "ಆರು": "6", "ಏಳು": "7", "ಎಂಟು": "8", "ಒಂಬತ್ತು": "9", "ಹತ್ತು": "10",
        # Telugu Romanized + Script
        "okati": "1", "oka": "1", "moodu": "3", "naalugu": "4",
        "ఒకటి": "1", "ఒక": "1", "రెండు": "2", "మూడు": "3", "నాలుగు": "4", "అయిదు": "5", "ఐదు": "5",
        "ఆరు": "6", "ఏడు": "7", "ఎనిమిది": "8", "తొమ్మిది": "9", "పది": "10",
        # Bengali Romanized + Literary + Colloquial Script
        "dui": "2", "tin": "3", "ekta": "1", "duto": "2", "tinte": "3", "charte": "4", "panchta": "5",
        "এক": "1", "একটা": "1", "দুই": "2", "দুটো": "2", "তিন": "3", "তিনটে": "3",
        "চার": "4", "চারটে": "4", "পাঁচ": "5", "পাঁচটা": "5",
        "ছয়": "6", "সাত": "7", "আট": "8", "নয়": "9", "দশ": "10",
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
            "dashboard": ["dashboard", "home", "मुख्य", "होम", "डैशबोर्ड", "முகப்பு", "ಡ್ಯಾಶ್", "డాష్", "డ్యాష్", "ড্যাশবোর্ড", "হোম", "डॅशबोर्ड"],
            "billing": ["billing", "bill counter", "बिलिंग", "பில்லிங்", "ಬಿಲ್ಲಿಂಗ್", "బిల్లింగ్", "বিলিং", "बिल"],
            "expenses": ["expenses", "expense", "history", "transactions", "खर्च", "हिसाब", "செலவு", "வரலாறு", "ಖರ್ಚು", "ಇತಿಹಾಸ", "ఖర్చు", "చరిత్ర", "খরচ", "ইতিহাস", "इतिहास"],
            "inventory": ["inventory", "stock", "स्टॉक", "सामान", "சரக்கு", "இருப்பு", "ದಾಸ್ತಾನು", "స్టాక్", "ইনভেন্টরি", "স্টক", "साठा"],
            "insights": ["insights", "procurement", "buying plan", "खरीद", "सुझाव", "ஆலோசனை", "கொள்முதல்", "ಸಲಹೆ", "ಖರೀದಿ", "సలహా", "కొనుగోలు", "পরামর্শ", "কেনাকাটা", "सल्ला", "खरेदी"],
            "reports": ["reports", "report", "रिपोर्ट", "அறிக்கை", "ವರದಿ", "నివేదిక", "রিপোর্ট", "अहवाल"],
            "assistant": ["advisor", "assistant", "ai", "सलाहकार", "ஆலோசகர்", "ಸಲಹೆಗಾರ", "సలహాదారు", "উপদেষ্টা", "सल्लागार"],
            "settings": ["settings", "menu settings", "सेटिंग", "அமைப்புகள்", "ಸೆಟ್ಟಿಂಗ್", "సెట్టింగ్స్", "সেটিংস", "सेटिंग्ज"],
        }
        open_verbs = [
            "open ", "go to ", "show ", "switch ", "खोलो", "दिखाओ", "जाओ", "बदलो",
            "திற", "காட்டு", "போ", "ತೆರೆ", "ತೋರಿಸು", "ಹೋಗು",
            "తెరువు", "చూపించు", "వెళ్ళు", "খোলো", "দেখাও", "যাও", "उघडा", "दाखवा", "जा",
        ]
        if any(p in text for p in open_verbs) or len(text.split()) <= 2:
            for view_name, kws in nav_map.items():
                if any(kw in text for kw in kws):
                    return {"intent": "navigate", "view": view_name, "items": [], "source": "fallback"}

    def _norm_unit(u: Optional[str]) -> str:
        if not u:
            return "kg"
        u = u.lower().strip()
        if u in ("l", "liter", "litre", "लीटर", "लिटर", "லிட்டர்", "ಲೀಟರ್", "లీటర్", "লিটার"):
            return "litre"
        if u in ("piece", "pcs", "pc", "पीस", "நபர்", "பீஸ்", "ಪೀಸ್", "పీస్", "পিস", "नग"):
            return "piece"
        return "kg"

    def _strip_tokens(src: str, words_to_remove: list[str]) -> str:
        """Remove whole words/phrases safely without corrupting substrings inside other words (e.g., 'in' in 'ginger')."""
        out = src
        for w in sorted(set(words_to_remove), key=len, reverse=True):
            if w.isascii():
                out = re.sub(r"\b" + re.escape(w) + r"\b", " ", out)
            else:
                out = re.sub(r"(?:^|\s)" + re.escape(w) + r"(?=$|\s)", " ", out)
        return re.sub(r"\s+", " ", out).strip()

    # 2. Add Ingredient by voice in all 7 languages (any word order):
    # e.g. "add ingredient ginger 3 kg", "सामान जोड़ो अदरक 3 किलो", "இஞ்சி 3 கிலோ பொருள் சேர்"
    ing_kws = [
        "ingredient", "ingredients", "raw material", "stock item", "samaan", "samagri", "porul",
        "सामान", "सामग्री", "माल", "பொருள்", "பொருட்கள்", "மளிகை", "சரக்கு",
        "ಪದಾರ್ಥ", "ಸಾಮಗ್ರಿ", "ವಸ್ತು", "పదార్థం", "సరుకు", "উপাদান", "জিনিস", "साहित्य", "जिन्नस",
    ]
    add_action_words = [
        "add", "new", "create", "save", "jodo", "dalo", "rakho",
        "जोड़ो", "डालो", "रखो", "சேர்", "போடு", "ಸೇರಿಸು", "ಹಾಕು",
        "జోడించు", "వేయి", "যোগ", "রাখো", "जोडा", "टाका",
    ]
    prep_words = [
        "to", "in", "into", "for", "from", "of", "with", "mein", "me", "se", "ko", "ka", "ki", "ke",
        "karo", "kar", "do", "pannu", "panna", "maadu", "cheyyi", "koro", "kara", "please",
        "में", "से", "को", "का", "की", "के", "க்கு", "இல்", "இருந்து", "ಗೆ", "ನಲ್ಲಿ", "ಇಂದ",
        "కు", "లో", "నుండి", "তে", "থেকে", "এর", "मध्ये", "मधून", "ला",
    ]
    if any(k in text for k in ing_kws) and re.search(r"\d", text):
        cleaned_ing = _strip_tokens(text, ing_kws + add_action_words + prep_words)
        m1 = re.search(r"([^\d\s]+)\s+(\d+(?:\.\d+)?)\s*([^\d\s]+)?", cleaned_ing)
        m2 = re.search(r"(\d+(?:\.\d+)?)\s*([^\d\s]+)?\s+([^\d\s]+)", cleaned_ing)
        if m1:
            return {
                "intent": "add_ingredient",
                "items": [{"name": m1.group(1), "current_stock": float(m1.group(2)), "unit": _norm_unit(m1.group(3))}],
                "source": "fallback",
            }
        if m2:
            return {
                "intent": "add_ingredient",
                "items": [{"name": m2.group(3), "current_stock": float(m2.group(1)), "unit": _norm_unit(m2.group(2))}],
                "source": "fallback",
            }

    remove_verbs = [
        "remove", "delete", "drop", "hatayo", "hatao", "nikalo",
        "हटाओ", "निकालो", "डिलीट", "நீக்கு", "அகற்று", "ತೆಗೆದುಹಾಕು", "ತೆಗೆ",
        "తొలగించు", "తీసివేయి", "সরাও", "বাদ দাও", "काढा", "काढून टाका",
    ]

    # Map native-language food/ingredient words to canonical DB names for recipes
    canon_food_ing = {
        "चाय": "chai", "चाए": "chai", "चाई": "chai", "tea": "chai", "டீ": "chai", "சாய்": "chai", "ಚಹಾ": "chai", "ಟೀ": "chai", "టీ": "chai", "চা": "chai", "चहा": "chai",
        "कॉफी": "coffee", "कॉफ़ी": "coffee", "காபி": "coffee", "ಕಾಫಿ": "coffee", "కాఫీ": "coffee", "কফি": "coffee",
        "समोसा": "samosa", "சமோசா": "samosa", "ಸಮೋಸಾ": "samosa", "సమోసా": "samosa", "সমোসা": "samosa",
        "भज्जी": "bajji", "பஜ்ஜி": "bajji", "ಬಜ್ಜಿ": "bajji", "బజ్జీ": "bajji", "ভাজা": "bajji", "भजी": "bajji",
        "वड़ा": "vada", "வடை": "vada", "ವಡೆ": "vada", "వడ": "vada", "বড়া": "vada", "वडा": "vada",
        "दूध": "milk", "doodh": "milk", "பால்": "milk", "ಹಾಲು": "milk", "పాలు": "milk", "দুধ": "milk",
        "चीनी": "sugar", "cheeni": "sugar", "साखर": "sugar", "சர்க்கரை": "sugar", "ಸಕ್ಕರೆ": "sugar", "చక్కెర": "sugar", "চিনি": "sugar",
        "तेल": "oil", "tel": "oil", "எண்ணெய்": "oil", "ಎಣ್ಣೆ": "oil", "నూనె": "oil", "তেল": "oil",
        "मैदा": "maida", "आलू": "potatoes", "aloo": "potatoes", "बेसन": "besan",
    }

    def _canon(w: str) -> str:
        return canon_food_ing.get(w.strip().lower(), w.strip().lower())

    # 3. Add or Remove Recipe by voice in all 7 languages (any word order):
    # e.g. "add recipe chai ginger 0.01", "चाय रेसिपी अदरक 0.01", "டீ செய்முறை இஞ்சி 0.01"
    rec_kws = ["recipe", "रेसिपी", "செய்முறையிலிருந்து", "செய்முறையில்", "செய்முறை", "ரெசிபி", "ಪಾಕವಿಧಾನ", "ರೆಸಿಪಿ", "వంటకం", "రెసిపీ", "রেসিপি", "पाककृती"]
    if any(k in text for k in rec_kws):
        if any(rv in text for rv in remove_verbs):
            cleaned_rem = _strip_tokens(text, rec_kws + remove_verbs + prep_words)
            parts = [_canon(p) for p in cleaned_rem.split() if p]
            if len(parts) >= 2:
                ing_cand, food_cand = parts[0], parts[1]
                known_foods = {m["name"].lower() for m in menu_items}
                if ing_cand in known_foods and food_cand not in known_foods:
                    food_cand, ing_cand = ing_cand, food_cand
                return {
                    "intent": "remove_recipe",
                    "items": [{"food": food_cand, "ingredient": ing_cand}],
                    "source": "fallback",
                }
        elif re.search(r"\d", text):
            cleaned_rec = _strip_tokens(text, rec_kws + add_action_words + prep_words)
            known_foods = {m["name"].lower() for m in menu_items}
            tokens_r = [t for t in cleaned_rec.split() if t]
            nums_r = [t for t in tokens_r if re.match(r"^\d+(?:\.\d+)?$", t)]
            words_r = [_canon(t) for t in tokens_r if not re.match(r"^\d+(?:\.\d+)?$", t)]
            if nums_r and len(words_r) >= 2:
                w1, w2 = words_r[0], words_r[1]
                food_cand, ing_cand = (w2, w1) if (w2 in known_foods and w1 not in known_foods) else (w1, w2)
                return {
                    "intent": "add_recipe",
                    "items": [{"food": food_cand, "ingredient": ing_cand, "qty_per_unit": float(nums_r[0])}],
                    "source": "fallback",
                }

    query_keywords = [
        "hisaab", "hisab", "profit", "kamaya", "kitna", "bata",
        "advice", "summary", "report", "kal", "tomorrow", "kya lena",
        "margin", "weather", "total", "aaj ka",
        "கணக்கு", "லாபம்", "இன்றைய",
        "ಲೆಕ್ಕ", "ಲಾಭ", "ಇಂದಿನ",
        "లెక్క", "లాభం", "ఈ రోజు",
        "হিসাব", "লাভ", "আজকের",
        "हिशोब", "नफा", "आजचा",
        "हिसाब", "मुनाफा", "आज का",
    ]
    expense_keywords = [
        "kharida", "kharid", "liya", "liye", "mila", "mile",
        "bought", "cost", "expense", "kharcha", "doodh", "milk",
        "sugar", "cheeni", "oil", "tel", "maida", "potato", "aloo",
        "besan", "tea_leaves", "chai patti", "patti", "lemon", "nimbu",
        "दूध", "चीनी", "तेल", "मैदा", "आलू", "बेसन", "खरीदा",
        "பால்", "சர்க்கரை", "எண்ணெய்", "வாங்கினேன்", "செலவு",
        "ಹಾಲು", "ಸಕ್ಕರೆ", "ಎಣ್ಣೆ", "ಖರೀದಿ", "ಖರ್ಚು",
        "పాలు", "చక్కెర", "నూనె", "కొన్నాను", "ఖర్చు",
        "দুধ", "চিনি", "তেল", "কিনলাম", "খরচ",
        "दूध", "साखर", "तेल", "खरेदी", "खर्च",
    ]

    # Check if it's a voice setup command (target or new menu item) in any language
    target_kws = ["target", "लक्ष्य", "टारगेट", "இலக்கு", "ಗುರಿ", "లక్ష్యం", "লক্ষ্য"]
    if any(k in text for k in target_kws) and re.search(r"\d+", text):
        nums = [float(n) for n in re.findall(r"\d+(?:\.\d+)?", text)]
        return {
            "intent": "setup",
            "items": [{"type": "target", "daily_target": nums[0]}],
            "query_text": "",
            "source": "fallback",
        }
    # Remove menu item by voice in all 7 languages:
    # e.g. "remove soda from menu", "delete poha from menu", "मेनू से पोहा हटाओ"
    menu_kws = [
        "மெனுவிலிருந்து", "மெனுவில்", "ಮೆನುವಿನಿಂದ", "ಮೆನುವಿನಲ್ಲಿ", "మెనూలో", "মেनুতে", "মেনুতে",
        "मेनूमधून", "मेनूमध्ये", "menu", "item", "मेनू", "आइटम", "மெனு", "ஐட்டம்",
        "ಮೆನು", "ಐಟಂ", "మెనూ", "ఐటెమ్", "মেনু", "আইটেম", "आयटम",
    ]
    if any(k in text for k in menu_kws) and any(rv in text for rv in remove_verbs):
        cleaned_rm = re.sub(
            "|".join(
                re.escape(w)
                for w in menu_kws + remove_verbs + [
                    "from", "in", "the", "se", "mein", "karo", "kar", "do", "please",
                    "pannu", "panna", "maadu", "cheyyi", "koro", "kara",
                    "से", "में", "இல்", "ಇಂದ", "నుండి", "থেকে", "मधून",
                ]
            ),
            " ",
            text,
        )
        name_clean = re.sub(r"\s+", "_", cleaned_rm.strip())
        if name_clean:
            return {
                "intent": "remove_menu",
                "items": [{"name": name_clean}],
                "query_text": "",
                "source": "fallback",
            }

    menu_add_triggers = [
        "add new item", "new item", "add menu", "menu add", "मेनू", "नया आइटम", "जोड़ो",
        "புதிய ஐட்டம்", "மெனுவில்", "மெனு", "சேர்", "ಹೊಸ ಐಟಂ", "ಮೆನುವಿನಲ್ಲಿ", "ಮೆನು", "ಸೇರಿಸು",
        "కొత్త ఐటెమ్", "మెనూలో", "మెనూ", "జోడించు", "নতুন আইটেম", "মেনুতে", "মেনু", "যোগ",
        "नवीन आयटम", "मेनूमध्ये", "मेनू", "जोडा",
    ]
    add_verbs = ["add", "jodo", "जोड़ो", "சேர்", "ಸೇರಿಸು", "జోడించు", "যোগ", "जोडा"]
    if text.startswith("add ") or any(t in text for t in menu_add_triggers) or (any(k in text for k in menu_kws) and any(av in text for av in add_verbs)):
        strip_words = menu_add_triggers + [
            "add", "new", "item", "menu", "to", "in", "on", "mein", "karo", "kar", "do", "please",
            "pannu", "panna", "maadu", "cheyyi", "koro", "kara", "में", "पर",
            "க்கு", "ಗೆ", "కు", "তে", "मध्ये", "price", "rs", "rupye",
            "रुपये", "ரூபாய்", "ರೂಪಾಯಿ", "రూపాయలు", "টাকা",
        ]
        cleaned_menu = re.sub("|".join(re.escape(t) for t in strip_words), " ", text).strip()
        m_price = re.search(r"([^\d]+?)\s+(\d+(?:\.\d+)?)\s*$", cleaned_menu)
        if m_price:
            name_clean = re.sub(r"\s+", "_", m_price.group(1).strip())
            if name_clean:
                return {
                    "intent": "setup",
                    "items": [{"type": "menu", "name": name_clean, "price": float(m_price.group(2))}],
                    "query_text": "",
                    "source": "fallback",
                }
        elif cleaned_menu and not re.search(r"\d", cleaned_menu):
            name_clean = re.sub(r"\s+", "_", cleaned_menu)
            return {
                "intent": "setup",
                "items": [{"type": "menu", "name": name_clean, "price": 20.0}],
                "query_text": "",
                "source": "fallback",
            }

    # Check if it's a restock command in any language
    restock_triggers = ["restock", "stock add", "bharo", "स्टॉक भरो", "இருப்பு சேர்", "ದಾಸ್ತಾನು ಸೇರಿಸು", "స్టాక్", "স্টক যোগ", "साठा भरा"]
    if any(t in text for t in restock_triggers):
        known_ings = {
            "doodh": "milk", "milk": "milk", "दूध": "milk", "பால்": "milk", "ಹಾಲು": "milk", "పాలు": "milk", "দুধ": "milk",
            "cheeni": "sugar", "sugar": "sugar", "चीनी": "sugar", "साखर": "sugar", "சர்க்கரை": "sugar", "ಸಕ್ಕರೆ": "sugar", "చక్కెర": "sugar", "চিনি": "sugar",
            "tel": "oil", "oil": "oil", "तेल": "oil", "எண்ணெய்": "oil", "ಎಣ್ಣೆ": "oil", "నూనె": "oil", "তেল": "oil",
            "maida": "maida", "मैदा": "maida",
            "aloo": "potatoes", "potato": "potatoes", "potatoes": "potatoes", "आलू": "potatoes",
            "besan": "besan", "बेसन": "besan",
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
    # Avoid misclassifying menu items like "nimbu soda" or "आलू भजिया" as raw ingredient expenses
    expense_text = re.sub(
        r"(?:nimbu\s+soda|nimbu\s+pani|lemon\s+soda|tea\s+stall|आलू\s+भजिया|आलू\s+बोंडा|aloo\s+bonda|aloo\s+bhajiya|बटाटा\s+भजी|बटाटा\s+वडा|batata\s+vada)",
        " ",
        text,
    )
    is_expense = any(kw in expense_text for kw in expense_keywords)
    if is_expense and not any(w in text for w in ["becha", "bika", "sold", "bill"]):
        known_ingredients = {
            "doodh": ("milk", "litre", 60), "milk": ("milk", "litre", 60),
            "दूध": ("milk", "litre", 60), "பால்": ("milk", "litre", 60),
            "ಹಾಲು": ("milk", "litre", 60), "పాలు": ("milk", "litre", 60),
            "দুধ": ("milk", "litre", 60),
            "cheeni": ("sugar", "kg", 45), "sugar": ("sugar", "kg", 45),
            "चीनी": ("sugar", "kg", 45), "साखर": ("sugar", "kg", 45),
            "சர்க்கரை": ("sugar", "kg", 45), "ಸಕ್ಕರೆ": ("sugar", "kg", 45),
            "చక్కెర": ("sugar", "kg", 45), "চিনি": ("sugar", "kg", 45),
            "tel": ("oil", "litre", 140), "oil": ("oil", "litre", 140),
            "तेल": ("oil", "litre", 140), "எண்ணெய்": ("oil", "litre", 140),
            "ಎಣ್ಣೆ": ("oil", "litre", 140), "నూనె": ("oil", "litre", 140),
            "তেল": ("oil", "litre", 140),
            "maida": ("maida", "kg", 42), "मैदा": ("maida", "kg", 42),
            "aloo": ("potatoes", "kg", 30), "potato": ("potatoes", "kg", 30),
            "potatoes": ("potatoes", "kg", 30), "आलू": ("potatoes", "kg", 30),
            "besan": ("besan", "kg", 80), "बेसन": ("besan", "kg", 80),
            "patti": ("tea_leaves", "kg", 320), "tea": ("tea_leaves", "kg", 320),
            "nimbu": ("lemons", "piece", 5), "lemon": ("lemons", "piece", 5),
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

    # Comprehensive aliases for street food items in all supported languages + slang
    aliases: dict[str, str] = {
        # English variants / common misspellings / local street slang
        "tea": "chai", "teas": "chai", "chay": "chai", "chaay": "chai", "chaha": "chai",
        "cha": "chai", "chaa": "chai", "chah": "chai", "chaya": "chai", "chaiya": "chai",
        "cutting chai": "chai", "cutting": "chai", "chai tea": "chai",
        "kadak": "chai", "kadak chai": "chai", "garam chai": "chai", "masala tea": "chai",
        "ginger tea": "chai", "adrak chai": "chai", "elaichi chai": "chai", "black tea": "chai", "lemon tea": "chai",
        "coffee": "coffee", "coffees": "coffee", "kaapi": "coffee", "kapi": "coffee", "kofi": "coffee",
        "cappuccino": "coffee", "cofee": "coffee", "filter coffee": "coffee", "filter kaapi": "coffee",
        "degree coffee": "coffee", "bru": "coffee", "bru coffee": "coffee",
        "samosa": "samosa", "samosas": "samosa", "samose": "samosa", "samosay": "samosa",
        "samoshe": "samosa", "somosa": "samosa", "samossa": "samosa", "samosha": "samosa", "somosha": "samosa",
        "singara": "samosa", "shingara": "samosa",
        "bajji": "bajji", "bhajji": "bajji", "bhaji": "bajji", "bajiya": "bajji", "bajjiya": "bajji",
        "bhajiya": "bajji", "bhajia": "bajji", "pakora": "bajji", "pakoda": "bajji", "pakode": "bajji",
        "pakodi": "bajji", "bonda": "bajji", "mirchi bajji": "bajji", "aloo bonda": "bajji", "punugulu": "bajji",
        "vada": "vada", "vadas": "vada", "vade": "vada", "wade": "vada", "wada": "vada", "bada": "vada",
        "vadai": "vada", "medu vada": "vada", "meduvada": "vada", "medhu vada": "vada",
        "ulundu vadai": "vada", "paruppu vadai": "vada", "masala vadai": "vada", "sambar vada": "vada", "dahi vada": "vada",
        "batata vada": "vada", "garelu": "vada", "bora": "vada",
        "soda": "lemon_soda", "lemon soda": "lemon_soda", "lemon_soda": "lemon_soda",
        "leamon": "lemon_soda", "leamon soda": "lemon_soda", "nimbu soda": "lemon_soda",
        "nimbu pani": "lemon_soda", "nimbu": "lemon_soda", "lemonade": "lemon_soda",
        "lime soda": "lemon_soda", "lime": "lemon_soda", "lime juice": "lemon_soda", "fresh lime": "lemon_soda",
        "shikanji": "lemon_soda", "nimbu sharbat": "lemon_soda",
        "goli soda": "lemon_soda", "sarbath": "lemon_soda", "sharbath": "lemon_soda", "nannari": "lemon_soda",
        # Hindi (literary + colloquial street-stall slang)
        "चाय": "chai", "चाए": "chai", "चाई": "chai", "कड़क चाय": "chai", "कटिंग": "chai",
        "अदरक चाय": "chai", "इलायची चाय": "chai", "मसाला चाय": "chai", "गरम चाय": "chai",
        "कॉफी": "coffee", "कॉफ़ी": "coffee", "फिल्टर कॉफी": "coffee",
        "समोसा": "samosa", "समोसे": "samosa", "भज्जी": "bajji", "भजिया": "bajji",
        "आलू भजिया": "bajji", "मिर्ची भजिया": "bajji", "प्याज पकोड़ा": "bajji",
        "पकोड़ा": "bajji", "पकोड़े": "bajji", "बोंडा": "bajji",
        "वड़ा": "vada", "वडा": "vada", "वड़े": "vada", "बड़ा": "vada", "मेदू वड़ा": "vada", "बटाटा वड़ा": "vada",
        "नींबू": "lemon_soda", "नींबू पानी": "lemon_soda", "नींबू सोडा": "lemon_soda",
        "नींबू शरबत": "lemon_soda", "मीठा सोडा": "lemon_soda", "सोडा": "lemon_soda", "शिकंजी": "lemon_soda",
        # Tamil (literary + colloquial street-stall slang)
        "டீ": "chai", "தேநீர்": "chai", "சாய்": "chai", "சாயா": "chai", "சுடு டீ": "chai",
        "இஞ்சி டீ": "chai", "ஏலக்காய் டீ": "chai", "மசாலா டீ": "chai", "பால் டீ": "chai",
        "கட்டன் டீ": "chai", "கட்டன் சாயா": "chai", "லெமன் டீ": "chai", "தண்ணி டீ": "chai",
        "காபி": "coffee", "காஃபி": "coffee", "காப்பி": "coffee", "பில்டர் காபி": "coffee",
        "டிகிரி காபி": "coffee", "ப்ரூ காபி": "coffee", "சூடான காபி": "coffee",
        "சமோசா": "samosa", "சமோஸா": "samosa", "சமுசா": "samosa", "சமோசே": "samosa",
        "வெங்காய சமோசா": "samosa", "உருளை சமோசா": "samosa", "பட்டி சமோசா": "samosa",
        "பஜ்ஜி": "bajji", "பஜ்ஜியா": "bajji", "வாழைக்காய் பஜ்ஜி": "bajji", "மிளகாய் பஜ்ஜி": "bajji",
        "வெங்காய பஜ்ஜி": "bajji", "உருளைக்கிழங்கு பஜ்ஜி": "bajji",
        "போண்டா": "bajji", "உளுந்து போண்டா": "bajji", "மசால் போண்டா": "bajji", "மைசூர் போண்டா": "bajji",
        "பக்கோடா": "bajji", "வெங்காய பக்கோடா": "bajji",
        "வடை": "vada", "வடா": "vada", "உளுந்து வடை": "vada", "மெது வடை": "vada",
        "பருப்பு வடை": "vada", "மசால் வடை": "vada", "மசாலா வடை": "vada",
        "தயிர் வடை": "vada", "சாம்பார் வடை": "vada", "ஆம வடை": "vada", "கீரை வடை": "vada",
        "எலுமிச்சை சோடா": "lemon_soda", "லெமன் சோடா": "lemon_soda", "சோடா": "lemon_soda",
        "எலுமிச்சை ஜூஸ்": "lemon_soda", "லெமன் ஜூஸ்": "lemon_soda",
        "கோலி சோடா": "lemon_soda", "சர்பத்": "lemon_soda", "நன்னாரி": "lemon_soda",
        "நன்னாரி சர்பத்": "lemon_soda", "உப்பு சோடா": "lemon_soda", "இனிப்பு சோடா": "lemon_soda",
        "எலுமிச்சை": "lemon_soda",
        # Kannada (literary + colloquial street-stall slang)
        "ಚಹಾ": "chai", "ಟೀ": "chai", "ಚಾಯ್": "chai", "ಶುಂಠಿ ಚಹಾ": "chai", "ಮಸಾಲೆ ಚಹಾ": "chai", "ಬಿಸಿ ಚಹಾ": "chai",
        "ಕಾಫಿ": "coffee", "ಕಾಫೀ": "coffee", "ಫಿಲ್ಟರ್ ಕಾಫಿ": "coffee", "ಡಿಗ್ರಿ ಕಾಫಿ": "coffee",
        "ಸಮೋಸಾ": "samosa", "ಸಮೋಸೆ": "samosa",
        "ಬಜ್ಜಿ": "bajji", "ಬೋಂಡಾ": "bajji", "ಪಕೋಡಾ": "bajji", "ಮೈಸೂರು ಬೋಂಡಾ": "bajji",
        "ಈರುಳ್ಳಿ ಬಜ್ಜಿ": "bajji", "ಮೆಣಸಿನಕಾಯಿ ಬಜ್ಜಿ": "bajji", "ಬಾಳೆಕಾಯಿ ಬಜ್ಜಿ": "bajji",
        "ವಡೆ": "vada", "ವಡಾ": "vada", "ಮೆದು ವಡೆ": "vada", "ಮಸಾಲೆ ವಡೆ": "vada", "ಉದ್ದಿನ ವಡೆ": "vada",
        "ನಿಂಬೆ ಸೋಡಾ": "lemon_soda", "ನಿಂಬೆ": "lemon_soda", "ಸೋಡಾ": "lemon_soda",
        "ಪಾನಕ": "lemon_soda", "ನಿಂಬೆ ಶರಬತ್ತು": "lemon_soda", "ಗೋಲಿ ಸೋಡಾ": "lemon_soda",
        # Telugu (literary + colloquial street-stall slang)
        "టీ": "chai", "చాయ్": "chai", "అల్లం టీ": "chai", "మసాలా టీ": "chai", "ఇరానీ చాయ్": "chai",
        "కాఫీ": "coffee", "ఫిల్టర్ కాఫీ": "coffee", "సమోసా": "samosa",
        "బజ్జీ": "bajji", "పకోడీ": "bajji", "పునుగులు": "bajji",
        "మిరపకాయ బజ్జీ": "bajji", "ఉల్లిపాయ పకోడీ": "bajji", "అరటికాయ బజ్జీ": "bajji",
        "వడ": "vada", "వడా": "vada", "గారె": "vada", "మినప వడ": "vada", "మెదు వడ": "vada", "మసాలా వడ": "vada",
        "నిమ్మ సోడా": "lemon_soda", "నిమ్మ": "lemon_soda", "సోడా": "lemon_soda",
        "నిమ్మరసం": "lemon_soda", "గోలీ సోడా": "lemon_soda", "సుగంధ": "lemon_soda",
        # Bengali (literary + colloquial street-stall slang)
        "চা": "chai", "চায়": "chai", "লাল চা": "chai", "দুধ চা": "chai",
        "আদা চা": "chai", "মসলা চা": "chai", "লিকার চা": "chai",
        "কফি": "coffee", "সমোসা": "samosa", "সিঙ্গারা": "samosa", "সিঙাড়া": "samosa",
        "বড়া": "vada", "ডালের বড়া": "vada",
        "পকোড়া": "bajji", "ভাজা": "bajji", "আলুর চপ": "bajji", "বেগুনি": "bajji", "পেঁয়াজি": "bajji",
        "লেবু সোডা": "lemon_soda", "লেবু": "lemon_soda", "সোডা": "lemon_soda",
        "শরবত": "lemon_soda", "লেবুর শরবত": "lemon_soda", "লেবু জল": "lemon_soda",
        # Marathi (literary + colloquial street-stall slang)
        "चहा": "chai", "कटिंग चहा": "chai", "आले चहा": "chai", "मसाला चहा": "chai", "बासुंदी चहा": "chai",
        "कॉफी": "coffee", "समोसा": "samosa",
        "भजी": "bajji", "कांदा भजी": "bajji", "बटाटा भजी": "bajji", "मिरची भजी": "bajji",
        "वडा": "vada", "बटाटा वडा": "vada", "मेदू वडा": "vada", "साबुदाणा वडा": "vada",
        "लिंबू सोडा": "lemon_soda", "लिंबू": "lemon_soda", "सोडा": "lemon_soda",
        "सरबत": "lemon_soda", "लिंबू सरबत": "lemon_soda", "गोली सोडा": "lemon_soda",
    }

    def _match_menu_item(word: str) -> Optional[dict]:
        """Match a word to a menu item using exact lookup, alias map, then fuzzy match."""
        w = word.strip().lower()
        if not w:
            return None
        # 1. Direct menu lookup
        if w in menu_lookup:
            return menu_lookup[w]
        if w.replace(" ", "_") in menu_lookup:
            return menu_lookup[w.replace(" ", "_")]
        # 2. Alias lookup
        if w in aliases and aliases[w] in menu_lookup:
            return menu_lookup[aliases[w]]
        # 3. Substring match in aliases (for multi-word aliases)
        for alias, canonical in aliases.items():
            if alias in w and canonical in menu_lookup:
                return menu_lookup[canonical]
        # 4. Fuzzy match against menu names and aliases (Levenshtein distance ≤ 2)
        best_match = None
        best_dist = 3  # threshold
        for key in menu_lookup:
            d = _levenshtein(w, key)
            if d < best_dist:
                best_dist = d
                best_match = menu_lookup[key]
        for alias, canonical in aliases.items():
            if canonical in menu_lookup:
                d = _levenshtein(w, alias)
                if d < best_dist:
                    best_dist = d
                    best_match = menu_lookup[canonical]
        return best_match

    # ---- MULTI-ITEM PARSER ----
    # Strategy: find all <number> <word> and <word> <number> pairs using regex,
    # then match each word to a menu item. This handles:
    # "5 chai 3 samosa 2 coffee", "chai 5 samosa 3", "5 டீ 3 சமோசா",
    # "5 ಚಹಾ 3 ಸಮೋಸಾ 2 ಕಾಫಿ", mixed language, etc.

    # Remove common sale/billing keywords that aren't menu items
    sale_noise = [
        "becha", "bika", "sold", "bill", "becho", "bikey", "bikha",
        "sale", "selling", "sell", "diya", "diye", "rupye", "rupees",
        "rupaya", "rs", "ka", "ki", "ke", "ko", "mein", "hai",
        "விற்றேன்", "விற்பனை", "ಮಾರಿದೆ", "ಮಾರಾಟ", "అమ్మాను", "बेचा",
        "dena", "de", "do", "cup", "cups", "plate", "plates", "glass", "glasses",
        "piece", "pieces", "कप", "प्लेट", "गिलास", "கப்", "பிளேட்", "கிளாஸ்",
        "ಕಪ್", "ಪ್ಲೇಟ್", "ಗ್ಲಾಸ್", "with", "plus", "bhi", "भी", "ಕೂಡ", "కూడా",
    ]
    cleaned = text
    for noise in sale_noise:
        cleaned = re.sub(r"\b" + re.escape(noise) + r"\b", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()

    # Remove English & regional conjunctions between items
    cleaned = re.sub(r"\b(aur|and|or|,|&)\b", " ", cleaned)
    cleaned = re.sub(r"[,&]", " ", cleaned)
    cleaned = re.sub(r"\b(?:और|आणि|এবং|আর|மற்றும்|ಮತ್ತು|మరియు)\b", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()

    parsed_items = []
    seen_names: set[str] = set()

    # Pattern 1: <number> <word(s)> — e.g., "5 chai", "3 lemon soda", "5 ಚಹಾ"
    # Pattern 2: <word(s)> <number> — e.g., "chai 5", "ಚಹಾ 5"
    # We use a greedy scan: find each number-word or word-number pair

    # First, try to extract <number> <non-number-word> groups
    # Split into tokens, then scan for number+word or word+number pairs
    tokens = cleaned.split()
    i = 0
    while i < len(tokens):
        token = tokens[i]
        # Case 1: token is a number, next token(s) are a food word
        if re.match(r"^\d+(?:\.\d+)?$", token):
            qty = int(float(token))
            # Collect the next non-number token(s) as the food name
            food_words = []
            j = i + 1
            while j < len(tokens) and not re.match(r"^\d+(?:\.\d+)?$", tokens[j]):
                food_words.append(tokens[j])
                j += 1
            if food_words:
                # Try matching progressively shorter word groups
                matched = None
                for end in range(len(food_words), 0, -1):
                    candidate = " ".join(food_words[:end])
                    matched = _match_menu_item(candidate)
                    if matched:
                        i = i + 1 + end
                        break
                if not matched and len(food_words) >= 1:
                    # Try each word individually
                    matched = _match_menu_item(food_words[0])
                    if matched:
                        i = i + 2
                if matched and matched["name"] not in seen_names:
                    parsed_items.append({
                        "name": matched["name"],
                        "qty": qty,
                        "price": float(matched["price"]),
                    })
                    seen_names.add(matched["name"])
                elif matched and matched["name"] in seen_names:
                    # Update qty of existing item
                    for pi in parsed_items:
                        if pi["name"] == matched["name"]:
                            pi["qty"] += qty
                            break
                    i = i if i > (i) else i + 2
                else:
                    i += 1
            else:
                i += 1
        else:
            # Case 2: token is a word, check if next token is a number
            if i + 1 < len(tokens) and re.match(r"^\d+(?:\.\d+)?$", tokens[i + 1]):
                matched = _match_menu_item(token)
                if matched:
                    qty = int(float(tokens[i + 1]))
                    if matched["name"] not in seen_names:
                        parsed_items.append({
                            "name": matched["name"],
                            "qty": qty,
                            "price": float(matched["price"]),
                        })
                        seen_names.add(matched["name"])
                    i += 2
                    continue
            # Case 3: standalone word without number — try to match, qty=1
            matched = _match_menu_item(token)
            if matched and matched["name"] not in seen_names:
                # Only add standalone if no numbers were found anywhere (single item order)
                # Defer these; collect them and add only if no numbered items found
                pass
            i += 1

    # If no numbered items found, try matching each token as qty=1
    if not parsed_items:
        for token in tokens:
            if re.match(r"^\d+(?:\.\d+)?$", token):
                continue
            matched = _match_menu_item(token)
            if matched and matched["name"] not in seen_names:
                parsed_items.append({
                    "name": matched["name"],
                    "qty": 1,
                    "price": float(matched["price"]),
                })
                seen_names.add(matched["name"])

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
        if festivals:
            tips.append(f"ಮುಂಬರುವ {festivals[0]['name']} — ಹೆಚ್ಚುವರಿ ಸರಕು ಇಟ್ಟುಕೊಳ್ಳಿ.")
        if weather.get("rain_likely"):
            tips.append("ಮಳೆ ಸಾಧ್ಯತೆ — ಬಿಸಿ ಚಹಾ ಮತ್ತು ಬಜ್ಜಿ ಸಿದ್ಧವಾಗಿರಲಿ.")
        if price_changes and price_changes[0].get("change_pct", 0) > 0:
            latest = price_changes[0]
            tips.append(f"ಎಚ್ಚರಿಕೆ: {latest['ingredient_name']} ಬೆಲೆ {latest['change_pct']}% ಹೆಚ್ಚಾಗಿದೆ.")
        return " ".join(tips)

    if lang.startswith("bn"):
        if profit < 0:
            tips.append(f"আজ ₹{abs(round(profit))} ক্ষতি হয়েছে। খরচ এবং অপচয় পরীক্ষা করুন।")
        elif sales >= target:
            tips.append(f"দারুণ! ₹{int(target)} লক্ষ্য ছাড়িয়ে আজকের লাভ ₹{int(profit)}।")
        else:
            tips.append(f"আজকের লাভ ₹{int(profit)}। {top_item_name} সবচেয়ে বেশি বিক্রি হয়েছে।")
        if festivals:
            tips.append(f"সামনে {festivals[0]['name']} আসছে — বাড়তি মজুত রাখুন।")
        if weather.get("rain_likely"):
            tips.append("বৃষ্টির সম্ভাবনা — গরম চা আর পকোড়া তৈরি রাখুন।")
        if price_changes and price_changes[0].get("change_pct", 0) > 0:
            latest = price_changes[0]
            tips.append(f"সতর্কতা: {latest['ingredient_name']}-এর দাম {latest['change_pct']}% বেড়েছে।")
        return " ".join(tips)

    if lang.startswith("mr"):
        if profit < 0:
            tips.append(f"आज ₹{abs(round(profit))} तोटा झाला. खर्च आणि नासाडी तपासा.")
        elif sales >= target:
            tips.append(f"छान! ₹{int(target)} चे लक्ष्य पार करून आज ₹{int(profit)} नफा झाला.")
        else:
            tips.append(f"आजचा नफा ₹{int(profit)} आहे. {top_item_name} सर्वाधिक विकला गेला.")
        if festivals:
            tips.append(f"लवकरच {festivals[0]['name']} येत आहे — जास्त साठा ठेवा.")
        if weather.get("rain_likely"):
            tips.append("पाऊस अपेक्षित — गरम चहा आणि भजी तयार ठेवा.")
        if price_changes and price_changes[0].get("change_pct", 0) > 0:
            latest = price_changes[0]
            tips.append(f"इशारा: {latest['ingredient_name']} चा दर {latest['change_pct']}% वाढला आहे.")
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
            if any(m in q for m in ["milk", "பால்", "ಹಾಲು", "పాలు", "দুধ", "दूध", "doodh"]):
                if milk_row:
                    if lang.startswith("ta"):
                        return f"பால் இருப்பு: {milk_row['current_stock']} {milk_row['unit']} (குறைந்தபட்சம்: {milk_row['min_stock']} {milk_row['unit']}).", "Calculated Inventory"
                    if lang.startswith("kn"):
                        return f"ಹಾಲು ದಾಸ್ತಾನು: {milk_row['current_stock']} {milk_row['unit']} (ಕನಿಷ್ಠ: {milk_row['min_stock']} {milk_row['unit']}).", "Calculated Inventory"
                    if lang.startswith("te"):
                        return f"పాలు స్టాక్: {milk_row['current_stock']} {milk_row['unit']} (కనీసం: {milk_row['min_stock']} {milk_row['unit']}).", "Calculated Inventory"
                    if lang.startswith("bn"):
                        return f"দুধের স্টক: {milk_row['current_stock']} {milk_row['unit']} (সর্বনিম্ন: {milk_row['min_stock']} {milk_row['unit']})।", "Calculated Inventory"
                    if lang.startswith("mr"):
                        return f"दुधाचा साठा: {milk_row['current_stock']} {milk_row['unit']} (किमान: {milk_row['min_stock']} {milk_row['unit']}).", "Calculated Inventory"
                    if lang.startswith("hi"):
                        return f"Doodh ka stock: {milk_row['current_stock']} {milk_row['unit']} (minimum: {milk_row['min_stock']} {milk_row['unit']}).", "Calculated Inventory"
                    return f"You have {milk_row['current_stock']} {milk_row['unit']} of milk left (minimum threshold: {milk_row['min_stock']} {milk_row['unit']}).", "Calculated Inventory"
            if low:
                names = ", ".join(f"{s['ingredient']} ({s['current_stock']} {s['unit']})" for s in low[:3])
                if lang.startswith("ta"):
                    return f"குறைந்த இருப்பு: {names}.", "Calculated Inventory"
                if lang.startswith("kn"):
                    return f"ಕಡಿಮೆ ದಾಸ್ತಾನು: {names}.", "Calculated Inventory"
                if lang.startswith("te"):
                    return f"తక్కువ స్టాక్: {names}.", "Calculated Inventory"
                if lang.startswith("bn"):
                    return f"কম স্টক: {names}।", "Calculated Inventory"
                if lang.startswith("mr"):
                    return f"कमी साठा: {names}.", "Calculated Inventory"
                if lang.startswith("hi"):
                    return f"Kam stock wale items: {names}.", "Calculated Inventory"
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
            if lang.startswith("te"):
                return f"ధర హెచ్చరిక: {pc['ingredient_name']} {pc['change_pct']}% పెరిగింది (₹{pc['old_price']} → ₹{pc['new_price']}).", "Observed Price History"
            if lang.startswith("bn"):
                return f"দাম বৃদ্ধির সতর্কতা: {pc['ingredient_name']} {pc['change_pct']}% বেড়েছে (₹{pc['old_price']} → ₹{pc['new_price']})।", "Observed Price History"
            if lang.startswith("mr"):
                return f"भाववाढ इशारा: {pc['ingredient_name']} {pc['change_pct']}% वाढले (₹{pc['old_price']} → ₹{pc['new_price']}).", "Observed Price History"
            if lang.startswith("hi"):
                return f"Price alert: {pc['ingredient_name']} ka rate {pc['change_pct']}% badha hai (₹{pc['old_price']} → ₹{pc['new_price']}).", "Observed Price History"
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

    if any(w in q for w in ["tomorrow", "buy", "kal", "lena", "procurement", "stock up", "நாளை", "ನಾಳೆ", "రేపు", "কাল", "কিনব", "उद्या", "खरेदी"]):
        ans, src = _loc("tomorrow")
        return {"answer": ans, "source": src}
    if any(w in q for w in ["most", "top", "best", "zyada", "sell", "அதிகம்", "ಹೆಚ್ಚು", "ఎక్కువ", "বেশি", "सर्वाधिक"]):
        ans, src = _loc("top")
        return {"answer": ans, "source": src}
    if any(w in q for w in ["milk", "stock", "left", "inventory", "kitna bacha", "பால்", "ಹಾಲು", "పాలు", "দুধ", "दूध", "இருப்பு", "ದಾಸ್ತಾನು", "స్టాక్", "স্টক", "साठा"]):
        ans, src = _loc("stock")
        return {"answer": ans, "source": src}
    if any(w in q for w in ["price", "hike", "cost", "expensive", "விலை", "ಬೆಲೆ", "ధర", "দাম", "भाव"]):
        ans, src = _loc("price")
        return {"answer": ans, "source": src}
    if any(w in q for w in ["why", "lower", "loss", "margin", "profit", "earn", "sales", "today", "kamai", "bikri", "லாபம்", "குறைவு", "வருமானம்", "இன்று", "ಲಾಭ", "ಕಡಿಮೆ", "ಗಳಿಸಿದೆ", "ಇಂದು", "లాభం", "తగ్గింది", "సంపాదించాను", "ఈ రోజు", "লাভ", "কম", "আয়", "আজ", "नफा", "कमी", "कमाई", "आज", "लाभ"]):
        is_why = any(w in q for w in ["why", "lower", "loss", "margin", "kam", "குறைவு", "ஏன்", "ಕಡಿಮೆ", "ಏಕೆ", "తగ్గింది", "ఎందుకు", "কম", "কেন", "कमी", "का"])
        ans, src = _loc("profit_why") if is_why else _loc("today")
        return {"answer": ans, "source": src}
    if any(w in q for w in ["week", "hafte", "7 day", "வாரம்", "ವಾರ", "వారం", "সপ্তাহ", "आठवडा"]):
        ans, src = _loc("week")
        return {"answer": ans, "source": src}
    if any(w in q for w in ["tip", "advice", "improve", "grow", "increase", "help", "idea", "யோசனை", "ಸಲಹೆ", "సలహా", "পরামর্শ", "सल्ला"]):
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
    if lang.startswith("te"):
        return {
            "answer": "ఈ ప్రశ్నకు పూర్తి AI సమాధానం కోసం GEMINI_API_KEY జోడించండి. ప్రస్తుతం ఈ రోజు అమ్మకాలు, లాభం, పాలు స్టాక్ లేదా రేపటి కొనుగోలు గురించి అడగండి.",
            "source": "Offline Rule Advisor (Add GEMINI_API_KEY for open Q&A)",
        }
    if lang.startswith("bn"):
        return {
            "answer": "এই প্রশ্নের পূর্ণ AI উত্তরের জন্য GEMINI_API_KEY যোগ করুন। এখন আজকের বিক্রি, লাভ, দুধের স্টক বা আগামীকালের কেনাকাটা সম্পর্কে জিজ্ঞাসা করুন।",
            "source": "Offline Rule Advisor (Add GEMINI_API_KEY for open Q&A)",
        }
    if lang.startswith("mr"):
        return {
            "answer": "या प्रश्नाच्या पूर्ण AI उत्तरासाठी GEMINI_API_KEY जोडा. सध्या तुम्ही आजची विक्री, नफा, दुधाचा साठा किंवा उद्याच्या खरेदीबद्दल विचारू शकता.",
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
