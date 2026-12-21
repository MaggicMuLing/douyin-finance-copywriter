# Douyin Trader-Psychology Cinema Workflow (`douyin-finance-copywriter` v5.0)

一套 **Codex 与 Antigravity 双端通用** 的抖音财经/黄金**纯人性电影短剧**工作流 Skill。

## 核心特点（v5.0 纯血升级）

1. **彻底零复盘 + 零技术指标讲课腔**：
   - 不碰当日指数点位、涨跌家数与板块复盘；
   - 不背 K 线/均线/成交量/分时均价线等技术课术语（告别“财经老师说教味”）；
   - **70% 写实交易人性弱点与铁血纪律 + 30% 买金/守财人性反差**，全片用电影角色戏剧冲突 + 4~6 字短句爆破 + 反转金句演出来。
2. **电影级高转粉 4 件套**：
   - 20–25 秒 5 镜节奏（85–112 字口播 + 1.5s 热门 BGM 卡点留白，MiniMax H3 `10s + 10s` 双段拼接）；
   - 自动烧录 **中英双语电影字幕**（大白粗体中文 + Georgia 斜体银白英文，兼容无 `libass`/`libfreetype` 的最小化 Homebrew FFmpeg）并同步导出 `.ass`；
   - 一键生成 **大黄字黑边主页封面 PNG**（`--make-cover`，智能断行防孤字）；
   - 必带 **`#AI创作浪潮计划`** + 抖音当月官方热门 BGM 原声挂载。
3. **Codex & Antigravity 双端零障碍通用**：一键软链同步安装。

## 一键安装（Codex + Antigravity 双端）

```bash
git clone https://github.com/MaggicMuLing/douyin-finance-copywriter.git \
  ~/.agents/skills/douyin-finance-copywriter
bash ~/.agents/skills/douyin-finance-copywriter/install.sh
```

## 快速校验与渲染

```bash
# 1. 合规 + 禁复盘 + 禁技术讲课腔 + 20–25s 字数 + 双语字幕自动校验
python3 scripts/validate_copy.py \
  outputs/douyin_evergreen_10episodes.md \
  examples/episode_sample.json

# 2. MiniMax H3 20秒双段拼接 + 中英双语电影字幕 + 大黄字封面图
export MINIMAX_API_KEY="你的MiniMax_API_Key"
python3 scripts/render_minimax_h3.py \
  --episode examples/episode_sample.json \
  --mode hybrid \
  --no-refs \
  --douyin-9x16 \
  --make-cover
```
