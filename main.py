"""Champion's Loaf: ship the proud little robot baker picture."""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "artwork.jpg")
DEST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(ART, "rb") as src, open(DEST, "wb") as dst:
        shutil.copyfileobj(src, dst)


if __name__ == "__main__":
    main()
