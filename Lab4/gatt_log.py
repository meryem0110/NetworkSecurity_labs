
from pathlib import Path
import re

# Path to the file containing the captured BLE notifications
file_path = Path.home() / "Downloads" / "lab4_log.hex"

# Store unique fragments using their sequence numbers
fragments = {}
total = 0

# Read the captured notifications line by line
with open(file_path, "r") as file:
    for line in file:
        line = line.strip()

        # Skip empty lines
        if not line:
            continue

        # Convert each hexadecimal notification into bytes
        data = bytes.fromhex(line.replace(":", ""))
        total += 1

        # Extract the sequence number
        # The sequence number is encoded in little-endian format
        seq = int.from_bytes(data[:2], "little")

        # Extract the log fragment
        payload = data[2:]

        # Store fragments by sequence number, removing duplicates
        fragments[seq] = payload

# Reassemble the log in sequence order
log = b"".join(fragments[seq] for seq in sorted(fragments))
# Decode the reconstructed log into readable text
log = log.decode("utf-8")

# Display statistics about the captured notifications
print("Total notifications:", total)
print("Unique fragments:", len(fragments))
print("Duplicates removed:", total - len(fragments))

# Display the reconstructed log
print("\nReconstructed log:\n")
print(log)

# Search the reconstructed log for the laboratory flag
flag = re.search(r"netsec\{[^}]+\}", log)

if flag:
    print("\nFLAG:", flag.group())
else:
    print("\nFlag not found")

# Save the reconstructed log
output_path = Path.home() / "Downloads" / "lab4_log.txt"
output_path.write_text(log, encoding="utf-8")
