#!/usr/bin/env python3

"""
=========================================================
SPONGEBOB JPEG INSPECTOR
=========================================================

This program is the first step in our "Packets to Pictures"
project.

Instead of looking at SpongeBob as a picture,
we will look at him exactly as the computer does:

                BYTES

The program will:

1. Open the JPEG.
2. Count how many bytes it contains.
3. Display the first 32 bytes.
4. Display the last 16 bytes.
5. Verify that it is a valid JPEG.
"""

# -------------------------------------------------------
# Name of our JPEG file
# -------------------------------------------------------

filename = "spongebob.jpg"

# -------------------------------------------------------
# Open the JPEG in binary mode
# -------------------------------------------------------

with open(filename, "rb") as image_file:
    jpeg_bytes = image_file.read()

# -------------------------------------------------------
# Display file information
# -------------------------------------------------------

print("=" * 60)
print("SPONGEBOB JPEG INSPECTOR")
print("=" * 60)

print(f"\nFile Name : {filename}")
print(f"File Size : {len(jpeg_bytes)} bytes")

# -------------------------------------------------------
# Display the first 32 bytes
# -------------------------------------------------------

print("\nFirst 32 bytes:")

for byte in jpeg_bytes[:32]:
    print(f"{byte:02X}", end=" ")

print()

# -------------------------------------------------------
# Display the last 16 bytes
# -------------------------------------------------------

print("\nLast 16 bytes:")

for byte in jpeg_bytes[-16:]:
    print(f"{byte:02X}", end=" ")

print()

# -------------------------------------------------------
# Check JPEG markers
# -------------------------------------------------------

print("\nChecking JPEG markers...")

if jpeg_bytes[:2] == b'\xFF\xD8':
    print("✓ JPEG starts with FF D8 (Start Of Image)")
else:
    print("✗ Invalid JPEG header")

if jpeg_bytes[-2:] == b'\xFF\xD9':
    print("✓ JPEG ends with FF D9 (End Of Image)")
else:
    print("✗ Invalid JPEG ending")

print("\nInspection complete.")