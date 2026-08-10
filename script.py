import os
import sys
from pathlib import Path

DEFAULT_OBSIDIAN_DIR = Path.home() / "Documents" / "Zettlekasten"
VAULT_ENV_VAR = "SIOYEK_OBSIDIAN_DIR"


def resolve_obsidian_dir() -> Path:
    configured = os.environ.get(VAULT_ENV_VAR)
    return Path(configured).expanduser() if configured else DEFAULT_OBSIDIAN_DIR


def build_note_path(obsidian_dir: Path, file_name: str, document_path: str) -> Path:
    # Sioyek normally passes a basename in %{file_name}; fall back to the
    # document path so direct/test invocations still produce a useful name.
    source_name = Path(file_name).name if file_name else Path(document_path).name
    stem = Path(source_name).stem
    if not stem:
        raise ValueError("could not determine a document name")
    return obsidian_dir / f"Ref. {stem}.md"


def append_highlight(
    note_path: Path,
    page_number: int,
    selected_text: str,
    optional_comment: str,
) -> None:
    mode = "a" if note_path.exists() else "w"
    with note_path.open(mode, encoding="utf-8", newline="\n") as note:
        print(page_number, selected_text, optional_comment, end="\n\n", file=note)


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 5:
        print(
            "Expected five arguments: file_name file_path page_number selected_text comment",
            file=sys.stderr,
        )
        return 2

    file_name, document_path, raw_page, selected_text, optional_comment = args

    try:
        page_number = int(raw_page) + 1  # Sioyek page numbers are zero-indexed.
    except ValueError:
        print(f"Invalid page number: {raw_page!r}", file=sys.stderr)
        return 2

    obsidian_dir = resolve_obsidian_dir()
    if not obsidian_dir.is_dir():
        print(
            f"Obsidian vault not found: {obsidian_dir}. "
            f"Set {VAULT_ENV_VAR} to your vault directory.",
            file=sys.stderr,
        )
        return 1

    try:
        note_path = build_note_path(obsidian_dir, file_name, document_path)
        append_highlight(note_path, page_number, selected_text, optional_comment)
    except (OSError, ValueError) as exc:
        print(f"Could not export highlight: {exc}", file=sys.stderr)
        return 1

    print(f"Exported highlight to {note_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
