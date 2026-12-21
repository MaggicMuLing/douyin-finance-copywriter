---
name: douyin-finance-copywriter
description: >-
  Generate high-retention, Douyin-compliant 15-second dramatic contrast finance
  short-video scripts (Republic-era / period drama aesthetic x A-share retail
  investor psychology) tied to real daily A-share market recaps, complete with
  hooks, pun punchlines, pinned comment baits, SRT subtitles, and MiniMax H3
  video prompts. Use when the user asks to write Douyin finance copy, generate
  daily/multi-day A-share trading-day short-video scripts, or produce MiniMax H3
  prompts for stock-market investor-psychology videos.
---

# Douyin Finance Contrast Copywriter (`douyin-finance-copywriter`)

Generate compliant, high-retention 15-second Douyin finance short-video scripts using the **"Vintage Cinema Contrast × Retail Investor Pain Point"** formula, grounded in real A-share market action.

## Workflow

Follow these steps strictly in order:

### 1. Gather Real Market Context
- Identify the target trading date(s) (exclude weekends and A-share public holidays).
- Search for the actual A-share session recap for each target date:
  - Shanghai Composite (`上证指数`) / ChiNext (`创业板指`) closing moves
  - Market turnover (`成交额`, expansion vs contraction)
  - Advancing vs declining stock counts (`上涨家数 / 下跌家数`)
  - Intraday pattern (e.g., high-open fade, V-shaped reversal, index-up/stocks-down split, late-session pull-up)
  - Sector rotation (leading vs fading themes)
- If the user asks for general evergreen topics (not tied to a trading day), skip web lookup and pick from [hook-library.md](./references/hook-library.md).

### 2. Map Session Action to a Concrete Retail Pain Point
- Consult [hook-library.md](./references/hook-library.md) to map the intraday pattern to one hyper-specific retail mistake (never write vague platitudes like "心态不好").
- Ensure multi-day batches use **distinct pain points**, **distinct physical actions**, and **distinct punchline structures** across consecutive days.

### 3. Draft the 15-Second Script Structure
Every script must follow this exact 3-beat rhythm:
1. **`0~6s` (4-Beat Rapid Impact)**: 4 short concrete lines (4–8 Chinese characters each), paired with rhythmic non-violent high-tension props/actions (拍桌、摔账本、抢手机、撕榜单、扫文件).
2. **`7~10s` (Emotional Drop & Close-up)**: 1 heartbroken/exasperated rhetorical question as pace slows and cello/string BGM swells.
3. **`11~15s` (Punchline Reversal)**: 1 short rhythmic pun or sharp contrast line (≤18 characters) paired with a climax visual (papers flying in warm tungsten light).

### 4. Enforce Douyin Compliance Audit
Before finalizing any script, check every line against [compliance-guide.md](./references/compliance-guide.md):
- Zero individual stock tickers, company names, or buy/sell point advice.
- Zero next-day market predictions or guaranteed-return language.
- Include the mandatory top disclaimer (`风险提示：视频仅限于科普，不用于投资建议`).
- Replace high-risk repeated face-slapping with safe high-tension actions from the rotation library.

### 5. Emit Complete Production Package
For each trading day, output:
1. **盘面依据**（日期、核心指数/量能/涨跌家数/盘面剧本）
2. **抖音 9:16 顶部吸睛标题**（≤12 字，两行以内）
3. **15 秒分镜台词**（`0~4s` / `4~7s` / `7~11s` / `11~15s`，含动作与音效）
4. **反转金句 & 置顶引战评论**
5. **MiniMax H3 提示词**（遵循 [minimax-h3-prompt-spec.md](./references/minimax-h3-prompt-spec.md)，强制锁死“男左女右”防越轴，支持双段混搭或单段 15 秒直出）

## Verification Checklist
- [ ] All target dates are real A-share trading days (no weekends/holidays).
- [ ] Market facts (direction, volume trend, advancers/decliners) match the day's real recap.
- [ ] Zero individual stock names/codes or investment advice appear in any script.
- [ ] Every script has a distinct pain point, action, and punchline.
- [ ] Every video prompt specifies fixed character staging (`男左女右`) and `无画面内文字，无水印`.
