#!/usr/bin/env python3
"""Regenerate the QR code that points at the onsite agenda PDF.

The QR encodes the GitHub Pages URL for agenda.pdf. If you deploy under a
different owner/repo, update AGENDA_URL and re-run this script.

Usage:
    pip install segno
    python tools/generate_qr.py
"""
import os
import segno

AGENDA_URL = "https://woodrumhouses.github.io/GoToMeeting-0813/agenda.pdf"

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "qr.png")


def main() -> None:
    qr = segno.make(AGENDA_URL, error="h")
    qr.save(OUT, scale=10, border=4, dark="#0b0b0f", light="#ffffff")
    print(f"Wrote {os.path.normpath(OUT)} -> {AGENDA_URL}")


if __name__ == "__main__":
    main()
