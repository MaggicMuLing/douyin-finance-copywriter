#!/usr/bin/env python3
"""
抖音财经反差短视频 · 跨 Agent 通用 MiniMax H3 渲染与后期包装脚本（零第三方依赖）
同时兼容 Codex 与 Antigravity 直接调用。

用法示例：
  # 1. 使用 JSON 剧本 + 双段混搭模式（前7秒 H3 768P + 后8秒 Lite 768P，约 ¥5.58）
  export MINIMAX_API_KEY="你的MiniMax_API_Key"
  python3 scripts/render_minimax_h3.py --episode examples/episode_sample.json --mode hybrid

  # 2. 输出抖音 9:16 电影感三段式竖屏（上大标题卡 + 中16:9画面 + 下精准字幕 + 顶免责条）
  python3 scripts/render_minimax_h3.py --episode examples/episode_sample.json --mode hybrid --douyin-9x16

  # 3. 网页端手动画好素材，只做自动拼接 + 字幕 + 免责条包装
  python3 scripts/render_minimax_h3.py --episode examples/episode_sample.json --post-only clip1.mp4 clip2.mp4 --douyin-9x16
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


def build_srt(subtitles: list[dict]) -> str:
    blocks = []
    for idx, item in enumerate(subtitles, start=1):
        blocks.append(f"{idx}\n{item['start']} --> {item['end']}\n{item['text']}\n")
    return "\n".join(blocks).strip() + "\n"


def escape_drawtext(text: str) -> str:
    return text.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def package_video(
    clips: list[Path],
    out_mp4: Path,
    episode: dict,
    douyin_9x16: bool = False,
) -> Path:
    out_dir = out_mp4.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    srt_path = out_dir / f"{episode.get('id', 'episode')}.srt"
    srt_path.write_text(build_srt(episode.get("subtitles", [])), encoding="utf-8")

    # 1. 多段标准化拼接
    if len(clips) == 1:
        merged = clips[0]
    else:
        merged = out_dir / f"{episode.get('id', 'episode')}_merged_raw.mp4"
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

    # 2. 字幕 + 合规条 + 可选抖音 9:16 电影感三段式竖屏
    font_path = find_cn_font()
    srt_escaped = str(srt_path).replace("\\", "/").replace(":", "\\:")
    disclaimer = escape_drawtext(episode.get("disclaimer", DEFAULT_DISCLAIMER))
    title = escape_drawtext(episode.get("title", ""))

    vf_chain = []
    if douyin_9x16:
        # 1080x1920 黑底画布，中间嵌入 1080x608 16:9 电影感画面
        vf_chain.append(
            "scale=1080:608:force_original_aspect_ratio=decrease,"
            "pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black,setsar=1"
        )
        if font_path:
            f_esc = font_path.replace(":", "\\:")
            if title:
                vf_chain.append(
                    f"drawtext=fontfile='{f_esc}':text='{title}':"
                    f"fontcolor=#FFD700:fontsize=56:borderw=4:bordercolor=black:"
                    f"x=(w-text_w)/2:y=420"
                )
            vf_chain.append(
                f"drawtext=fontfile='{f_esc}':text='{disclaimer}':"
                f"fontcolor=white@0.8:fontsize=28:borderw=2:bordercolor=black@0.8:"
                f"x=(w-text_w)/2:y=220"
            )
        vf_chain.append(
            f"subtitles='{srt_escaped}':force_style='FontName=STHeiti,FontSize=20,"
            f"PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,MarginV=75'"
        )
    else:
        vf_chain.append(
            f"subtitles='{srt_escaped}':force_style='FontName=STHeiti,FontSize=20,"
            f"PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=1,MarginV=24'"
        )
        if font_path:
            f_esc = font_path.replace(":", "\\:")
            vf_chain.append(
                f"drawtext=fontfile='{f_esc}':text='{disclaimer}':"
                f"fontcolor=white@0.85:fontsize=20:borderw=2:bordercolor=black@0.7:"
                f"x=(w-text_w)/2:y=22"
            )

    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(merged),
            "-vf", ",".join(vf_chain),
            "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "copy",
            str(out_mp4),
        ],
        check=True,
    )
    print(f"\n[完成] 成品已输出: {out_mp4}")
    return out_mp4


def main():
    parser = argparse.ArgumentParser(description="MiniMax H3 抖音财经反差短视频工作流（Codex / Antigravity 通用）")
    parser.add_argument("--episode", type=Path, default=SKILL_ROOT / "examples" / "episode_sample.json", help="单期 JSON 剧本路径")
    parser.add_argument("--mode", choices=["hybrid", "single", "draft"], default="hybrid")
    parser.add_argument("--ratio", default="16:9", help="生成画面比例（如 16:9 或 9:16）")
    parser.add_argument("--douyin-9x16", action="store_true", help="将 16:9 画面封装为抖音 9:16 三段式电影感竖屏")
    parser.add_argument("--out-dir", type=Path, default=SKILL_ROOT / "outputs" / "rendered", help="成片输出目录")
    parser.add_argument("--global-api", action="store_true", help="使用国际站 api.minimax.io")
    parser.add_argument("--refs", nargs="*", type=Path, help="自定义参考图列表（默认使用 assets/ 下的 3 张免费定妆图）")
    parser.add_argument("--no-refs", action="store_true", help="不使用固定参考图，纯文生多场景热点二创（推荐用于多场景轮换）")
    parser.add_argument("--post-only", nargs="+", type=Path, help="跳过生视频，直接拼接并加字幕/免责条")
    args = parser.parse_args()

    episode = json.loads(args.episode.read_text(encoding="utf-8"))
    ep_id = episode.get("id", "episode")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    suffix = "9x16" if args.douyin_9x16 else "16x9"
    final_mp4 = args.out_dir / f"{ep_id}_{suffix}_final.mp4"

    if args.post_only:
        package_video(args.post_only, final_mp4, episode, douyin_9x16=args.douyin_9x16)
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
        d2 = int(episode.get("clip2_duration", 9))
        p1 = episode.get("prompt_clip1") or episode.get("prompt_clip1_7s")
        p2 = episode.get("prompt_clip2") or episode.get("prompt_clip2_8s")
        m1 = episode.get("clip1_model", "MiniMax-H3")
        m2 = episode.get("clip2_model", "MiniMax-H3-Lite")
        t1 = submit_h3_task(api_base, api_key, m1, p1, d1, "768P", refs, args.ratio)
        t2 = submit_h3_task(api_base, api_key, m2, p2, d2, "768P", refs, args.ratio)
        c1 = poll_and_download(api_base, api_key, t1, args.out_dir / f"{ep_id}_clip1_{d1}s.mp4")
        c2 = poll_and_download(api_base, api_key, t2, args.out_dir / f"{ep_id}_clip2_{d2}s.mp4")
        package_video([c1, c2], final_mp4, episode, douyin_9x16=args.douyin_9x16)
    elif args.mode == "single":
        t1 = submit_h3_task(api_base, api_key, "MiniMax-H3-Lite", episode["prompt_single_15s"], 15, "768P", refs, args.ratio)
        c1 = poll_and_download(api_base, api_key, t1, args.out_dir / f"{ep_id}_single_15s_768p.mp4")
        package_video([c1], final_mp4, episode, douyin_9x16=args.douyin_9x16)
    else:
        t1 = submit_h3_task(api_base, api_key, "MiniMax-H3-Lite", episode["prompt_single_15s"], 15, "480P", refs, args.ratio)
        c1 = poll_and_download(api_base, api_key, t1, args.out_dir / f"{ep_id}_draft_15s_480p.mp4")
        package_video([c1], final_mp4, episode, douyin_9x16=args.douyin_9x16)


if __name__ == "__main__":
    main()
