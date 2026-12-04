# Prints the cat's honest review kept in entry.txt beside this script.
# Wherever the process starts, the review is located from this file's
# own path, so a foreign working directory cannot break the lookup.


def load_review():
    script = __file__
    slash = script.rfind("/")
    folder = script[:slash] if slash >= 0 else "."
    review_path = folder + "/entry.txt"
    with open(review_path, encoding="utf-8") as source:
        return source.read().strip()


if __name__ == "__main__":
    print(load_review())
