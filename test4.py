import struct

# Values to be stored in the header
values = (0x1234, 0x00A5)

# Create two header formats
network_header = struct.Struct("!HH")
little_header = struct.Struct("<HH")

# Encode the values using both byte orders
network_bytes = network_header.pack(*values)
little_bytes = little_header.pack(*values)

# Decode network-order bytes using little-endian
decoded = little_header.unpack(network_bytes)

# Display results
print("Original values:", values)
print("Network byte order:", network_bytes.hex(" ").upper())
print("Little-endian:", little_bytes.hex(" ").upper())

print("Network header size:", network_header.size)
print("Little-endian header size:", little_header.size)

print("Network bytes decoded as little-endian:",
      ", ".join(f"0x{x:04X}" for x in decoded))