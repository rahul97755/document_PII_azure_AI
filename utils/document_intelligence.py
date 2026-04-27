from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.core.credentials import AzureKeyCredential
from config import DOC_INTELLIGENCE_ENDPOINT, DOC_INTELLIGENCE_KEY


def analyze_document(file_path):
    client = DocumentIntelligenceClient(
        endpoint=DOC_INTELLIGENCE_ENDPOINT,
        credential=AzureKeyCredential(DOC_INTELLIGENCE_KEY)
    )

    with open(file_path, "rb") as f:
        poller = client.begin_analyze_document(
            "prebuilt-layout",
            body=f
        )
        result = poller.result()

    return result


# def extract_text_and_tables(result):
#     extracted_data = []

#     for page in result.pages:
#         for line in page.lines:
#             extracted_data.append({
#                 "text": line.content,
#                 "polygon": line.polygon
#             })

#     return extracted_data

def extract_tables(result):
    tables_data = []

    for table in result.tables:
        table_data = []

        for cell in table.cells:
            polygon = None
            page_number = None

            if cell.bounding_regions:
                region = cell.bounding_regions[0]
                polygon = region.polygon
                page_number = region.page_number   # 🔥 IMPORTANT

            table_data.append({
                "row": cell.row_index,
                "col": cell.column_index,
                "text": cell.content,
                "polygon": polygon,
                "page_number": page_number
            })

        tables_data.append(table_data)

    return tables_data


def structure_table(table):
    structured = {}

    for cell in table:
        row = cell["row"]
        col = cell["col"]

        if row not in structured:
            structured[row] = {}

        structured[row][col] = cell

    return structured

def extract_investor_amount(structured_table):
    extracted = []

    for row_index, row in structured_table.items():
        investor_cell = row.get(0, {})
        amount_cell = row.get(2, {})

        investor = investor_cell.get("text", "")
        amount = amount_cell.get("text", "")

        if investor and amount:
            extracted.append({
                "investor": investor,
                "amount": amount,
                "polygon": investor_cell.get("polygon"),
                "page_number": investor_cell.get("page_number")  # 🔥
            })

    return extracted


def find_column_indexes(structured_table):
    header_row = structured_table.get(0, {})

    investor_col = None
    amount_col = None

    for col_index, cell in header_row.items():
        text = cell.get("text", "").lower()

        if "investor" in text:
            investor_col = col_index

        if "amount" in text or "value" in text:
            amount_col = col_index

    return investor_col, amount_col


def extract_dynamic_fields(structured_table):
    extracted = []

    investor_col, amount_col = find_column_indexes(structured_table)

    if investor_col is None or amount_col is None:
        return extracted

    for row_index, row in structured_table.items():
        if row_index == 0:
            continue

        investor_cell = row.get(investor_col, {})
        amount_cell = row.get(amount_col, {})

        investor = investor_cell.get("text", "")
        amount = amount_cell.get("text", "")

        if investor:
            extracted.append({
                "investor": investor,
                "amount": amount,
                "polygon": investor_cell.get("polygon"),
                "page_number": investor_cell.get("page_number")
            })

    return extracted


def extract_words(result):
    words_data = []

    for page in result.pages:
        for word in page.words:
            words_data.append({
                "text": word.content,
                "polygon": word.polygon,
                "page_number": page.page_number
            })

    return words_data


def extract_text_with_bbox(result):

    extracted = []

    for page in result.pages:
        for line in page.lines:
            extracted.append({
                "text": line.content,
                "polygon": line.polygon,
                "page": page.page_number
            })

    return extracted


def extract_sensitive_cells(result):

    sensitive_data = []

    if not result.tables:
        print("⚠️ No tables detected!")
        return sensitive_data

    for table_idx, table in enumerate(result.tables):

        page_number = table.bounding_regions[0].page_number

        print(f"\n📊 Table {table_idx} found on page {page_number}")

        # 🔍 Get page text (to identify exhibit)
        page_text = ""
        for page in result.pages:
            if page.page_number == page_number:
                for line in page.lines:
                    page_text += line.content + " "

        print(f"🔎 Page {page_number} text preview: {page_text[:100]}")

        # 🎯 FILTER TARGET TABLES
        if "Exhibit 9" not in page_text and "Exhibit 16" not in page_text:
            print("⏭️ Skipping non-target table")
            continue

        print("✅ Target table detected!")

        for cell in table.cells:
            if cell.column_index in [0, 1]:  # Company + Investors

                if cell.content and cell.bounding_regions:

                    sensitive_data.append({
                        "text": cell.content,
                        "polygon": cell.bounding_regions[0].polygon,
                        "page": cell.bounding_regions[0].page_number
                    })

    return sensitive_data