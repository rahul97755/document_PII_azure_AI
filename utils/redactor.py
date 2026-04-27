import fitz  # PyMuPDF


def redact_pdf_full(input_pdf, output_pdf, data):

    doc = fitz.open(input_pdf)

    for item in data:

        polygon = item.get("polygon")
        page_number = item.get("page")

        if not polygon:
            continue

        page = doc[page_number - 1]

        # 🔥 Each polygon = one cell → use exact bounding box
        x0 = polygon[0] * 72
        y0 = polygon[1] * 72
        x1 = polygon[4] * 72
        y1 = polygon[5] * 72

        rect = fitz.Rect(x0, y0, x1, y1)

        # Optional: small padding (looks cleaner)
        rect = rect + (-1, -1, 1, 1)

        page.add_redact_annot(rect, fill=(0, 0, 0))

    # Apply after all annotations
    for page in doc:
        page.apply_redactions()

    doc.save(output_pdf)
    doc.close()