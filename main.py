import os

LINE = "Food: late, doors: shut, laptop: my bed, 3am zoomies: illegal apparently. Two stars — warm keyboard saves you, human."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
