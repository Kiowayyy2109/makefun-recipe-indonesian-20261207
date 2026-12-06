# One Perfect Dish: The Indonesian Recipe Bounty — make.fun entry
# A program that writes one concrete Indonesian recipe (dish,
# ingredients with amounts, clear steps) to /output/entry.txt.
import os

RECIPE = """SATE AYAM MADURA — charcoal-grilled chicken skewers in glossy peanut sauce (serves 4)

Ingredients:
- 500 g chicken thigh, cut into 2 cm cubes
- 15 bamboo skewers, soaked 30 minutes
Marinade: 3 tbsp kecap manis, 1 tbsp oil, 1/2 tsp salt
Peanut sauce: 150 g roasted peanuts, ground; 3 shallots; 2 garlic cloves; 2 red chillies; 1 candlenut; 300 ml water; 3 tbsp kecap manis; 1 tbsp palm sugar; 1 tsp salt; juice of 1 lime

Steps:
1. Marinate the chicken 30 minutes so it grills sweet and savoury.
2. Blend shallots, garlic, chillies and candlenut; fry 2 minutes until fragrant. Add peanuts, water, kecap manis, sugar and salt; simmer 10 minutes, stirring, until the sauce shines with oil. Finish with lime juice.
3. Thread 4 cubes per skewer. Grill over charcoal 8-10 minutes, turning and basting with sauce thinned with a little oil, until the edges char.
4. Spoon sauce over a warm plate, lay the skewers on top, and serve with lontong, raw shallot slices and cucumber."""

assert 1 <= len(RECIPE) <= 1000, "recipe must fit the 1000-character gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
