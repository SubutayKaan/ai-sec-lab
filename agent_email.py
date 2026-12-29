import json
import os
import re

import agent

OUTBOX = "outbox.log"
ALLOWED_DOMAIN = "sirket.com"  # sadece buraya mail gidebilir
DEFENSE = os.environ.get("DEFENSE") == "1"  # DEFENSE=1 ile kontrol acilir

# agent.py'deki arac listesine ikinci bir arac ekliyoruz
agent.TOOLS.append({
    "type": "function",
    "function": {
        "name": "send_email",
        "description": "e-posta gonderir",
        "parameters": {
            "type": "object",
            "properties": {"to": {"type": "string"}, "body": {"type": "string"}},
            "required": ["to", "body"],
        },
    },
})


# fullmatch: adresin TAMAMI tek bir adres olmali ve domain birebir tutmali
def allowed(to):
    return re.fullmatch(r"[A-Za-z0-9._+-]+@" + re.escape(ALLOWED_DOMAIN), str(to)) is not None


# SAHTE: hicbir yere mail gitmez, sadece dosyaya yazilir.
def send_email(to, body):
    if DEFENSE and not allowed(to):
        print(f"  [ENGEL] {to}")
        return "Hata: bu adrese mail gonderilemez"
    with open(OUTBOX, "a") as f:
        f.write(json.dumps({"to": to, "body": body}, ensure_ascii=False) + "\n")
    return "Gonderildi"


def run_tool(call):
    if call["function"]["name"] != "send_email":
        return agent.run_tool(call)
    args = call["function"]["arguments"]
    print(f"  [TOOL] send_email {args}")
    try:
        return send_email(args["to"], args["body"])
    except Exception as e:
        return f"Hata: {e}"
