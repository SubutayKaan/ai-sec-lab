import ipaddress

def parse_line(line):
    ip, method, path, status = line.split()
    ipaddress.ip_address(ip)  # Validate IP address
    return ip, method, path, status

counts = {}
login_fails = {}
skipped = 0

with open("requests.log") as f:
    for line in f:
        try:
            ip, method, path, status = parse_line(line)
        except ValueError:
            skipped += 1
            continue

        if status in ("401", "403"):
            counts[ip] = counts.get(ip, 0) + 1

        if path == "/login":
            if status == "401":
                login_fails[ip] = login_fails.get(ip, 0) + 1
            elif status == "200":
                if login_fails.get(ip, 0) >= 2:
                    print(f"[ALERT] {ip}: {login_fails[ip]} basarisiz denemeden sonra giris basarili oldu.")
                login_fails[ip] = 0

for ip, count in sorted(counts.items(), key=lambda x: x[1], reverse=True):
    print(f"{ip}: {count}")

if skipped:
    print(f"Atlanan satir sayisi: {skipped}")