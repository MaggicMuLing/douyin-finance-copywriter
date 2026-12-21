#!/usr/bin/env python3
"""
抖音财经无资质文案合规与结构校验器（Codex / Antigravity 通用）

用法：
  python3 scripts/validate_copy.py outputs/2026-12-07_to_2026-12-18_10days.md
  python3 scripts/validate_copy.py examples/episode_sample.json
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

BANNED_PATTERNS = [
    (r"(?:^|[^0-9])(600|601|603|605|688|000|001|002|003|300|301)\d{3}(?:$|[^0-9])", "疑似包含具体 A 股股票代码"),
    (r"稳赚不赔|保证盈利|必涨停|明天必涨|绝对翻倍|躺赢暴富", "包含绝对化收益/预测违禁词"),
    (r"加微信|进群领牛股|扫码进群|私信领代码|带单群", "包含违规私域导流/荐股词"),
    (r"扇耳光|抽耳光|连扇巴掌", "包含高频肢体暴力动作词，建议替换为拍桌/撕账单/掀文件以防平台限流"),
]

REQUIRED_HINTS = [
    ("风险提示", "缺少合规免责声明（风险提示）"),
    ("不用于投资建议", "免责声明中缺少“不用于投资建议”"),
]


def validate_file(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    errors = []
    warnings = []

    for pattern, msg in BANNED_PATTERNS:
        matches = re.findall(pattern, text)
        if matches:
            if "暴力" in msg:
                warnings.append(f"[WARN] {msg}: 命中 {len(matches)} 处")
            else:
                errors.append(f"[FAIL] {msg}: 命中 {matches[:3]}")

    for token, msg in REQUIRED_HINTS:
        if token not in text:
            errors.append(f"[FAIL] {msg}")

    if "不越轴" not in text and "左侧" not in text:
        warnings.append("[WARN] 未检测到固定人物站位（男左女右/不越轴）约束，建议补充以防视频越轴")

    print(f"=== 校验文件: {path} ===")
    for w in warnings:
        print(w)
    for e in errors:
        print(e)

    if not errors:
        print("[PASS] 合规基础校验通过！")
        return 0
    return 1


def main() -> int:
    if len(sys.argv) < 2:
        print("用法: python3 scripts/validate_copy.py <markdown_or_json_path> [...]")
        return 2
    code = 0
    for arg in sys.argv[1:]:
        code |= validate_file(Path(arg))
    return code


if __name__ == "__main__":
    sys.exit(main())
