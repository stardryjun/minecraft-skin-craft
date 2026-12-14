# Minecraft Skin Craft _(minecraft-skin-craft)_

[![standard-readme compliant](https://img.shields.io/badge/readme%20style-standard-brightgreen.svg?style=flat-square)](https://github.com/RichardLitt/standard-readme)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](./LICENSE)
[![Python](https://img.shields.io/badge/Python-3.x%20Stdlib%20Only-3776AB.svg?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

**English** | [简体中文](README_zh.md)

A zero-dependency Agent Skill for designing Minecraft 64×64 skins, with built-in pixel-craft rules, automated linting, and offline 3D five-view rendering.

It packages pixel-craft techniques distilled from highly upvoted community skins, an offline 3D five-view renderer, and automated pixel-quality linting into a reusable workflow — enabling AI Agents (Claude Code, Cursor, Codex, Gemini CLI, etc.) to reliably generate **64×64 RGBA skins that can be imported directly into the game**.

## Table of Contents

- [Background: Why This Skill Exists](#background-why-this-skill-exists)
- [Installation](#installation)
- [Usage](#usage)
- [Showcase](#showcase)
- [Key Features](#key-features)
- [Repository Structure](#repository-structure)
- [Known Limitations](#known-limitations)
- [Contributing](#contributing)
- [License](#license)

## Background: Why This Skill Exists

- **Easy to misroute to AI image generation**: Multimodal LLMs often misunderstand the request and call diffusion models to draw an image, which cannot produce a usable skin file that follows the 64×64 UV specification.
- **Misaligned UV mapping**: Confused coordinates for body parts, flipped front/back faces, or incorrect overlay coverage.
- **Lacking aesthetics and depth**: Harsh color blocks, excessive outlines, and distorted lighting make the skin look like a cheap pixel collage.
- **No visual verification**: AI can only write pixel arrays blindly and cannot intuitively "see" how the finished skin actually looks on the 3D model.

This Skill breaks all these problems down into an **executable three-pass pixel craft + automated lint gates + offline 3D closed-loop self-check**.

## Installation

### Option 1: Universal One-Line Install (Recommended)

Works with mainstream Agent Skills-compatible tools such as Claude Code, Cursor, Codex, and Gemini CLI:

```bash
npx skills add stardryjun/minecraft-skin-craft
```

### Option 2: Manual Git Clone (No Node.js Required)

Simply clone into the skills directory of your tool:

```bash
# Claude Code global install
git clone https://github.com/stardryjun/minecraft-skin-craft.git ~/.claude/skills/minecraft-skin-craft

# Project-level install (for Cursor / generic Agents)
git clone https://github.com/stardryjun/minecraft-skin-craft.git .agents/skills/minecraft-skin-craft
```

## Usage

### 1. Chat Directly in Your AI Agent

> Note: The Skill identifier registered in `SKILL.md` is `minecraft-skin-craft`. You can mention that name in conversation or simply describe your need to trigger it.

Once installed, just describe the character you want:

- "Use `minecraft-skin-craft` to make moe-fied MC skins of the Big Three AI models for me."
- "With LittleSkin's Chinese-style aesthetic as reference, create a set of 3 original ancient-style character skins with different hairstyles, and output 3D five-view and overview sheets."
- "Help me check and fix the bangs and limb outlining issues in this 64×64 skin."

The Agent automatically follows the five-step workflow in `SKILL.md`: lock body type and style → write a pure-stdlib generation script → run `lint_skin.py` for quality checks → render 3D five-view sheets and self-critique/refine → deliver game-ready PNGs and preview images.

### 2. Use the Bundled CLI Tools Standalone

Even without AI, you can use the scripts in this repository to lint or preview your own Minecraft skins directly:

```bash
# Automated lint (--expect accepts slim or classic)
python3 scripts/lint_skin.py path/to/skin.png --expect slim

# Generate 3D self-check five-view sheet (--slim or --wide to force a body type)
python3 scripts/render_skin_preview.py path/to/skin.png path/to/preview_3d.png
```

## Showcase

All skins below were generated **from a single prompt** using this Skill and captured automatically by script, with no manual retouching:

![ChatGPT Girl (Slim) 3D five-view preview](previews/01_ChatGPT娘（Slim）_3D预览.png)

![Claude Girl (Slim) 3D five-view preview](previews/02_Claude娘（Slim）_3D预览.png)

![Gemini Girl (Slim) 3D five-view preview](previews/03_Gemini娘（Slim）_3D预览.png)

## Key Features

- **Pure Python 3 standard library, zero external dependencies, no MCP required**: No Pillow, NumPy, or any Node build environment; Python 3 alone is enough to run skin drawing, linting, and 3D rendering.
- **Trained on real, highly upvoted community skins (`references/pixel-craft-rules.md`)**:
  1. **Proper overlay-layer mindset**: AI often fails to grasp the accent role of the outer layer (Overlay) and tends to cover large areas of the base skin with it, degrading the look; this Skill guides AI to use overlays as tasteful 3D accents.
  2. **Strong costume design**: Combines garment tailoring structure with lighting/shading understanding to avoid large flat same-color blocks that look like a puppet.
  3. **Avoids harsh color blocks**: Addresses AI's tendency to wrap limbs in outlines and its poor handling of natural shadows; this Skill enforces more natural light-dark transitions.
  4. **Timely revision**: AI can quickly inspect generated results with the bundled scripts and iterate accordingly.
- **4 built-in community aesthetic presets (`references/community-styles.md`)**:
  - LittleSkin / Japanese and Chinese-style soft atmosphere
  - PlanetMinecraft / Skindex Western high-contrast textured pixel style
  - NameMC minimalist streetwear and modern casual style
  - Classic fantasy RPG / armored adventure style
- **7 automated pixel-quality checks (`scripts/lint_skin.py`)**:
  1. 64×64 RGBA dimensions, transparency, and `Slim / Classic` UV body-type validation
  2. 3D head-edge overlay seam continuity across all 8 edges
  3. Invisible interior overlay ratio on non-front faces (top/back/sides)
  4. `HatFront r5` nose-bridge double-pixel obstruction check
  5. `HatFront r1..r3` horizontal bangs luminance jump check
  6. Limb bilateral outlining (Pillow-Shading) check
  7. Non-front overlay skin-tone leak check & `BaseFront r7` chin/mouth left-right asymmetry check
- **Offline 3D five-view and multi-character overview rendering (`scripts/render_skin_preview.py` / `scripts/skin_lib.py`)**: A lightweight bundled script that needs no launcher; import a skin file to automatically render 5 views — front 3/4, front, back 3/4, back, and base-layer front — with multi-character overview contact sheets.
- **Mandatory closed-loop self-check (Step 4 Look-Critique-Revise)**: After generation, the Agent inspects the 3D renders and reworks them, so AI is no longer "drawing blind".

## Repository Structure

```text
minecraft-skin-craft/
├── SKILL.md                       # Core Skill workflow and strict constraints
├── README.md                      # Project documentation (English)
├── README_zh.md                   # Project documentation (Simplified Chinese)
├── LICENSE                        # MIT License
├── .gitignore                     # Git ignore rules
├── previews/                      # One-prompt 3D five-view showcase of the Big Three AI models
│   ├── 01_ChatGPT娘（Slim）_3D预览.png
│   ├── 02_Claude娘（Slim）_3D预览.png
│   └── 03_Gemini娘（Slim）_3D预览.png
├── assets/
│   └── palettes.json              # Preset skin tones, hair colors, and low-saturation fabric ramps
├── references/
│   ├── pixel-craft-rules.md       # 64×64 pixel craft, 3D overlay, and anti-repetition rules
│   └── community-styles.md        # 4 mainstream community aesthetic style guides
└── scripts/
    ├── skin_lib.py                # Pure-stdlib pixel drawing, shading, overlay sculpting, overview library
    ├── lint_skin.py               # 7 automated UV and pixel-craft lint checks
    └── render_skin_preview.py     # Offline 3D five-view renderer
```

## Known Limitations

- **Limited training samples**: Rules were distilled from 60+ highly upvoted community skins, so the patterns may be confined to the stylistic range of that sample set.
- **Aesthetics carry the author's subjective taste**: Sample selection criteria were set by the author and may not suit everyone's preferences; you are very welcome to extend and fine-tune on top of this project to build a more general skin-making Skill.
- **Model prefers non-minimalist style**: To avoid large flat same-color empty areas, the Agent tends by default to enrich the image with outfit details and layered lighting rather than a minimalist flat style; if you want a minimalist look, specify it explicitly in your prompt.

## Contributing

Feel free to report bugs, ask questions, or share aesthetic/rule suggestions via [GitHub Issues](https://github.com/stardryjun/minecraft-skin-craft/issues).

Pull Requests are welcome, especially:

- New community aesthetic style presets (`references/community-styles.md`) or palette extensions (`assets/palettes.json`)
- Richer pixel-craft rules and lint checks (`references/pixel-craft-rules.md`, `scripts/lint_skin.py`)
- Improvements to offline 3D rendering and drawing libraries (`scripts/render_skin_preview.py`, `scripts/skin_lib.py`)

Before submitting a PR, please use `scripts/lint_skin.py` and `scripts/render_skin_preview.py` to verify that the relevant scripts and example skins run correctly.

## License

[MIT](LICENSE) © 2026 Charlie Louis
