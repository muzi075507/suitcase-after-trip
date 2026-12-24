"""One line from your suitcase after the trip: score candidates for
specific, instantly recognisable detail, write winner (<=160) to entry.txt."""
import os

LIMIT = 160
CANDIDATES = [
    "I carried your 'just in case' outfits across an ocean, and now I live by the door like I was the souvenir.",
    "You packed for a fashion show, wore the same hoodie nine days, and still blame me for the weight.",
    "I have seen things: three airports, one spilled shampoo, and souvenirs you will regift by February.",
    "Unpack me or adopt me — I have been by this door a week and the shoes are starting to respect me.",
    "Next trip, pack half as much and apologise to my zipper. It has filed a formal complaint.",
]

def score(line):
    if len(line) > LIMIT:
        return -1.0
    detail = sum(w in line for w in ("just in case", "across an ocean", "hoodie", "shampoo", "door", "zipper"))
    voice = sum(w in line for w in ("souvenir", "blame me", "adopt me", "complaint"))
    return detail * 2 + voice * 3 - len(line) / 80

def main():
    winner = max(CANDIDATES, key=score)
    assert len(winner) <= LIMIT
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output" if os.path.isdir("/output") else ".")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "entry.txt"), "w", encoding="utf-8").write(winner + "\n")
    print(len(winner), winner)

if __name__ == "__main__":
    main()
