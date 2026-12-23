# Writes the approved one-line elevator entry to /output/entry.txt.
import os

LINE = "I parked between floors because Mrs. Chen in 12B presses 'Door Close' while people are still boarding, so now nobody is closing anything, ever."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
