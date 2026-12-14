---
name: ace-music-prompts
description: "Write, adapt, or check paste-ready prompts for ACE Music V1 Flash (acemusic). Use for ACE Music descriptions, original or supplied lyrics, section tags, instrumental arrangements, and prompt settings, including 写 ACE Music 提示词 and 为 ACE Music 编排歌词. Covers the Compose page and optional API or CLI formats."
---

# ACE Music Prompts

Produce the requested prompt. A writing request needs no model, server, or audio generation. Preserve the user's choices about language, singer, style, length, story, and wording. Use the conversation to fill gaps. Ask only when a missing detail materially changes the result.

## Default delivery for Compose

Give a short title outside the fields, then **Description** and **Lyrics**, each followed by its own plain text code block. Keep labels, explanations, settings and the internal `# Caption` and `# Lyric` headers outside the pasted text. If the user requests only one part, give just that part.

- **Description** is required. Default to a compact English paragraph, even for Mandarin vocals, unless the user asks for another language. Describe what can be heard. Give the genre, lead voice and delivery, a few instruments with specific roles, groove, mood, and one change in the arrangement. Translate artist references into musical traits. Avoid conflicting cues or long lists of generic quality claims.
- **Lyrics** uses the actual language and script to be sung. For Mandarin, write natural Chinese with short, speakable phrases. Keep translations and pinyin out of the sung text unless requested. For original lyrics, build the hook around one memorable line. Let a later verse or bridge change what that line means. For supplied lyrics, preserve the words and order unless the user asks for rewriting.
- **Instrumental** prompts say “instrumental” and describe the musical progression in Description. Under Lyrics, say to leave the field empty, outside any code block. In v0.1.2, tag-only lyrics collapse to a single instrumental marker, so details such as a guitar entrance must be in Description. For a cover, an empty lyrics field may inherit the source words.

## Arrange a vocal track

Put each English section tag on its own line. Add a short cue after a spaced hyphen when the voice, dynamics or instrumentation changes. Name duet parts in tags. Put one sung phrase per line and a blank line between sections. Parentheses are for sung responses or ad-libs. A tag without sung lines can mark an instrumental passage within a vocal song.

### Example for a short Mandarin hook 《一罐给谁》

**Description**

```text
Mandarin indie pop, 84 BPM. An intimate female alto sings over a muted guitar, with a short piano reply between lines. Brushed drums and warm bass join on the hook. Let a soft second voice echo the last phrase.
```

**Lyrics**

```text
[Verse 1 - Close Female Vocal, Muted Guitar]
你搬走后的第一个夏天
电扇吹起了旧窗帘
半夜起来找冰汽水
还是顺手拿了两罐

[Chorus - Full Band, Soft Backing Echo]
一罐给我 一罐给谁
开了两罐才想起没人碰杯
(没人碰杯)
```

**Advanced settings** · Target length 30 seconds · BPM 84 · Time signature 4/4

### Full songs

Choose a structure that fits the requested duration. A short jingle may need only a hook. A three-minute pop song might use two numbered verses, a recurring chorus, and a bridge. **Write every returning chorus out in full.** Avoid repeat instructions, timestamps, line numbers, or stage directions in sung lines. Check that verse phrasing and hook rhythm can be sung at the intended tempo.

## Controls and other delivery formats

Include a brief **Advanced settings** line outside the blocks when useful. Distinguish suggestions from fixed user choices. Target length and Maximum length use seconds, capped at 600. BPM, Key (e.g. G minor), Time signature (e.g. 4/4), and Seed are optional. Blank controls let ACE decide. The lyrics indicate the sung language. Avoid inventing a language selector. A target length can end slightly early.

If the user requests API JSON, give a single valid body for `POST /api/sessions` with `caption` and optional `lyrics` using escaped newlines. Map overrides to `duration`, `max_duration`, `bpm`, `keyscale`, `timesignature` (beats per bar, e.g. 4), and `seed`. For CLI requests use the positional description and UTF-8 `--lyrics-file` for vocals. The v0.1.2 CLI supports `--duration` and `--seed`. Use the page or API to fix tempo, key or metre.

## Check before delivery

ACE Music v0.1.2 checks Description plus Lyrics against 4,096 Unicode characters. Its model also clips at 4,096 **including** 21 characters of headers and separators. Aim below 4,000 combined including tags and line breaks. For long or tightly constrained drafts, check the actual text with [the offline checker](scripts/check_prompt.py). It verifies field layout, vocal versus instrumental input and length. Use the Compose answer with fenced blocks or an API JSON body.

```sh
python -X utf8 scripts/check_prompt.py vocal draft.md
python -X utf8 scripts/check_prompt.py instrumental draft.json
```

Run from the skill folder or resolve the script relative to this file. Omit the path to read UTF-8 from stdin. Any Python 3.9+ interpreter works, including Codex's bundled Python on Windows.

Trim redundant description and arrangement cues first. Never silently cut supplied lyrics. If they cannot fit intact, explain the limit and offer a split or ask which passages may be shortened. Check the matching release when behavior differs from the v0.1.2 [prompt guide](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/v0.1.2/docs/PROMPTING.md) or [model input code](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/v0.1.2/acemusic/lm/contract.py).
