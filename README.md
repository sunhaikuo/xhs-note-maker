# xhs-note-maker

[![skills.sh](https://skills.sh/b/sunhaikuo/xhs-note-maker)](https://skills.sh/sunhaikuo/xhs-note-maker)

Generate Xiaohongshu experience-sharing image notes from raw app screenshots, markdown copy, or ad-hoc prompts.

This skill helps Codex turn product launch stories, App Store review journeys, independent developer lessons, workflow screenshots, and practical step-by-step experience into a Xiaohongshu-ready image pack and optimized Chinese caption text.

## Install

```bash
npx skills add sunhaikuo/xhs-note-maker
```

Install for Codex specifically:

```bash
npx skills add sunhaikuo/xhs-note-maker -a codex
```

## Use

Ask Codex to use the skill:

```text
Use $xhs-note-maker to turn these screenshots and notes into a Xiaohongshu experience-sharing image pack.
```

The default output is:

- 3-6 vertical PNG pages at `1242x1660`
- `caption.md` with a hook, story, practical lessons, and hashtags

## What's Included

- `SKILL.md`: the reusable workflow instructions
- `references/experience-note-guide.md`: page structure, crop, visual, and caption guidance
- `scripts/render_xhs_pack.py`: deterministic PNG renderer for clean infographic-style note packs
- `agents/openai.yaml`: Codex-facing display metadata

## Renderer

The renderer accepts a JSON spec and writes PNG pages:

```bash
python3 scripts/render_xhs_pack.py spec.json --output ./xhs-output
```

It requires Python 3 and Pillow:

```bash
python3 -m pip install pillow
```

## License

MIT
