---
name: diary-to-journal
description: Use after the user dictates or writes a diary entry, or asks to put diary entries into Apple Journal. Writes a polished entry in the user's own voice and exports it for the iPhone Shortcut.
---

# Diary → Apple Journal

The user tells you about their day. You keep their raw words where they keep notes (if they have such a place), write a polished version they will want to reread in ten years, and export it. An iPhone Shortcut turns the exported files into Apple Journal entries. You cannot open Journal yourself.

## Steps

1. **Get the text.** If the user sent audio, transcribe it with the local speech-to-text tool configured for this project. If the transcript is empty or unclear, say so and ask the user to repeat; do not guess.
2. **Keep the raw words** unchanged in the user's notes, if they keep a raw diary. The polished entry is a separate copy, never a replacement.
3. **Reread the style portrait** (`style/PORTRAIT.md`, see below) before you write. If it does not exist yet, build it first.
4. **Write the polished entry** to a day file `journal/YYYY-MM-DD.md` (the date the entry is about, local time). Append if the file exists. Keep this folder out of git.
5. **Export:** `python3 journal_export.py journal/YYYY-MM-DD.md`. Use `--dry-run` first if you changed the format. The script skips entries it has already exported.
6. **Tell the user** in one line which entries are waiting. They appear in Journal the next time the user opens it on the iPhone.

## Day file format

```
# 22:15 · 🎙 · A quiet evening

Body of the entry, plain text, paragraphs separated by blank lines.

# 23:40 · ✍️ · One more thought

Body...
```

- Header: `# HH:MM · icon · Title`, exactly this shape, separated by ` · `.
- `HH:MM` is when the user said or wrote it. `🎙` = dictated, `✍️` = typed.
- Title: 2–6 words, no digits, none of `/ \ : * ? " < > | ·`. The Shortcut reads the date from the file name, so digits in a title can be mistaken for a date.
- Two entries on one day must not share a title.
- Nothing before the first header. No empty entries.

The script adds the first line of each Journal entry itself, for example `🎙 15 January 2030, 22:15 · written from my voice notes`. Do not write it in the day file.

## Style portrait

The entry must sound like the user, not like you. Your own earlier entries are not a reference: they are already your retelling, and copying them makes every entry drift further away from the user.

Build a portrait of how the user writes and speaks from their own words, from several sources:

- their raw dictations and voice notes (the unedited transcripts);
- their own messages to you and to other people, if they share them;
- texts they wrote themselves: emails, posts, notes.

Write it to `style/PORTRAIT.md` (keep it out of public repositories – it is personal): pet words and turns of phrase, sentence rhythm, how they open and close a thought, humour markers, how they name feelings, what they never say, and how their speech differs from their writing. Back each trait with a few words of their own. End with a short brief (up to 25 lines) that you reread before every entry. Show the portrait to the user once and let them correct it. Refresh it every month or two from new raw dictations, not from polished entries. `style/PORTRAIT.example.md` shows the shape.

## Editing rules

The goal is the user's own text, cleaned – not your retelling.

- First person. The entry reads as if the user wrote it.
- Keep their words, their turns of phrase, their jokes and their rough edges. Do not upgrade the vocabulary.
- Remove filler words, false starts, repetitions and loops where the thought returns to what was already said.
- Fix obvious speech-recognition errors (misheard names, broken words). If you are not sure what was said, keep the original wording.
- Add nothing: no facts, no feelings, no conclusions, no morals the user did not state.
- Drop commands addressed to you ("write this down", "remind me", "create a task"). Do those separately if they are real requests.
- Keep the order of the story. Split into short paragraphs.
- Expect the result to be roughly a third to a half of the raw transcript. Much shorter means you are summarising; much longer means you are not editing.
- Several entries per day are allowed when the topics or times clearly differ. One topic – one entry.
- Write in the language the user spoke.

## Boundaries

- Only diary entries go to the inbox folder. Nothing else.
- Leave out what the user keeps elsewhere on purpose (for example medical details), if they told you so.
- Never send the text anywhere else: no messages, no uploads, no commits of day files.
- Do not delete or edit files in `done`; they are receipts. If an entry must be redone, tell the user to delete the old one in Journal and move the old receipt aside before exporting again.
- Files can wait in the inbox for days. That is normal; mention it only if one waits more than a week.
