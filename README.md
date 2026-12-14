# Minecraft Skin Designer (Agent Skill)

A zero-dependency Agent Skill for designing, linting, and 3D-previewing high-craft **64×64 RGBA Minecraft skins** (`Slim 3px Alex` & `Classic 4px Steve`), grounded in empirical community pixel-art rules.

一个零第三方依赖的 **Minecraft 64×64 皮肤设计 Agent Skill**，内置基于社区原稿总结的三阶段像素规范、自动化质检脚本与离线 3D 五视图渲染器，适配 Claude Code、Cursor、Codex、Gemini 等主流 AI 编程工具。

---

## Features / 核心特性

- **Zero External Dependencies / 纯 Python 3 标准库**：No Pillow, no NumPy, no Node build step — runs out of the box anywhere Python 3 is installed.
- **Three-Pass Pixel Craft / 三阶段像素工艺**：
  1. **Head First**：Silky low-contrast hair gradients, 3D edge-wrapping `Hat` layer, 6 non-repetitive back-of-head silhouettes, and community-verified diverse eye constructions.
  2. **Tailored Clothing**：Real garment structure (collars, cuffs, lapels, pleated hems, sculpted socks/boots) before shading.
  3. **Local Structural Shading**：Luminous low-saturation palettes with shadow strictly at real occlusion seams — zero bilateral limb/skin outlining.
- **Automated Craft Linter (`scripts/lint_skin.py`) / 自动化像素质检**：
  - 64×64 RGBA & Slim (3px) vs Classic (4px) UV validation
  - 8-edge 3D head seam continuity (`>= 85%`)
  - Non-front invisible interior `Hat` pixel ratio (`<= 30%`)
  - Front bangs luminance smoothness & nose-bridge obstruction checks
  - Bilateral limb pillow-shading / outlining detection
  - Non-front `Hat` skin-pixel leak & chin symmetry checks
- **Offline 3D Multi-View Renderer (`scripts/render_skin_preview.py`) / 离线 3D 五视图渲染**：Renders front 3/4, front, back 3/4, back, and base-layer views plus multi-skin overview contact sheets.
- **Closed-Loop Self-Critique / 闭环自检精修**：Generate → Lint → Render 3D → Inspect → Revise until zero warnings.

---

## Installation / 安装方式

### Option 1: One-Line CLI (Recommended / 推荐)

Works with Claude Code, Cursor, Codex, Gemini CLI, and other Agent Skills-compatible tools:

```bash
npx skills add <your-github-username>/minecraft-skin-designer
```

### Option 2: Manual Git Clone / 手动克隆

Clone directly into your agent's skills directory:

```bash
# Claude Code (global)
git clone https://github.com/<your-github-username>/minecraft-skin-designer.git ~/.claude/skills/minecraft-skin-designer

# Project-local (Cursor / generic agents)
git clone https://github.com/<your-github-username>/minecraft-skin-designer.git .agents/skills/minecraft-skin-designer
```

---

## CLI Tools Usage / 附带脚本用法

```bash
# Lint a 64x64 Minecraft skin (Slim 3px Alex or Classic 4px Steve)
python3 scripts/lint_skin.py path/to/skin.png --expect slim

# Render a 5-view 3D preview sheet
python3 scripts/render_skin_preview.py path/to/skin.png path/to/preview_3d.png
```

---

## Repository Structure / 目录结构

```text
minecraft-skin-designer/
├── SKILL.md                       # Main Agent Skill instructions & workflow
├── LICENSE                        # MIT License
├── README.md                      # Documentation (EN / ZH)
├── assets/
│   └── palettes.json              # Curated luminous skin, hair, and fabric ramps
├── references/
│   ├── pixel-craft-rules.md       # Empirical 64x64 pixel-art & 3D Hat rules
│   └── community-styles.md        # Aesthetic archetypes & silhouette guides
└── scripts/
    ├── skin_lib.py                # Pure-stdlib 64x64 drawing, shading & overview helpers
    ├── lint_skin.py               # Automated UV & pixel-craft linter
    └── render_skin_preview.py     # Offline 3D 5-view renderer
```

---

## License

[MIT](./LICENSE)
