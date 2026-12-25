import os

# Revised for concreteness within 200 chars: timed aromatic broth, measured
# soy/mirin tare, fresh-noodle timing, named toppings, and the memorable
# off-heat yolk trick (silk without curdling). Semicolons keep steps cookable.
LINE = (
    "Simmer 500ml chicken stock, ginger, garlic, shiitake 15 min; "
    "season 2 tbsp soy, 1 tbsp mirin, sesame oil; cook fresh noodles 2 min; "
    "top jammy egg, scallions, chili crisp; whisk yolk off-heat for silk."
)

assert 1 <= len(LINE) <= 200
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
