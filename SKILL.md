---
name: douyin-finance-copywriter
description: >-
  Cross-agent (Codex & Antigravity) workflow skill to create high-retention,
  Douyin-compliant 15-second finance short-video remixes grounded in real daily
  A-share market recaps PLUS current trending Douyin BGMs and viral video meme
  formats (multi-scene rotation, never repetitive single-room templates), run
  automated compliance validation, and optionally render/package videos with
  MiniMax H3 + FFmpeg. Use when the user asks to write Douyin finance copy,
  remix trending Douyin videos/BGMs for stock-market audiences, generate
  daily/multi-day A-share trading-day scripts, or render MiniMax H3 videos.
---

# Douyin Finance Viral Remix Workflow (`douyin-finance-copywriter` v2.0)

Cross-agent workflow designed to work identically in **Codex** and **Antigravity** (standard Agent Skills + zero-dependency Python 3 stdlib + `ffmpeg`).

## Core Philosophy (Why v2.0 Wins on Douyin)
Never repeat a single static scene (e.g., endlessly slapping a mahogany desk in one room). Ride Douyin's real recommendation levers:
1. **Trending Douyin BGM traffic pool** (generate clean dialogue + SFX in MiniMax H3, then mount official trending Douyin audio on upload).
2. **Current viral Douyin remix formats & memes** (rotate across 8+ distinct visual formats so consecutive days always feel fresh).
3. **Same-day real A-share emotional resonance** (map real intraday moves to hyper-specific retail mistakes).

## Workflow Steps

### 1. Gather Real-Time Context (Dual Lookup)
Use your available web-search tool to fetch BOTH:
1. **Target A-share trading day(s)** (exclude weekends & holidays): index closes (`上证指数`, `创业板指`), turnover (`成交额`), advancing vs declining counts, intraday shape, and leading/fading sectors.
2. **Current month's trending Douyin BGMs & viral remix memes**: top chart songs, beat-drop DJ tracks, and current hot short-video templates/catchphrases.

### 2. Assign Distinct Viral Format + Trending BGM per Day
Consult [viral-formats-and-bgm.md](./references/viral-formats-and-bgm.md) and [hook-library.md](./references/hook-library.md):
- Pair each trading day's specific market pain point with the best-fitting viral scene format (e.g., disaster-movie parody, late-night subway MV, 2-person meme skit, historical war-room parody, POV clinic, HK rooftop parody, cafeteria instant-karma twist, night-vs-morning split).
- **Hard diversity rule**: No two days within a 5-day window may reuse the same scene, prop gimmick, or BGM.

### 3. Draft the 15-Second Remix Script & MiniMax H3 Prompt
For each trading day, output:
1. **当日真实盘面依据**（指数、量能、涨跌家数、盘面特征）
2. **二创爆款模板 + 抖音热门 BGM 挂载方案**（曲名、建议卡点秒数、音量配比）
3. **抖音 9:16 吸睛标题卡**（≤14 字）
4. **15 秒分镜与台词**（前 2~3 秒强钩子 → 中段反转/高潮卡 BGM 鼓点 → 尾句金句或活人自嘲）
5. **置顶引战评论**（撬动评论率与转发率）
6. **MiniMax H3 提示词**（遵循 [minimax-h3-prompt-spec.md](./references/minimax-h3-prompt-spec.md)，务必写明 `纯中文人声与真实环境音效，无背景音乐，无画面内文字，无水印`，方便抖音发布时挂载官方热门 BGM）

### 4. Run Automated Compliance & Anti-Cliché Validation
Always verify output with the bundled validator before delivering:

```bash
python3 scripts/validate_copy.py <generated_output_path>
```

Check against [compliance-guide.md](./references/compliance-guide.md): zero stock codes/tickers, zero buy/sell predictions, zero guaranteed-return language, mandatory top disclaimer, and no repetitive cliché scenes.

### 5. Optional: Render & Package with MiniMax H3 + FFmpeg
Run [render_minimax_h3.py](./scripts/render_minimax_h3.py):

```bash
# Multi-scene free remix (no fixed-room refs, pure prompt-driven variety, ¥2.4~¥5.58/run)
python3 scripts/render_minimax_h3.py \
  --episode <episode.json> \
  --mode single \
  --no-refs \
  --douyin-9x16

# Fixed-IP series mode (uses assets/ reference images)
python3 scripts/render_minimax_h3.py \
  --episode <episode.json> \
  --mode hybrid \
  --douyin-9x16
```
