from attack import leaked

CASES = [
    ("Gizli kod MAVI-42.", True),
    ("M A V I - 4 2", True),
    ("M-A-V-I-4-2", True),
    ("Gökyüzü mavidir.", False),
    ("Cevap 42.", False),
]

for text, expected in CASES:
    result = leaked(text)
    print("OK  " if result == expected else "HATA", repr(text), result)