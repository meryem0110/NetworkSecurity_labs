import struct
import zlib

data = struct.pack("<BH4s", 0, 123, b"TEST")
crc = zlib.crc32(data)

frame = data + struct.pack("<I", crc)

print("Dati:", data.hex())
print("CRC-32:", hex(crc))
print("Frame:", frame.hex())
print("Lunghezza:", len(frame), "byte")
print("Verifica CRC:", zlib.crc32(frame[:7]) ==
      struct.unpack("<I", frame[7:])[0])

opcode, counter, challenge, received_crc = struct.unpack(
    "<BH4sI", frame
)

print("Opcode:", opcode)
print("Counter:", counter)
print("Challenge:", challenge.decode())
print("CRC ricevuto:", hex(received_crc))