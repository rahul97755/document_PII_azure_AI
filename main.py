from utils.pdf_splitter import split_pdf
from utils.document_intelligence import analyze_document, extract_sensitive_cells
from utils.redactor import redact_pdf_full
from config import INPUT_FILE, OUTPUT_FILE


def main():

    # ==========================================================
    # Step 1: Split PDF
    # ==========================================================
    print("Step 1: Splitting PDF...")
    chunk_files = split_pdf(INPUT_FILE)

    # ==========================================================
    # Step 2: Extract Sensitive Data from Tables
    # ==========================================================
    print("\nStep 2: Extracting sensitive table data...")

    all_sensitive_data = []

    for chunk in chunk_files:
        print(f"Processing: {chunk}")

        result = analyze_document(chunk)

        sensitive_cells = extract_sensitive_cells(result)

        all_sensitive_data.extend(sensitive_cells)

    print(f"\nTotal sensitive items: {len(all_sensitive_data)}")

    # ==========================================================
    # Step 3: Redact PDF
    # ==========================================================
    print("\nStep 3: Redacting PDF...")

    redact_pdf_full(
        input_pdf=INPUT_FILE,
        output_pdf=OUTPUT_FILE,
        data=all_sensitive_data
    )

    print(f"\n✅ Redacted file saved at: {OUTPUT_FILE}")


# ==========================================================
# ENTRY POINT
# ==========================================================
if __name__ == "__main__":
    main()