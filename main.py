import os

LINE = "I parked between floors because Mrs. Chen in 12B presses 'door close' while people are still boarding, so now nobody is closing anything, ever."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
