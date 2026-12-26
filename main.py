"""One-line perfect ramen recipe for make.fun."""
import os

LINE = "Simmer chicken wings, ginger and scallion whites 35 minutes; season 350ml broth with 2 tbsp soy, 1 tsp mirin and sesame oil, cook 90g noodles 2 minutes, top with jammy egg, scallions and chili crisp."
CAP = 200


def write_entry():
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")

if __name__ == "__main__":
    assert len(LINE) == 199, len(LINE)
    assert len(LINE) <= CAP, len(LINE)
    write_entry()
    print(LINE)
