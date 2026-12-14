---
name: minecraft-skin-designer
description: Design, generate, lint, and 3D-verify original 64x64 Minecraft Java/Bedrock character skins aligned with global Minecraft community aesthetics (LittleSkin/Bilibili anime & guofeng, PlanetMinecraft/Skindex pixel craft, NameMC minimalist streetwear, and classic fantasy). Use whenever the user asks to create, redesign, or refine a Minecraft skin, build multi-outfit character wardrobes, adapt a character from a novel/anime/game into a Minecraft skin, or render 3D previews of 64x64 skins.
---

# Minecraft Skin Designer

Create production-ready 64x64 RGBA Minecraft skins using a disciplined **three-pass craft workflow**: build a complete base head with light edge-sculpting `Hat` accents, tailor body garments (`shoes/socks/skirts/pants/sleeves`) through design and folds, and finish with local structural shadows and luminous color discipline.

## When to Use

- Creating an original Minecraft skin (Slim 3px Alex or Classic 4px Steve) from a character description, reference image, or story.
- Designing a cohesive multi-outfit wardrobe for a character while keeping head and face identity consistent.
- Fixing visual flaws on an existing 64x64 skin (boxy double-layer heads, flat or collapsing hair, muddy white shading, monotonous flat blocks, heavy overlays, or UV misalignment).
- Rendering offline 3D five-view previews and lineup overview boards for Minecraft skins.

## Workflow

### Step 1: Lock Brief, Body Type, and Community Style

Before writing any generator code, clarify three parameters from the user's request (use sensible defaults if unspecified):

1. **Body model**: Default to `Slim (3px Alex)` for modern, anime, guofeng, or slender characters; use `Classic (4px Steve)` when requested or for bulky armor or retro silhouettes.
2. **Community aesthetic style**: Read `references/community-styles.md` and select the best-fit preset (LittleSkin/Bilibili Anime & Guofeng, PlanetMinecraft/Skindex Western Pixel Craft, NameMC Minimalist Streetwear, or Classic/Fantasy Adventure).
3. **Reference check**: If the user points to a local skin folder or reference image, inspect it first via pixel sampling or image viewing to match their target proportions and palette discipline.

### Step 2: Three-Pass Pixel Craft (`references/pixel-craft-rules.md`)

Read `references/pixel-craft-rules.md` and `assets/palettes.json` before drafting pixel matrices, and use `scripts/skin_lib.py` (pure Python 3 stdlib) to assemble 64x64 RGBA PNGs cleanly. Always divide the build into three distinct passes:

#### Pass 1 — Head First (`Silky Base Hair` -> `Community Hairline` -> `Same-Color 3D Hat Sculpting & Smooth Front Bangs`)

- **Silky, low-contrast hair on all non-front faces**: Cover `Base Top`, `Base Back`, and `Base Sides` 100% with smooth, low-contrast vertical hair gradients (`val_span ~0.14–0.18`; zero exposed nape/side skin, zero crown donuts, zero harsh stripes, zero `h0/h1` checkerboards).
- **8×8 Hairline Iron Law, 2px upper-lash/brows & Community-Verified Diverse Eyes (`Base Front`)**: Keep `rows 0..2` **100% hair-covered** (never bare skin on `row 1–2` which creates a receding hairline), open forehead skin softly across `row 3 c2..c5` underneath floating bangs, and paint **2px-wide dark upper-lash/brows (`br br` on `c1..c2` & `c5..c6`)** on `row 4` (or `row 5` for low-set brooding eyes). **NEVER use goofy 1px-tall Steve-style eyes (`r5` white+pupil with bare skin on `r6`), and NEVER lock every character into the exact same `r5` dark / `r6` pastel-light 2×2 eye formula**—use real community eye constructions matched to character personality & maturity:
  - *Shadowed-Lid Mature / Masculine Eyes* (most common cool community style): `r5` outer sclera shaded darker under the upper lid (`lum ~115–155`) + deep pupil; `r6` crisp bright white sclera (`lum ~240–255`) + rich solid iris (no pastel highlight bar), paired with athletic/warm skin and clean jawline (`zero blush`).
  - *Low-Set Brooding / Hard-Boiled Eyes*: `r5` heavy dark upper-eyelid/brow (`D D` across both columns) + `r6` crisp white sclera & intense iris (`W M`)—gives a mature, stoic, shadowed stare without looking goofy.
  - *Piercing Solid-Iris / Top-Lit Jewel / Winged-Liner Eyes*: Vary sclera shading, solid vs. top-bright/bottom-deep iris, or outer eyeliner wings (`el`) for stylish, aristocratic, or fierce characters—always ensuring strong eye–hair color separation.
  - *Clean `row 7` chin (no crooked or heavy mouth)*: In modern 8×8 community skins, keep `Base Front row 7` clean, symmetric skin (`s0` across `c2..c5`, optional soft cheek/jaw shading only at corners)—avoid painting a dark mouth bar or an asymmetric 1px `c4` pixel on `row 7`, which reads as a crooked or awkward mouth in 3D.
- **`Hat Overlay` 3D visibility, silky bangs & anti-cookie-cutter diversity** (use `skin_lib.stamp_sculpted_hat()`):
  - **Same-color hair MUST wrap 3D cube edges & corners (`91.5%–97.2%` adjacent-face seam continuity)**: Same-color outer hair (`Hat(x,y) == Base(x,y)`) is **only** visible when it wraps across the 3D edges/corners of the head cube (Back-Top corners, Front-Side temples/sideburns, Back-Lower corners). Never leave isolated same-color `Hat` pixels floating in the flat interior (`1<=x<=6, 1<=y<=6`); interior locks must use subtle matte palette contrast (`'+'`: existing `h0` over shadowed `h3` Base, never artificial `+25~+34` greasy highlights). Keep flat center columns (`c2–5` on `Top`/upper `Back`) open so the head reads 3D without feeling like a heavy wrapped helmet.
  - **Front bangs (`Hat Front 40,8`) — ultra-silky `h0/h1`, cohesive clusters, 1–2px breathability, zero nose-choking**: Match `HatFront r1..r2` closely to `BaseFront r1..r2` (`73%–82%` same/near-same), use only adjacent `h0/h1` shades on `r1..r4` (never `h0` right next to `h2`), and reserve decisive darkening (`h3/h4`) for hanging `r5` tips. Keep `r4` breathability openings to **1–2px** (never 1px wet spikes or a 4px bald gap), NEVER block both `c3` and `c4` on `r5` between the eyes, NEVER fake unreadable micro-accessories with 2–4 scattered dots (like thin wire glasses), and always open a continuous downward path below facial focal features (like scars) instead of boxing them in.
  - **Anti-cookie-cutter Front AND Back hairstyle diversity**: Never stamp every character with the same `HatFront` bangs OR the same `##....##` two upper-corner tufts on `HatBack`! Use classic upper-corner back tufts on **at most 1** character per set; vary everyone else across clean-crown/low-nape waves, asymmetric single-side sweep/braid, central ponytail/bun/braid, sculpted hood/hat/crest, or low twin-tails/accessories (see `references/pixel-craft-rules.md`).

#### Pass 2 — Body Clothing (`Shoes, Socks, Skirts, Pants, Sleeves`)

- **Break monotony through garment design**: Use real tailoring first—color blocking, plackets, collars, waistbands, pockets, cuffs, pleated hems, or layered inner shirts.
- **Follow part proportions**: Keep `Sleeve Overlay` focused on cuffs (`rows 8..9` or rolled `5..6`), `Jacket Overlay` focused on collars/lapels/badges/hems (leaving `row 0` open around the neck), and `Pants Overlay` focused on trouser cuffs, sock folds (`堆堆袜`), or boot rims (`rows 7..10`).
- **Use folds & lighting on solid areas**: Where a garment stays a single color, add crisp pixel-cluster folds and vertical pleats rather than uniform blurs.

#### Pass 3 — Local Structural Shading & Color Discipline

- **Luminous, low-saturation palettes**: Keep skin bright and clean (`val ~0.92–0.96`, or warm athletic tan for rugged characters) and garment saturation restrained (`~0.14–0.28`) with deep Hue-Shifted shadow anchors.
- **Paint local structural shadows only — ZERO limb or bare-skin pillow-shading outlines**: Never apply global gradient filters, and **NEVER outline both left and right edges of 3px arms, 4px legs, or bare skin (`s2 s1 s2`, `s1 s0 s1`, `c2 c1 c1 c2`) on every row** (`scripts/lint_skin.py` automatically flags bilateral limb outlining). Keep bare skin (`s0 s0 s0`) and main fabric planes clean and open (or gently directional `c0 c0 c1`); place darker shadows strictly at real occlusion/structural seams—under chin/collar, under sleeves/pauldrons, subtle elbow/knee folds, wrist cuffs, waistbands/hems, fingertips, and boot/shoe soles.

### Step 3: Automated Lint and 3D Multi-View Rendering

Never deliver a skin without running both automated validation and offline 3D rendering using the bundled scripts:

1. **Run automated lint**:

```bash
python3 scripts/lint_skin.py <skin.png> --expect slim
```

2. **Render 5-view 3D preview** (front 3/4, front, back 3/4, back, base-layer-only front):

```bash
python3 scripts/render_skin_preview.py <skin.png> <output_preview.png>
```

3. **Render multi-outfit overview board** (when generating 2 or more outfits): Use `render_overview_grid` from `scripts/skin_lib.py` to produce a single contact sheet showing front 3/4 and back 3/4 for every skin.

### Step 4: Mandatory Look-Critique-Revise Loop (Until Genuinely Satisfied)

**Never deliver a first-pass draft without looking at it yourself and iterating.** After running `lint_skin.py` (which MUST pass with **0 errors and 0 warnings**—including 3D edge continuity `>= 85%`, invisible non-front Hat `<= 30%`, no `r5 c3..c4` nose-bridge choking, and no choppy `HatFront` jumps `> 15`) and rendering the 5-view previews + zoomed head close-up + overview board, run this closed loop:

1. **Look at every rendered view yourself**: Open EVERY `*_3D预览.png`, the zoomed head close-up, and the overview board with your image-viewing tool (if image upload is unavailable in the environment, run a pixel-level inspection script to verify every face & silhouette).
2. **Critique ruthlessly like a picky Minecraft player**:
   - *Head & Bangs*: Do the bangs look silky, natural, and well-proportioned against the 2px upper-lash/brows? Are the eyes varied/expressive (not one recycled template) and focal features crisp?
   - *3D Outer Layer & Back-of-Head Variety*: Is the `Hat` clearly visible in 3D from Front, Back, Side, and 3/4 views—and did you avoid repeating `##....##` two upper-corner back tufts across everyone?
   - *Originality (multi-character)*: Does each character look genuinely distinct from BOTH front and back 3/4 views rather than stamped from one mold?
   - *Body & Zero Limb Outlining*: Inspect arms, legs, hands, and bare skin closely—are planes clean and open without dark vertical border columns down both left & right edges (`s1 s0 s1`, `c2 c1 c1 c2`), and did `lint_skin.py` pass with zero bilateral pillow-shading warnings?
3. **Revise → Re-lint → Re-render → Re-inspect**: If ANY detail looks even slightly awkward, flat, muddy, repetitive, or unreadable, **edit the generator script, re-run `lint_skin.py`, re-render all previews, and look again**. Repeat this loop until you are genuinely satisfied with every angle before showing the result to the user.

### Step 5: Organize Deliverables Cleanly

When saving files to a user project folder, keep the directory tidy and game-ready:

- Place game-ready 64x64 PNGs in a dedicated skins folder (e.g., `skins/` or `皮肤贴图_导入游戏用/`) with clear numbered filenames (`01_...png`, `02_...png`).
- Place 5-view previews in a dedicated previews folder (`previews/` or `3D五视图预览/`).
- Place the multi-outfit overview grid at the character folder root (`00_overview.png` or `00_成品总览.png`).
- Keep generator scripts and superseded versions in an archive/scripts subfolder so they never mix with final game-ready textures.

## Gotchas

- **Slim vs. Classic arm UV trap**: Slim (Alex) arms are 3px wide on front/back (`44..46` and `51..53` on right arm), leaving 2px transparent columns at `x=54..55` (right arm) and `x=46..47` (left arm). Painting opaque pixels into those columns causes games and `detect_slim` to misclassify the skin as Classic 4px Steve. Always verify with `scripts/lint_skin.py`.
- **Avoid pure `#000000` or `#FFFFFF`**: Cap brightest whites around `(248, 244, 236)` (warm) or `(242, 246, 250)` (cool), and keep deepest shadows around luminance 18 to 34 with subtle cool/warm tint so contrast feels deep without crushing into dead black.
