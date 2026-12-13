# Baccarat Rouge 540, kitchen version: inspired-by home recipe.

sections = [
    "Baccarat Rouge 540, kitchen version (inspired-by, not the commercial formula)",
    "Base: 10 ml perfumer's alcohol in a 15 ml amber spray bottle.",
    (
        "Drops: saffron fragrance oil 3, jasmine absolute (10%) 4, "
        "ambroxan solution (10%) 8, amber fragrance oil 5, cedarwood 3, "
        "fir balsam (10%) 2, ethyl maltol (cotton-candy sugar note, 10%) 4, "
        "oakmoss (10%) 1."
    ),
    (
        "Order: ambroxan and amber first, then cedar, fir, oakmoss; "
        "jasmine and saffron last so the top stays bright. "
        "Add alcohol and shake 30 seconds."
    ),
    (
        "Macerate 14 days dark and cool, shaking daily; "
        "the sugary amberwood glow arrives around day 10."
    ),
    "As mixed it is roughly 15%, wearable as-is; add 5 ml alcohol for softer.",
    "Wear 1-2 sprays max: it projects for hours and clings to coats for days.",
    "Store away from heat and light; use within 6 months.",
]

recipe = "\n".join(sections)

with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(recipe)
