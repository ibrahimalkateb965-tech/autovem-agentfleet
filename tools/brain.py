"""Initialize or use a local Brain notes vault."""

from datetime import date
from pathlib import Path
import sys

TEMPLATES = Path(__file__).resolve().parents[1] / "fleet_templates" / "Brain"
FOLDERS = (
    "01_Guidance",
    "02_Projects",
    "03_Workflows",
    "04_Products",
    "05_Fleet",
    "06_Daily",
    "07_Archive",
    "_templates",
)


def vault_path(root, relative):
    path = root / relative
    if not path.is_relative_to(root) or path.resolve() != path:
        raise ValueError(f"Vault path must stay inside the selected directory: {relative}")
    return path


def write_note_once(path, content):
    try:
        note = path.open("x", encoding="utf-8", newline="\n")
    except FileExistsError:
        if not path.is_file():
            raise
        return False

    try:
        with note:
            note.write(content)
    except (OSError, UnicodeError):
        path.unlink(missing_ok=True)
        raise
    return True


def initialize(directory):
    if not (TEMPLATES / "00_Home.md").is_file():
        raise ValueError("Brain templates are missing. Install from an AgentFleet checkout.")

    root = directory.expanduser().resolve()
    folders = [vault_path(root, name) for name in FOLDERS]
    notes = [
        (vault_path(root, source.relative_to(TEMPLATES)), source.read_text(encoding="utf-8"))
        for source in sorted(TEMPLATES.rglob("*.md"))
    ]
    for folder in [root, *folders]:
        if folder.exists() and not folder.is_dir():
            raise ValueError(f"A file blocks the vault directory: {folder}")
    for path, _ in notes:
        if path.exists() and not path.is_file():
            raise ValueError(f"A directory blocks the vault note: {path}")

    root.mkdir(parents=True, exist_ok=True)
    for folder in folders:
        folder.mkdir(exist_ok=True)

    added = sum(write_note_once(path, content) for path, content in notes)
    print(f"Brain ready at {root}. Created {added} starter notes.")
    return 0


def create_daily(directory, day):
    root = directory.expanduser().resolve()
    home = vault_path(root, "00_Home.md")
    template = vault_path(root, "_templates/daily.md")
    if not home.is_file() or not template.is_file():
        raise ValueError("Initialize this Brain vault before creating a daily note.")

    date_label = day.isoformat()
    note = vault_path(root, f"06_Daily/{date_label}.md")
    note.parent.mkdir(exist_ok=True)
    contents = template.read_text(encoding="utf-8").replace("YYYY-MM-DD", date_label)
    created = write_note_once(note, contents)
    print(f"{'Created' if created else 'Preserved'} {note}")
    return 0


def run_brain(args):
    try:
        if args.brain_command == "init":
            return initialize(args.directory)
        return create_daily(args.directory, args.date or date.today())
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"Brain: {exc}", file=sys.stderr)
        return 1


def add_brain_commands(subparsers):
    brain = subparsers.add_parser("brain", help="Set up and use a local project notes vault")
    commands = brain.add_subparsers(dest="brain_command", required=True)
    init = commands.add_parser("init", help="Create the vault structure and starter notes")
    init.add_argument("directory", type=Path)
    init.set_defaults(func=run_brain)
    daily = commands.add_parser("daily", help="Create or locate a daily session note")
    daily.add_argument("directory", type=Path)
    daily.add_argument("--date", type=date.fromisoformat, metavar="YYYY-MM-DD")
    daily.set_defaults(func=run_brain)
