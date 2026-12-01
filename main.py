"""Museum placard stager for the Placard from 3026 bounty."""
import json
import os

WALL_LIMIT = 280


class Placard:
    def __init__(self):
        self.src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")

    def load(self):
        with open(self.src, "rb") as fh:
            return fh.read()

    def verify(self, raw):
        card = raw.decode("utf-8").strip()
        if not card:
            raise SystemExit("empty wall card")
        if len(card) > WALL_LIMIT:
            raise SystemExit("wall card over limit: %d" % len(card))
        return card

    def describe(self, card):
        return {"first_word": card.split(" ", 1)[0], "word_total": len(card.split())}

    def ship(self, card):
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
            fh.write(card.encode("utf-8"))
        return out_dir


def main():
    p = Placard()
    card = p.verify(p.load())
    where = p.ship(card)
    print(json.dumps({"card_chars": len(card), "ceiling": WALL_LIMIT, "staged_in": where,
                      "label": p.describe(card)}))


main()
