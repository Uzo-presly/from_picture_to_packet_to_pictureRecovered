#!/usr/bin/env python3

"""
=========================================================
SPONGEBOB CHUNKER
=========================================================

This program prepares our JPEG for transmission.

Networks do not send one huge file.

Instead, they send many smaller packets.

This program divides SpongeBob into fixed-size chunks
that will later become RTP payloads.
"""

# -------------------------------------------------------
# STEP 1
# Name of the JPEG file.
# -------------------------------------------------------

filename = "spongebob.jpg"

# -------------------------------------------------------
# STEP 2
# Choose how many bytes each RTP payload should carry.
#
# We are NOT including RTP headers yet.
#
# This value only represents the JPEG bytes.
# -------------------------------------------------------

PAYLOAD_SIZE = 1000

# -------------------------------------------------------
# STEP 3
# Open the JPEG in binary mode.
# -------------------------------------------------------

with open(filename, "rb") as image_file:
    image_data = image_file.read()

# -------------------------------------------------------
# STEP 4
# Determine the total number of bytes.
# -------------------------------------------------------

total_bytes = len(image_data)

print("=" * 60)
print("SPONGEBOB CHUNKER")
print("=" * 60)

print(f"\nJPEG Size : {total_bytes} bytes")

print(f"Payload Size : {PAYLOAD_SIZE} bytes")

# -------------------------------------------------------
# STEP 5
# Divide the JPEG into chunks.
#
# Each chunk contains at most PAYLOAD_SIZE bytes.
# -------------------------------------------------------

chunks = []

# -------------------------------------------------------
# Move through the JPEG 1000 bytes at a time.
# -------------------------------------------------------

for start in range(0, total_bytes, PAYLOAD_SIZE):

    # -----------------------------------------------
    # Calculate where this chunk ends.
    #
    # Normally:
    #
    # start + 1000
    #
    # But the final chunk may be smaller.
    # -----------------------------------------------

    end = min(start + PAYLOAD_SIZE, total_bytes)

    # -----------------------------------------------
    # Extract this section of the JPEG.
    # -----------------------------------------------

    chunk = image_data[start:end]

    # -----------------------------------------------
    # Save the chunk.
    # -----------------------------------------------

    chunks.append(chunk)

# -------------------------------------------------------
# STEP 6
# Display overall statistics.
# -------------------------------------------------------

print(f"\nTotal RTP Payloads Needed : {len(chunks)}")

print("\n" + "-" * 60)

# -------------------------------------------------------
# STEP 7
# Display information about every chunk.
# -------------------------------------------------------

for packet_number, chunk in enumerate(chunks, start=1):

    # -----------------------------------------------
    # Calculate the first byte in this payload.
    # -----------------------------------------------

    first_byte = (packet_number - 1) * PAYLOAD_SIZE

    # -----------------------------------------------
    # Calculate the last byte.
    # -----------------------------------------------

    last_byte = first_byte + len(chunk) - 1

    print(f"\nPacket {packet_number}")

    print(f"Bytes        : {first_byte} -> {last_byte}")

    print(f"Payload Size : {len(chunk)} bytes")

print("\nDone.")