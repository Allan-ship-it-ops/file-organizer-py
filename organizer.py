import shutil
from pathlib import Path

CATEGORIES = {
    "Images": [".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".csv"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".cs", ".js", ".html", ".css", ".json"],
    "Executables": [".exe", ".msi", ".apk"]
}

def organize_folder(target_path: str):
    folder = Path(target_path)
    if not folder.exists():
        print(f"Folder not found: {target_path}")
        return

    moved_count = 0
    for item in folder.iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            for category, extensions in CATEGORIES.items():
                if ext in extensions:
                    dest_dir = folder / category
                    dest_dir.mkdir(exist_ok=True)
                    shutil.move(str(item), str(dest_dir / item.name))
                    moved_count += 1
                    break

    print(f"Done! {moved_count} files organized successfully.")

if __name__ == "__main__":
    path = input("Enter folder path to organize: ").strip()
    organize_folder(path)
