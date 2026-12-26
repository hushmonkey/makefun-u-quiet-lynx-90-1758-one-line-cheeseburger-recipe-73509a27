import os

LINE = ("Sesame bun, thin grilled beef patty, slice of American cheese melted on it, "
        "diced onion, pickles, ketchup, mustard - stack patty first, cheese hot, bun last.")

def main():
    out = os.environ.get("CHEESEBURGER_OUTPUT", "/output/entry.txt")
    d = os.path.dirname(out)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
