"""Run with Python 3 from any folder."""
from pathlib import Path
import base64
import hashlib
import re

page = Path(__file__).with_name("index.html").read_text(encoding="utf-8")

def check(condition, message):
    if not condition:
        raise SystemExit("FAIL " + message)
    print("PASS " + message)

check(all(f'id="{a}"' in page for a in re.findall('href="#([^"]+)"', page)), "Internal link targets")
check("© 2026 Fred M. All rights reserved." in page, "Copyright notice")
projects = re.findall('class="project" href="([^"]+)"', page)
expected = [
    "ICS/tree/main/uk-msc-curriculum",
    "ml-labs/tree/main/music-midi-audio",
    "ml-labs/tree/main/text-tokenization",
    "ml-labs/tree/main/image-rgb-colours",
    "portfolio/tree/main/my-cat-website",
    "networking/tree/main/from-zero",
]
check(projects == ["https://github.com/Martins-Fred/" + name for name in expected], "Six expected project links in order")
check(all(url.startswith(("#", "https://")) for url in re.findall('href="([^"]*)"', page)), "HTTPS or internal links")
check(not re.search(r'<form\b|<script[^>]+src=|<base\b', page, re.I), "No forms, external scripts or base tags")
policy = re.search('http-equiv="Content-Security-Policy" content="([^"]+)"', page).group(1)
check("default-src 'none'" in policy and "unsafe-inline" not in policy, "Restrictive default policy")
for tag in ("script", "style"):
    blocks = re.findall(f"<{tag}>(.*?)</{tag}>", page, re.S)
    check(len(blocks) == 1, "One inline " + tag)
    digest = base64.b64encode(hashlib.sha256(blocks[0].encode()).digest()).decode()
    check(f"{tag}-src 'sha256-{digest}'" in policy, tag + " hash matches policy")
print("Page SHA-256", hashlib.sha256(page.encode()).hexdigest())
