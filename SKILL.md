---
name: douyin-finance-copywriter
description: >-
  Cross-agent (Codex & Antigravity) workflow skill to produce 20–25s cinema-grade
  Douyin short-video scripts focused 100% on trader psychology, human nature,
  iron discipline, and gold/wealth mindset—STRICTLY NO daily market recaps AND
  NO technical-indicator lecturing (no K-line/MA/volume/VWAP lessons). Includes
  multi-scene rotation, 4–6 char punchy hooks, reversal punchlines, bilingual
  CN+EN movie subtitles, bold-yellow cover thumbnails, #AI创作浪潮计划 tags,
  trending Douyin BGMs, automated compliance validation, and MiniMax H3 (10s+10s)
  + FFmpeg rendering. Use when the user asks to write Douyin finance/trading
  human-nature drama scripts, validate compliance, or render bilingual cinema
  MiniMax H3 videos.
---

# Douyin Trader-Psychology Cinema Workflow (`douyin-finance-copywriter` v5.0)

Cross-agent skill built for **Codex** and **Antigravity** (pure Agent Skills + zero-dependency Python 3 stdlib + Pillow/FFmpeg).

## Ironclad Creative & Compliance Rules (v5.0)
1. **STRICTLY NO daily market recaps (`严禁复盘`)**: Zero dates, zero index points, zero trillion-yuan turnover, zero advancers/decliners, zero daily sector moves.
2. **STRICTLY NO technical-indicator lecturing (`严禁讲师腔/技术课`)**: Never lecture on K-lines, shadows, moving averages, volume bars, VWAP, T+0 mechanics, or macro interest-rate formulas. Speak like **cinema characters confronting human weakness**, never like a chart-reading teacher.
3. **100% Pure Human Nature × Iron Discipline × Sharp Reversal**:
   - **70% Trader Psychology & Human Weaknesses**: holding losers while cutting winners, inability to stay in cash, chasing tips/rumors, revenge trading, overconfidence after one win, mistaking luck for skill, sunk-cost stubbornness.
   - **30% Gold & Wealth-Mindset Human Contrast**: buying FOMO at trending peaks vs. patience, confusing vanity spending with wealth preservation, emotional crowd-following.
4. **20–25s Cinema Pacing (`85–112` spoken Chinese chars)**: 5 beats opening with 4–6 char punchy bursts + 1.5s BGM beat-drop pause + unforgettable reversal punchline. Rendered via MiniMax H3 2-clip (`10s + 10s`), AI BGM OFF so official trending Douyin BGM is mounted on publish.
5. **High-Conversion Packaging**: Multi-scene cinematic variety (no guns, no repetitive face-slapping, no single-room monotony), bilingual CN+EN `.ass`/burned movie subtitles, bold-yellow cover thumbnail (`--make-cover`), top disclaimer, and `#AI创作浪潮计划`.

## Workflow Steps

### 1. Research Current Viral Douyin BGMs & Character-Drama Hooks
- Fetch current month's trending Douyin BGMs and viral skit/cinema formats per [viral-formats-and-bgm.md](./references/viral-formats-and-bgm.md).
- Pick fresh, non-repetitive human-nature conflicts per [benchmark-cinema-style.md](./references/benchmark-cinema-style.md) (never hollow slogans, never chart lessons).

### 2. Draft 20–25s Bilingual Cinema Script & MiniMax H3 Dual-Clip Prompts
For each episode, output:
1. **人性主题与场景模板**（10 期绝不重复场景，严禁枪械/高频扇耳光）
2. **推荐抖音热门 BGM 挂载方案**（曲名、精确卡点秒数、原声 100% + BGM 30%）
3. **封面大黄字标题（≤10 字） + 发布标签（必含 `#AI创作浪潮计划`）**
4. **20 秒 5 镜纯戏剧台词（含中英双语字幕对照 + 85~112 字口播）**
5. **置顶引战评论钩子**
6. **MiniMax H3 双段提示词**（`Clip 1: 10s` + `Clip 2: 10s`，末尾强制 `纯中文人声与真实环境音效，无背景音乐，无画面内文字，无水印`）

### 3. Run Automated Compliance, Anti-Recap & Anti-Lecturer Validation
```bash
python3 scripts/validate_copy.py <generated_output_path>
```
`validate_copy.py` strictly blocks: daily recap words, technical-indicator lecturing jargon, stock codes, guaranteed returns, gun/slap violence cues, missing disclaimers, missing `#AI创作浪潮计划`, and under-length scripts.

### 4. Optional: Render Bilingual Cinema Video + Yellow-Title Cover
```bash
export MINIMAX_API_KEY="你的MiniMax_API_Key"

python3 scripts/render_minimax_h3.py \
  --episode examples/episode_sample.json \
  --mode hybrid \
  --no-refs \
  --douyin-9x16 \
  --make-cover
```
