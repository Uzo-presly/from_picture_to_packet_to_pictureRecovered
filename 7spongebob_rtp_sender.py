#!/usr/bin/env python3

"""
=========================================================
SPONGEBOB RTP SENDER
=========================================================

This program sends the SpongeBob JPEG as RTP packets.

Workflow

JPEG
   ↓
Split into 1000-byte chunks
   ↓
Build RTP header
   ↓
Send using UDP
"""

import socket
import struct
import time

# -------------------------------------------------------
# Configuration
# -------------------------------------------------------

DESTINATION_IP = "127.0.0.1"
DESTINATION_PORT = 5004

JPEG_FILE = "spongebob.jpg"

PAYLOAD_SIZE = 1000

TIMESTAMP = 1000

SSRC = 12345

# -------------------------------------------------------
# Open the JPEG.
# -------------------------------------------------------

with open(JPEG_FILE, "rb") as image_file:
    image_data = image_file.read()

print("=" * 60)
print("SPONGEBOB RTP SENDER")
print("=" * 60)

print(f"\nJPEG Size : {len(image_data)} bytes")

# -------------------------------------------------------
# Create a UDP socket.
# -------------------------------------------------------

sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# -------------------------------------------------------
# Split JPEG into chunks.
# -------------------------------------------------------

sequence_number = 1

for start in range(0, len(image_data), PAYLOAD_SIZE):

    # ---------------------------------------------------
    # Calculate where this payload ends.
    # ---------------------------------------------------

    end = min(start + PAYLOAD_SIZE, len(image_data))

    payload = image_data[start:end]

    # ---------------------------------------------------
    # Build RTP Byte 0
    #
    # Version = 2
    # Padding = 0
    # Extension = 0
    # CSRC Count = 0
    # ---------------------------------------------------

    byte0 = (2 << 6)

    # ---------------------------------------------------
    # Build RTP Byte 1
    #
    # Marker = 0
    # Payload Type = JPEG (26)
    # ---------------------------------------------------

    byte1 = 26

    # ---------------------------------------------------
    # Construct the 12-byte RTP header.
    # ---------------------------------------------------

    rtp_header = struct.pack(
        "!BBHII",
        byte0,
        byte1,
        sequence_number,
        TIMESTAMP,
        SSRC
    )

    # ---------------------------------------------------
    # Attach the JPEG payload.
    # ---------------------------------------------------

    packet = rtp_header + payload

    # ---------------------------------------------------
    # Send packet.
    # ---------------------------------------------------

    sender.sendto(packet, (DESTINATION_IP, DESTINATION_PORT))

    print(
        f"Packet {sequence_number:3d}"
        f"   Sent"
        f"   Payload={len(payload)} bytes"
    )

    # ---------------------------------------------------
    # Increase sequence number.
    # ---------------------------------------------------

    sequence_number += 1

    # ---------------------------------------------------
    # Small delay so the packets don't all arrive
    # at exactly the same instant.
    # ---------------------------------------------------

    time.sleep(0.005)

print("\nTransmission complete.")

sender.close()
