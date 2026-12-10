#!/usr/bin/env python3
"""Turn polished diary entries into text files that an iPhone Shortcut files into Apple Journal.

Usage: python3 journal_export.py [--dry-run] [--inbox DIR] [--state FILE] YYYY-MM-DD.md [...]

A day file is named YYYY-MM-DD.md and holds one or more entries:

    # 23:44 · 🎙 · A quiet evening

    Body of the entry...

(🎙 = dictated, ✍️ = typed.) For every entry not exported before, the script writes
"<inbox>/YYYY-MM-DD <Title>.txt". The first line of the file is a header such as
"🎙 6 December 2026, 23:44 · written from my voice notes", because the Shortcut can only
set the entry date, not the real time. The Shortcut takes the date and the title from the
file name, so titles must not contain digits or characters that are illegal in file names.

Settings (argument wins over environment variable, which wins over the default):
  --inbox / JOURNAL_INBOX   folder the Shortcut reads (default: iCloud Drive/DiaryToJournal/inbox)
  --state / JOURNAL_STATE   list of exported entries (default: journal-exported.txt next to
                            this script; keep it OUT of the inbox)
  JOURNAL_SUFFIX            text after the date in the header line
  JOURNAL_MONTHS            12 comma-separated month names, to localise the header date
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_INBOX = "~/Library/Mobile Documents/com~apple~CloudDocs/DiaryToJournal/inbox"
DEFAULT_STATE = os.path.join(HERE, "journal-exported.txt")
DEFAULT_SUFFIX = "written from my voice notes"
DEFAULT_MONTHS = ("January,February,March,April,May,June,July,"
                  "August,September,October,November,December")
HEADER = re.compile(r"# (\d{2}:\d{2}) · (🎙|✍️) · (.+)")
BAD_TITLE = re.compile(r'[/\\:*?"<>|·]|\d')


def fail(message):
    sys.exit(f"journal_export: {message}")


def parse(path):
    """Return (date, entries) for one day file, or exit with a clear error."""
    date = os.path.basename(path)[:10]
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        fail(f"not a day file name (want YYYY-MM-DD.md): {path}")
    entries, cur = [], None
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    for n, line in enumerate(lines, 1):
        if line.startswith("# "):
            m = HEADER.fullmatch(line.strip())
            if not m:
                fail(f"{path}:{n}: bad header {line!r}")
            time, icon, title = m.group(1), m.group(2), m.group(3).strip()
            if BAD_TITLE.search(title):
                fail(f"{path}:{n}: title has digits or forbidden characters: {title!r}")
            cur = {"time": time, "icon": icon, "title": title, "lines": []}
            entries.append(cur)
        elif cur is not None:
            cur["lines"].append(line)
        elif line.strip():
            fail(f"{path}:{n}: text before the first header")
    for e in entries:
        e["body"] = "\n".join(e.pop("lines")).strip()
        if not e["body"]:
            fail(f"{path}: entry {e['title']!r} is empty")
    titles = [e["title"] for e in entries]
    if len(set(titles)) != len(titles):
        fail(f"{path}: two entries share a title (file names would clash)")
    return date, entries


def render(date, e, months, suffix):
    y, m, d = (int(x) for x in date.split("-"))
    return f"{e['icon']} {d} {months[m - 1]} {y}, {e['time']} · {suffix}\n\n{e['body']}\n"


def main():
    env = os.environ.get
    ap = argparse.ArgumentParser(
        description="Export polished diary entries as text files for the Journal Shortcut.",
        epilog="See the module docstring and README.md for the day-file format.")
    ap.add_argument("files", nargs="+", metavar="YYYY-MM-DD.md", help="day files to export")
    ap.add_argument("--inbox", default=env("JOURNAL_INBOX", DEFAULT_INBOX),
                    help="folder the iPhone Shortcut reads (env JOURNAL_INBOX)")
    ap.add_argument("--state", default=env("JOURNAL_STATE", DEFAULT_STATE),
                    help="file that remembers exported entries (env JOURNAL_STATE)")
    ap.add_argument("--dry-run", action="store_true", help="print what would be written")
    args = ap.parse_args()

    inbox = os.path.abspath(os.path.expanduser(args.inbox))
    state = os.path.abspath(os.path.expanduser(args.state))
    if os.path.dirname(state) == inbox:
        fail("the state file must not live in the inbox (the Shortcut would import it)")
    suffix = env("JOURNAL_SUFFIX", DEFAULT_SUFFIX)
    months = [m.strip() for m in env("JOURNAL_MONTHS", DEFAULT_MONTHS).split(",")]
    if len(months) != 12:
        fail("JOURNAL_MONTHS needs exactly 12 comma-separated names")

    done = set()
    if os.path.exists(state):
        with open(state, encoding="utf-8") as f:
            done = set(f.read().splitlines())
    if not args.dry_run:
        os.makedirs(inbox, exist_ok=True)

    for path in args.files:
        date, entries = parse(path)
        for e in entries:
            key = f"{date} {e['time']} {e['title']}"
            name = f"{date} {e['title']}.txt"
            if key in done:
                print(f"{name}: already exported")
                continue
            content = render(date, e, months, suffix)
            if args.dry_run:
                print(f"=== {name} ({len(content)} chars)\n{content[:300]}\n")
                continue
            out = os.path.join(inbox, name)
            if os.path.exists(out):
                fail(f"{name} is already waiting in the inbox; not overwriting")
            with open(out, "w", encoding="utf-8") as f:
                f.write(content)
            with open(state, "a", encoding="utf-8") as f:
                f.write(key + "\n")
            done.add(key)
            print(f"{name}: written ({len(content)} chars)")


if __name__ == "__main__":
    main()
