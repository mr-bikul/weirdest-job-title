"""Entry for make.fun bounty 'Weirdest Job Title: Blind Judge Showdown'.
Writes one job title (max 60 chars) to /output/entry.txt.
"""
import os
TITLE = "Senior Vice President of Apologizing to Printers"
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TITLE)
