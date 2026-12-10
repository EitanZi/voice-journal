# Diary to Apple Journal: details

The technical description, for people who want to understand it or build it by hand. Most people only need the [README](../README.en.md): it has one prompt.

Dictate your day to an AI agent on your Mac and find a clean entry, in your own voice, in Apple Journal on your iPhone.

Apple Journal has no API. On the Mac it has no AppleScript support and no Shortcuts actions. This kit goes around that: the agent writes a text file into iCloud Drive, and a small Shortcut on the iPhone turns each file into a Journal entry.

## What it does

1. You tell your agent about your day, by voice or text.
2. The agent keeps your raw words in your notes (optional) and writes a polished entry in your own voice. It edits, it does not invent.
3. `journal_export.py` saves each entry as `YYYY-MM-DD Title.txt` in an iCloud Drive folder.
4. When you open Journal on the iPhone, a Shortcut picks up every file that has piled up in that folder, creates an entry with the right date and title, and moves the file to `done`.

The agent writes in your voice from a style portrait built from your own words (see `SKILL.md`, «Style portrait»), not from its own earlier entries.

![How an entry gets to Journal](../images/how-it-works.en.png)

Русская версия: [details.ru.md](details.ru.md).

```mermaid
flowchart LR
    A[You: voice or text] --> B[Speech-to-text<br/>optional, local]
    B --> C[AI agent on the Mac]
    C --> D[Raw words kept<br/>in your notes]
    C --> E[Polished day file<br/>YYYY-MM-DD.md]
    E --> F[journal_export.py]
    F --> G[iCloud Drive<br/>DiaryToJournal/inbox]
    G --> H[iPhone Shortcut<br/>runs when Journal opens]
    H --> I[Apple Journal entry]
    H --> J[DiaryToJournal/done]
```

Why polished and not raw: the first version of this setup sent raw transcripts. They were complete, honest and unreadable. Nobody rereads a transcript ten years later. The entry should be something you want to read again.

## Files

| File | What it is |
|---|---|
| `journal_export.py` | Small Python script (standard library only). Validates day files and writes the text files. |
| `SKILL.md` | Instructions for the agent: entry format, editing rules, how to run the script. |
| `images/how-it-works.en.png` | The diagram. A Russian version is `images/how-it-works.png`. |
| `README.en.md`, `README.ru.md` | The short guide and the prompt for your agent. |
| `style/PORTRAIT.example.md` | The shape of a style portrait. Your real one stays private. |

## Requirements

- A Mac and an iPhone on the same Apple Account, with iCloud Drive turned on.
- Apple Journal on the iPhone (iOS 17.2 or later; the Journal actions in Shortcuts may need a newer iOS, see "Not verified" below).
- Any AI coding agent that can read instructions and run a script: Claude Code, Codex or similar.
- The agent does not have to live on your Mac. A cloud assistant (for example Dots) can work too, if it can save a text file into a cloud folder your iPhone sees (iCloud Drive, Dropbox, Google Drive) in the same format the script writes. We have not tested this.
- Python 3.9+ (already on a Mac with the Xcode command line tools).
- Optional: local speech-to-text on the Mac (any Whisper-based tool) if you dictate through a channel that gives the agent audio files.

## Setup

### 1. Mac

1. Copy `journal_export.py` and `SKILL.md` into your agent's project.
   - Claude Code: `.claude/skills/diary-to-journal/SKILL.md`.
   - Codex and others: paste the content of `SKILL.md` into `AGENTS.md`, or link to it from there.
2. Create the folders in iCloud Drive: `DiaryToJournal/inbox` and `DiaryToJournal/done`. On the Mac they live under `~/Library/Mobile Documents/com~apple~CloudDocs/`. Use another name if you like and pass it with `--inbox` or `JOURNAL_INBOX`.
3. Test without touching iCloud:

   ```sh
   mkdir -p /tmp/journal-test/days
   printf '# 22:15 · 🎙 · A test entry\n\nHello, Journal.\n' > /tmp/journal-test/days/2030-01-15.md
   python3 journal_export.py --dry-run --inbox /tmp/journal-test/inbox --state /tmp/journal-test/state.txt /tmp/journal-test/days/2030-01-15.md
   ```

4. Run it for real once (without `--dry-run`, without `--inbox`) so there is a file in the iCloud inbox to test the Shortcut with.

Settings:

| Argument | Env var | Default | Meaning |
|---|---|---|---|
| `--inbox` | `JOURNAL_INBOX` | `iCloud Drive/DiaryToJournal/inbox` | Folder the Shortcut reads |
| `--state` | `JOURNAL_STATE` | `journal-exported.txt` next to the script | Remembers exported entries, so a second run does nothing |
| – | `JOURNAL_SUFFIX` | `written from my voice notes` | Text after the date in the header line |
| – | `JOURNAL_MONTHS` | English month names | 12 comma-separated names for the header date in your language |
| `--dry-run` | – | off | Print, write nothing |

### 2. iPhone: the Shortcut

**Recommended: let the agent build it.** macOS has iPhone Mirroring: your iPhone screen in a Mac window. An agent with computer use opens that window and builds the shortcut and the automation from the table below by itself. That is how ours was built. You need macOS 15 and iOS 18 or later, both on one Apple Account, the iPhone locked and nearby (iPhone Mirroring may be unavailable in some regions, such as the EU), and an agent with computer use, for example Claude in the desktop app. Answer the iOS access prompts ("Always Allow") yourself, or explicitly let the agent press them. Without iPhone Mirroring, build it by hand from the same table.

Open **Shortcuts**, create a new shortcut, name it for example `Diary to Journal`, and add these actions in order. Action names are from the English Shortcuts app; items marked **(?)** are written from memory and may be named a little differently on your iOS version. Search the action list by keyword if a name does not match.

| # | Action | Settings |
|---|---|---|
| 1 | **Get Contents of Folder** | Folder: `iCloud Drive/DiaryToJournal/inbox`. The first run asks for access to the folder. |
| 2 | **Repeat with Each** | Input: `Contents of Folder`. Actions 3–8 go inside the loop. |
| 3 | **Get Details of Files** | Get `Name` from `Repeat Item`. Gives the name without the `.txt` extension. |
| 4 | **Get Dates from Input** | Input: the `Name` from step 3. Finds `2030-01-15` in the name. The time comes out as 12:00. |
| 5 | **Replace Text** | In the `Name` from step 3: replace `^\d{4}-\d{2}-\d{2}\s*` with nothing. Turn on **Regular Expression** (under "Show More"). The result is the title. |
| 6 | **Get Text from Input** **(?)** | Input: `Repeat Item`. Gives the file text. On some versions you can pass the file straight into step 7 and skip this. |
| 7 | **Create Journal Entry** **(?)** | The Journal app's own action (search for "Journal"). Text/Message: result of step 6. Title: result of step 5. Date: result of step 4. The exact name and field names of this action are the least certain part of this table. |
| 8 | **Move File** | Move `Repeat Item` to `iCloud Drive/DiaryToJournal/done`. If the action offers a "Replace" option **(?)**, turn it off so nothing is lost silently. |
| 9 | **End Repeat** | Added automatically. |

Then make it run by itself:

1. Shortcuts → **Automation** → **New Automation** → **App**.
2. Choose **Journal**, tick **Is Opened**, choose **Run Immediately** (not "Run After Confirmation").
3. Action: **Run Shortcut** → `Diary to Journal`.

Run the shortcut once by hand. When iOS asks about access to iCloud Drive and Journal, choose **Always Allow**; without it the automation stops and waits for you every time.

### 3. Daily use

Tell the agent about your day. It follows `SKILL.md`: writes the polished day file, runs the script, and tells you which entries are waiting. Open Journal on the phone – the entries appear.

## Known quirks

- **Journal cannot be automated on the Mac.** No AppleScript dictionary, no Shortcuts actions there, and UI scripting would need Accessibility access and break often. That is the whole reason for the iPhone step.
- **A time-of-day automation does not run on a locked iPhone.** A daily "Time of Day" trigger looked like the obvious choice and silently did nothing while the phone was locked. "When Journal is Opened" works because the phone is unlocked in your hand at that moment.
- **iCloud lag.** A file written on the Mac may not be on the iPhone yet. The first time you open Journal the folder can look empty; the entry arrives the next time. Files can wait in `inbox` for days if you do not open Journal – that is fine.
- **No digits in titles.** The Shortcut finds the date by scanning the file name. A title such as "Plans for 2031" or "Meeting at 10" can be read as a date or time. The script refuses digits in titles, and also `/ \ : * ? " < > | ·`.
- **Entry time is always 12:00.** The file name carries only the date. The real time is in the first line of the entry text, e.g. `🎙 15 January 2030, 22:15 · written from my voice notes`.
- **Same name in `done`.** If you export an entry again with the same date and title (for example after rewriting it), the move to `done` clashes with the old file. Rename or move the old receipt first, and delete the old entry in Journal by hand.
- **You cannot check Journal from the Mac.** The agent sees only the folders. A file in `done` is the receipt that the Shortcut handled it.
- **Several entries per day are fine.** Each gets its own file; titles within one day must differ.

## Privacy

Be honest with yourself about where the text goes:

- The files live in your iCloud Drive and the entries in Apple Journal, under your Apple Account. The script itself sends nothing anywhere; it only writes local files.
- With local speech-to-text, the audio stays on your Mac.
- **The text does not stay on your devices if your agent uses a cloud model.** To polish an entry, the agent sends your words to its model provider (Anthropic, OpenAI or other) under that provider's data terms. If that is not acceptable for a diary, use a local model or skip the polishing step.
- If you dictate through a messenger bot, the audio and text also pass through that messenger.
- Keep the day files and the state file out of public repositories. Add them to `.gitignore`.

## Untested: typing entries through iPhone Mirroring

The same agent could skip the files entirely and type each entry into Journal through iPhone Mirroring every evening. We have not tried it. It is slower, breaks with any iOS interface change and needs the phone nearby every day. Using iPhone Mirroring once to build the shortcut is handy; using it daily is not.

## Not verified

- The exact name and parameters of the Journal action in Shortcuts (step 7), of "Get Text from Input" (step 6), and the "Replace" option of Move File (step 8). The flow itself works in real use; the labels here were written from notes, not copied from the phone screen.
- The minimum iOS version that has Journal actions in Shortcuts.

## Credits

Built by a founder together with his AI assistant. Edit this line as you like.
