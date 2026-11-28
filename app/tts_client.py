from __future__ import annotations

import base64
import os
from urllib.parse import quote
import httpx

SARVAM_SPEAKER_MAP = {
    "hi-IN": "shubh",
    "bn-IN": "shubh",
    "ta-IN": "simran",
    "te-IN": "simran",
    "mr-IN": "shubh",
    "gu-IN": "shubh",
    "kn-IN": "simran",
    "ml-IN": "simran",
    "en-IN": "simran_en_customer",
}


async def synthesize_speech(text: str, language: str = "hi-IN") -> bytes | None:
    """
    Generate MP3 speech audio in the requested Indian language.
    1. Uses Sarvam Bulbul TTS if SARVAM_API_KEY is set.
    2. Falls back to free public Google Translate TTS endpoint (no key needed)
       so Tamil/Hindi/Telugu/Kannada/Bengali/Marathi speak natively even on Windows.
    """
    clean_text = (text or "").strip()
    if not clean_text:
        return None

    sarvam_key = os.getenv("SARVAM_API_KEY", "").strip()
    if sarvam_key:
        try:
            speaker = SARVAM_SPEAKER_MAP.get(language, "shubh")
            async with httpx.AsyncClient(timeout=10.0) as client:
                resp = await client.post(
                    "https://api.sarvam.ai/text-to-speech",
                    headers={
                        "api-subscription-key": sarvam_key,
                        "Content-Type": "application/json",
                    },
                    json={
                        "inputs": [clean_text[:500]],
                        "target_language_code": language,
                        "speaker": speaker,
                        "model": "bulbul:v2",
                        "audio_format": "mp3",
                    },
                )
                if resp.status_code == 200:
                    audios = resp.json().get("audios", [])
                    if audios:
                        return base64.b64decode(audios[0])
        except Exception:
            pass

    # Free public TTS fallback (no API key required)
    short_lang = language.split("-")[0].lower() if language else "hi"
    tts_url = (
        "https://translate.googleapis.com/translate_tts"
        f"?ie=UTF-8&client=tw-ob&tl={short_lang}&q={quote(clean_text[:200])}"
    )
    try:
        async with httpx.AsyncClient(timeout=8.0, follow_redirects=True) as client:
            resp = await client.get(
                tts_url,
                headers={"User-Agent": "Mozilla/5.0"},
            )
            if resp.status_code == 200 and resp.content:
                return resp.content
    except Exception:
        pass

    return None
