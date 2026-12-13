#!/usr/bin/env python3
"""
生成可打印塑封的 LRK-WH802L 仪器箱扫码贴纸 (PNG)
安装依赖：pip install qrcode[pil] pillow
使用方法：python scripts/make_qr_poster.py "https://your-domain.com/"
"""
import sys
from pathlib import Path
from urllib.parse import urlsplit

try:
    import qrcode
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("[错误] 请先安装依赖：pip install qrcode[pil] pillow")
    sys.exit(1)


def load_cn_font(size: int):
    candidates = [
        "C:/Windows/Fonts/msyhbd.ttc",
        "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/simhei.ttf",
        "/System/Library/Fonts/PingFang.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def generate_poster(url: str, out_file: str = "LRK-WH802L_扫码贴纸.png") -> None:
    parsed = urlsplit(url)
    if parsed.scheme.lower() != "https" or not parsed.hostname or parsed.username or parsed.password or parsed.hostname in {"localhost", "127.0.0.1", "::1"}:
        raise ValueError("请使用已部署、可公开访问的 HTTPS 网址")
    W, H = 900, 1220
    img = Image.new("RGB", (W, H), "#FFFFFF")
    draw = ImageDraw.Draw(img)

    # 顶部深蓝标题栏
    draw.rectangle([0, 0, W, 190], fill="#0F3D6E")
    f_title = load_cn_font(48)
    f_sub = load_cn_font(30)
    f_warn = load_cn_font(34)
    f_body = load_cn_font(28)
    f_small = load_cn_font(22)

    draw.text((W // 2, 72), "LRK-WH802L 沥青无核密度仪", fill="#FFFFFF", font=f_title, anchor="mm")
    draw.text((W // 2, 138), "微信扫码：教学视频 · 真机仿真 · 实操考核 · 操作手册", fill="#DCEBFA", font=f_sub, anchor="mm")

    # 红色安全警示条
    draw.rounded_rectangle([55, 225, W - 55, 315], radius=16, fill="#FFF1F0", outline="#D93025", width=4)
    draw.text((W // 2, 270), "注意：测试开始后绝对不能触摸仪器！", fill="#C5221F", font=f_warn, anchor="mm")

    # 生成高清二维码
    qr = qrcode.QRCode(version=None, error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=1, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    qr_img = qr.make_image(fill_color="#111827", back_color="#FFFFFF").convert("RGB")
    qr_size = (540 // qr_img.width) * qr_img.width
    if qr_size < 1:
        raise ValueError("网址过长，无法生成可打印二维码")
    qr_img = qr_img.resize((qr_size, qr_size), Image.Resampling.NEAREST)

    qr_x = (W - qr_size) // 2
    qr_y = 355 + (540 - qr_size) // 2
    draw.rounded_rectangle([qr_x - 24, qr_y - 24, qr_x + qr_size + 24, qr_y + qr_size + 24],
                           radius=24, fill="#FFFFFF", outline="#CBD5E1", width=4)
    img.paste(qr_img, (qr_x, qr_y))

    # 底部操作提示
    draw.text((W // 2, 965), "请使用【微信扫一扫】打开，打开手机媒体音量", fill="#0F172A", font=f_body, anchor="mm")
    draw.text((W // 2, 1020), "标准依据：《公路路基路面现场测试规程》JTG 3450—2019 (T 0925)", fill="#475569", font=f_small, anchor="mm")
    draw.text((W // 2, 1075), "使用完毕请关闭电源，干布擦净底盘后放回防震箱", fill="#475569", font=f_small, anchor="mm")
    draw.text((W // 2, 1155), url if len(url) <= 72 else url[:69] + "…", fill="#94A3B8", font=f_small, anchor="mm")

    img.save(out_file, dpi=(300, 300))
    print(f"[完成] 贴纸已生成: {out_file} (建议打印塑封贴于仪器箱盖内侧)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('用法: python scripts/make_qr_poster.py "https://你的部署网址/"')
        sys.exit(1)
    generate_poster(sys.argv[1])
