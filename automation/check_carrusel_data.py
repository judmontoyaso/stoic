import os
import sys
import glob

HERE = os.path.dirname(os.path.abspath(__file__))
folder_name = "dia_01"
folder_path = os.path.join(HERE, "output", "carruseles", folder_name)

images = sorted(glob.glob(os.path.join(folder_path, "*.jpg")))
print(f"Found {len(images)} images:")
for img in images:
    print(f"  {os.path.basename(img)} ({os.path.getsize(img)} bytes)")

caption_path = os.path.join(folder_path, "caption.txt")
if os.path.exists(caption_path):
    with open(caption_path, "r", encoding="utf-8") as f:
        caption = f.read().strip()
    print("\nCaption:")
    print(caption[:150] + "...")
