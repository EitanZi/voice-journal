# Voice diary → Apple Journal

Tell your AI assistant about your day, and a clean entry in your own words appears in Apple Journal on your iPhone.

You do not set anything up by hand: the assistant builds it all from one prompt.

Русская версия: [README.ru.md](README.ru.md).

![How an entry gets into Journal](images/how-it-works.en.png)

## What you need

- A Mac and an iPhone signed in to the same Apple Account.
- The Journal app on the iPhone.
- An AI assistant on the Mac that can control the computer. For example, Claude in the Mac app.

## Setup

1. **Connect your iPhone to the Mac.** On the Mac, open the iPhone Mirroring app and follow its steps. Lock the iPhone and keep it nearby. The iPhone screen appears in a window on the Mac.
2. **Open your AI assistant** on the Mac.
3. **Copy the prompt** below: the copy button is in the top right corner of the box. Paste it to the assistant and send it.
4. **Answer the assistant's questions.** When the iPhone asks for access, choose "Always Allow".

```text
I want a voice diary that goes into Apple Journal on my iPhone by itself.
Build it with the kit at https://github.com/EitanZi/voice-journal. First read
docs/details.en.md and SKILL.md. Guide me step by step in plain words: I am not a programmer.
Before doing anything that is not on this list, ask me.

1. Ask how I will tell you about my day (voice or text) and where to keep my entries.
2. Create the folders DiaryToJournal/inbox and DiaryToJournal/done in iCloud Drive.
3. Take the script journal_export.py and the instructions SKILL.md from the kit, set them up
   on your side and test the script on a temporary folder.
4. Ask which of my texts show how I write and speak. Build a portrait of my style and show
   it to me. Write entries in my words, not yours.
5. My iPhone is connected through iPhone Mirroring. Build the shortcut on it from the table
   in docs/details.en.md, then the automation "when Journal is opened". Tell me what you
   are doing. When the iPhone asks for permission, stop: I will answer myself.
   If you cannot control the computer, walk me through it: one action at a time, wait for my "done".
6. Make a test entry. I will open Journal and tell you what I see.

Rules: do not send anything anywhere and do not install anything without my permission.
Tell me which company sees my diary text when you edit it.
```

No iPhone Mirroring (it may be unavailable in some regions, such as the EU)? The assistant will walk you through building the shortcut yourself.

## Daily use

1. In the evening, tell your assistant about your day.
2. Open Journal on your iPhone – the entry is there. If several have piled up, they all arrive at once.

## Good to know

- The script sends nothing anywhere. Your entries stay in your iCloud and in Journal.
- To polish an entry, the assistant sends your text to its company (Anthropic, OpenAI or another). If that is not acceptable for a diary, use a local model.
- A cloud assistant (for example, Dots) can work too, if it can save a file to the cloud. We have not tested this.

## For the curious

How it works, every shortcut action and the known quirks: [docs/details.en.md](docs/details.en.md).

MIT license.
