#!/usr/bin/env python3

"""
=========================================================
SPONGEBOB HEX VIEWER
=========================================================

This program displays the JPEG exactly the way
Wireshark displays packet bytes.

Each line contains:

Offset | Hex Bytes | ASCII
"""

# -------------------------------------------------------
# Open the JPEG
# -------------------------------------------------------

filename = "spongebob.jpg"

with open(filename, "rb") as image_file:
    data = image_file.read()

print("=" * 78)
print("SPONGEBOB HEX VIEWER")
print("=" * 78)

# -------------------------------------------------------
# Display 16 bytes per line
# -------------------------------------------------------

for offset in range(0, len(data), 16):

    chunk = data[offset:offset + 16]

    # Hexadecimal representation
    hex_values = " ".join(f"{byte:02X}" for byte in chunk)

    # ASCII representation
    ascii_values = ""

    for byte in chunk:

        if 32 <= byte <= 126:
            ascii_values += chr(byte)
        else:
            ascii_values += "."

    print(f"{offset:08X}  {hex_values:<47}  {ascii_values}")