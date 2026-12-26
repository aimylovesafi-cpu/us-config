import urllib.request

SOURCES = [
    "https://raw.githubusercontent.com/morpheusadam/v2ray-config/main/subs/bundles/best.txt",
    "https://raw.githubusercontent.com/iboxz/free-v2ray-collector/main/main/vless.txt",
    "https://raw.githubusercontent.com/F0rc3Run/F0rc3Run/refs/heads/main/splitted-by-protocol/vless.txt",
]

seen = set()
out = []

for url in SOURCES:
    try:
        text = urllib.request.urlopen(url, timeout=20).read().decode(errors="ignore")
    except Exception as e:
        print("skip", url, e)
        continue
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith(("vless://", "vmess://", "trojan://")):
            continue
        name = line.lower()
        if "🇺🇸" in line or "united states" in name or "-us" in name or " us " in name or "usa" in name:
            if line not in seen:
                seen.add(line)
                out.append(line)

with open("us.txt", "w") as f:
    f.write("\n".join(out[:200]))

print(len(out), "US configs")
