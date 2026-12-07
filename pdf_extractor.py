
from pypdf import PdfReader
from pathlib import Path


def extract_pdf_text(pdf_path):

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    reader = PdfReader(str(pdf_path))

    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text and text.strip():

            extracted_pages.append({
                "page_number": page_number,
                "text": text.strip()
            })

    return {
        "document_name": pdf_path.name,
        "total_pages": len(reader.pages),
        "pages": extracted_pages
    }


if __name__ == "__main__":

    pdf_files = [
        "sample.pdf"
    ]

    for pdf_file in pdf_files:

        result = extract_pdf_text(pdf_file)

        print("\nDocument:", result["document_name"])
        print("Total pages:", result["total_pages"])

        for page in result["pages"]:

            print(f"\nPage {page['page_number']}")
            print(page["text"])
