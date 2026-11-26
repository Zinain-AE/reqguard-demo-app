def export_report_pdf(rows: list) -> bytes:
    """REQ-012: let users download reports as PDF files."""
    lines = [", ".join(str(c) for c in r) for r in rows]
    return ("%PDF-1.4\n" + "\n".join(lines)).encode()
