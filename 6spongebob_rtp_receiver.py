#!/usr/bin/env python3

"""
=========================================================
SPONGEBOB RTP RECEIVER
=========================================================

This program listens for RTP packets.

For every RTP packet received:

1. Remove the 12-byte RTP header.
2. Save the JPEG payload.
3. After the final packet arrives,
   rebuild the original JPEG.
"""

import socket

# ------------------------------------------------------
# Configuration
# ------------------------------------------------------

LISTEN_IP = "127.0.0.1"

PORT = 5004

OUTPUT_FILE = "recovered_spongebob.jpg"

EXPECTED_PACKETS = 110

# ------------------------------------------------------
# Create a UDP socket.
# ------------------------------------------------------

receiver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# ------------------------------------------------------
# Bind the socket.
#
# This tells Linux:
#
# "Deliver UDP packets arriving on
# 127.0.0.1:5004 to this program."
# ------------------------------------------------------

receiver.bind((LISTEN_IP, PORT))

print("=" * 60)
print("SPONGEBOB RTP RECEIVER")
print("=" * 60)

print(f"\nListening on {LISTEN_IP}:{PORT}")

payloads = []

# ------------------------------------------------------
# Receive packets.
# ------------------------------------------------------

while len(payloads) < EXPECTED_PACKETS:

    packet, address = receiver.recvfrom(2048)

    # First 12 bytes = RTP Header

    rtp_header = packet[:12]

    # Everything after the header is JPEG data.

    jpeg_payload = packet[12:]

    payloads.append(jpeg_payload)

    print(
        f"Packet {len(payloads):3d}"
        f"   Received"
        f"   Payload={len(jpeg_payload)} bytes"
    )

print("\nRebuilding JPEG...")

with open(OUTPUT_FILE, "wb") as image:

    for payload in payloads:

        image.write(payload)

print("\nImage successfully rebuilt!")

print(f"Saved as {OUTPUT_FILE}")

receiver.close()