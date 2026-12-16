import os
TEXT = 'wake up. the food bowl is only 90% full and i have seen things no cat should see.\n'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(TEXT)
