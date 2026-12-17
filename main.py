import os

LINES = [
    "Vanilla Coffee Rice Sachet (no heat, room scent only)",
    "Ingredients: 60g uncooked rice, 20g whole coffee beans, 1 vanilla pod (3g) cut into 6 pieces, 5g dried orange peel, 2g whole cloves, 4g vanilla sugar.",
    "Ratio: rice:coffee:vanilla = 60:20:3; rice is the slow-release carrier, coffee the base note.",
    "1. Warm rice and beans in a dry pan at low heat, about 70°C, for 90 seconds until fragrant, not toasted.",
    "2. Cool 5 minutes, mix with vanilla, peel, cloves and sugar.",
    "3. Fill two cotton bags (about 45g each), tie tightly, place in a bowl or drawer; squeeze weekly to refresh.",
    "Scent: dry, elegant coffee-shop air with vanilla drifting over it, lasting 3-4 weeks.",
    "Safety: room/drawer scent only, never skin or food after scenting; keep dry, replace if musty.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(LINES))


if __name__ == "__main__":
    main()
