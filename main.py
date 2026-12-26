import os

TEXT = "I didn't die at 12%, I retired early: you ignored every warning since 20% and still opened the camera, the flashlight and a video of a cat."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
