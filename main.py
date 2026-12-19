import os

TEXT = """Black Opium-Inspired Kitchen Perfume — 10 mL

1) Fragrance concentrate (weigh into a clean glass vial):
coffee absolute 0.3 g
vanilla absolute 0.4 g
jasmine absolute 0.1 g
orange blossom absolute 0.1 g
pear ester (ethyl butyrate, 1% in ethanol) 0.1 g
pink pepper essential oil 0.1 g
patchouli essential oil 0.2 g
cedarwood essential oil 0.2 g
Total 1.5 g.

2) Add 8.5 g perfumer's alcohol (96% ethanol). Cap and swirl for one minute.
3) Macerate 4 weeks in a cool, dark cupboard, opening the cap briefly once a week. Chill 1 hour, filter through a coffee filter, then cure 1 more week.
4) Fill a 10 mL atomizer.

Patch test: dab one drop on the inner forearm, wait 24 hours, and do not use if it itches or reddens. Keep away from eyes and children; flammable."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
