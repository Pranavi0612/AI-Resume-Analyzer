
import pymupdf
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
dataset_folder = project_folder / "dataset"

pdf_files = list(dataset_folder.glob("*.pdf"))

if not pdf_files:
    print("ERROR: No PDF found inside dataset folder!")
else:
    pdf_path = pdf_files[0]

    print("PDF found:", pdf_path.name)

    document = pymupdf.open(pdf_path)

    print("\n===== RESUME TEXT =====")

    for page_number, page in enumerate(document, start=1):
        text = page.get_text()
        print("\nPage:", page_number)
        print(text)

    document.close()
