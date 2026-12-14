# Minecraft Skin Craft _(minecraft-skin-craft)_

[![standard-readme compliant](https://img.shields.io/badge/readme%20style-standard-brightgreen.svg?style=flat-square)](https://github.com/RichardLitt/standard-readme)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](./LICENSE)
[![Python](https://img.shields.io/badge/Python-3.x%20Stdlib%20Only-3776AB.svg?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

[English](README.md) | **简体中文**

一个零第三方依赖的 Minecraft 64×64 皮肤设计 Agent Skill，内置像素工艺规范、自动质检与离线 3D 五视图渲染。

它把社区高赞皮肤的像素工艺、离线 3D 五视图渲染器和自动化像素质检脚本打包成一套可复用的工作流，让 AI Agent（Claude Code、Cursor、Codex、Gemini CLI 等）能够稳定生成**可直接导入游戏的 64×64 RGBA 皮肤**。

## 目录

- [背景：为什么做这个 Skill](#背景为什么做这个-skill)
- [安装方式](#安装方式)
- [使用方法](#使用方法)
- [效果预览](#效果预览)
- [核心特性](#核心特性)
- [目录结构](#目录结构)
- [已知局限](#已知局限)
- [贡献指南](#贡献指南)
- [开源协议](#开源协议)

## 背景：为什么做这个 Skill

- **容易误用 AI 生图**：具有多模态能力的大模型常误解需求并调用扩散模型（Diffusion）画图，无法产出符合 64×64 UV 规范的可用皮肤文件。
- **UV 贴图错位**：身体各部位坐标混淆、正反面颠倒或外层（Overlay）覆盖异常。
- **缺乏审美与层次感**：色块生硬、过度描边、明暗关系失真，看起来像廉价的像素拼接。
- **缺少视觉验证**：AI 只能盲写像素数组，无法直观“看到”成品在 3D 模型上的实际表现。

本 Skill 把这些问题全部拆解成了**可执行的三阶段像素工艺 + 自动化 Lint 拦截 + 离线 3D 闭环自检**。

## 安装方式

### 方式一：通用一键安装（推荐）

适用于 Claude Code、Cursor、Codex、Gemini CLI 等支持 Agent Skills 的主流工具：

```bash
npx skills add stardryjun/minecraft-skin-craft
```

### 方式二：Git 手动克隆（无需 Node.js）

直接克隆到你所用工具的技能目录即可：

```bash
# Claude Code 全局安装
git clone https://github.com/stardryjun/minecraft-skin-craft.git ~/.claude/skills/minecraft-skin-craft

# 项目级安装（适用于 Cursor / 通用 Agent）
git clone https://github.com/stardryjun/minecraft-skin-craft.git .agents/skills/minecraft-skin-craft
```

## 使用方法

### 1. 在 AI Agent 中直接对话使用

> 注：`SKILL.md` 中注册的 Skill 标识名为 `minecraft-skin-craft`，在对话中可直接提及该名称或直接描述需求触发。

安装完成后，直接描述你想做的角色即可：

- “用 `minecraft-skin-craft` 帮我做御三家的娘化 MC 皮肤。”
- “参考 LittleSkin 国风审美，做一组 3 个不同发型的原创古风角色皮肤，输出 3D 五视图和总览图。”
- “帮我检查并修复这张 64×64 皮肤的刘海和四肢描边问题。”

Agent 会自动按 `SKILL.md` 的五步流程执行：锁定体型与风格 → 编写纯标准库生成脚本 → 运行 `lint_skin.py` 质检 → 渲染 3D 五视图并自检精修 → 整理游戏可用 PNG 与预览图交付。

### 2. 单独调用附带的命令行工具

即使不通过 AI，也可以直接用本仓库的脚本来质检或预览你自己的 Minecraft 皮肤：

```bash
# 自动化质检（--expect 可选 slim 或 classic）
python3 scripts/lint_skin.py path/to/skin.png --expect slim

# 生成 3D 自检五视图（可选 --slim 或 --wide 强制指定体型）
python3 scripts/render_skin_preview.py path/to/skin.png path/to/preview_3d.png
```

## 效果预览

以下皮肤均通过本 Skill **一句话生成**，由脚本自动拍照，未经过人工处理：

![ChatGPT 娘（Slim）3D 五视图预览](previews/01_ChatGPT娘（Slim）_3D预览.png)

![Claude 娘（Slim）3D 五视图预览](previews/02_Claude娘（Slim）_3D预览.png)

![Gemini 娘（Slim）3D 五视图预览](previews/03_Gemini娘（Slim）_3D预览.png)
## 核心特性

- **纯 Python 3 标准库，零外部依赖，无需 MCP**：不依赖 Pillow、NumPy 或任何 Node 构建环境，只需要 Python 3 即可完整运行绘皮、质检与 3D 渲染。
- **基于社区高赞皮肤实测训练（`references/pixel-craft-rules.md`）**：
  1. **正确的外层皮肤观念**：AI 生成皮肤时常分不清外层（Overlay）的点缀作用，容易用外层大片覆盖底层皮肤导致观感变差；本 Skill 引导 AI 合理使用外层做立体点缀。
  2. **服装设计优秀**：兼具服装剪裁结构与光影理解，避免皮肤中出现大面积同色块的木偶感。
  3. **避免生硬色块**：针对 AI 喜欢给四肢包绕描边且不善处理自然阴影的问题，本 Skill 约束了更自然的明暗过渡。
  4. **及时修改**：AI 可通过自带脚本快速检查生成结果，并据此迭代微调。
- **4 套内置社区审美预设（`references/community-styles.md`）**：
  - LittleSkin / 日系与国风柔和氛围感
  - PlanetMinecraft / Skindex 欧美高对比质感像素风
  - NameMC 极简街头与现代日常风
  - 经典奇幻 RPG / 盔甲冒险风
- **7 项自动化像素质检（`scripts/lint_skin.py`）**：
  1. 64×64 RGBA 尺寸、透明度与 `Slim / Classic` UV 体型校验
  2. 头部 8 条 3D 棱边外层接缝连续率检测
  3. 非正面（顶/背/侧）同色隐形内嵌外层占比检测
  4. `HatFront r5` 鼻梁双格遮挡检测
  5. `HatFront r1..r3` 刘海横向亮度跳变检测
  6. 四肢双侧描边（Pillow-Shading）检测
  7. 非正面外层肉色泄漏检测 & `BaseFront r7` 下巴/嘴部左右不对称检测
- **离线 3D 五视图与多套总览渲染（`scripts/render_skin_preview.py` / `scripts/skin_lib.py`）**：自带简易脚本，无需启动器即可导入皮肤文件自动渲染前 3/4、正面、后 3/4、背面、纯底层正面共 5 个视角，并支持多角色总览拼图。
- **强制闭环自检（Step 4 Look-Critique-Revise）**：生成后交由 Agent 查看 3D 渲染图并返工，让 AI 不再“盲画”。

## 目录结构

```text
minecraft-skin-craft/
├── SKILL.md                       # Skill 核心工作流与强约束规范
├── README.md                      # 项目说明文档（英文）
├── README_zh.md                   # 中文说明文档
├── LICENSE                        # MIT 开源协议
├── .gitignore                     # Git 忽略配置
├── previews/                      # 一句话生成的御三家 3D 五视图效果预览
│   ├── 01_ChatGPT娘（Slim）_3D预览.png
│   ├── 02_Claude娘（Slim）_3D预览.png
│   └── 03_Gemini娘（Slim）_3D预览.png
├── assets/
│   └── palettes.json              # 预设肤色、发色与低饱和布料色阶库
├── references/
│   ├── pixel-craft-rules.md       # 64×64 像素工艺、3D 外层与防重复细则
│   └── community-styles.md        # 4 套社区主流审美风格指南
└── scripts/
    ├── skin_lib.py                # 纯标准库像素绘制、色阶生成、外层雕刻与总览拼图库
    ├── lint_skin.py               # 7 项自动化 UV 与像素工艺质检脚本
    └── render_skin_preview.py     # 离线 3D 五视图渲染器
```

## 已知局限

- **训练样本量有限**：规则提炼基于六十余款社区高赞皮肤，总结出的规律可能局限于这批样本的风格范围。
- **审美带有作者主观偏好**：样本挑选标准由作者决定，不一定符合所有人的审美偏好；非常欢迎在本项目基础上继续扩展和微调，沉淀出更通用的皮肤制作 Skill。
- **模型偏好非极简风格**：为了避免出现大片同色空白，Agent 默认倾向通过服饰细节与光影层次来丰富画面，而非极简扁平风；如需极简风格，可通过提示词显式指定。

## 贡献指南

欢迎通过 [GitHub Issues](https://github.com/stardryjun/minecraft-skin-craft/issues) 反馈 Bug、提出问题或分享审美/规则建议。

本项目欢迎 Pull Request，尤其是：

- 新的社区审美风格预设（`references/community-styles.md`）或色板扩展（`assets/palettes.json`）
- 更丰富的像素工艺规律与质检规则（`references/pixel-craft-rules.md`、`scripts/lint_skin.py`）
- 离线 3D 渲染与绘图库改进（`scripts/render_skin_preview.py`、`scripts/skin_lib.py`）

提交 PR 前，请先使用 `scripts/lint_skin.py` 与 `scripts/render_skin_preview.py` 验证相关脚本与示例皮肤可正常运行。

## 开源协议

[MIT](LICENSE) © 2026 Charlie Louis
