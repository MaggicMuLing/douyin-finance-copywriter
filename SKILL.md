---
name: douyin-finance-copywriter
description: >-
  Cross-agent (Codex & Antigravity) workflow skill to research viral evergreen
  "炒股干货" and gold/precious-metal literacy topics on Douyin—STRICTLY NO daily
  market recaps—and produce 20–25s cinema-grade multi-scene remix scripts with
  punchy 4–6 char hooks, bilingual CN+EN movie subtitles, bold-yellow cover
  thumbnails, #AI创作浪潮计划 tags, trending Douyin BGMs, automated compliance
  validation, and MiniMax H3 (10s+10s) + FFmpeg rendering. Use when the user asks
  to search Douyin for 炒股干货, write evergreen finance/gold short-video copy,
  validate compliance/duration, or render bilingual cinema-style MiniMax H3 videos.
---

# Douyin Evergreen Finance & Gold Cinema Workflow (`douyin-finance-copywriter` v4.0)

Cross-agent workflow built for **Codex** and **Antigravity** (pure Agent Skills + zero-dependency Python 3 stdlib + `ffmpeg`).

## Ironclad Rules
1. **STRICTLY NO daily market recaps (`严禁发复盘`)**: Never mention today's index points, trillion-yuan turnover, advancing/declining counts, or daily sector recaps.
2. **70 / 30 Evergreen Topic Mix** (per [benchmark-cinema-style.md](./references/benchmark-cinema-style.md)):
   - **70% concrete 「炒股干货」** (volume traps, K-line shadows, 5-day MA, washout vs distribution, T+0 mistakes, stop-loss/position systems) — never hollow "悟道鸡汤".
   - **30% 「黄金 / 贵金属避坑口诀」** — broader audience, gentler moderation, proven breakout lever.
3. **20–25s Full Density (`85–108` spoken Chinese chars)**: 5 crisp beats opening with punchy 4–6 char lines + 1.5s BGM drop pause, rendered as **MiniMax H3 2-clip (`10s + 10s`)** with AI BGM OFF so official trending Douyin BGM is mounted on upload.
4. **Cinema Packaging**: Bilingual CN+EN movie subtitles (`.ass`), bold-yellow cover thumbnail (`cover_thumb.png`), multi-scene rotation (no guns / no repetitive face-slapping / no single-room monotony), mandatory top disclaimer, and `#AI创作浪潮计划` tag.

## Workflow Steps

### 1. Research Evergreen Topics + Current Trending Douyin BGMs
- Open/search Douyin for `炒股干货` / `黄金避坑` or draw from verified high-like topics in [douyin-evergreen-topics.md](./references/douyin-evergreen-topics.md).
- Fetch current month's trending Douyin BGMs and viral formats per [viral-formats-and-bgm.md](./references/viral-formats-and-bgm.md).

### 2. Draft 20–25s Bilingual Cinema Script & MiniMax H3 Dual-Clip Prompts
For each episode, output:
1. **抖音母题与赛道分类**（70% 炒股干货 / 30% 黄金避坑，严禁复盘）
2. **电影级场景模板 + 当月热门 BGM 挂载方案**（曲名、精确卡点秒数、原声 100% + BGM 30%）
3. **封面大黄字标题（≤10 字） + 发布标签（必含 `#AI创作浪潮计划`）**
4. **20 秒 5 镜剧本（中英双语字幕对照 + 85~108 字口播）**
5. **置顶互动评论钩子**
6. **MiniMax H3 双段提示词**（`Clip 1: 10s` + `Clip 2: 10s`，末尾强制 `纯中文人声与真实环境音效，无背景音乐，无画面内文字，无水印`）

### 3. Run Automated Compliance, Anti-Recap & Duration Validation
```bash
python3 scripts/validate_copy.py <generated_output_path>
```

### 4. Optional: Render Bilingual Cinema Video + Yellow-Title Cover via MiniMax H3 + FFmpeg
[render_minimax_h3.py](./scripts/render_minimax_h3.py) automatically builds `.ass` **bilingual CN+EN movie subtitles**, burns the top disclaimer, supports `--douyin-9x16`, and exports a matching **bold-yellow-title cover PNG** (`--make-cover`):

```bash
export MINIMAX_API_KEY="你的MiniMax_API_Key"

python3 scripts/render_minimax_h3.py \
  --episode examples/episode_sample.json \
  --mode hybrid \
  --no-refs \
  --douyin-9x16 \
  --make-cover
```
