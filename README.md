# Douyin Evergreen Finance & Gold Cinema Workflow (`douyin-finance-copywriter` v4.0)

一套 **Codex 与 Antigravity 双端通用** 的抖音财经/黄金电影感短视频工作流 Skill，融合真实对标起号账号（33 条 1.6 万粉、赞粉比 5.3:1、单条最高 2.8 万转发）的高转粉包装与硬核常青干货体系。

## 核心亮点（v4.0 对标升级版）

1. **70% 硬核「炒股干货」 + 30%「黄金/贵金属避坑口诀」（严禁当日复盘）**：
   - 彻底告别当日指数复盘风控雷区，也拒绝后期易掉量的空洞“悟道鸡汤”；
   - 70% 聚焦抖音高赞搜索长尾词（放量滞涨、高位避雷针、5 日均线、左侧接飞刀、洗盘 vs 出货、做 T 反 T、交易系统四步）；
   - 30% 拓展受众更广、审核更松的 **黄金价格口诀与买金避坑** 破圈线。
2. **电影级高转粉 4 件套**：
   - **20–25 秒 4~6 字短句爆破**（85–108 字口播 + 1.5s BGM 留白，MiniMax H3 `10s + 10s` 双段拼接）；
   - **自动烧录中英双语电影字幕（`.ass`）**：大白粗体中文 + 小号斜体银白英文；
   - **一键生成大黄字黑边主页封面（`--make-cover`）**；
   - **必带 `#AI创作浪潮计划` + 抖音当月热门 BGM 挂载**（关闭 AI 背景音乐，吃满平台热歌池 + AI 扶持池）。
3. **Codex & Antigravity 双端零依赖通用**：纯 Python 3 标准库 + `ffmpeg`。

## 一键安装（同时接入 Codex 和 Antigravity）

```bash
git clone https://github.com/MaggicMuLing/douyin-finance-copywriter.git \
  ~/.agents/skills/douyin-finance-copywriter
bash ~/.agents/skills/douyin-finance-copywriter/install.sh
```

## 快速校验与渲染

```bash
# 1. 合规 + 禁复盘 + 20–25s 字数 + 双语字幕 + 扶持标签自动校验
python3 scripts/validate_copy.py \
  outputs/douyin_evergreen_10episodes.md \
  examples/episode_sample.json

# 2. MiniMax H3 20秒双段拼接（10s+10s）+ 中英双语电影字幕 + 大黄字封面图
export MINIMAX_API_KEY="你的MiniMax_API_Key"
python3 scripts/render_minimax_h3.py \
  --episode examples/episode_sample.json \
  --mode hybrid \
  --no-refs \
  --douyin-9x16 \
  --make-cover
```
