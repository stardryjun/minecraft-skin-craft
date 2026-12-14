#!/usr/bin/env python3
"""
Minecraft 64x64 皮肤本地离线 3D 多角度渲染自检脚本（零第三方依赖，纯 Python 标准库）
用法:
    python3 render_skin_preview.py <skin.png> [output_preview.png] [--slim | --wide]
"""

import math
import os
import struct
import sys
import zlib


def read_png(path):
    with open(path, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a valid PNG file: {path}")
    pos = 8
    w = h = color_type = 0
    idat = bytearray()
    plte = trns = None
    while pos < len(data):
        length = struct.unpack("!I", data[pos : pos + 4])[0]
        ctype = data[pos + 4 : pos + 8]
        cdata = data[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            w, h, _, color_type, _, _, _ = struct.unpack("!IIBBBBB", cdata)
        elif ctype == b"PLTE":
            plte = [tuple(cdata[i : i + 3]) for i in range(0, len(cdata), 3)]
        elif ctype == b"tRNS":
            trns = cdata
        elif ctype == b"IDAT":
            idat.extend(cdata)
        elif ctype == b"IEND":
            break

    raw = zlib.decompress(bytes(idat))
    bpp = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[color_type]
    stride = w * bpp
    pixels = [[(0, 0, 0, 0)] * w for _ in range(h)]
    prev = bytearray(stride)
    idx = 0
    for y in range(h):
        ft = raw[idx]
        idx += 1
        row = bytearray(raw[idx : idx + stride])
        idx += stride
        for x in range(stride):
            a = row[x - bpp] if x >= bpp else 0
            b = prev[x]
            c = prev[x - bpp] if x >= bpp else 0
            if ft == 1:
                row[x] = (row[x] + a) & 0xFF
            elif ft == 2:
                row[x] = (row[x] + b) & 0xFF
            elif ft == 3:
                row[x] = (row[x] + ((a + b) >> 1)) & 0xFF
            elif ft == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                row[x] = (row[x] + pr) & 0xFF
        prev = row
        for x in range(w):
            if color_type == 6:
                pixels[y][x] = tuple(row[x * 4 : x * 4 + 4])
            elif color_type == 2:
                pixels[y][x] = (row[x * 3], row[x * 3 + 1], row[x * 3 + 2], 255)
            elif color_type == 3:
                pi = row[x]
                r, g, b_ = plte[pi]
                a_ = trns[pi] if (trns and pi < len(trns)) else 255
                pixels[y][x] = (r, g, b_, a_)
            elif color_type == 0:
                v = row[x]
                pixels[y][x] = (v, v, v, 255)
            elif color_type == 4:
                v, a_ = row[x * 2], row[x * 2 + 1]
                pixels[y][x] = (v, v, v, a_)
    return w, h, pixels


def write_png(path, w, h, buf):
    def chunk(tag, data):
        return (
            struct.pack("!I", len(data))
            + tag
            + data
            + struct.pack("!I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        )

    raw = bytearray()
    for y in range(h):
        raw.append(0)
        row = buf[y]
        for r, g, b in row:
            raw.extend((r, g, b, 255))
    ihdr = struct.pack("!IIBBBBB", w, h, 8, 6, 0, 0, 0)
    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(bytes(raw), 6))
        + chunk(b"IEND", b"")
    )
    with open(path, "wb") as f:
        f.write(png)


def detect_slim(px):
    for y in range(20, 32):
        for x in range(54, 56):
            if px[y][x][3] > 0:
                return False
    return True


def build_box_faces(center, size, uv_origin, tex_size, inflate=0.0):
    """
    构建一个 Minecraft 3D 方块部件的 6 个面。
    center: (cx, cy, cz), Y 向上，角色面朝 +Z
    size: (sx, sy, sz) 几何尺寸
    tex_size: (tw, th, td) UV 贴图尺寸
    """
    cx, cy, cz = center
    hx, hy, hz = size[0] / 2.0 + inflate, size[1] / 2.0 + inflate, size[2] / 2.0 + inflate
    u, v = uv_origin
    tw, th, td = tex_size

    x0, x1 = cx - hx, cx + hx
    y0, y1 = cy - hy, cy + hy
    z0, z1 = cz - hz, cz + hz

    # 每个面定义: (p00, p10, p01, p11, u0, v0, uw, vh, shade)
    # p00=左上, p10=右上, p01=左下, p11=右下 (从面外侧看)
    faces = [
        # Front (+Z)
        ((x0, y1, z1), (x1, y1, z1), (x0, y0, z1), (x1, y0, z1), u + td, v + td, tw, th, 1.00),
        # Back (-Z)
        ((x1, y1, z0), (x0, y1, z0), (x1, y0, z0), (x0, y0, z0), u + td + tw + td, v + td, tw, th, 0.90),
        # Right (-X, 角色右侧)
        ((x0, y1, z0), (x0, y1, z1), (x0, y0, z0), (x0, y0, z1), u, v + td, td, th, 0.94),
        # Left (+X, 角色左侧)
        ((x1, y1, z1), (x1, y1, z0), (x1, y0, z1), (x1, y0, z0), u + td + tw, v + td, td, th, 0.92),
        # Top (+Y)
        ((x0, y1, z0), (x1, y1, z0), (x0, y1, z1), (x1, y1, z1), u + td, v, tw, td, 1.04),
        # Bottom (-Y)
        ((x0, y0, z1), (x1, y0, z1), (x0, y0, z0), (x1, y0, z0), u + td + tw, v, tw, td, 0.80),
    ]
    return faces


def build_character(slim=True, include_overlay=True):
    arm_w = 3 if slim else 4
    arm_cx = 4.0 + arm_w / 2.0

    base_parts = [
        # Head
        ((0.0, 28.0, 0.0), (8, 8, 8), (0, 0), (8, 8, 8), 0.0),
        # Body
        ((0.0, 18.0, 0.0), (8, 12, 4), (16, 16), (8, 12, 4), 0.0),
        # Right Arm (-X)
        ((-arm_cx, 18.0, 0.0), (arm_w, 12, 4), (40, 16), (arm_w, 12, 4), 0.0),
        # Left Arm (+X)
        ((arm_cx, 18.0, 0.0), (arm_w, 12, 4), (32, 48), (arm_w, 12, 4), 0.0),
        # Right Leg (-X)
        ((-2.0, 6.0, 0.0), (4, 12, 4), (0, 16), (4, 12, 4), 0.0),
        # Left Leg (+X)
        ((2.0, 6.0, 0.0), (4, 12, 4), (16, 48), (4, 12, 4), 0.0),
    ]

    overlay_parts = [
        # Hat
        ((0.0, 28.0, 0.0), (8, 8, 8), (32, 0), (8, 8, 8), 0.45),
        # Jacket
        ((0.0, 18.0, 0.0), (8, 12, 4), (16, 32), (8, 12, 4), 0.25),
        # Right Sleeve
        ((-arm_cx, 18.0, 0.0), (arm_w, 12, 4), (40, 32), (arm_w, 12, 4), 0.25),
        # Left Sleeve
        ((arm_cx, 18.0, 0.0), (arm_w, 12, 4), (48, 48), (arm_w, 12, 4), 0.25),
        # Right Pant
        ((-2.0, 6.0, 0.0), (4, 12, 4), (0, 32), (4, 12, 4), 0.25),
        # Left Pant
        ((2.0, 6.0, 0.0), (4, 12, 4), (0, 48), (4, 12, 4), 0.25),
    ]

    base_faces = []
    for c, s, uv, ts, inf in base_parts:
        base_faces.extend(build_box_faces(c, s, uv, ts, inf))

    ov_faces = []
    if include_overlay:
        for c, s, uv, ts, inf in overlay_parts:
            ov_faces.extend(build_box_faces(c, s, uv, ts, inf))

    return base_faces, ov_faces


def rotate_point(p, yaw_deg, pitch_deg):
    x, y, z = p
    y -= 16.0  # 围绕身体中心旋转
    yr = math.radians(yaw_deg)
    pr = math.radians(pitch_deg)
    cy, sy = math.cos(yr), math.sin(yr)
    cp, sp = math.cos(pr), math.sin(pr)

    # Yaw around Y
    x1 = x * cy + z * sy
    z1 = -x * sy + z * cy
    y1 = y

    # Pitch around X
    y2 = y1 * cp - z1 * sp
    z2 = y1 * sp + z1 * cp
    return (x1, y2, z2)


def render_view(px, slim, yaw_deg, pitch_deg, panel_w, panel_h, include_overlay=True, bg=(30, 32, 40)):
    buf = [[bg] * panel_w for _ in range(panel_h)]
    zbuf = [[-1e9] * panel_w for _ in range(panel_h)]

    base_faces, ov_faces = build_character(slim=slim, include_overlay=include_overlay)

    scale = panel_h / 38.0
    cx = panel_w / 2.0
    cy = panel_h / 2.0 + 4.0

    def project(p):
        rx, ry, rz = rotate_point(p, yaw_deg, pitch_deg)
        sx = cx + rx * scale
        sy = cy - ry * scale
        return sx, sy, rz

    def rasterize_face(face, is_overlay):
        p00, p10, p01, p11, u0, v0, uw, vh, shade = face
        q00 = project(p00)
        q10 = project(p10)
        q01 = project(p01)
        q11 = project(p11)

        # 背面剔除（正交投影下，法线 Z <= 0 的背面不渲染；外层半透明在斜视时只画朝向摄像机的面）
        ax, ay = q10[0] - q00[0], q10[1] - q00[1]
        bx, by = q01[0] - q00[0], q01[1] - q00[1]
        cross = ax * by - ay * bx
        # 屏幕 Y 向下，正面朝向摄像机(+Z)时 cross > 0
        if cross <= 1e-4:
            return

        # 用两个三角形光栅化 (q00, q10, q11) 和 (q00, q11, q01)
        tris = [
            (q00, q10, q11, (0.0, 0.0), (1.0, 0.0), (1.0, 1.0)),
            (q00, q11, q01, (0.0, 0.0), (1.0, 1.0), (0.0, 1.0)),
        ]
        for a, b, c, uva, uvb, uvc in tris:
            min_x = max(0, int(math.floor(min(a[0], b[0], c[0]))))
            max_x = min(panel_w - 1, int(math.ceil(max(a[0], b[0], c[0]))))
            min_y = max(0, int(math.floor(min(a[1], b[1], c[1]))))
            max_y = min(panel_h - 1, int(math.ceil(max(a[1], b[1], c[1]))))

            denom = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
            if abs(denom) < 1e-8:
                continue
            inv_denom = 1.0 / denom

            for py in range(min_y, max_y + 1):
                py_c = py + 0.5
                for px_i in range(min_x, max_x + 1):
                    px_c = px_i + 0.5
                    w1 = ((b[1] - c[1]) * (px_c - c[0]) + (c[0] - b[0]) * (py_c - c[1])) * inv_denom
                    w2 = ((c[1] - a[1]) * (px_c - c[0]) + (a[0] - c[0]) * (py_c - c[1])) * inv_denom
                    w3 = 1.0 - w1 - w2
                    if w1 < -1e-4 or w2 < -1e-4 or w3 < -1e-4:
                        continue

                    z = w1 * a[2] + w2 * b[2] + w3 * c[2]
                    if z <= zbuf[py][px_i]:
                        continue

                    fu = w1 * uva[0] + w2 * uvb[0] + w3 * uvc[0]
                    fv = w1 * uva[1] + w2 * uvb[1] + w3 * uvc[1]
                    tx = min(63, max(0, u0 + int(min(0.9999, max(0.0, fu)) * uw)))
                    ty = min(63, max(0, v0 + int(min(0.9999, max(0.0, fv)) * vh)))

                    r, g, bl, al = px[ty][tx]
                    if al == 0:
                        continue

                    sr = min(255, int(r * shade))
                    sg = min(255, int(g * shade))
                    sb = min(255, int(bl * shade))

                    if al == 255:
                        buf[py][px_i] = (sr, sg, sb)
                        zbuf[py][px_i] = z
                    else:
                        alpha = al / 255.0
                        br, bg_, bb = buf[py][px_i]
                        buf[py][px_i] = (
                            int(sr * alpha + br * (1.0 - alpha)),
                            int(sg * alpha + bg_ * (1.0 - alpha)),
                            int(sb * alpha + bb * (1.0 - alpha)),
                        )
                        if not is_overlay:
                            zbuf[py][px_i] = z

    for f in base_faces:
        rasterize_face(f, is_overlay=False)
    for f in ov_faces:
        rasterize_face(f, is_overlay=True)

    return buf


def render_sheet(skin_path, out_path, slim_override=None):
    w, h, px = read_png(skin_path)
    if (w, h) != (64, 64):
        raise ValueError(f"Expected 64x64 skin, got {w}x{h}")
    slim = detect_slim(px) if slim_override is None else slim_override

    panel_w, panel_h = 210, 380
    gap = 12
    views = [
        (-28, 12, True),   # 正面微侧 3/4
        (0, 6, True),      # 正视图
        (152, 12, True),   # 背面微侧 3/4
        (180, 6, True),    # 背视图
        (0, 6, False),     # 无外层裸模正视图
    ]

    total_w = len(views) * panel_w + (len(views) + 1) * gap
    total_h = panel_h + 2 * gap
    bg = (24, 26, 33)
    panel_bg = (34, 37, 46)
    canvas = [[bg] * total_w for _ in range(total_h)]

    for i, (yaw, pitch, ov) in enumerate(views):
        pbuf = render_view(px, slim, yaw, pitch, panel_w, panel_h, include_overlay=ov, bg=panel_bg)
        ox = gap + i * (panel_w + gap)
        oy = gap
        for y in range(panel_h):
            canvas[oy + y][ox : ox + panel_w] = pbuf[y]

    write_png(out_path, total_w, total_h, canvas)
    return slim


def main():
    if len(sys.argv) < 2:
        print("用法: python3 render_skin_preview.py <skin.png> [output_preview.png] [--slim|--wide]")
        sys.exit(1)
    skin_path = sys.argv[1]
    out_path = None
    slim_override = None
    for arg in sys.argv[2:]:
        if arg == "--slim":
            slim_override = True
        elif arg == "--wide":
            slim_override = False
        elif not arg.startswith("--"):
            out_path = arg
    if out_path is None:
        base, _ = os.path.splitext(skin_path)
        out_path = base + "_3d_preview.png"
    slim = render_sheet(skin_path, out_path, slim_override)
    model_str = "Slim (3px Alex)" if slim else "Wide (4px Steve)"
    print(f"已生成 3D 自检五视图 ({model_str}): {out_path}")


if __name__ == "__main__":
    main()
