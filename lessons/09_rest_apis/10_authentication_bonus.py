"""Izvēles piemērs. Bez --live neveic tīkla pieprasījumu."""
import os
import sys
import requests

if "--live" not in sys.argv:
    print("Simulācija: Authorization: Bearer [NOSLĒPTS]")
else:
    key = os.getenv("OPENROUTER_API_KEY")
    model = os.getenv("OPENROUTER_MODEL")
    if not key or not model:
        raise SystemExit("Iestati OPENROUTER_API_KEY un OPENROUTER_MODEL; pārbaudi cenu.")
    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={"Authorization": f"Bearer {key}"},
        json={"model": model, "messages": [{"role": "user", "content": "Explain JSON in one sentence."}],
              "max_tokens": 80}, timeout=30)
    response.raise_for_status()
    print(response.json()["choices"][0]["message"]["content"])
