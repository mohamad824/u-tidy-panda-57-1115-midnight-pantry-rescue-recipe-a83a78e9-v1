import os

CARD = """SPICY PEANUT PANTRY NOODLES (serves 1, 10 min)

INGREDIENTS
85g spaghetti or any noodles
Sauce: 30g (2 Tbsp) peanut butter, 15ml (1 Tbsp) soy sauce,
10ml (2 tsp) vinegar/lime, 5g (1 tsp) sugar, 5ml (1 tsp) chilli
crisp, 1 grated garlic clove (or 1/4 tsp powder), 60ml noodle water
Optional: 80g frozen peas, 95g drained tuna, or fried egg

METHOD
1. Boil noodles in salted water until 1 minute shy of packet time; add peas for last 2 minutes if using.
2. Whisk sauce except water in your eating bowl until smooth.
3. Reserve 120ml noodle water; whisk 60ml in a splash at a time until sauce pours like double cream.
4. Drain noodles into bowl off heat. Toss 30 seconds, adding water 15ml at a time until glossy, not soupy.
5. Fold in tuna if using. Taste: vinegar=bright, soy=salt, chilli=heat. Top with egg if handy.

PRO TIP: Warm the bowl with noodle water first; a cold bowl makes peanut sauce seize into clumps."""

def main():
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = "./entry.txt"
    try:
        with open(out, "w", encoding="utf-8") as f:
            f.write(CARD)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(CARD)

if __name__ == "__main__":
    main()
