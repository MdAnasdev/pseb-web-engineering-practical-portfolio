"""Pathlib practice: create, write, read and list files safely.

Uses a temporary folder so running this script never touches real files.
"""
from pathlib import Path
import tempfile


def summarise_folder(folder: Path) -> dict[str, int]:
    """Count files in a folder grouped by their suffix (extension)."""
    counts: dict[str, int] = {}
    for item in folder.iterdir():
        if item.is_file():
            suffix = item.suffix.lower() or "(no extension)"
            counts[suffix] = counts.get(suffix, 0) + 1
    return counts


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        notes = folder / "notes.txt"
        notes.write_text("Django templates\nSQL joins\n", encoding="utf-8")
        (folder / "data.csv").write_text("region,sales\nWest,100\n", encoding="utf-8")
        (folder / "readme.md").write_text("# Practice\n", encoding="utf-8")

        print("notes.txt exists:", notes.exists())
        print("notes.txt lines:", len(notes.read_text(encoding="utf-8").splitlines()))
        print("File counts by extension:", summarise_folder(folder))


if __name__ == "__main__":
    main()
