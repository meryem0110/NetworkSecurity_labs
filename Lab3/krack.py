
from pathlib import Path
import re

# Directory containing the extracted packets and known plaintext
cartella = Path.home() / "Downloads"

# Load the hexadecimal data extracted from packets 192 and 425
c1 = bytes.fromhex((cartella / "c192.hex").read_text().strip())
c2 = bytes.fromhex((cartella / "c425.hex").read_text().strip())

# Load the known plaintext used for the XOR analysis
plaintext = (cartella / "expense-form.txt").read_bytes()

print("Packet 192:", len(c1), "byte")
print("Packet 425:", len(c2), "byte")
print("Known plaintext:", len(plaintext), "byte")

# Verify that the input files have the expected lengths
assert len(c1) == 1423
assert len(c2) == 238
assert len(plaintext) == 1367

# Skip the LLC/SNAP, IPv4 and TCP headers
offset = 48

# Exclude the final 8-byte CCMP authentication tag (MIC)
lunghezza = len(c2) - offset - 8

# Recover the unknown plaintext using the XOR relationship
# C1 XOR C2 XOR P1 = P2
risultato = bytes(
    c1[offset + i] ^ c2[offset + i] ^ plaintext[i]
    for i in range(lunghezza)
)

# Display the recovered HTTP request
print("\nRECOVERED CONTEN:\n")
print(risultato.decode("utf-8", errors="replace"))

flag = re.search(rb"netsec\{[^}]+\}", risultato)

# Search the recovered data for the laboratory flag
if flag:
    print("\nFLAG FOUND:", flag.group().decode())
else:
    print("\nFlag not found: check the alignment")
