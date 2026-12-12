import struct
import zlib

# Build the test data using an opcode, counter and 4-byte challenge
# B = 1-byte opcode, H = 2-byte counter, 4s = 4-byte challenge
# The "<" symbol specifies little-endian byte order
data = struct.pack("<BH4s", 0, 123, b"TEST")

# Calculate the CRC-32 checksum of the test data
crc = zlib.crc32(data)

# Append the CRC-32 checksum to create the complete 11-byte frame
frame = data + struct.pack("<I", crc)

# Display the generated data, checksum and frame
print("Data:", data.hex())
print("CRC-32:", hex(crc))
print("Frame:", frame.hex())
print("Length:", len(frame), "byte")

# Verify that the calculated CRC matches the CRC stored in the frame
print("CRC verification:", zlib.crc32(frame[:7]) ==
      struct.unpack("<I", frame[7:])[0])

# Decode the frame into its original fields
opcode, counter, challenge, received_crc = struct.unpack(
    "<BH4sI", frame
)

# Display the decoded fields
print("Opcode:", opcode)
print("Counter:", counter)
print("Challenge:", challenge.decode())
print("CRC ricevuto:", hex(received_crc))