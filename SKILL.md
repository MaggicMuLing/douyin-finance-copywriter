---
name: douyin-finance-copywriter
description: >-
  Cross-agent (Codex & Antigravity) workflow skill to generate Douyin-compliant
  15-second dramatic contrast finance short-video scripts grounded in real daily
  A-share market recaps, validate compliance automatically, and optionally render
  and package final videos with MiniMax H3 + FFmpeg. Use when the user asks to
  write Douyin finance copy, generate daily/multi-day A-share trading-day scripts,
  validate finance short-video compliance, or render MiniMax H3 finance videos.
---

# Douyin Finance Contrast Workflow (`douyin-finance-copywriter`)

Cross-agent skill designed to work identically in **Codex** and **Antigravity** (using only standard Agent Skills conventions + zero-dependency Python 3 stdlib + `ffmpeg`).

## Workflow Steps

### 1. Gather Real A-Share Market Context
- Identify target trading date(s), excluding weekends and A-share public holidays.
- Use your available web-search tool to fetch each target date's real A-share closing recap:
  - Index moves (`上证指数`, `创业板指`)
  - Market turnover (`成交额`, expansion or contraction)
  - Advancing vs declining stock counts (`上涨家数 / 下跌家数`)
  - Intraday shape (high-open fade, V-shaped reversal, index-up/stocks-down split, late-session pull-up)
  - Leading vs fading sector themes
- For evergreen (non-date-bound) topics, skip web lookup and choose a classic retail mistake from [hook-library.md](./references/hook-library.md).

### 2. Map Session Action to a Concrete Retail Pain Point
- Follow [hook-library.md](./references/hook-library.md) to translate the day's market action into one hyper-specific retail mistake.
- Across multi-day batches, guarantee **zero duplicate pain points, physical props/actions, or punchline templates**.

### 3. Draft the 15-Second Script & MiniMax H3 Prompts
Follow the 3-beat rhythm:
1. **`0~6s` (4-Beat Impact)**: 4 short concrete lines (4–8 Chinese chars each) paired with rhythmic non-violent high-tension actions from [compliance-guide.md](./references/compliance-guide.md).
2. **`7~10s` (Emotional Drop)**: 1 close-up rhetorical question as悲情大提琴弦乐 swells.
3. **`11~15s` (Punchline Reversal)**: 1 short rhythmic pun/contrast line (≤18 chars) with climax flying-paper visual.

Format the MiniMax H3 prompt strictly per [minimax-h3-prompt-spec.md](./references/minimax-h3-prompt-spec.md):
- Enforce fixed staging (`男左女右，不越轴`).
- End every prompt with `中文口型精准同步，画面无字幕，无水印`.
- If the user also wants automated rendering, export a structured JSON following [episode_sample.json](./examples/episode_sample.json).

### 4. Run Automated Compliance Validation
Run the bundled validator script against the generated Markdown or JSON before delivering:

```bash
python3 scripts/validate_copy.py <generated_output_path>
```

Fix any `[FAIL]` items (stock codes, guaranteed-return words, missing disclaimer) before responding.

### 5. Optional: Render & Package Video via MiniMax H3 + FFmpeg
When the user requests video generation (with `MINIMAX_API_KEY` set) or post-processing of manually generated clips, run [render_minimax_h3.py](./scripts/render_minimax_h3.py). It automatically loads the 3 reusable IP reference assets from `assets/` (`female_lead.jpg`, `male_lead.jpg`, `study_scene.jpg` — free under MiniMax H3's 5-image allowance):

```bash
# Hybrid 7s H3 + 8s H3-Lite (768P, ~¥5.58/run) packaged into Douyin 9:16 cinema vertical
python3 scripts/render_minimax_h3.py \
  --episode <episode.json> \
  --mode hybrid \
  --douyin-9x16

# Post-process clips generated manually in Hailuo web UI
python3 scripts/render_minimax_h3.py \
  --episode <episode.json> \
  --post-only clip1.mp4 clip2.mp4 \
  --douyin-9x16
```
