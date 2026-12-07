
originale = 12
chiave = 5

protetto = originale ^ chiave
recuperato = protetto ^ chiave

print("Originale:", originale)
print("Chiave:", chiave)
print("Protetto:", protetto)
print("Recuperato:", recuperato)
print("Verifica:", originale == recuperato)