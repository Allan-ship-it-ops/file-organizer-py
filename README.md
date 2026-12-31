# 📁 `file-organizer-py`

A lightweight Python CLI automation script that scans a target directory and automatically organizes files into categorized subfolders based on their extensions.

---

### `{ features }`

* **Zero external dependencies:** Built exclusively with Python's standard library (`pathlib` and `shutil`).
* **Automatic folder creation:** Creates category directories (`Images`, `Documents`, `Archives`, `Code`, `Executables`) only when matching files are found.
* **Safe execution:** Checks if the target path exists before moving any files.

---

### `{ supported_categories }`

| Folder | File Extensions |
| :--- | :--- |
| **`Images/`** | `.png`, `.jpg`, `.jpeg`, `.gif`, `.webp`, `.svg` |
| **`Documents/`** | `.pdf`, `.docx`, `.txt`, `.xlsx`, `.csv` |
| **`Archives/`** | `.zip`, `.rar`, `.7z`, `.tar`, `.gz` |
| **`Code/`** | `.py`, `.cs`, `.js`, `.html`, `.css`, `.json` |
| **`Executables/`** | `.exe`, `.msi`, `.apk` |

---

### `{ how_to_run }`

1. Clone this repository:
   ```bash
   git clone https://github.com
   ```
2. Navigate to the project folder:
   ```bash
   cd file-organizer-py
   ```
3. Run the script in your terminal or VS Code:
   ```bash
   python organizer.py
   ```
4. Enter the full path of the folder you want to organize when prompted.
