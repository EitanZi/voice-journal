# Prompt: build this for me

Paste the text below into Claude Code, Codex or another coding agent, in the project where your assistant lives. It builds the setup from scratch; you do not need the other files of this kit, but the agent may use them if they are present.

```text
I want a voice diary that ends up in Apple Journal on my iPhone. Build the setup below with me, step by step. Ask me before anything that is not listed here.

Background you need:
- Apple Journal has no API, no AppleScript support and no Shortcuts actions on the Mac. So the path goes through the iPhone: you write text files into an iCloud Drive folder, and an iPhone Shortcut turns each file into a Journal entry.
- I will tell you about my day by voice or text. Journal must get a polished entry in my own voice, not the raw transcript.

Build this:

1. Folders in iCloud Drive: DiaryToJournal/inbox and DiaryToJournal/done
   (on the Mac: ~/Library/Mobile Documents/com~apple~CloudDocs/DiaryToJournal/). Ask me if I want another name.

2. A small Python script journal_export.py, standard library only:
   - Input: day files named YYYY-MM-DD.md. Each holds one or more entries: a header line
     "# HH:MM · 🎙 · Title" (🎙 dictated, ✍️ typed), a blank line, then the body.
   - For each entry not exported before, write "<inbox>/YYYY-MM-DD Title.txt". The first line is a header
     like "🎙 15 January 2030, 22:15 · written from my voice notes", then a blank line, then the body.
   - Inbox path from --inbox or the env var JOURNAL_INBOX. Remember exported entries in a state file
     outside the inbox (--state or JOURNAL_STATE). Support --dry-run.
   - Refuse with a clear error: a wrong file name, a bad header, text before the first header, an empty entry,
     two entries with the same title on one day, a title with digits or any of / \ : * ? " < > | ·,
     and a file with the same name already waiting in the inbox. Never overwrite.
   - Test it against a temporary folder, not the real iCloud folder, and show me the output.

3. An instruction file for yourself (a skill in .claude/skills/, or a section in AGENTS.md) that says:
   - After I dictate or write a diary entry: keep my raw words unchanged where I keep notes, write the
     polished entry to a day file, run the script, tell me in one line what is waiting.
   - Editing rules: first person; keep my words and turns of phrase; remove filler, repetitions and loops;
     fix obvious recognition errors; add nothing I did not say; drop commands addressed to you;
     several entries per day are allowed when topics differ. Titles: 2-6 words, no digits.
   - The day files and the state file stay out of git.

3b. A portrait of my style in style/PORTRAIT.md (out of git): how I write and speak, built from my own words – my raw
   dictations, my messages and texts I wrote myself (ask me which sources you may read). Not from polished entries you
   wrote. Pet words, rhythm, humour, what I never say, how speech differs from writing; a few words of mine as proof
   for each trait; a brief of up to 25 lines at the end. Show it to me and let me correct it. The skill tells you to
   reread the brief before every entry and to refresh the portrait every month or two.

4. Build the iPhone Shortcut. If you have computer use and my Mac has iPhone Mirroring (macOS 15 / iOS 18 or later),
   build it yourself in the iPhone Mirroring window and show me each step; let me answer the iOS access prompts.
   Otherwise walk me through it, one action at a time, and wait for my "done" after each:
   Get Contents of Folder (inbox) -> Repeat with Each -> Get Details of Files (Name) ->
   Get Dates from Input (from the name) -> Replace Text with the regular expression ^\d{4}-\d{2}-\d{2}\s*
   (gives the title) -> get the text of the file -> the Journal app's create-entry action with text,
   title and date -> Move File to done.
   Then an automation: App -> Journal -> Is Opened -> Run Immediately -> run this shortcut. Each time I open Journal
   it picks up every file that has piled up in the inbox.
   Action names can differ between iOS versions. If I cannot find one, help me search for it; do not insist
   on a name. Remind me to choose Always Allow when iOS asks about access.
   Do not suggest a time-of-day trigger: it does not run on a locked iPhone.

5. An end-to-end test with a harmless sample entry: you export it, I open Journal and tell you what I see.
   Remember that iCloud can take a few minutes to deliver the file to the phone.

Rules:
- Do not send anything anywhere: no messages, no emails, no uploads, no git push. Everything stays in local
  files and my iCloud Drive.
- Do not install anything without asking. If I want voice input, propose a local speech-to-text option and
  let me choose.
- Tell me plainly which model provider sees my diary text when you polish it.
- Create files only inside this project and the DiaryToJournal folder.
```
