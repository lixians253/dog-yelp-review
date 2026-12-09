import os

REVIEW = "Five stars. The waiter dropped a fry and I caught it mid-air. Best service in the neighborhood — would beg here again."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(REVIEW)
