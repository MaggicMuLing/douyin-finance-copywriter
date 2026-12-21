# Douyin Finance Viral Remix Workflow (`douyin-finance-copywriter` v2.0)

一套 **Codex 与 Antigravity 双端通用** 的抖音财经爆款二创工作流 Skill：  
**双路实时抓取（A 股当日真实盘面 + 当月抖音最火 BGM 与热梗模板）→ 多场景轮换二创（绝不千篇一律拍同一张桌子）→ 合规与防同质化自动校验 → MiniMax H3 纯人声/环境音生成 + FFmpeg 抖音 9:16 封装**。

## 核心亮点（v2.0 升级）

1. **多场景爆款二创矩阵**（[viral-formats-and-bgm.md](./references/viral-formats-and-bgm.md)）：轮换 8+ 抖音高流量二创形式（末世大片体、伤感热歌 MV、双人魔性走位热梗、三国历史跨时空复盘、大排档「不烧心」活人自嘲、港片天台、第一人称 POV 诊室、食堂装 B 秒打脸、昼夜极速转场），连续 5 期不撞场景。
2. **抖音热门 BGM 流量池打法**：MiniMax H3 仅生成纯人声对白 + 真实环境音效，发布抖音时挂载脚本指定的**当月抖音官方热歌/飙升榜原声（人声 100% + BGM 30%）**，精准卡鼓点蹭推流。
3. **Codex + Antigravity 双端零依赖开箱即用**：所有脚本仅用 Python 3 标准库 + `ffmpeg`。

## 一键安装（同时接入 Codex 和 Antigravity）

```bash
git clone https://github.com/MaggicMuLing/douyin-finance-copywriter.git \
  ~/.agents/skills/douyin-finance-copywriter
bash ~/.agents/skills/douyin-finance-copywriter/install.sh
```

`install.sh` 会自动将本仓库软链至：
- `~/.agents/skills/douyin-finance-copywriter`
- `~/.codex/skills/douyin-finance-copywriter`（**Codex**）
- `~/.gemini/config/skills/douyin-finance-copywriter`（**Antigravity**）

## 使用示例

```bash
# 1. 合规 + 防同质化校验
python3 scripts/validate_copy.py outputs/2026-12-07_to_2026-12-18_10days.md

# 2. 多场景自由二创渲染（不锁死单一场景参考图，768P 约 ¥3.9 / 480P 约 ¥2.4）
export MINIMAX_API_KEY="你的MiniMax_API_Key"
python3 scripts/render_minimax_h3.py \
  --episode examples/episode_sample.json \
  --mode single \
  --no-refs \
  --douyin-9x16
```
