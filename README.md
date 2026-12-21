# Douyin Finance Copywriter Skill (`douyin-finance-copywriter`)

一套面向 **个人起号** 的抖音财经情绪短剧文案与 **MiniMax H3** 提示词生成 Skill。  
核心定位：**无资质不做荐股大师，做替股民骂醒自己的「复古影视反差嘴替」**——结合每日真实 A 股盘面，批量产出 15 秒高完播、强共鸣、合规防限流的短视频脚本与音画同出提示词。

## 目录结构

```text
douyin-finance-copywriter/
├── SKILL.md                                    # Agent Skill 核心指令（YAML frontmatter）
├── README.md                                   # 仓库说明与使用方式
├── references/
│   ├── compliance-guide.md                     # 抖音财经无资质合规红线与安全替代动作库
│   ├── hook-library.md                         # A 股典型盘面 → 股民痛点映射与谐音金句公式
│   └── minimax-h3-prompt-spec.md               # MiniMax H3 音画同出与防越轴分镜规范
└── outputs/
    └── 2026-12-07_to_2026-12-18_10days.md      # 示例：2026年12月7日-18日连续10个交易日完整文案
```

## 安装与使用

### Antigravity / Codex / 通用 Agent Skills
将本仓库克隆到全局或项目 skills 目录即可自动发现：

```bash
git clone https://github.com/<your-username>/douyin-finance-copywriter.git \
  ~/.agents/skills/douyin-finance-copywriter
```

### 常用触发口令示例
- “用 `douyin-finance-copywriter` 生成今天收盘后的抖音财经反差文案和 MiniMax H3 提示词”
- “用 `douyin-finance-copywriter` 生成最近 10 个交易日的 A 股情绪吐槽脚本”
- “围绕‘追高炸板’写一条 15 秒民国书房财经文案”

## 配套成本参考（MiniMax H3）
- **单段 15 秒直出**：`MiniMax-H3-Lite` 768P 约 ¥3.9 / 次（480P 草稿约 ¥2.4 / 次）
- **双段混搭（最稳）**：前 7 秒 `MiniMax-H3` 768P（¥3.5）+ 后 8 秒 `MiniMax-H3-Lite` 768P（¥2.08）= 约 ¥5.58 / 次
- 前 5 张参考图免费，可长期复用固定男主、女主与场景图打造账号 IP。
