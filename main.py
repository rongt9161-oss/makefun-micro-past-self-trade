import os

# Entry for make.fun: One Line to Your Past Self Before That Trade.
# Writes exactly one line — the entry — to /output/entry.txt.
# The line is 159 characters, inside the 1-280 gate.
LINE = "Future you here: that coin your group chat calls 'the next Bitcoin' is about to teach you what 'down 90%' feels like — close the tab and buy groceries instead."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
