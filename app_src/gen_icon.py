# -*- coding: utf-8 -*-
"""生成 APP 图标（熊猫 + 暖色底），输出 PNG 到 res/mipmap-* 各密度目录"""
import os, struct, zlib

BASE = r"C:/Users/Administrator/WorkBuddy/2026-09-25-09-08-46/app_src/app/src/main/res"

def png_bytes(w, h, pixels):
    """pixels: list of rows, each row list of (r,g,b,a)"""
    raw = b""
    for row in pixels:
        raw += b"\x00" + b"".join(bytes(px) for px in row)
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
    hdr = struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)  # 8bit RGBA
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", hdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))

def draw(size):
    W = H = size
    bg = (255, 246, 224, 255)      # 暖米黄
    dark = (46, 42, 34, 255)       # 熊猫黑（深灰）
    white = (255, 255, 255, 255)
    eye = (46, 42, 34, 255)
    red = (224, 108, 117, 255)     # 腮红

    px = [[bg for _ in range(W)] for _ in range(H)]
    cx, cy = W / 2.0, H / 2.0
    R = W * 0.30                   # 身体半径
    r_ear = W * 0.115
    r_eye = W * 0.075
    r_pup = W * 0.032

    def put(x, y, col, a=255):
        if 0 <= x < W and 0 <= y < H:
            old = px[y][x]
            if a >= 255:
                px[y][x] = col
            else:
                px[y][x] = tuple(int(old[i] * (1 - a / 255) + col[i] * a / 255) for i in range(3)) + (255,)

    def circle(ox, oy, rad, col):
        for yy in range(int(oy - rad) - 1, int(oy + rad) + 2):
            for xx in range(int(ox - rad) - 1, int(ox + rad) + 2):
                d = ((xx - ox) ** 2 + (yy - oy) ** 2) ** 0.5
                if d <= rad - 0.5:
                    put(xx, yy, col)
                elif d <= rad + 0.5:  # 抗锯齿边缘
                    a = int(255 * (rad + 0.5 - d))
                    put(xx, yy, col, a)

    # 耳朵
    circle(cx - R * 0.72, cy - R * 0.78, r_ear, dark)
    circle(cx + R * 0.72, cy - R * 0.78, r_ear, dark)
    # 脸
    circle(cx, cy, R, white)
    circle(cx, cy, R, white)
    # 眼影（黑眼圈）
    circle(cx - R * 0.38, cy - R * 0.10, r_eye, dark)
    circle(cx + R * 0.38, cy - R * 0.10, r_eye, dark)
    # 瞳孔
    circle(cx - R * 0.38, cy - R * 0.10, r_pup, white)
    circle(cx + R * 0.38, cy - R * 0.10, r_pup, white)
    # 鼻子
    circle(cx, cy + R * 0.22, W * 0.028, dark)
    # 腮红
    circle(cx - R * 0.66, cy + R * 0.30, W * 0.045, red)
    circle(cx + R * 0.66, cy + R * 0.30, W * 0.045, red)
    return png_bytes(W, H, px)

sizes = {"mipmap-mdpi": 48, "mipmap-hdpi": 72, "mipmap-xhdpi": 96,
         "mipmap-xxhdpi": 144, "mipmap-xxxhdpi": 192}
for d, sz in sizes.items():
    out = os.path.join(BASE, d)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "ic_launcher.png"), "wb") as f:
        f.write(draw(sz))
    print("icon:", d, sz)

# 前景图（自适应图标用）
fg = os.path.join(BASE, "drawable")
os.makedirs(fg, exist_ok=True)
with open(os.path.join(fg, "ic_launcher_foreground.png"), "wb") as f:
    f.write(draw(432))
print("foreground: 432")
print("OK")
