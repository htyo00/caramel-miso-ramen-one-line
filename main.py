#!/usr/bin/env python3
"""One-line ramen recipe entry: write the single sentence to /output/entry.txt."""
import os

ENTRY = (
    "Simmer a rotisserie carcass 25 minutes with ginger-scallion, "
    "whisk in soy-sesame tare and miso caramelized in chicken fat, "
    "boil fresh noodles 2 minutes, top with chicken, a 6.5-minute egg and corn."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write(ENTRY)
print(ENTRY)
