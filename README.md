# xhs-note-maker

[![skills.sh](https://skills.sh/b/sunhaikuo/xhs-note-maker)](https://skills.sh/sunhaikuo/xhs-note-maker)

从原始 App 截图、Markdown 文案或临时想法生成小红书经验分享型图文笔记。

这个 skill 可以帮助 Codex 把产品/App 发布经历、App Store 审核过程、独立开发者复盘、工作流截图和实操步骤，整理成可发布的小红书图片组和中文文案。

## 安装

```bash
npx skills add sunhaikuo/xhs-note-maker
```

只安装到 Codex：

```bash
npx skills add sunhaikuo/xhs-note-maker -a codex
```

## 使用

让 Codex 使用这个 skill：

```text
使用 $xhs-note-maker，把这些截图和笔记整理成小红书经验分享型图文笔记。
```

默认输出：

- 3-6 张 `1242x1660` 竖版 PNG 图片
- 一份 `caption.md`，包含开头 hook、故事、实用经验和话题标签

## 包含内容

- `SKILL.md`：可复用的工作流说明
- `references/experience-note-guide.md`：页面结构、截图裁剪、视觉和文案参考
- `scripts/render_xhs_pack.py`：用于生成干净信息图风格笔记的稳定 PNG 渲染器
- `agents/openai.yaml`：面向 Codex 的展示信息

## 渲染器

渲染器接受 JSON 规格，并输出 PNG 页面：

```bash
python3 scripts/render_xhs_pack.py spec.json --output ./xhs-output
```

需要 Python 3 和 Pillow：

```bash
python3 -m pip install pillow
```

## 许可证

MIT
