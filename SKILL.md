---
name: douyin-finance-copywriter
description: >-
  Cross-agent (Codex & Antigravity) workflow skill to research viral evergreen
  "炒股干货" (stock-trading fundamentals & psychology) on Douyin—STRICTLY NO daily
  market recaps—and remix them into 15–20 second (85–105 Chinese chars, 5-beat)
  Douyin-compliant multi-scene short videos paired with current trending Douyin
  BGMs and MiniMax H3 2-clip (10s + 8–10s) prompts. Use when the user asks to
  search Douyin for 炒股干货, write evergreen Douyin finance copy, validate
  compliance/duration, or render MiniMax H3 + FFmpeg videos.
---

# Douyin Evergreen "炒股干货" Viral Remix Workflow (`douyin-finance-copywriter` v3.0)

Cross-agent skill designed to run identically in **Codex** and **Antigravity** (pure Agent Skills + zero-dependency Python 3 stdlib + `ffmpeg`).

## Ironclad Rules
1. **NO daily market recaps (`严禁发复盘`)**: Never write scripts about today's index points, turnover in trillions, advancing/declining stock counts, or daily sector rotation. Only produce **evergreen 「炒股干货」** (K-line basics, volume traps, moving averages, position sizing, stop-loss discipline, washout vs distribution, T+0 mistakes, trading systems).
2. **15–20s Full Density (`85–105` spoken Chinese chars)**: Never under-write a 50-word stub. Every script must contain **85–105 spoken Chinese characters** + **1.5s BGM beat-drop / visual twist** across **5 crisp beats** (total **18–20s**).
3. **Multi-Scene + Trending Douyin BGM Rotation**: Never repeat one static room/prop. Rotate across the 8+ viral formats in [viral-formats-and-bgm.md](./references/viral-formats-and-bgm.md), turn OFF AI BGM in MiniMax H3 prompts, and mount official trending Douyin BGM on publish.

## Workflow Steps

### 1. Source Viral Topics from Douyin Search (`炒股干货`) + Trending BGMs
- **Topic Discovery**: Open/search Douyin for `炒股干货` (e.g., `https://www.douyin.com/search/炒股干货`, filtering by 最多点赞 / 一月内 if accessible) or draw from the verified high-like evergreen library in [douyin-evergreen-topics.md](./references/douyin-evergreen-topics.md) (topics validated by 10k–314k likes on Douyin).
- **BGM & Meme Discovery**: Use web search to confirm the current month's top Douyin trending BGMs and viral remix templates.

### 2. Map Each Evergreen Tip to a Distinct Viral Format & BGM
- Pair each 「炒股干货」 concept with one high-retention visual template from [viral-formats-and-bgm.md](./references/viral-formats-and-bgm.md) (e.g., disaster-movie parody, late-night subway MV, 2-person meme skit, historical war-room, night-market relaxed self-roast, HK rooftop, POV clinic, cafeteria instant-karma twist, night-vs-morning split, warm sunset confessional).
- Enforce zero duplicate formats, props, or BGMs across consecutive episodes.

### 3. Write 18–20s (5-Beat, 85–105 Char) Script & MiniMax H3 Dual-Clip Prompts
Every episode must include:
1. **抖音高赞母题来源**（对应搜索词与干货知识点，严禁当日行情复盘）
2. **二创模板 + 抖音热门 BGM 挂载方案**（曲名、精确卡点秒数、人声 100% + BGM 30%）
3. **抖音 9:16 顶部吸睛标题卡**（≤16 字）
4. **5 镜 18–20 秒逐秒剧本与字数核算**（必须注明有效口播字数在 `85–105 字`）
5. **置顶互动评论钩子**（引发收藏/转发/评论）
6. **MiniMax H3 双段拼接提示词**（`Clip 1: 10s` + `Clip 2: 9s` = `19s`，避开 15s 单次上限；末尾必加 `纯中文人声与真实环境音效，无背景音乐，无画面内文字，无水印`）

### 4. Run Automated Compliance, Anti-Recap & Word-Count Validation
Always verify generated scripts before delivering:

```bash
python3 scripts/validate_copy.py <generated_output_path>
```

`validate_copy.py` enforces:
- Zero market-recap terms (`上证指数`/`收报`/`万亿`/`复盘` etc.)
- Zero stock codes / buy-sell calls / guaranteed returns
- Mandatory top disclaimer (`风险提示` + `不用于投资建议`)
- Spoken word count check (`85–105 字` target for 15–20s)
- Multi-scene diversity & BGM annotation checks

### 5. Optional: Render 18–20s Video via MiniMax H3 (10s + 9s) + FFmpeg
Use [render_minimax_h3.py](./scripts/render_minimax_h3.py) with an episode JSON like [episode_sample.json](./examples/episode_sample.json):

```bash
export MINIMAX_API_KEY="你的MiniMax_API_Key"

# 19s dual-clip (10s + 9s) multi-scene remix packaged into Douyin 9:16
python3 scripts/render_minimax_h3.py \
  --episode examples/episode_sample.json \
  --mode hybrid \
  --no-refs \
  --douyin-9x16
```
