# The cat left a review in entry.txt; this script just reads it back.
def read_review():
    with open("entry.txt", "r", encoding="utf-8") as f:
        text = f.read()
    return text.strip()

def announce():
    print(read_review())

announce()
