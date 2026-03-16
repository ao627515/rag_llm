from pathlib import Path
from docling.document_converter import DocumentConverter


def convert_documents_to_markdown(input_dir, output_dir):
    input_dir_path = Path(input_dir)
    output_dir_path = Path(output_dir)
    output_dir_path.mkdir(parents=True, exist_ok=True)

    if not input_dir_path.exists():
        print(f"❌ Input directory '{input_dir}' does not exist.")
        return

    print(
        f"📂 Converting documents from '{input_dir}' to Markdown in '{output_dir}'...\n"
    )

    # Récupération de tous les fichiers (récursif)
    files_list = [f for f in input_dir_path.rglob("*") if f.is_file()]
    if not files_list:
        print("⚠️ No files found to convert.")
        return

    converter = DocumentConverter()
    success_count = 0
    error_count = 0

    for file_path in files_list:
        try:
            relative_path = file_path.relative_to(input_dir_path)
            output_file_path = output_dir_path.joinpath(
                relative_path.with_suffix(".md")
            )
            output_file_path.parent.mkdir(
                parents=True, exist_ok=True
            )  # crée sous-dossiers si nécessaire

            print(f"🔄 Processing: {file_path}")
            doc = converter.convert(file_path).document

            with open(output_file_path, "w", encoding="utf-8") as f:
                f.write(doc.export_to_markdown())

            print(f"✅ Saved Markdown: {output_file_path}\n")
            success_count += 1

        except Exception as e:
            print(f"⚠️ Failed to convert '{file_path}': {e}\n")
            error_count += 1
            continue

    print("🎯 Conversion finished.")
    print(f"✅ Success: {success_count} files")
    print(f"⚠️ Failed: {error_count} files")
