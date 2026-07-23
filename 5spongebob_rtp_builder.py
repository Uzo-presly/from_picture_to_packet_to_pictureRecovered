#!/usr/bin/env python3

"""
=========================================================
SPONGEBOB RTP BUILDER
=========================================================

This program builds ONE RTP packet.

The packet consists of:

12-byte RTP Header

+

1000-byte JPEG Payload
"""

import struct

# -------------------------------------------------------
# STEP 1
# Open the JPEG.
# -------------------------------------------------------

filename = "spongebob.jpg"

with open(filename, "rb") as image_file:
    image_data = image_file.read()

# -------------------------------------------------------
# STEP 2
# Use only the FIRST 1000 bytes.
#
# We are building ONLY Packet 1.
# -------------------------------------------------------

payload = image_data[:1000]

# -------------------------------------------------------
# STEP 3
# RTP Header values.
# -------------------------------------------------------

version = 2
padding = 0
extension = 0
csrc_count = 0

marker = 0

payload_type = 26          # JPEG

sequence_number = 1

timestamp = 1000

ssrc = 12345

# -------------------------------------------------------
# STEP 4
# Build Byte 0.
#
# Bits:
#
# Version
# Padding
# Extension
# CSRC Count
# -------------------------------------------------------

byte0 = (version << 6) | (padding << 5) | (extension << 4) | csrc_count

# -------------------------------------------------------
# STEP 5
# Build Byte 1.
#
# Marker
# Payload Type
# -------------------------------------------------------

byte1 = (marker << 7) | payload_type

# -------------------------------------------------------
# STEP 6
# Pack everything into binary.
#
# ! = Network byte order (Big Endian)
#
# B = Unsigned Byte (1 byte)
#
# H = Unsigned Short (2 bytes)
#
# I = Unsigned Integer (4 bytes)
# -------------------------------------------------------

rtp_header = struct.pack(
    "!BBHII",
    byte0,
    byte1,
    sequence_number,
    timestamp,
    ssrc
)

# -------------------------------------------------------
# STEP 7
# Create the RTP packet.
# -------------------------------------------------------

rtp_packet = rtp_header + payload

print("=" * 60)
print("SPONGEBOB RTP BUILDER")
print("=" * 60)

print(f"\nHeader Length : {len(rtp_header)} bytes")

print(f"Payload Length: {len(payload)} bytes")

print(f"Packet Length : {len(rtp_packet)} bytes")

print("\nFirst 32 bytes of RTP packet:\n")

for b in rtp_packet[:32]:
    print(f"{b:02X}", end=" ")

print("\n")