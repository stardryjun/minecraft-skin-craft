#!/usr/bin/env python3
"""
Automated quality linter for 64x64 Minecraft skins.
Pure Python 3 stdlib (zero external dependencies).
Usage:
    python3 lint_skin.py <skin.png> [--expect slim|classic]
"""

import argparse
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import render_skin_preview as rsp


def is_pure_black_or_white(r, g, b):
    return (r == 0 and g == 0 and b == 0) or (r == 255 and g == 255 and b == 255)


def check_skin(path, expect=None):
    errors = []
    warnings = []
    metrics = {}

    if not os.path.isfile(path):
        return [f"File not found: {path}"], [], metrics

    w, h, tex = rsp.read_png(path)
    if (w, h) != (64, 64):
        errors.append(f"Expected 64x64 PNG, got {w}x{h}")
        return errors, warnings, metrics

    is_slim = rsp.detect_slim(tex)
    detected = "slim" if is_slim else "classic"
    metrics["model"] = "slim (3px Alex)" if is_slim else "classic (4px Steve)"
    if expect and detected != expect:
        errors.append(f"Body model mismatch: expected {expect}, detected {detected}")

    head_transparent = sum(1 for y in range(8, 16) for x in range(8, 16) if tex[y][x][3] < 255)
    if head_transparent > 0:
        errors.append(f"Base head front has {head_transparent} non-opaque pixel(s)")

    torso_transparent = sum(1 for y in range(20, 32) for x in range(20, 28) if tex[y][x][3] < 255)
    if torso_transparent > 0:
        errors.append(f"Base torso front has {torso_transparent} non-opaque pixel(s)")

    extreme_px = 0
    hat_px = 0
    for y in range(64):
        for x in range(64):
            r, g, b, a = tex[y][x]
            if a > 0:
                if is_pure_black_or_white(r, g, b):
                    extreme_px += 1
                if 32 <= x < 64 and 0 <= y < 16:
                    hat_px += 1

    if extreme_px > 12:
        warnings.append(
            f"Found {extreme_px} pure #000000/#FFFFFF pixels; prefer slightly tinted values"
        )
    if hat_px == 0:
        warnings.append("Hat overlay (32..63, 0..15) is completely empty; hair may look flat")

    if expect == "slim":
        stray_right = sum(1 for y in range(20, 32) for x in (54, 55) if tex[y][x][3] > 0)
        stray_left = sum(1 for y in range(52, 64) for x in (46, 47) if tex[y][x][3] > 0)
        if stray_right or stray_left:
            errors.append(
                f"Slim arm unused columns contain opaque pixels (right={stray_right}, left={stray_left})"
            )

    # --- Community Head & Hat Craft Checks ---
    def _lum(c):
        return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]

    def _dist(c1, c2):
        return ((c1[0] - c2[0]) ** 2 + (c1[1] - c2[1]) ** 2 + (c1[2] - c2[2]) ** 2) ** 0.5

    # 1. 3D Edge Seam Continuity across all 8 head edges
    edges = [
        [((40, 8 + y), (39, 8 + y)) for y in range(8)],
        [((47, 8 + y), (48, 8 + y)) for y in range(8)],
        [((63, 8 + y), (32, 8 + y)) for y in range(8)],
        [((56, 8 + y), (55, 8 + y)) for y in range(8)],
        [((40 + x, 7), (40 + x, 8)) for x in range(8)],
        [((40 + x, 0), (63 - x, 8)) for x in range(8)],
        [((40, y), (32 + y, 8)) for y in range(8)],
        [((47, y), (55 - y, 8)) for y in range(8)],
    ]
    both = single = 0
    for pairs in edges:
        for (ax, ay), (bx, by) in pairs:
            oa, ob = tex[ay][ax][3] >= 128, tex[by][bx][3] >= 128
            if oa and ob:
                both += 1
            elif oa or ob:
                single += 1
    seam_pct = 100.0 * both / (both + single) if (both + single) else 100.0
    metrics["seam_pct"] = seam_pct
    if (both + single) > 0 and seam_pct < 85.0:
        warnings.append(
            f"Head 3D edge seam continuity is low ({seam_pct:.1f}%, target >=85%); wrap adjacent Hat faces at cube edges"
        )

    # 2. Invisible Interior Hat Pixels on non-front faces (Top/Back/Sides)
    nf_tot = nf_invis = 0
    for (bx, by), (hx, hy) in [((8, 0), (40, 0)), ((24, 8), (56, 8)), ((0, 8), (32, 8)), ((16, 8), (48, 8))]:
        for y in range(8):
            for x in range(8):
                hc = tex[hy + y][hx + x]
                if hc[3] < 128:
                    continue
                nf_tot += 1
                if 1 <= x <= 6 and 1 <= y <= 6 and _dist(hc, tex[by + y][bx + x]) <= 10.0:
                    nf_invis += 1
    invis_pct = 100.0 * nf_invis / nf_tot if nf_tot else 0.0
    metrics["invis_pct"] = invis_pct
    if nf_tot > 0 and invis_pct > 30.0:
        warnings.append(
            f"Non-front Hat has {invis_pct:.1f}% invisible same-color interior pixels (target <=30%); move to 3D edges or use subtle '+' contrast"
        )

    # 3. Eye-bridge choking on HatFront r5 (blocking BOTH c3 and c4 between eyes)
    if tex[13][43][3] >= 128 and tex[13][44][3] >= 128:
        warnings.append(
            "HatFront row 5 blocks BOTH c3 and c4 between the eyes (chokes nose bridge; allow at most 1px wisp)"
        )

    # 4. HatFront r1..r3 choppy horizontal luminance jumps (>15)
    choppy = 0
    for r in (1, 2, 3):
        for x in range(7):
            c1, c2 = tex[8 + r][40 + x], tex[8 + r][40 + x + 1]
            if c1[3] >= 128 and c2[3] >= 128 and abs(_lum(c1) - _lum(c2)) > 15.0:
                choppy += 1
    if choppy > 0:
        warnings.append(
            f"HatFront r1..r3 has {choppy} sharp horizontal luminance jump(s) (>15); keep upper bangs silky (h0/h1)"
        )

    # 5. Bilateral Limb Pillow-Shading / Outlining (both left & right edges darker than center on many rows)
    arm_w = 3 if metrics.get("model", "").startswith("slim") else 4
    def _pillow_rows(x0, y0, width):
        cnt = 0
        for r in range(12):
            row = [tex[y0 + r][x0 + c] for c in range(width)]
            if any(p[3] < 128 for p in row):
                continue
            ls = [_lum(p) for p in row]
            mid = ls[1] if width == 3 else (ls[1] + ls[2]) / 2.0
            if ls[0] < mid - 6.0 and ls[-1] < mid - 6.0:
                cnt += 1
        return cnt

    arm_p = max(_pillow_rows(44, 20, arm_w), _pillow_rows(36, 52, arm_w))
    leg_p = max(_pillow_rows(4, 20, 4), _pillow_rows(20, 52, 4))
    metrics["arm_pillow_rows"] = arm_p
    metrics["leg_pillow_rows"] = leg_p
    if arm_p >= 5 or leg_p >= 6:
        warnings.append(
            f"Bilateral limb outlining/pillow-shading detected (arm {arm_p}/12, leg {leg_p}/12 rows darker on BOTH edges); keep skin/cloth planes open and shade only at key structural seams"
        )

    # 6. Skin-colored pixel leak onto non-front Hat (caused by bare skin on BaseRight/BaseLeft + stamp_sculpted_hat)
    face_skin = tex[13][11]  # BaseFront (r5, c3) nose-bridge skin reference
    skin_hat_leaks = 0
    for hx, hy in [(32, 8), (48, 8), (56, 8), (40, 0)]:
        for y in range(8):
            for x in range(8):
                hc = tex[hy + y][hx + x]
                if hc[3] >= 128 and _dist(hc, face_skin) <= 28.0:
                    skin_hat_leaks += 1
    if skin_hat_leaks > 0:
        warnings.append(
            f"Non-front Hat has {skin_hat_leaks} skin-colored pixel(s) sticking out (likely bare skin on BaseRight/BaseLeft copied by stamp_sculpted_hat); keep Base Sides/Back/Top 100% hair-covered"
        )

    # 7. Asymmetric BaseFront row 7 (chin/mouth c3 vs c4 -> reads as a crooked mouth)
    if _dist(tex[15][11], tex[15][12]) > 8.0:
        warnings.append(
            "BaseFront row 7 (chin/mouth c3 vs c4) is asymmetric and reads as a crooked mouth; keep row 7 clean and symmetric"
        )

    return errors, warnings, metrics


def main():
    parser = argparse.ArgumentParser(description="Lint a 64x64 Minecraft skin PNG.")
    parser.add_argument("skin", help="Path to 64x64 PNG skin")
    parser.add_argument("--expect", choices=["slim", "classic"], default=None)
    args = parser.parse_args()

    errors, warnings, m = check_skin(args.skin, args.expect)
    name = os.path.basename(args.skin)
    if errors:
        print(f"[FAIL] {name}")
        for e in errors:
            print(f"  ERROR: {e}")
        for w in warnings:
            print(f"  WARN:  {w}")
        sys.exit(1)
    else:
        print(f"[PASS] {name} | 64x64 | {m.get('model')}")
        for w in warnings:
            print(f"  WARN:  {w}")
        sys.exit(0)


if __name__ == "__main__":
    main()
