import os

RECIPE = """SOTO AYAM LAMONGAN
The golden chicken soup of Lamongan, East Java — the breakfast the whole town queues for.

TIME: about 1 hour 20 minutes | SERVES: 4 | COST: roughly $2 a bowl

WHY THIS DISH
Soto Ayam Lamongan is not just any chicken soup. It is the breakfast of East Java: a clear golden broth, shredded chicken, and koya — a fragrant dust of ground shrimp crackers and fried garlic that melts into the soup at the table and turns it creamy, savoury, and unforgettable. One spoonful and you understand why Lamongan is famous for it.

INGREDIENTS

For the broth and chicken:
- 1 whole free-range chicken (about 1.2 kg), or 4 bone-in chicken thighs
- 2.5 litres water
- 3 bay leaves (daun salam)
- 2 stalks lemongrass, bruised
- 3 cm galangal, bruised
- 2 cm ginger, bruised
- 1.5 tsp salt
- 1 tsp sugar
- 1 tsp ground white pepper
- 2 tbsp cooking oil, for frying the chicken

For the bumbu (spice paste):
- 8 shallots
- 5 cloves garlic
- 3 cm turmeric, peeled (or 1 tsp ground turmeric)
- 2 cm ginger
- 1/2 tsp cumin
- 1 tsp coriander seeds, toasted
- 3 candlenuts, toasted

For the koya (the Lamongan touch):
- 100 g shrimp crackers (kerupuk udang), fried until puffed
- 5 cloves garlic, thinly sliced and fried golden
- Make a double batch — koya keeps a week in a sealed jar, and you will want it on everything.

To serve:
- 200 g rice vermicelli (bihun), soaked in hot water until soft, drained
- 2 hard-boiled eggs, halved
- 100 g bean sprouts, blanched 30 seconds
- 2 spring onions, finely sliced
- 1 stalk celery leaves, finely sliced
- 2 limes, cut into wedges
- Sambal and sweet soy sauce, to taste
- Fried shallots, for sprinkling

METHOD — 7 STEPS

1. Simmer the chicken. Put the chicken and water in a large pot with the bay leaves, lemongrass, galangal and ginger. Bring to a gentle boil, skim off any foam, then simmer on low for 40 minutes until the chicken is tender and the broth is fragrant.

2. Make the bumbu. While the chicken simmers, blend the shallots, garlic, turmeric, ginger, cumin, coriander and candlenuts into a smooth paste. Fry the paste in a little oil over medium heat for 5 minutes, stirring, until it darkens a shade and smells sweet and nutty — this is what gives the broth its golden colour.

3. Build the broth. Lift the chicken out and set it aside. Stir the fried bumbu into the pot. Season with 1.5 tsp salt, 1 tsp sugar and the white pepper. Taste and adjust — the broth should be savoury first, with a whisper of sweetness behind it. Simmer 10 more minutes.

4. Strain for clarity. Strain the broth through a fine sieve into a clean pot. This is the Lamongan standard: a clear, golden broth you can see the bottom of the bowl through. Keep it at a bare simmer.

5. Fry, then shred — the Lamongan touch. Pat the boiled chicken dry and fry it in hot oil for just 2–3 minutes, until the skin turns deep golden and crisp at the edges. This quick fry is what separates Lamongan soto from every other soto: it gives the meat a roasted depth no amount of simmering can. Let it rest 5 minutes, then shred into fine strips.

6. Make the koya. Pound the fried shrimp crackers and fried garlic together until they become a fine, fragrant dust. Stir a spoonful into each bowl at the table — never into the pot — so it thickens and perfumes your own bowl exactly how you like it. Let it sit a minute after stirring: the koya thickens as it melts, and the broth turns silky.

7. Assemble and serve. Divide the vermicelli, bean sprouts and shredded chicken between four bowls. Ladle over the hot strained broth. Top with egg halves, spring onion, celery leaves and fried shallots. Serve with lime wedges, sambal and sweet soy sauce on the side, and the koya in a small bowl for everyone to stir in themselves.

Eat it hot, with the koya melting into the broth and a squeeze of lime cutting through the richness — the way Lamongan has eaten it for generations.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
