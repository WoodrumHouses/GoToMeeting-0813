#!/usr/bin/env python3
"""Generate a simple, dependency-free agenda.pdf placeholder.

Replace agenda.pdf with the real agenda anytime, or edit the AGENDA data
below and re-run:  python tools/make_agenda.py
"""
import os

TITLE = "GitHub \u00d7 GoTo \u2014 Executive Onsite"
SUBTITLE = "Agenda"
DATELINE = "August 13, 2026  \u00b7  GitHub HQ, San Francisco  \u00b7  9:00 AM \u2013 4:00 PM PT"

AGENDA = [
    ("9:00", "Welcome, introductions & objectives"),
    ("9:30", "GitHub platform overview & strategy"),
    ("10:15", "GitHub Copilot & the AI roadmap"),
    ("11:00", "Break"),
    ("11:15", "Security & compliance: GHAS, dependency management"),
    ("12:00", "Lunch & networking"),
    ("1:00", "Hands-on deep dive"),
    ("2:30", "Adoption & rollout planning"),
    ("3:15", "Break"),
    ("3:30", "Q&A and next steps"),
    ("4:00", "Close"),
]

FOOTER = "Placeholder agenda \u2014 edit tools/make_agenda.py or replace agenda.pdf."

OUT = os.path.join(os.path.dirname(__file__), "..", "agenda.pdf")


def esc(s: str) -> bytes:
    """Encode text as WinAnsi (cp1252) and escape PDF string specials."""
    b = s.encode("cp1252", "replace")
    return b.replace(b"\\", b"\\\\").replace(b"(", b"\\(").replace(b")", b"\\)")


def build_content() -> bytes:
    lines = []
    lines.append(b"q")
    # Orange divider + accents use this fill color; reset to text color per block.
    # Title
    lines.append(b"BT /F2 24 Tf 0.06 0.07 0.09 rg 72 720 Td (" + esc(TITLE) + b") Tj ET")
    # Subtitle (orange)
    lines.append(b"BT /F2 13 Tf 0.96 0.55 0.18 rg 72 696 Td (" + esc(SUBTITLE.upper()) + b") Tj ET")
    # Dateline (gray)
    lines.append(b"BT /F1 11 Tf 0.40 0.44 0.49 rg 72 676 Td (" + esc(DATELINE) + b") Tj ET")
    # Divider rule
    lines.append(b"0.90 0.55 0.18 rg 72 662 468 1.5 re f")

    y = 636
    for t, d in AGENDA:
        lines.append(b"BT /F2 12 Tf 0.96 0.55 0.18 rg 72 %d Td (" % y + esc(t) + b") Tj ET")
        lines.append(b"BT /F1 12 Tf 0.10 0.12 0.15 rg 160 %d Td (" % y + esc(d) + b") Tj ET")
        y -= 26

    lines.append(b"BT /F1 9 Tf 0.55 0.58 0.62 rg 72 90 Td (" + esc(FOOTER) + b") Tj ET")
    lines.append(b"Q")
    return b"\n".join(lines)


def main() -> None:
    content = build_content()
    objs = []
    objs.append(b"<< /Type /Catalog /Pages 2 0 R >>")
    objs.append(b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>")
    objs.append(
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
        b"/Resources << /Font << /F1 5 0 R /F2 6 0 R >> >> /Contents 4 0 R >>"
    )
    objs.append(b"<< /Length %d >>\nstream\n" % len(content) + content + b"\nendstream")
    objs.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
    objs.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")

    pdf = bytearray(b"%PDF-1.5\n%\xe2\xe3\xcf\xd3\n")
    offsets = []
    for i, body in enumerate(objs, start=1):
        offsets.append(len(pdf))
        pdf += b"%d 0 obj\n" % i + body + b"\nendobj\n"

    xref_pos = len(pdf)
    n = len(objs) + 1
    pdf += b"xref\n0 %d\n" % n
    pdf += b"0000000000 65535 f \n"
    for off in offsets:
        pdf += b"%010d 00000 n \n" % off
    pdf += b"trailer\n<< /Size %d /Root 1 0 R >>\n" % n
    pdf += b"startxref\n%d\n%%%%EOF" % xref_pos

    with open(OUT, "wb") as f:
        f.write(pdf)
    print(f"Wrote {os.path.normpath(OUT)} ({len(pdf)} bytes)")


if __name__ == "__main__":
    main()
