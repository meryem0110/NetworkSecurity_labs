
from pathlib import Path
import re

file_path = Path.home() / "Downloads" / "lab4_log.hex"

fragments = {}
total = 0

with open(file_path, "r") as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        data = bytes.fromhex(line.replace(":", ""))
        total += 1

        # Extract the sequence number
        seq = int.from_bytes(data[:2], "little")

        # Extract the log fragment
        payload = data[2:]

        # Remove duplicates
        fragments[seq] = payload

# Reassemble the log in sequence order
log = b"".join(fragments[seq] for seq in sorted(fragments))
log = log.decode("utf-8")

print("Total notifications:", total)
print("Unique fragments:", len(fragments))
print("Duplicates removed:", total - len(fragments))

print("\nReconstructed log:\n")
print(log)

# Extract the flag
flag = re.search(r"netsec\{[^}]+\}", log)

if flag:
    print("\nFLAG:", flag.group())
else:
    print("\nFlag not found")

# Save the reconstructed log
output_path = Path.home() / "Downloads" / "lab4_log.txt"
output_path.write_text(log, encoding="utf-8")
