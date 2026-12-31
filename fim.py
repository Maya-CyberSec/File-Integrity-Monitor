import os
import hashlib
import time
def calculate_hash(filepath):
    with open(filepath, "rb") as f:
        data = f.read()
        return hashlib.sha256(data).hexdigest()
folder = "monitored_files"
baseline = {}
for filename in os.listdir(folder):
    path = os.path.join(folder, filename)
    baseline[filename] = calculate_hash(path)
print("Monitoring started...")
while True:
    time.sleep(5)
    current_files = os.listdir(folder)
    for filename in current_files:
        path = os.path.join(folder, filename)
        current_hash = calculate_hash(path)
        if filename not in baseline:
            print("Warning: New file added ->", filename)
        elif baseline[filename] != current_hash:
            print ("Warning: File modified ->", filename)
    for filename in baseline:
        if filename not in current_files:
            print("Warning: File deleted ->", filename)