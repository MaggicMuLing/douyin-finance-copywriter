#!/usr/bin/env python3
"""
抖音财经「纯人性电影短剧」合规、禁复盘、禁技术讲课腔、字数时长与双语包装校验器（v5.0）
同时兼容 Codex 与 Antigravity。

校验项：
1. 严禁当日行情复盘词（上证指数/创业板指/收报/万亿/涨跌家数/今日复盘等）
2. 严禁技术指标/看盘教学讲师词（放量滞涨/上影线/分时均价线/5日均线/乖离率/筹码分布/高抛低吸/降息周期等）
3. 严禁股票代码、荐股预测、绝对化收益、违规私域导流
4. 严禁枪械/高频扇耳光等高风控画面动作词（告警提醒替换）
5. 必须包含合规免责声明（风险提示 + 不用于投资建议）与 #AI创作浪潮计划 扶持标签
6. 20–25 秒时长字数核算（每期有效口播 80–115 字）+ JSON 中英双语字幕完整性校验
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

BANNED_HARD = [
    (r"(?:^|[^0-9])(600|601|603|605|688|000|001|002|003|300|301)\d{3}(?:$|[^0-9])", "疑似包含具体 A 股股票代码"),
    (r"稳赚不赔|保证盈利|必涨停|明天必涨|绝对翻倍|躺赢暴富", "包含绝对化收益/预测违禁词"),
    (r"加微信|进群领牛股|扫码进群|私信领代码|带单群", "包含违规私域导流/荐股词"),
    (r"上证指数|创业板指|深证成指|北证50|收报\d+|成交额.*\d+\.\d+万亿|涨跌家数|今日复盘|收盘复盘|早盘翻红.*午盘跳水", "违反「严禁发当日大盘复盘」红线"),
    (r"放量滞涨|长上影线|上影线|避雷针K线|分时均价线|五日均线|5日均线|乖离率|筹码分布|高抛低吸|低位缩量|量价背离|降息周期|美元走强", "包含技术指标/盘面教学讲师词（易产生复盘/教学腔），请改写为纯人性博弈与交易心法"),
]

SOFT_WARNINGS = [
    (r"扇耳光|抽耳光|连扇巴掌|举枪|手枪|枪口", "包含高风控暴力/枪械画面词，建议替换为雨夜强光对峙/拍桌/摔茶杯等安全电影张力动作"),
]

REQUIRED_HINTS = [
    ("风险提示", "缺少合规免责声明（风险提示）"),
    ("不用于投资建议", "免责声明中缺少“不用于投资建议”"),
]

CLICHE_PROPS = ["红木书房", "红木书桌", "金属怀表", "厚账本"]


def count_cn_chars(s: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff0-9A-Za-z]", s))


def check_episode_word_counts_md(text: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    sections = re.split(r"(?=^## 第 \d+ 期)", text, flags=re.M)
    for sec in sections:
        header = re.match(r"^## (第 \d+ 期[^\n]*)", sec)
        if not header:
            continue
        title = header.group(1).strip()
        body_before_prompt = sec.split("MiniMax H3")[0]
        spoken_lines = re.findall(r"）：\s*“([^”]+)”", body_before_prompt)
        if not spoken_lines:
            spoken_lines = re.findall(r"“([^”]+)”", body_before_prompt)
        total_chars = sum(count_cn_chars(line) for line in spoken_lines)
        if total_chars < 75:
            errors.append(f"[FAIL] {title}: 口播仅 {total_chars} 字，撑不满 20–25 秒（要求 80–115 字）")
        elif total_chars > 120:
            warnings.append(f"[WARN] {title}: 口播 {total_chars} 字，可能超过 25 秒偏长（建议 85–112 字）")
        else:
            est = total_chars / 5.0 + 1.5
            print(f"  [OK] {title}: 有效口播 {total_chars} 字（≈ {est:.1f}s）")
    return errors, warnings


def check_episode_json(text: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return ["[FAIL] JSON 格式解析失败"], []
    subs = data.get("subtitles", [])
    total_chars = sum(count_cn_chars(item.get("text", "")) for item in subs)
    missing_en = sum(1 for item in subs if not item.get("en", "").strip())
    if total_chars < 75:
        errors.append(f"[FAIL] JSON 字幕口播仅 {total_chars} 字，撑不满 20–25 秒")
    elif total_chars > 120:
        warnings.append(f"[WARN] JSON 字幕口播 {total_chars} 字，可能偏长")
    else:
        print(f"  [OK] JSON {data.get('id', 'episode')}: 有效口播 {total_chars} 字，双语字幕 {len(subs) - missing_en}/{len(subs)} 条")
    if missing_en > 0:
        warnings.append(f"[WARN] JSON 有 {missing_en} 条字幕缺少英文翻译字段 `en`")
    if "#AI创作浪潮计划" not in " ".join(data.get("hashtags", [])):
        warnings.append("[WARN] JSON `hashtags` 未包含 `#AI创作浪潮计划`")
    return errors, warnings


def validate_file(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    warnings: list[str] = []

    print(f"=== 校验文件: {path} ===")

    for pattern, msg in BANNED_HARD:
        matches = re.findall(pattern, text)
        if matches:
            errors.append(f"[FAIL] {msg}: 命中 {matches[:3]}")

    for pattern, msg in SOFT_WARNINGS:
        matches = re.findall(pattern, text)
        if matches:
            warnings.append(f"[WARN] {msg}: 命中 {len(matches)} 处")

    for token, msg in REQUIRED_HINTS:
        if token not in text:
            errors.append(f"[FAIL] {msg}")

    if path.suffix.lower() == ".json":
        e2, w2 = check_episode_json(text)
        errors.extend(e2)
        warnings.extend(w2)
    else:
        e2, w2 = check_episode_word_counts_md(text)
        errors.extend(e2)
        warnings.extend(w2)
        if text.count("## 第 ") >= 3:
            for prop in CLICHE_PROPS:
                cnt = text.count(prop)
                if cnt >= 3:
                    warnings.append(f"[WARN] 道具/场景 '{prop}' 重复出现 {cnt} 次，建议增加场景多样性")
            if "AI创作浪潮计划" not in text:
                warnings.append("[WARN] 未标注 `#AI创作浪潮计划` 流量扶持标签")
            if "BGM" not in text and "bgm" not in text.lower():
                warnings.append("[WARN] 未标注推荐挂载的抖音热门 BGM")

    for w in warnings:
        print(w)
    for e in errors:
        print(e)

    if not errors:
        print("[PASS] 零复盘、零技术讲课腔、20–25s 双语电影包装校验全部通过！")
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
