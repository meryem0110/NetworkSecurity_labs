
from pathlib import Path
import re

cartella = Path.home() / "Downloads"

# Leggiamo i due pacchetti cifrati
c1 = bytes.fromhex((cartella / "c192.hex").read_text().strip())
c2 = bytes.fromhex((cartella / "c425.hex").read_text().strip())

# Testo pubblico conosciuto
plaintext = (cartella / "expense-form.txt").read_bytes()

print("Pacchetto 192:", len(c1), "byte")
print("Pacchetto 425:", len(c2), "byte")
print("Modulo pubblico:", len(plaintext), "byte")

# Verifica delle dimensioni attese
assert len(c1) == 1423
assert len(c2) == 238
assert len(plaintext) == 1367

# LLC/SNAP (8) + IPv4 (20) + TCP (20)
offset = 48

# Escludiamo il MIC CCMP finale di 8 byte
lunghezza = len(c2) - offset - 8

# C1 XOR C2 XOR P1 = P2
risultato = bytes(
    c1[offset + i] ^ c2[offset + i] ^ plaintext[i]
    for i in range(lunghezza)
)

print("\nCONTENUTO RECUPERATO:\n")
print(risultato.decode("utf-8", errors="replace"))

flag = re.search(rb"netsec\{[^}]+\}", risultato)

if flag:
    print("\nFLAG TROVATO:", flag.group().decode())
else:
    print("\nFlag non trovato: verificare l'allineamento.")
