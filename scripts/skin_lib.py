#!/usr/bin/env python3
"""
Pure-stdlib Python 3 helper library for generating 64x64 Minecraft skins
with Hue-Shifted palettes, mirrored Slim/Classic arm helpers, and 3D overview rendering.
Zero external dependencies.
"""

import colorsys
import math
import os
import struct
import zlib

W, H = 64, 64


def new_canvas():
    """Return a blank transparent 64x64 RGBA pixel grid."""
    return [[(0, 0, 0, 0) for _ in range(W)] for _ in range(H)]


def draw(cv, pal, x0, y0, rows):
    """Paint whitespace-separated palette token rows onto canvas at (x0, y0)."""
    for j, row in enumerate(rows):
        for i, tok in enumerate(row.split()):
            if tok != ".":
                cv[y0 + j][x0 + i] = pal[tok]


def mirror_rows(rows):
    """Horizontally mirror a list of whitespace-separated token rows."""
    return [" ".join(row.split()[::-1]) for row in rows]


def save_png(filename, cv):
    """Write a 64x64 RGBA canvas to a PNG file using pure stdlib zlib."""
    def chunk(tag, data):
        return (
            struct.pack("!I", len(data))
            + tag
            + data
            + struct.pack("!I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        )

    raw = bytearray()
    for row in cv:
        raw.append(0)
        for r, g, b, a in row:
            raw.extend((r, g, b, a))
    ihdr = struct.pack("!IIBBBBB", W, H, 8, 6, 0, 0, 0)
    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
        + chunk(b"IEND", b"")
    )
    parent = os.path.dirname(filename)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(filename, "wb") as f:
        f.write(png)


def hue_shift_ramp(base_rgb, steps=5, warm_light=True, hue_delta=0.03, val_span=0.45):
    """
    Generate a Hue-Shifted RGBA palette ramp (lightest -> darkest) from a base (R, G, B) tuple.
    """
    r, g, b = [c / 255.0 for c in base_rgb]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    mid = (steps - 1) / 2.0
    ramp = []
    for idx in range(steps):
        t = (mid - idx) / max(mid, 1.0)
        direction = -1.0 if warm_light else 1.0
        nh = (h + direction * t * hue_delta) % 1.0
        ns = max(0.0, min(1.0, s - t * 0.08 if t > 0 else s + (-t) * 0.12))
        nv = max(0.08, min(0.97, v + t * (val_span / 2.0)))
        rr, gg, bb = colorsys.hsv_to_rgb(nh, ns, nv)
        ramp.append((int(round(rr * 255)), int(round(gg * 255)), int(round(bb * 255)), 255))
    return ramp


def fill_slim_arm(
    cv, pal, bx, by, ox, oy,
    top_3x4, bot_3x4,
    front_3, outer_4, inner_4, back_3,
    ov_front_3, ov_outer_4, ov_inner_4, ov_back_3,
    is_right=True,
):
    """
    Fill a 3px-wide Slim (Alex) arm (both base and overlay layers).
    Right arm: bx=40, by=16, ox=40, oy=32
    Left arm:  bx=32, by=48, ox=48, oy=48
    """
    draw(cv, pal, bx + 4, by, top_3x4 if is_right else mirror_rows(top_3x4))
    draw(cv, pal, bx + 7, by, bot_3x4 if is_right else mirror_rows(bot_3x4))
    if is_right:
        draw(cv, pal, bx,      by + 4, outer_4)
        draw(cv, pal, bx + 4,  by + 4, front_3)
        draw(cv, pal, bx + 7,  by + 4, inner_4)
        draw(cv, pal, bx + 11, by + 4, back_3)
        draw(cv, pal, ox,      oy + 4, ov_outer_4)
        draw(cv, pal, ox + 4,  oy + 4, ov_front_3)
        draw(cv, pal, ox + 7,  oy + 4, ov_inner_4)
        draw(cv, pal, ox + 11, oy + 4, ov_back_3)
    else:
        draw(cv, pal, bx,      by + 4, mirror_rows(inner_4))
        draw(cv, pal, bx + 4,  by + 4, mirror_rows(front_3))
        draw(cv, pal, bx + 7,  by + 4, mirror_rows(outer_4))
        draw(cv, pal, bx + 11, by + 4, mirror_rows(back_3))
        draw(cv, pal, ox,      oy + 4, mirror_rows(ov_inner_4))
        draw(cv, pal, ox + 4,  oy + 4, mirror_rows(ov_front_3))
        draw(cv, pal, ox + 7,  oy + 4, mirror_rows(ov_outer_4))
        draw(cv, pal, ox + 11, oy + 4, mirror_rows(ov_back_3))


def fill_classic_arm(
    cv, pal, bx, by, ox, oy,
    top_4x4, bot_4x4,
    front_4, outer_4, inner_4, back_4,
    ov_front_4, ov_outer_4, ov_inner_4, ov_back_4,
    is_right=True,
):
    """
    Fill a 4px-wide Classic (Steve) arm (both base and overlay layers).
    Right arm: bx=40, by=16, ox=40, oy=32
    Left arm:  bx=32, by=48, ox=48, oy=48
    """
    draw(cv, pal, bx + 4, by, top_4x4 if is_right else mirror_rows(top_4x4))
    draw(cv, pal, bx + 8, by, bot_4x4 if is_right else mirror_rows(bot_4x4))
    if is_right:
        draw(cv, pal, bx,      by + 4, outer_4)
        draw(cv, pal, bx + 4,  by + 4, front_4)
        draw(cv, pal, bx + 8,  by + 4, inner_4)
        draw(cv, pal, bx + 12, by + 4, back_4)
        draw(cv, pal, ox,      oy + 4, ov_outer_4)
        draw(cv, pal, ox + 4,  oy + 4, ov_front_4)
        draw(cv, pal, ox + 8,  oy + 4, ov_inner_4)
        draw(cv, pal, ox + 12, oy + 4, ov_back_4)
    else:
        draw(cv, pal, bx,      by + 4, mirror_rows(inner_4))
        draw(cv, pal, bx + 4,  by + 4, mirror_rows(front_4))
        draw(cv, pal, bx + 8,  by + 4, mirror_rows(outer_4))
        draw(cv, pal, bx + 12, by + 4, mirror_rows(back_4))
        draw(cv, pal, ox,      oy + 4, mirror_rows(ov_inner_4))
        draw(cv, pal, ox + 4,  oy + 4, mirror_rows(ov_front_4))
        draw(cv, pal, ox + 8,  oy + 4, mirror_rows(ov_outer_4))
        draw(cv, pal, ox + 12, oy + 4, mirror_rows(ov_back_4))


def render_overview_grid(skin_paths, out_path, cols=None, pw=220, ph=320, bg=(24, 26, 34)):
    """
    Render a clean multi-outfit contact sheet (front 3/4 + back 3/4 per skin).
    Requires render_skin_preview.py in the same scripts/ directory.
    """
    import render_skin_preview as rsp

    n = len(skin_paths)
    if n == 0:
        raise ValueError("skin_paths must not be empty")
    if cols is None:
        cols = 2 if n <= 4 else (3 if n <= 9 else 4)
    rows = math.ceil(n / cols)
    gap_pair = 8
    pad = 24
    cell_w = pw * 2 + gap_pair
    cell_h = ph
    W_out = pad * (cols + 1) + cell_w * cols
    H_out = pad * (rows + 1) + cell_h * rows
    canvas = [[bg] * W_out for _ in range(H_out)]

    def blit(src, dx, dy):
        for y, row in enumerate(src):
            canvas[dy + y][dx:dx + len(row)] = row

    for idx, path in enumerate(skin_paths):
        _, _, tex = rsp.read_png(path)
        slim = rsp.detect_slim(tex)
        front = rsp.render_view(tex, slim, -28.0, 8.0, pw, ph, include_overlay=True, bg=bg)
        back = rsp.render_view(tex, slim, 152.0, 8.0, pw, ph, include_overlay=True, bg=bg)
        c = idx % cols
        r = idx // cols
        ox = pad + c * (cell_w + pad)
        oy = pad + r * (cell_h + pad)
        blit(front, ox, oy)
        blit(back, ox + pw + gap_pair, oy)

    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    rsp.write_png(out_path, W_out, H_out, canvas)
    return out_path




def stamp_sculpted_hat(cv, bx, by, hx, hy, mask_rows, pal):
    """Community 3D Hat sculpting helper:
    - '#' (3D edge/corner): exact same RGB as Base(x,y) so 0.5px 3D edge protrusion creates clean non-greasy volume.
    - '+' (interior lock): existing matte lighter hair shade (h0) over subtly shadowed Base (h3) for clean visibility.
    """
    for y, row in enumerate(mask_rows):
        for x, ch in enumerate(row):
            if ch == "#":
                cv[hy + y][hx + x] = cv[by + y][bx + x]
            elif ch == "+":
                cv[by + y][bx + x] = pal["h3"]
                cv[hy + y][hx + x] = pal["h0"]
