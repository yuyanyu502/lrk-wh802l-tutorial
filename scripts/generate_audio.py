#!/usr/bin/env python3
"""
LRK-WH802L 沥青无核密度仪 —— 本地 MP3 教学配音一键生成脚本
运行环境：Windows / macOS / Linux (Python 3.8+)
安装依赖：pip install edge-tts
使用方法：python scripts/generate_audio.py
"""
import argparse
import asyncio
import json
import os
import sys
from pathlib import Path

try:
    import edge_tts
except ImportError:
    print("[错误] 未安装 edge-tts，请先运行：pip install edge-tts")
    sys.exit(1)

ROOT_DIR = Path(__file__).resolve().parent.parent
SCRIPT_JSON = ROOT_DIR / "scripts" / "audio_script.json"
AUDIO_DIR = ROOT_DIR / "audio"

# 推荐中文神经网络音色：
#   zh-CN-YunxiNeural    (沉稳清晰男声，适合工科实验教学，默认)
#   zh-CN-XiaoxiaoNeural (自然柔和女声)
#   zh-CN-YunjianNeural  (播音腔男声)
DEFAULT_VOICE = "zh-CN-YunxiNeural"
DEFAULT_RATE = "-12%"   # 平缓适中，避免语速过快


async def synth_one(item: dict, voice: str, rate: str, force: bool) -> None:
    out_path = AUDIO_DIR / f"{item['id']}.mp3"
    if out_path.exists() and not force and out_path.stat().st_size > 1024:
        print(f"  [跳过] {out_path.name} 已存在 ({out_path.stat().st_size // 1024} KB)")
        return

    for attempt in range(1, 4):
        try:
            communicate = edge_tts.Communicate(text=item["text"], voice=voice, rate=rate)
            await communicate.save(str(out_path))
            size_kb = out_path.stat().st_size / 1024
            print(f"  [完成] {out_path.name}  ({size_kb:.1f} KB) - {item['title']}")
            return
        except Exception as exc:
            print(f"  [重试 {attempt}/3] {item['id']} 失败: {exc}")
            await asyncio.sleep(1.5)
    raise RuntimeError(f"生成 {item['id']}.mp3 失败，请检查网络连接。")


async def main() -> None:
    parser = argparse.ArgumentParser(description="生成 LRK-WH802L 教学配音 MP3 文件")
    parser.add_argument("--voice", default=DEFAULT_VOICE, help=f"Edge-TTS 音色 (默认 {DEFAULT_VOICE})")
    parser.add_argument("--rate", default=DEFAULT_RATE, help=f"语速调整 (默认 {DEFAULT_RATE})")
    parser.add_argument("--force", action="store_true", help="强制重新生成所有 MP3")
    args = parser.parse_args()

    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    items = json.loads(SCRIPT_JSON.read_text(encoding="utf-8"))

    print(f"开始生成 {len(items)} 条教学配音 | 音色: {args.voice} | 语速: {args.rate}")
    print(f"输出目录: {AUDIO_DIR}\n")

    for item in items:
        await synth_one(item, args.voice, args.rate, args.force)

    total_kb = sum(p.stat().st_size for p in AUDIO_DIR.glob("*.mp3")) / 1024
    print(f"\n全部完成！共 {len(items)} 个 MP3，总计 {total_kb:.1f} KB。")
    print("现在可直接将项目推送至 GitHub 并部署到 EdgeOne Pages / GitHub Pages。")


if __name__ == "__main__":
    asyncio.run(main())
