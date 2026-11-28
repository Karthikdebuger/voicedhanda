from __future__ import annotations

import base64
import json
import os
import websockets


async def transcribe_with_wispr(audio_bytes: bytes, language: str = "auto") -> dict:
    """
    Transcribe 16kHz 16-bit mono PCM audio using Wispr Flow WebSocket API.
    Requires WISPR_API_KEY in environment.
    """
    api_key = os.getenv("WISPR_API_KEY", "").strip()
    if not api_key:
        return {
            "text": "",
            "language": language,
            "provider": "none",
            "error": "WISPR_API_KEY not set — using browser Web Speech API fallback",
        }

    ws_url = f"wss://platform-api.wisprflow.ai/api/v1/dash/ws?api_key=Bearer%20{api_key}"
    chunk_size = 32000  # ~1s of 16kHz 16-bit mono PCM
    chunks = [audio_bytes[i : i + chunk_size] for i in range(0, len(audio_bytes), chunk_size)]

    result = {"text": "", "language": language, "provider": "wispr"}
    try:
        async with websockets.connect(ws_url, open_timeout=8) as ws:
            await ws.send(
                json.dumps(
                    {
                        "type": "start",
                        "language": language,
                        "app_type": "other",
                    }
                )
            )

            for idx, chunk in enumerate(chunks):
                await ws.send(
                    json.dumps(
                        {
                            "type": "append",
                            "audio": base64.b64encode(chunk).decode("utf-8"),
                            "position": idx,
                        }
                    )
                )

            await ws.send(json.dumps({"type": "commit", "total_packets": len(chunks)}))

            async for msg in ws:
                data = json.loads(msg)
                if data.get("text"):
                    result["text"] = data["text"]
                if data.get("language"):
                    result["language"] = data["language"]
                if data.get("type") == "final":
                    break
        return result
    except Exception as exc:
        return {
            "text": "",
            "language": language,
            "provider": "wispr_error",
            "error": str(exc),
        }
