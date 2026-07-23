#!/usr/bin/env python3

"""
=========================================================
SPONGEBOB JPEG PARSER
=========================================================

This program does more than display bytes.

It searches through the JPEG looking for
JPEG MARKERS.

A JPEG marker always begins with:

    FF

followed by another byte that tells us
what kind of marker it is.
"""

# -------------------------------------------------------
# STEP 1
# Open the JPEG in binary mode ("rb")
# -------------------------------------------------------

filename = "spongebob.jpg"

with open(filename, "rb") as image_file:
    data = image_file.read()

print("=" * 60)
print("SPONGEBOB JPEG PARSER")
print("=" * 60)

# -------------------------------------------------------
# Dictionary of common JPEG markers.
#
# The key is the marker byte.
#
# Example:
#
# FF D8
#
# D8 is the key.
# -------------------------------------------------------

markers = {

    0xD8: "Start Of Image (SOI)",

    0xD9: "End Of Image (EOI)",

    0xE0: "APP0 (JFIF)",

    0xE1: "APP1 (EXIF)",

    0xE2: "APP2 (ICC Profile)",

    0xDB: "Define Quantization Table",

    0xC0: "Start Of Frame",

    0xC4: "Define Huffman Table",

    0xDA: "Start Of Scan"
}

print("\nSearching for JPEG markers...\n")

# -------------------------------------------------------
# Look through the JPEG one byte at a time.
#
# range(len(data)-1)
#
# We stop one byte before the end because
# every marker is TWO bytes:
#
# FF XX
# -------------------------------------------------------

for i in range(len(data)-1):

    # Is the current byte FF?
    if data[i] == 0xFF:

        # Look at the next byte
        marker = data[i + 1]

        # Is it one of the markers we know?
        if marker in markers:

            print(
                f"Offset 0x{i:08X} : "
                f"FF {marker:02X} --> {markers[marker]}"
            )

print("\nDone.")