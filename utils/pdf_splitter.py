from PyPDF2 import PdfReader, PdfWriter
import os


def split_pdf(input_file, output_folder="data/chunks", chunk_size=3):

    os.makedirs(output_folder, exist_ok=True)

    reader = PdfReader(input_file)
    total_pages = len(reader.pages)

    chunk_files = []

    for i in range(0, total_pages, chunk_size):
        writer = PdfWriter()

        for j in range(i, min(i + chunk_size, total_pages)):
            writer.add_page(reader.pages[j])

        chunk_path = f"{output_folder}/chunk_{i}.pdf"

        with open(chunk_path, "wb") as f:
            writer.write(f)

        chunk_files.append(chunk_path)

    return chunk_files