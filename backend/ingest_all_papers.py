from pathlib import Path
from backend.ingestion.pipeline import ingest_document

pdf_folder = Path("research_papers")
pdf_files = sorted(pdf_folder.glob("*.pdf"))

successful = 0
failed = 0

print(f"Found {len(pdf_files)} PDF files.")

for index, pdf_file in enumerate(pdf_files, start=1):
    document_id = pdf_file.stem

    print(f"\n{'=' * 55}")
    print(f"Processing {index}/{len(pdf_files)}: {pdf_file.name}")
    print(f"{'=' * 55}")

    try:
        result = ingest_document(
            file_path=str(pdf_file),
            document_id=document_id
        )

        print("SUCCESS:", result)
        successful += 1

    except Exception as error:
        print(f"FAILED: {pdf_file.name}")
        print(f"Reason: {error}")
        failed += 1

print("\n" + "=" * 55)
print("BATCH INGESTION SUMMARY")
print("=" * 55)
print(f"Total PDFs: {len(pdf_files)}")
print(f"Successfully ingested: {successful}")
print(f"Failed: {failed}")
print("=" * 55)
