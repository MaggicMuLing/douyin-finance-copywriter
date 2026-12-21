# Douyin Evergreen "炒股干货" Viral Remix Workflow (`douyin-finance-copywriter` v3.0)

一套 **Codex 与 Antigravity 双端通用** 的抖音「炒股干货」爆款二创工作流 Skill：  
**抖音搜索 `炒股干货` 抓高赞常青母题（严禁发当日行情复盘）→ 多场景爆款模板 + 当月热门 BGM 二创 → 18–20 秒（85–105 字 · 5 镜递进）合规与时长自动校验 → MiniMax H3 双段拼接（10s+9s）+ FFmpeg 抖音 9:16 封装**。

## 核心规则（v3.0）

1. **严禁当日行情复盘**：彻底杜绝当日指数点位、万亿成交额、板块涨跌点评等高风控复盘内容，专注常青「炒股干货」（成交量、K 线、5 日均线、抄底误区、做 T、交易系统、洗盘 vs 出货、关键位确认、尾盘陷阱等），既安全又能长期吃抖音搜索长尾流量。
2. **18–20 秒硬核时长密度**：每期严格控制在 **85 ~ 105 字口播 + 1.5s BGM 鼓点空拍 = 18–20 秒**，`validate_copy.py` 自动核算字数并拦截过短/涉复盘文案。
3. **10 期 10 场景 + 抖音官方热门 BGM 蹭流**：MiniMax H3 只出纯人声+环境音，发抖音挂载官方热门原声（人声 100% + BGM 30%），同时吃进「热歌推荐池 + 炒股干货搜索池」。
4. **Codex & Antigravity 双端通用**：零 `pip` 依赖（纯 Python 3 标准库 + `ffmpeg`）。

## 一键安装（同时接入 Codex 和 Antigravity）

```bash
git clone https://github.com/MaggicMuLing/douyin-finance-copywriter.git \
  ~/.agents/skills/douyin-finance-copywriter
bash ~/.agents/skills/douyin-finance-copywriter/install.sh
```

## 快速验证与渲染

```bash
# 1. 合规 + 禁复盘 + 15–20s 字数时长自动校验
python3 scripts/validate_copy.py \
  outputs/douyin_evergreen_10episodes.md \
  examples/episode_sample.json

# 2. MiniMax H3 19秒双段拼接（10s+9s）并封装抖音 9:16 竖屏
export MINIMAX_API_KEY="你的MiniMax_API_Key"
python3 scripts/render_minimax_h3.py \
  --episode examples/episode_sample.json \
  --mode hybrid \
  --no-refs \
  --douyin-9x16
```
