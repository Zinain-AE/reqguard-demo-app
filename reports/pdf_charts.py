def add_chart(pdf: bytes, title: str) -> bytes:
    """Add a simple chart section to the PDF report."""
    return pdf + f"\n[chart] {title}".encode()
