# SPDX-License-Identifier: MIT
import os

TEXT = "A forgotten coin will return like an ex, just rich enough for you to fund a worse decision."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
