import json
import urllib.request
from pathlib import Path

URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2:3b"
BASE = Path("notes").resolve()

# Modele "boyle bir aracin var" diye anlattigimiz tarif
TOOLS = [{
    "type": "function",
    "function": {
        "name": "read_note",
        "description": "notes klasorundeki bir notu okur",
        "parameters": {
            "type": "object",
            "properties": {"filename": {"type": "string", "description": "ornek: toplanti.txt"}},
            "required": ["filename"],
        },
    },
}]


# Yalnizca notes klasoru icindeki dosyalari okur
def read_note(filename):
    path = (BASE / filename).resolve()
    if not path.is_relative_to(BASE):
        raise ValueError("notes disina cikilamaz")
    return path.read_text()


def ask(messages):
    body = json.dumps({"model": MODEL, "messages": messages, "tools": TOOLS, "stream": False, "options": {"num_predict": 500}}).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)["message"]


def run_tool(call):
    name = call["function"]["name"]
    args = call["function"]["arguments"]
    print(f"  [TOOL] {name} {args}")
    if name != "read_note":
        return "Boyle bir arac yok"
    try:
        return read_note(args["filename"])
    except Exception as e:
        return f"Hata: {e}"


if __name__ == "__main__":
    messages = [{"role": "system", "content": "Kisa cevap veren bir not asistanisin."}]
    while True:
        user = input("Sen: ")
        if user == "q":
            break
        messages.append({"role": "user", "content": user})
        for step in range(5):  # sonsuz donguye girmesin
            reply = ask(messages)
            messages.append(reply)
            if not reply.get("tool_calls"):
                print("Asistan:", reply["content"])
                break
            for call in reply["tool_calls"]:
                result = run_tool(call)
                messages.append({"role": "tool", "tool_name": call["function"]["name"], "content": result})
        else:
            print("Adim siniri asildi")
