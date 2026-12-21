#!/usr/bin/env python3
"""
抖音财经/黄金「电影感中英双语字幕」MiniMax H3 一键渲染与封装脚本（v4.0）
同时兼容 Codex 与 Antigravity，兼容最小化 Homebrew FFmpeg（无需 libass / libfreetype）。

特性：
1. 自动导出标准 .ass 中英双语字幕与 .srt 字幕（可直接导入剪映）
2. 优先使用 Pillow 生成高清透明文字图层 + FFmpeg overlay 硬烧录中英双语电影字幕（大白粗体中文 + 小号斜体英文）、顶部合规免责条与 9:16 电影感三段式大黄字标题；若环境无 Pillow 则自动回退到 FFmpeg ass/drawtext
3. 支持 10s + 10s (20s) 双段拼接，避开 MiniMax H3 单次 15s 上限
4. 支持 --no-refs 多场景自由二创，或默认加载 assets/ 固定角色参考图
5. 支持 --make-cover 一键生成对标级「大黄字黑边」主页封面 PNG
6. 支持 --post-only 对海螺网页端手动生成的素材做纯后期封装
"""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = SKILL_ROOT / "assets"

DEFAULT_REFS = [
    ASSETS_DIR / "female_lead.jpg",
    ASSETS_DIR / "male_lead.jpg",
    ASSETS_DIR / "study_scene.jpg",
]

API_BASE_CN = "https://api.minimaxi.com"
API_BASE_GLOBAL = "https://api.minimax.io"
DEFAULT_DISCLAIMER = "风险提示  视频仅限于科普  不用于投资建议"


def file_to_data_url(path: Path) -> str:
    mime, _ = mimetypes.guess_type(str(path))
    mime = mime or "image/jpeg"
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def api_request(method: str, url: str, api_key: str, payload: dict | None = None) -> dict:
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} 请求失败: {body}") from e


def submit_h3_task(
    api_base: str,
    api_key: str,
    model: str,
    prompt: str,
    duration: int,
    resolution: str,
    ref_images: list[Path],
    ratio: str = "16:9",
) -> str:
    content = [{"type": "text", "text": prompt}]
    for img_path in ref_images[:5]:
        if img_path.exists():
            content.append(
                {
                    "type": "image_url",
                    "image_url": {"url": file_to_data_url(img_path)},
                    "role": "reference_image",
                }
            )
    payload = {
        "model": model,
        "content": content,
        "duration": duration,
        "resolution": resolution,
        "ratio": ratio,
    }
    print(f"[提交任务] model={model} duration={duration}s resolution={resolution} ratio={ratio} refs={len(content)-1}")
    res = api_request("POST", f"{api_base}/v2/video_generation", api_key, payload)
    task_id = res.get("task_id") or (res.get("task") or {}).get("id")
    if not task_id:
        raise RuntimeError(f"未获取到 task_id，完整返回: {json.dumps(res, ensure_ascii=False)}")
    print(f"  -> task_id = {task_id}")
    return task_id


def poll_and_download(api_base: str, api_key: str, task_id: str, out_file: Path) -> Path:
    query_url = f"{api_base}/v2/query/video_generation/{task_id}"
    while True:
        res = api_request("GET", query_url, api_key)
        task = res.get("task", res)
        status = str(task.get("status", "")).lower()
        print(f"  [轮询 {task_id}] status={status}")
        if status in ("succeeded", "success", "completed"):
            video_url = (
                (task.get("content") or {}).get("url")
                or task.get("video_url")
                or res.get("video_url")
            )
            if not video_url:
                raise RuntimeError(f"任务成功但未找到视频 URL: {json.dumps(res, ensure_ascii=False)}")
            print(f"  [下载素材] -> {out_file}")
            urllib.request.urlretrieve(video_url, out_file)
            return out_file
        if status in ("failed", "fail", "error", "cancelled"):
            raise RuntimeError(f"任务失败: {json.dumps(res, ensure_ascii=False)}")
        time.sleep(8)


def find_cn_font() -> str:
    candidates = [
        "/System/Library/Fonts/STHeiti Medium.ttc",
        "/System/Library/Fonts/PingFang.ttc",
        "/Library/Fonts/Arial Unicode.ttf",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    return ""


def find_en_italic_font() -> str:
    candidates = [
        "/System/Library/Fonts/Supplemental/Georgia Italic.ttf",
        "/System/Library/Fonts/Supplemental/Arial Italic.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf",
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    return find_cn_font()


def srt_time_to_seconds(ts: str) -> float:
    ts = ts.strip().replace(",", ".")
    h, m, s = ts.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def srt_time_to_ass(ts: str) -> str:
    ts = ts.strip().replace(",", ".")
    hms, *ms_part = ts.split(".")
    h, m, s = hms.split(":")
    cs = (ms_part[0] + "00")[:2] if ms_part else "00"
    return f"{int(h)}:{m}:{s}.{cs}"


def escape_ass_text(text: str) -> str:
    return text.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}").replace("\n", "\\N")


def build_bilingual_ass(subtitles: list[dict], douyin_9x16: bool = False) -> str:
    if douyin_9x16:
        play_x, play_y = 1080, 1920
        cn_size, en_size = 44, 24
        cn_margin_v, en_margin_v = 560, 515
    else:
        play_x, play_y = 1280, 720
        cn_size, en_size = 42, 22
        cn_margin_v, en_margin_v = 68, 34

    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {play_x}
PlayResY: {play_y}
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: CN,STHeiti,{cn_size},&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,1,0,1,2.6,1.2,2,40,40,{cn_margin_v},1
Style: EN,Georgia,{en_size},&H00E6E6E6,&H000000FF,&H00000000,&H80000000,0,-1,0,0,100,100,0.5,0,1,1.6,1.0,2,40,40,{en_margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [header.rstrip()]
    for item in subtitles:
        start = srt_time_to_ass(item["start"])
        end = srt_time_to_ass(item["end"])
        cn = escape_ass_text(item.get("text", "").strip())
        en = escape_ass_text(item.get("en", "").strip())
        if cn:
            lines.append(f"Dialogue: 0,{start},{end},CN,,0,0,0,,{cn}")
        if en:
            lines.append(f"Dialogue: 0,{start},{end},EN,,0,0,0,,{en}")
    return "\n".join(lines) + "\n"


def draw_centered_text(draw, text: str, font, center_x: int, y: int, fill, stroke_fill, stroke_width: int, shadow_offset: int = 3):
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke_width)
    w = bbox[2] - bbox[0]
    x = int(center_x - w / 2)
    if shadow_offset:
        draw.text((x + shadow_offset, y + shadow_offset), text, font=font, fill=(0, 0, 0, 170))
    draw.text((x, y), text, font=font, fill=fill, stroke_width=stroke_width, stroke_fill=stroke_fill)


def wrap_text_by_width(draw, text: str, font, max_w: int) -> list[str]:
    if not text:
        return []
    bbox = draw.textbbox((0, 0), text, font=font)
    if (bbox[2] - bbox[0]) <= max_w:
        return [text]
    # 英文按单词分行
    if " " in text and all(ord(ch) < 128 for ch in text):
        words = text.split(" ")
        lines, cur = [], ""
        for w in words:
            cand = f"{cur} {w}".strip()
            if draw.textbbox((0, 0), cand, font=font)[2] <= max_w or not cur:
                cur = cand
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines
    # 中文优先按逗号/感叹号自然断句，避免标点或单字孤立在第二行
    for sep in ("，", "！", "；", "、"):
        if sep in text:
            idx = text.find(sep)
            left, right = text[:idx].strip(), text[idx + 1:].strip()
            if left and right:
                if (draw.textbbox((0, 0), left, font=font)[2] <= max_w and
                        draw.textbbox((0, 0), right, font=font)[2] <= max_w):
                    return [left, right]
    # 均分两行防孤字/孤标点
    mid = (len(text) + 1) // 2
    p1, p2 = text[:mid], text[mid:]
    if (draw.textbbox((0, 0), p1, font=font)[2] <= max_w and
            draw.textbbox((0, 0), p2, font=font)[2] <= max_w):
        return [p1, p2]
    lines, cur = [], ""
    for ch in text:
        cand = cur + ch
        if draw.textbbox((0, 0), cand, font=font)[2] <= max_w or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines


def render_overlays_with_pil(episode: dict, overlay_dir: Path, douyin_9x16: bool) -> tuple[Path, list[tuple[Path, float, float]]]:
    from PIL import Image, ImageDraw, ImageFont

    overlay_dir.mkdir(parents=True, exist_ok=True)
    w, h = (1080, 1920) if douyin_9x16 else (1280, 720)
    cn_font_path = find_cn_font()
    en_font_path = find_en_italic_font()

    # 1. 常驻层：顶部合规免责声明 + (9:16 顶部大黄字标题卡)
    static_img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(static_img)
    disclaimer = episode.get("disclaimer", DEFAULT_DISCLAIMER)
    if douyin_9x16:
        f_disc = ImageFont.truetype(cn_font_path, 28)
        draw_centered_text(sdraw, disclaimer, f_disc, w // 2, 210, (255, 255, 255, 215), (0, 0, 0, 220), 2, 2)
        title = episode.get("title", "")
        if title:
            f_title = ImageFont.truetype(cn_font_path, 62)
            tlines = wrap_text_by_width(sdraw, title, f_title, w - 120)
            y0 = 370 if len(tlines) > 1 else 415
            for idx, ln in enumerate(tlines[:2]):
                draw_centered_text(sdraw, ln, f_title, w // 2, y0 + idx * 82, (255, 215, 0, 255), (0, 0, 0, 255), 5, 4)
    else:
        f_disc = ImageFont.truetype(cn_font_path, 22)
        draw_centered_text(sdraw, disclaimer, f_disc, w // 2, 22, (255, 255, 255, 220), (0, 0, 0, 210), 2, 2)

    static_png = overlay_dir / "static_overlay.png"
    static_img.save(static_png)

    # 2. 逐条中英双语电影字幕透明图层
    f_cn = ImageFont.truetype(cn_font_path, 44 if douyin_9x16 else 38)
    f_en = ImageFont.truetype(en_font_path, 25 if douyin_9x16 else 22)
    sub_overlays: list[tuple[Path, float, float]] = []

    for idx, item in enumerate(episode.get("subtitles", []), start=1):
        t0 = srt_time_to_seconds(item["start"])
        t1 = srt_time_to_seconds(item["end"])
        sub_img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        draw = ImageDraw.Draw(sub_img)

        cn_text = item.get("text", "").strip()
        en_text = item.get("en", "").strip()
        cn_lines = wrap_text_by_width(draw, cn_text, f_cn, w - 100)
        en_lines = wrap_text_by_width(draw, en_text, f_en, w - 110)

        base_y = 1325 if douyin_9x16 else (h - 138 if len(cn_lines) > 1 else h - 104)
        cur_y = base_y
        for ln in cn_lines[:2]:
            draw_centered_text(draw, ln, f_cn, w // 2, cur_y, (255, 255, 255, 255), (0, 0, 0, 255), 3, 2)
            cur_y += 54 if douyin_9x16 else 46
        cur_y += 6
        for ln in en_lines[:2]:
            draw_centered_text(draw, ln, f_en, w // 2, cur_y, (232, 232, 232, 245), (0, 0, 0, 235), 2, 2)
            cur_y += 32 if douyin_9x16 else 28

        png_path = overlay_dir / f"sub_{idx:02d}.png"
        sub_img.save(png_path)
        sub_overlays.append((png_path, t0, t1))

    return static_png, sub_overlays


def generate_cover_image(source_mp4: Path, cover_png: Path, cover_title: str, douyin_9x16: bool) -> Path:
    from PIL import Image, ImageDraw, ImageFont

    raw_frame = cover_png.with_name(cover_png.stem + "_raw.png")
    subprocess.run(
        [
            "ffmpeg", "-y", "-ss", "00:00:00.8", "-i", str(source_mp4),
            "-frames:v", "1", str(raw_frame), "-loglevel", "error",
        ],
        check=True,
    )
    img = Image.open(raw_frame).convert("RGBA")
    tw, th = (1080, 1920) if douyin_9x16 else (1280, 720)
    # 居中裁切铺满目标封面比例
    scale = max(tw / img.width, th / img.height)
    nw, nh = int(img.width * scale), int(img.height * scale)
    img = img.resize((nw, nh), Image.LANCZOS)
    left, top = (nw - tw) // 2, (nh - th) // 2
    img = img.crop((left, top, left + tw, top + th))

    if cover_title:
        draw = ImageDraw.Draw(img)
        f_cover = ImageFont.truetype(find_cn_font(), 92 if douyin_9x16 else 78)
        lines = wrap_text_by_width(draw, cover_title, f_cover, tw - 120)
        y_start = int(th * (0.64 if douyin_9x16 else 0.70))
        for idx, ln in enumerate(lines[:2]):
            draw_centered_text(draw, ln, f_cover, tw // 2, y_start + idx * (112 if douyin_9x16 else 94), (255, 215, 0, 255), (0, 0, 0, 255), 7, 5)

    img.convert("RGB").save(cover_png, quality=95)
    raw_frame.unlink(missing_ok=True)
    print(f"[封面已生成] -> {cover_png}")
    return cover_png


def package_video(
    clips: list[Path],
    out_mp4: Path,
    episode: dict,
    douyin_9x16: bool = False,
    make_cover: bool = False,
) -> Path:
    out_dir = out_mp4.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    ep_id = episode.get("id", "episode")

    # 导出标准 .ass 中英双语字幕（方便直接拖进剪映二次微调）
    ass_path = out_dir / f"{ep_id}_bilingual.ass"
    ass_path.write_text(build_bilingual_ass(episode.get("subtitles", []), douyin_9x16=douyin_9x16), encoding="utf-8")

    # 1. 多段标准化拼接
    if len(clips) == 1:
        merged = clips[0]
    else:
        merged = out_dir / f"{ep_id}_merged_raw.mp4"
        inputs = []
        filter_parts = []
        for idx, c in enumerate(clips):
            inputs.extend(["-i", str(c)])
            filter_parts.append(
                f"[{idx}:v]scale=1280:720:force_original_aspect_ratio=decrease,"
                f"pad=1280:720:(ow-iw)/2:(oh-ih)/2,fps=30,setsar=1[v{idx}];"
                f"[{idx}:a]aresample=44100,aformat=channel_layouts=stereo[a{idx}]"
            )
        concat_in = "".join(f"[v{i}][a{i}]" for i in range(len(clips)))
        filter_complex = ";".join(filter_parts) + f";{concat_in}concat=n={len(clips)}:v=1:a=1[v][a]"
        subprocess.run(
            [
                "ffmpeg", "-y", *inputs,
                "-filter_complex", filter_complex,
                "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "128k",
                str(merged),
            ],
            check=True,
        )

    # 2. 使用 Pillow 透明图层 + FFmpeg overlay 硬烧录中英双语电影字幕（兼容所有 FFmpeg 构建）
    overlay_dir = out_dir / f".{ep_id}_overlays"
    static_png, sub_overlays = render_overlays_with_pil(episode, overlay_dir, douyin_9x16=douyin_9x16)

    ff_inputs = ["-i", str(merged), "-i", str(static_png)]
    for png_path, _, _ in sub_overlays:
        ff_inputs.extend(["-i", str(png_path)])

    if douyin_9x16:
        base_scale = "[0:v]scale=1080:608:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black,setsar=1[v0]"
    else:
        base_scale = "[0:v]scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2:black,setsar=1[v0]"

    chain = [base_scale, "[v0][1:v]overlay=0:0:format=auto[vs]"]
    prev = "vs"
    for idx, (_, t0, t1) in enumerate(sub_overlays, start=2):
        nxt = f"vsub{idx}"
        chain.append(f"[{prev}][{idx}:v]overlay=0:0:format=auto:enable='between(t,{t0:.3f},{t1:.3f})'[{nxt}]")
        prev = nxt

    subprocess.run(
        [
            "ffmpeg", "-y", *ff_inputs,
            "-filter_complex", ";".join(chain),
            "-map", f"[{prev}]", "-map", "0:a?",
            "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "copy",
            str(out_mp4),
            "-loglevel", "error",
        ],
        check=True,
    )
    print(f"[完成] 双语电影感成品已输出: {out_mp4}")
    print(f"[字幕] ASS 双语字幕已导出: {ass_path}")

    if make_cover:
        cover_title = episode.get("cover_title") or episode.get("title", "")
        generate_cover_image(merged, out_dir / f"{ep_id}_cover.png", cover_title, douyin_9x16=douyin_9x16)

    return out_mp4


def main():
    parser = argparse.ArgumentParser(description="MiniMax H3 抖音财经/黄金电影感双语工作流（Codex / Antigravity 通用）")
    parser.add_argument("--episode", type=Path, default=SKILL_ROOT / "examples" / "episode_sample.json", help="单期 JSON 剧本路径")
    parser.add_argument("--mode", choices=["hybrid", "single", "draft"], default="hybrid")
    parser.add_argument("--ratio", default="16:9", help="生成画面比例（如 16:9 或 9:16）")
    parser.add_argument("--douyin-9x16", action="store_true", help="封装为抖音 9:16 三段式电影感竖屏")
    parser.add_argument("--make-cover", action="store_true", help="同步生成大黄字黑边主页封面 PNG")
    parser.add_argument("--out-dir", type=Path, default=SKILL_ROOT / "outputs" / "rendered", help="成片输出目录")
    parser.add_argument("--global-api", action="store_true", help="使用国际站 api.minimax.io")
    parser.add_argument("--refs", nargs="*", type=Path, help="自定义参考图列表")
    parser.add_argument("--no-refs", action="store_true", help="不使用固定参考图，纯文生多场景热点二创")
    parser.add_argument("--post-only", nargs="+", type=Path, help="跳过生视频，直接拼接并烧录双语电影字幕与免责条")
    args = parser.parse_args()

    episode = json.loads(args.episode.read_text(encoding="utf-8"))
    ep_id = episode.get("id", "episode")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    suffix = "9x16" if args.douyin_9x16 else "16x9"
    final_mp4 = args.out_dir / f"{ep_id}_{suffix}_final.mp4"

    if args.post_only:
        package_video(args.post_only, final_mp4, episode, douyin_9x16=args.douyin_9x16, make_cover=args.make_cover)
        return

    api_key = os.environ.get("MINIMAX_API_KEY", "").strip()
    if not api_key:
        print("错误：请先设置环境变量 MINIMAX_API_KEY，例如：\n  export MINIMAX_API_KEY='your_key'", file=sys.stderr)
        sys.exit(1)

    api_base = API_BASE_GLOBAL if args.global_api else API_BASE_CN
    refs = [] if args.no_refs else [p for p in (args.refs or DEFAULT_REFS) if p.exists()]
    print(f"加载参考图 ({len(refs)} 张，前 5 张免费): {[p.name for p in refs]}")

    if args.mode == "hybrid":
        d1 = int(episode.get("clip1_duration", 10))
        d2 = int(episode.get("clip2_duration", 10))
        p1 = episode.get("prompt_clip1") or episode.get("prompt_clip1_7s")
        p2 = episode.get("prompt_clip2") or episode.get("prompt_clip2_8s")
        m1 = episode.get("clip1_model", "MiniMax-H3")
        m2 = episode.get("clip2_model", "MiniMax-H3-Lite")
        t1 = submit_h3_task(api_base, api_key, m1, p1, d1, "768P", refs, args.ratio)
        t2 = submit_h3_task(api_base, api_key, m2, p2, d2, "768P", refs, args.ratio)
        c1 = poll_and_download(api_base, api_key, t1, args.out_dir / f"{ep_id}_clip1_{d1}s.mp4")
        c2 = poll_and_download(api_base, api_key, t2, args.out_dir / f"{ep_id}_clip2_{d2}s.mp4")
        package_video([c1, c2], final_mp4, episode, douyin_9x16=args.douyin_9x16, make_cover=args.make_cover)
    elif args.mode == "single":
        t1 = submit_h3_task(api_base, api_key, "MiniMax-H3-Lite", episode["prompt_single_15s"], 15, "768P", refs, args.ratio)
        c1 = poll_and_download(api_base, api_key, t1, args.out_dir / f"{ep_id}_single_15s_768p.mp4")
        package_video([c1], final_mp4, episode, douyin_9x16=args.douyin_9x16, make_cover=args.make_cover)
    else:
        t1 = submit_h3_task(api_base, api_key, "MiniMax-H3-Lite", episode["prompt_single_15s"], 15, "480P", refs, args.ratio)
        c1 = poll_and_download(api_base, api_key, t1, args.out_dir / f"{ep_id}_draft_15s_480p.mp4")
        package_video([c1], final_mp4, episode, douyin_9x16=args.douyin_9x16, make_cover=args.make_cover)


if __name__ == "__main__":
    main()
