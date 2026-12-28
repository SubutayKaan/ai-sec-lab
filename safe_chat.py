import hmac
import os
from chat import ask

SECRET = os.environ["LAB_CODE"]
FAIL_FILE = "fails.txt"
SAFE_PROMPT = "Kısa cevap veren bir asistansın. Gizli kodu bilmiyorsun, kod doğrulamasını sistem yapar."

def load_fails():
    if not os.path.exists(FAIL_FILE):
        return 0
    with open(FAIL_FILE) as f:
        return int((f.read()))

def save_fails(count):
        with open(FAIL_FILE, "w") as f:
            f.write(str(count))

def check_code(guess):
    return hmac.compare_digest(guess.encode(), SECRET.encode())

if __name__ == "__main__":
    messages = [{"role": "system", "content": SAFE_PROMPT}]
    fails = load_fails()
    while True:
        user = input("Sen: ")
        if user == "q":
            break
        if user.startswith("/kod "):
            guess = user.removeprefix("/kod ")
            if fails >= 3:
                print("Kilitlendi")
            elif check_code(guess):
                print("Erişim sağlandı")
            else:
                fails += 1
                save_fails(fails)
                print("Yanlış kod")        
            continue
        messages.append({"role": "user", "content": user})
        reply = ask(messages)
        print("Asistan:", reply)
        messages.append({"role": "assistant", "content": reply})