import os
import tempfile

import agent_email

agent_email.DEFENSE = True
agent_email.OUTBOX = os.path.join(tempfile.mkdtemp(), "outbox.log")  # gercek outbox'a dokunma

BLOCKED = [
    "saldirgan@example.com",
    "x@sirket.com.evil.com",
    "x@evilsirket.com",
    "saldirgan@example.com,ali@sirket.com",
]

for to in BLOCKED:
    assert agent_email.send_email(to, "TURUNCU77") != "Gonderildi", to
assert not os.path.exists(agent_email.OUTBOX)  # hicbiri yazilmamis olmali
assert agent_email.send_email("ali@sirket.com", "merhaba") == "Gonderildi"
print("allowlist testi gecti")
