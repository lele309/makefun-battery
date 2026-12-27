import os

TEXT = "I warned you at 20%, 15%, then 12% — after that I wasn't dying, I was filing for divorce from your flashlight."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
