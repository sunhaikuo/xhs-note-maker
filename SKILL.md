---
name: xhs-note-maker
description: Generate Xiaohongshu experience-sharing image notes from raw app screenshots, markdown copy, or ad-hoc prompts. Use when Codex needs to turn product/app launch stories, App Store review journeys, independent developer lessons, workflow screenshots, or step-by-step practical experience into a Xiaohongshu-ready image pack and optimized Chinese caption text.
---

# Xhs Note Maker

Create an experience-sharing Xiaohongshu image note pack from raw materials. The default output is 3:4 vertical PNG pages plus an optimized Chinese text file.

## Core Shape

Use this skill for practical sharing posts, not generic posters.

Structure every note as:

1. Cover: raise the problem/tension and show the result or payoff.
2. Middle pages: explain N experiences, steps, or decision points with the strongest cropped evidence from the source screenshots.
3. Final page: summarize the conclusion, checklist, or pitfalls worth saving.

The cover must be visually concentrated. Prefer one sharp claim such as "等了5天，进审核后秒过", "第一次上架别急着撤回", or "我踩完这3个坑才通过". Use a real screenshot or real icon as proof.

## Workflow

1. Inventory the inputs:
   - Read markdown copy and extract timeline, key outcome, lessons, call to action, and hashtags.
   - Inspect each screenshot visually. Identify the exact UI region that proves the point.
   - Note any app icons, store icons, brand marks, or platform icons that appear.

2. Protect factual assets:
   - Never invent App Store, app, Apple, iOS, or third-party product icons.
   - Use real icons only from the provided screenshots, the installed app bundle, official asset sources, or verified public sources.
   - If a needed icon cannot be verified, omit it or use a text label. Do not draw an approximate replacement.

3. Plan the page deck:
   - Default size: `1242x1660` px, 3:4 vertical.
   - Produce 3-6 pages unless the user asks otherwise.
   - Page 1: cover with problem + result.
   - Pages 2..N-1: one page per step cluster, lesson cluster, or proof cluster.
   - Last page: conclusion, pitfalls, checklist, or "收藏备用" summary.

4. Crop screenshots for meaning:
   - Keep only the UI region that carries evidence: status history, notification, approval result, key settings, error message, analytics number, before/after comparison.
   - Remove private data where possible. Blur or crop account names, emails, tokens, addresses, and unrelated notification content.
   - Preserve enough surrounding UI for credibility.

5. Write optimized text:
   - Create `caption.md` with a hook, concise story, practical lessons, and hashtags.
   - Keep the voice like a real creator sharing experience: direct, specific, useful, and not salesy.
   - Align page titles and caption claims with the actual evidence in screenshots.

6. Render the images:
   - Prefer using `scripts/render_xhs_pack.py` with a JSON spec for deterministic output.
   - Use manual image tools only when the requested style cannot be expressed in the script.
   - Verify output dimensions before delivery.

Read `references/experience-note-guide.md` when planning page structure, writing the visual spec, or deciding how to crop and summarize source material.

## Renderer

Use the bundled renderer when a clean infographic style is enough:

```bash
python3 /path/to/xhs-note-maker/scripts/render_xhs_pack.py spec.json --output ./xhs-output
```

The renderer accepts a JSON spec with `pages`. Each page can include:

- `badge`, `top_right`, `headline`, `subtitle`
- `images` with `path`, `box`, and optional normalized `crop`
- `stats`, `cards`, `timeline`, and `footer`

Use the renderer to make the final PNGs, then write the optimized caption separately.

## Output Checklist

Before finishing, confirm:

- Every image is `1242x1660` unless the user requested another Xiaohongshu-supported size.
- Cover has a clear problem/result hook and one primary visual focus.
- Middle pages each explain one experience cluster or step.
- Final page is a useful summary, checklist, or pitfalls guide.
- Icons and brand marks are real, sourced, or cropped from screenshots.
- Key screenshots are cropped to the strongest evidence, with private data removed.
- `caption.md` includes hook, body, practical takeaway, and hashtags.
