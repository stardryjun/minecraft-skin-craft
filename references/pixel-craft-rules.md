# Cross-Style Pixel Craft Rules

These rules encode empirical pixel anatomy from real top Minecraft community skins and enforce the three-pass workflow: **Head & Edge-Sculpting Hat -> Body Tailoring (Shoes/Socks/Skirts/Pants/Sleeves) -> Local Structural Shadows & Color Discipline**.

## 1. Head & Hat Overlay: Silky Base Hair + Same-Color 3D Hat + Smooth Front Bangs

Empirical pixel analysis of 60 real community skins reveals five core rules governing `Base` and `Hat Overlay`:

- **Non-front faces are 100% hair-covered (zero exposed skin)**: `Base Top (8,0)`, `Base Back (24,8)`, and `Base Left/Right (0,8 / 16,8)` stay completely covered with hair—never leave bare skin patches on the nape or sides of the head.
- **Silky, low-contrast `Base` hair shading (NEVER checkerboards, donuts, or harsh stripes)**:
  - Keep adjacent base-hair pixel luminance differences gentle (`~3–8` on `Base Top` and `Base Back`, total base hair `val_span ~0.14–0.18`).
  - **`Base Top (8,0)`**: Smooth subtle crown shading (optionally a faint darker parting seam)—**never** draw a high-contrast concentric donut/bullseye ring.
  - **`Base Back (24,8)` & Sides**: Smooth vertical flow (softly brighter near `rows 1..2`, gently darker toward the bottom tips)—**never** draw a stark horizontal highlight bar or `h0/h1` checkerboard noise.
- **8×8 Hairline Iron Law & Soft Community Eyes (`Base Front 8,8`)**:
  - **Never expose bare forehead skin on `row 1` or `row 2`**: On an 8px face, 1 row = 12.5% of head height. `Base Front` must keep **`rows 0..2` 100% hair-covered** (and `row 3` mostly hair, with at most a 1–2px center skin peek on `row 3` for parted styles). Express middle/side parts using darker hair-part seam pixels (`H3/H4`), never bare skin.
  - **Soft community eye anatomy (`rows 4..6`)**: Tuck a soft brow / upper-lash shadow on `row 4` directly beneath the bangs; put **warm off-white sclera on outer columns (`col 1, 6`)** and **2-tone iris on inner columns (`col 2, 5`)** (darker top on `row 5`, brighter catchlight bottom on `row 6`)—never reverse sclera/iris (cross-eyed) and never use stark `#FFFFFF` + neon pupils.
- **`Hat Overlay` 3D Visibility & Sculpting Law (Edge Wrapping + Zero Invisible Interior Pixels)**:
  - **Same-color outer hair MUST sit on 3D edges & corners with adjacent-face continuity (`91.5%–97.2%`)**: Across 60 community skins, **77.8%–78.8%** of hair-on-hair `Hat Top/Back` pixels reuse the exact/near-same `Base` RGB—and they remain unmistakably visible because **53%–61%** sit on the **8 cube edges & 4 corners** with adjacent faces wrapping continuously (`Top-Back` **97.2%**, `Back-Side` **95.3%–96.7%**, `Front-Side` **91.8%–92.2%**, `Top-Side` **91.5%–91.9%**).
  - **BREAK THE `##....##` BACK-CORNER MOLD — Choose from 6 Distinct Back/Top 3D Silhouettes** (never stamp every character with identical two upper-corner hair tufts `"##....##"` on `HatBack r0..r1`! Use classic upper-corner tufts on **at most 1** character per set; vary everyone else creatively):
    1. *Classic Upper-Corner Tufts* (`Top r0–1, c0–1 & c6–7` ↔ `Back r0–2, c0–1 & c6–7` ↔ `Sides r0–2`) — classic community look, **max 1 character per set**.
    2. *Clean Smooth Crown + Low-Nape Flare* — leave `HatTop r0..r1` and `HatBack r0..r2` **completely clean/open**, and put all 3D volume into flared lower waves/feathered nape (`Back r4..r7` ↔ `Sides r4..r6`).
    3. *Asymmetric Side-Sweep / Single Cowlick / Side Braid* — lift or wrap volume on **one side only** (`##......` or `......##`), or drape a single diagonal braid/ponytail down `c1..c2` or `c5..c6` onto `Torso Back`.
    4. *Central Ponytail / High Bun / Central Braid* — keep top corners clean and sculpt a bold central tail, bun, or braid down `HatBack c2..c5` or `c3..c4` (wrapping onto `HatTop r0..r1` for high ponytails).
    5. *Unified Headgear / Hood / Beret / Pompadour Crest* — shape `HatTop` & `HatBack` as a continuous cap, hood, beret, or thick central crest rather than corner ears.
    6. *Low Twin-Tails / Space Buns / Ribbons & Hair Accessories* — place sculptural buns, ribbons, clips, or headphones at custom positions wrapped 3D-continuously across adjacent faces.
  - **NEVER place isolated same-color `Hat` pixels in the flat face interior (`1<=x<=6, 1<=y<=6`)**: A same-color pixel away from all 3D edges has zero silhouette protrusion and zero color contrast—it is 100% invisible dead weight. Whenever an interior `Hat` pixel is added on `Right/Left` (`~21%` of community side pixels) or `Back` (`~14%`), make it read cleanly via **shifted hair-palette contrast** (a lighter existing hair shade `dL ≈ +10~+14` overlapping a subtly darkened `-8~-12` `Base` crease)—never flat `+25~+34` greasy highlights.
  - **Contrasting colors on `Hat Overlay`**: Reserved strictly for (1) **hair floating over bare `Base` skin** (`Hat Front rows 3..7`) and (2) **non-hair accessories** (glasses, goggles, ribbons, hairpins, crowns, headbands, flowers).
  - **Volume vs. breathability balance**: Target community medians (`Top ~8–12/64` on corners/edges, `Back ~18–26/64` framing edges, `Right/Left ~14–22/64`), keeping flat center columns (`c2..c5` on `Top` and upper `Back`) open unless sculpted into a central ponytail/bun/hat so the head stays airy and 3D rather than looking wrapped in a heavy helmet.
  - **Zero Bilateral Limb / Bare-Skin Outlining (No Pillow-Shading)**:
    - *DON'T*: `"s1 s0 s1"`, `"s2 s1 s2"`, `"c2 c1 c1 c2"` repeated down every row of a 3px arm or 4px leg—this creates muddy dark vertical borders on limbs and bare skin (and triggers `lint_skin.py` warnings).
    - *DO*: Keep bare skin (`"s0 s0 s0"`, `"s0 s0 s0 s0"`) and main fabric planes clean and open (optional gentle single-side directional shading `"c0 c0 c1"` / `"c0 c0 c0 c1"`), placing darker shadows **strictly at real anatomical/structural occlusion points** (under sleeves/pauldrons, subtle elbow/knee creases, cuffs, waistbands, fingertips, boot tops).
- **Front Outer Layer (`Hat Front 40,8`) — Narrow Top, Cohesive Body, Smooth Shading**:
  - **Narrow top -> wide brow silhouette (rounds off cube corners)**: Leave `row 0` mostly open (`33/60` empty; `c0, c7` only `8%–10%`); narrow `row 1` to center 4px (`..####..`); keep `rows 2–3` a **6px cohesive block (`.######.`, leaving `c0, c7` open)**; then flare out to full 8px width at **`row 4`** (`c0, c7` jump to `95%`) to frame the eyes and temples softly without looking like a heavy square helmet.
  - **Cohesive clusters, NEVER 1px wet-looking needles**: `51/60` (85%) community skins keep `row 3` as 1 continuous hair mass. On `row 4`, keep **2px+ plump clusters** and vary hairstyle via clean lower-edge notches:
    - *W-notched bangs (male & female)*: `##.##.##` (1px breathable notch directly above each iris `c2, c5`), optionally 1 hanging wisp on `row 5` (`#...#..#`).
    - *Blunt / full bangs*: `########` on `row 4`, opening into `###..###` or `#......#` on `row 5`.
    - *Asymmetric / side-swept bangs*: `####.###` or `#####.##` (1 clean notch on one side, remaining 2px+ cohesive—never `# . # . #`).
  - **Ultra-silky `HatFront r1..r4` shading + 2px `BaseFront r4` upper-lash/brows**: Across 60 community skins, `HatFront r1..r2` is **73%–82% same/near-same as `BaseFront r1..r2`** with ultra-gentle adjacent horizontal differences (`hdiff med = 2.3–4.4`, `vdiff r1→r3 = 0.1–0.5`)—use only two close adjacent shades (`h0/h1`) on `r1..r4`, **never** placing `h0` directly next to `h2` (`diff 14–18`, which creates choppy stripes), and reserve the decisive darkening (`dL ≈ -19.5`) for hanging `r5` tips (`h3/h4`). Underneath the bangs, `BaseFront r4` MUST carry **2px-wide dark upper-lash/brows (`br br` on `c1..c2` and `c5..c6`, `83%–87%` of community skins)** with open skin at `c3..c4`, and keep `HatFront r4` open breathability notches to **1–2px** (avg `1.4px`, never a 4px bald gap or stray isolated 1px dots).
  - **Anti-cookie-cutter hairstyle diversity (NEVER stamp multiple characters with the same `HatFront` + `HatTop/Back` mold)**: Grounding in community pixel laws does NOT mean cloning one silhouette. Vary `HatFront` + `HatTop/Back` across distinct archetypes per character:
    - *Neat asymmetric side-part* (e.g., `r4: ##.#####`, symmetric back-top corners, clean jaw).
    - *Tousled diagonal / spiky-messy* (diagonal bangs lifted on one side to reveal brow/scar, uneven asymmetric `HatTop` cowlicks, jagged nape).
    - *Open curtain-parted / center-parted waves* (raised 1 row higher in center — `r3` opens `c3..c4`, `r4` opens `c2..c5` — with airy `HatTop` and lower-flared bushy back/side waves).
    - *Blunt / hime-cut or sculptural buns* (`r4: ########` or explicit top/side volume accessories).
  - **Eye–hair value/hue separation**: When a character has brown/chestnut hair AND brown eyes, deepen the hair slightly and brighten/warm the lower iris catchlight (e.g., luminous honey-amber) while raising bangs 1 row above the eyes so hair and eyes never blur together.
  - **8×8 Facial Readability & Focal-Feature Framing (NO unreadable micro-accessories)**:
    - **Never choke the 2px nose bridge (`HatFront r5 c3..c4`)**: Community skins allow at most a **1px** delicate hair wisp on `r5` (`#...#..#`), NEVER blocking both `c3` and `c4` simultaneously.
    - **Never fake tiny facial accessories with scattered dots**: On an 8×8 face, 2–4 disconnected dark pixels (e.g., pretending to be thin wire round glasses) are completely unreadable and just muddy the face. Either draw a clear, full-silhouette accessory or omit unreadable dot-accessories so the eyes and hair stay crisp.
    - **Open breathing path for facial focal features (scars, bandages, marks)**: Never trap a 1px scar/mark inside a 4-sided hair cage on `HatFront`; open at least 1–2 pixels below it (e.g., `r4 c4..c5`) so it connects naturally down into the forehead and nose bridge.

## 2. Garment Part Anatomy: Shoes, Socks, Skirts, Pants, and Sleeves

Design garments part-by-part with realistic Minecraft proportions before adding shading:

- **Sleeves (`Arms`, 12 rows: `0=shoulder` .. `11=fingertips`)**:
  - **Short sleeves**: Fabric rows `0..4`, 1px cast shadow `s1` at `row 5`, bare arm `rows 6..11`.
  - **Rolled / 3/4 sleeves**: Fabric rows `0..6` with `Sleeve Overlay` cuff rim at `row 5..6`, bare forearm `rows 7..11`.
  - **Long sleeves**: Fabric rows `0..8` (optionally `row 8` peeking inner white cuff), hands `rows 9..11`. Community skins concentrate `Sleeve Overlay` heavily at the **cuff (`rows 8..9`)**—avoid covering the upper arm unless drawing puffy jackets or armor pauldrons.
- **Skirts & Pants (`Torso rows 8..11` + `Legs rows 0..11`)**:
  - **Pleated / short skirts**: Waistband at `Torso row 9..10`, skirt upper at `Torso row 11` and `Leg rows 0..2` (or `0..3`), keeping vertical pleat columns aligned (`d0 d1 d0 d1`, never checkerboards). Optionally add a thin `Pants Overlay` hem flare on `Leg row 2`.
  - **Trousers**: Span `Leg rows 0..8` or `0..9`. Break flat legs with knee/pocket shading and optional **cuffed trouser hems on `Pants Overlay` (`rows 8..9`)**.
- **Socks & Shoes (`Legs rows 4..11`)**:
  - **Socks / Tights**: Over-the-knee socks/tights run `rows 4..9` with a 1px cast shadow at the top edge under skin; slouchy stacked socks (`堆堆袜`) sit at `rows 7..9` with staggered `Pants Overlay` folds on `rows 8..9`.
  - **Shoes & Boots**: Standard shoes/sneakers occupy `rows 9..10` (upper) + `row 11` (1px dark sole); tall boots occupy `rows 7..10` with an optional `Pants Overlay` cuff rim at `row 7..8`.

## 3. Body Overlays (`Jacket`, `Sleeve`, `Pants`): Selective Accents

Community skins keep `Jacket` (~25% coverage), `Sleeve` (~12%), and `Pants` (~22%) light and purposeful:

- Keep `Jacket row 0` mostly open around the neck so the collar breathes.
- Reserve body overlays for **tactile details**: open cardigan lapels, tie knots, collars, chest badges, belt buckles, pocket flaps, rolled cuffs, and boot/sock rims—never a second opaque body suit.

## 4. Color Application & Local Structural Shading

- **Luminous, low-saturation skin**: Keep exposed face and limb skin bright and clean (community face highlights sit around `val ~0.92–0.96`, `sat ~0.03–0.18`).
- **Cohesive low-saturation garments + deep value span**: Target restrained overall saturation (`~0.14–0.28`) rather than neon primaries, while pushing value contrast wide (`lum_span ~0.85–0.96`) via deep cool-tinted shadow anchors (luminance `18..34`, never dead `#000000`) and crisp highlights (`<= (248, 244, 236)`).
- **Hue-Shifted ramps**: Shift highlights slightly warmer and shadows slightly cooler (or vice versa) instead of linear RGB darkening.
- **Local structural shadows only**: Never apply global muddy gradients. Paint 1px structural shadows strictly at real seams—under chin/collar, inner arms/torso sides, beneath hair cascades, under cuffs/waistbands/skirt hems, and at shoe-to-sole seams.
- **Avoid skin-colored "hole" illusions**: Never place warm peach/apricot trim directly along the bottom edge of a dark skirt or cuff touching bare skin.
