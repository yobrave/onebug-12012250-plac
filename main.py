import json
import os
from pathlib import Path

CAP = 280

def load_card():
    folder = Path(__file__).resolve().parent
    data = (folder / "entry.txt").read_text(encoding="utf-8")
    return " ".join(data.split())

def save_card(card):
    spot = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    spot.mkdir(parents=True, exist_ok=True)
    (spot / "entry.txt").write_text(card + "\n", encoding="utf-8")

card = load_card()
n = len(card)
if n < 1 or n > CAP:
    raise SystemExit("wall card rejected at %d chars" % n)
save_card(card)
print(json.dumps({"card_ok": True, "n": n, "max": CAP, "wing": "plac-r2-1202"}))
