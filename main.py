import os

ENTRY = (
    "AYAM TALIWANG (4 servings): Grill 1 small chicken (800g), butterflied and "
    "marinated 30 min in lime and salt, over charcoal 25 min, basting with a "
    "fried paste of 12 red chillies, 8 shallots, 4 garlic, 2 tomatoes, 1 tsp "
    "shrimp paste and 100ml coconut milk. Char the edges, rest 5 min, and serve "
    "with plecing kangkung and rice — smoky first, then a slow Lombok burn."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
