# Douyin Finance Copywriter Workflow (`douyin-finance-copywriter`)

一套 **Codex 与 Antigravity 双端通用** 的抖音财经反差短视频工作流 Skill：  
从 **A 股每日真实盘面抓取 → 15 秒民国反差文案生成 → 合规自动校验 → MiniMax H3 音画同出 + FFmpeg 抖音 9:16 成品封装** 全链路打通，且所有脚本仅依赖 Python 3 标准库 + `ffmpeg`，零 `pip` 依赖。

## 目录结构

```text
douyin-finance-copywriter/
├── SKILL.md                                    # Codex / Antigravity 通用 Skill 核心指令
├── agents/
│   └── openai.yaml                             # Codex Skill UI 元数据
├── install.sh                                  # 一键软链安装到 Codex + Antigravity + .agents
├── assets/
│   ├── female_lead.jpg                         # 固定女主定妆照（民国墨绿旗袍，男左女右）
│   ├── male_lead.jpg                           # 固定男主定妆照（深灰三件套西装）
│   └── study_scene.jpg                         # 固定场景图（复古红木书房 + 绿罩台灯）
├── scripts/
│   ├── validate_copy.py                        # 抖音财经无资质合规与结构自动校验器
│   └── render_minimax_h3.py                    # MiniMax H3 API 生成 + FFmpeg 16:9/9:16 封装脚本
├── references/
│   ├── compliance-guide.md                     # 抖音财经无资质合规红线与安全替代动作库
│   ├── hook-library.md                         # A 股盘面 → 股民痛点映射与谐音金句库
│   └── minimax-h3-prompt-spec.md               # MiniMax H3 音画同出与防越轴规范
├── examples/
│   └── episode_sample.json                     # 可直接喂给渲染脚本的单期标准 JSON 样例
└── outputs/
    └── 2026-12-07_to_2026-12-18_10days.md      # 2026-12-07 至 12-18 连续 10 个交易日实盘文案
```

## 一键安装（同时支持 Codex 和 Antigravity）

```bash
git clone https://github.com/MaggicMuLing/douyin-finance-copywriter.git \
  ~/.agents/skills/douyin-finance-copywriter
bash ~/.agents/skills/douyin-finance-copywriter/install.sh
```

`install.sh` 会自动将本仓库软链到三个标准发现路径（单份源码同步更新，无重复拷贝）：
- `~/.agents/skills/douyin-finance-copywriter`（跨 Agent 标准路径）
- `~/.codex/skills/douyin-finance-copywriter`（**Codex** 全局 Skill 路径）
- `~/.gemini/config/skills/douyin-finance-copywriter`（**Antigravity** 全局 Skill 路径）

## 使用方式（Codex / Antigravity 通用）

### 1. 对话直接触发生成文案
在 Codex 或 Antigravity 中直接说：
- “用 `douyin-finance-copywriter` 生成今天收盘后的抖音财经文案和 MiniMax H3 提示词”
- “用 `douyin-finance-copywriter` 生成最近 5 个交易日的 A 股情绪吐槽脚本，并做合规校验”

### 2. 运行合规自动校验
```bash
python3 scripts/validate_copy.py outputs/2026-12-07_to_2026-12-18_10days.md
```

### 3. 一键调用 MiniMax H3 渲染并封装抖音 9:16 成片
```bash
export MINIMAX_API_KEY="你的MiniMax_API_Key"

# 双段混搭（前7秒 MiniMax-H3 768P + 后8秒 MiniMax-H3-Lite 768P，单次约 ¥5.58）
python3 scripts/render_minimax_h3.py \
  --episode examples/episode_sample.json \
  --mode hybrid \
  --douyin-9x16

# 若在海螺网页端手动生成视频，仅用脚本自动拼接 + 烧录防错字字幕 + 顶部免责条
python3 scripts/render_minimax_h3.py \
  --episode examples/episode_sample.json \
  --post-only clip1.mp4 clip2.mp4 \
  --douyin-9x16
```
