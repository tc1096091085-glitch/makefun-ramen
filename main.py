"""One-line recipe for the perfect bowl of ramen."""
import os
os.makedirs("/output", exist_ok=True)
line = "Simmer pork bones, ginger and garlic 3 hours; season with soy, mirin, sesame oil; cook fresh noodles 90 seconds; top with chashu, a 6-minute egg, scallions, and a spoon of black garlic oil."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
