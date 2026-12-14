# ACE Music Prompts

A Codex skill for writing songs and instrumental prompts for [ACE Music V1 Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash). It gives you a **Description** and **Lyrics** to paste into Compose, with suggested settings outside the fields. The skill works without starting the audio model.

## Install

Ask Codex to install the skill from this folder.

```text
Install the Codex skill from https://github.com/zjlstepper/acemusic/tree/main/ace-music-prompts
```

For a manual installation, [download the repository](https://github.com/zjlstepper/acemusic/archive/refs/heads/main.zip), extract it and copy the entire `ace-music-prompts` folder into `~/.codex/skills/` or `%USERPROFILE%\.codex\skills\` on Windows. Open a new Codex chat to use it.

## Try it

```text
Use $ace-music-prompts to write a Mandarin pop duet about two strangers who keep missing the same train. Give each singer a verse and let them share the last chorus.
```

```text
用 $ace-music-prompts 写一首 90 秒的纯音乐提示词。以雨夜的街道为主题，电钢琴开场，后半段加入萨克斯，最后只留下钢琴。
```

For instrumentals, paste the arrangement into **Description** and leave **Lyrics** empty. For vocal songs, copy the section tags together with the words.

## Check a draft

The optional [offline checker](ace-music-prompts/scripts/check_prompt.py) checks the text length and whether ACE Music v0.1.2 will treat the input as vocal or instrumental. It uses Python 3.9+ with no extra packages. From the skill folder, pass a Markdown answer with fenced text blocks or a JSON request containing `caption` and optional `lyrics`.

```sh
python -X utf8 scripts/check_prompt.py vocal draft.md
python -X utf8 scripts/check_prompt.py instrumental draft.json
```

[Read the skill and its Mandarin example](ace-music-prompts/SKILL.md)
