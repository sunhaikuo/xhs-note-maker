# Experience Note Guide

Use this reference when turning app/product screenshots and draft copy into Xiaohongshu image notes.

## Page Strategy

Default page sequence:

1. **Cover**
   - Goal: make the reader stop.
   - Formula: "specific pain or suspense" + "specific result".
   - Examples: "第一次 App Store 提审，等了5天才过", "别急着撤回，等待审核可能正在核验", "上架前这3件事先做好".
   - Visual: one proof screenshot, one real icon or status cue, and 1-2 fact cards.

2. **Experience / Step pages**
   - Goal: explain what happened and what to do.
   - Use one page for one cluster:
     - timeline/process
     - before/after result
     - checklist or preparation items
     - mistake/pitfall and fix
   - Keep page titles specific. Avoid generic titles like "经验分享".

3. **Final page**
   - Goal: make the post save-worthy.
   - Choose one ending:
     - "我的结论"
     - "踩坑指南"
     - "上架前检查清单"
     - "收藏备用"
   - Restate the highest-value action and avoid adding new unrelated evidence.

## Visual Rules

- Canvas: `1242x1660` px, vertical 3:4.
- Safe margin: 86 px left/right, 88 px top, 76 px bottom.
- Use large Chinese headlines. Cover title may use 82-128 px text; inner page titles 58-76 px.
- Prefer calm off-white / pale green / pale blue backgrounds with dark text, blue/green emphasis, and white cards.
- Use cards for repeated items only. Do not nest cards inside cards.
- Use arrows, numbered chips, status dots, and real screenshots to explain sequence.
- Keep each page scannable in 2 seconds.

## Screenshot Cropping

Select the most important crop manually after visual inspection.

Strong evidence includes:

- status history rows
- approval/pass/fail notifications
- error messages or rejection reasons
- before/after UI states
- settings that unlock the result
- analytics numbers or timestamps

Weak evidence includes:

- full long screenshots with tiny text
- decorative lock screens without the relevant notification
- app screens that do not support the claim
- repeated screenshots that prove the same point twice

For long mobile screenshots, crop the relevant vertical band and place it in a rounded rectangle. For credibility, retain enough context around the evidence so the reader can tell it is a real app/system UI.

## Real Icon Requirement

Treat platform and app icons as factual assets.

Allowed:

- crop the icon from a provided screenshot
- extract the icon from the app bundle or asset catalog
- use official platform assets when licensing and context allow
- use verified public assets with source awareness

Forbidden:

- drawing a fake App Store icon from memory
- using a "similar enough" generated app icon
- replacing a real brand mark with a random icon
- inventing the user's app icon when no source exists

When no verified icon is available, use a text badge or omit the icon.

## Copy Pattern

Caption structure:

```markdown
# 小红书图文笔记文案

## 开头
[一句具体 hook。最好包含时间、结果、反常识或痛点。]

## 正文
[简短叙事，说明发生了什么。]

[列出 3-5 条经验、步骤或踩坑点。每条要有可执行建议。]

## 结尾
[总结结论或行动建议。可加入轻 CTA，但不要强推。]

## 话题
#[话题1] #[话题2] ...
```

Tone:

- Use first-person experience when source material supports it.
- Be concrete with dates, numbers, statuses, and outcomes.
- Avoid exaggerated claims that screenshots do not prove.
- Prefer "我的经验是..." over broad universal claims.

## JSON Spec Hints

Use `headline` as a list so words can have different colors:

```json
"headline": [
  {"text": "等了5天", "color": "#1D6BFF"},
  {"text": "进审核后", "color": "#111827"},
  {"text": "秒审核", "color": "#18B966", "size": 126}
]
```

Use normalized `crop` values for screenshots: `[left, top, width, height]`, each from 0 to 1.

```json
{
  "path": "../org2.jpg",
  "box": [88, 860, 1066, 430],
  "crop": [0.03, 0.42, 0.94, 0.32]
}
```
