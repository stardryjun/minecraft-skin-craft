# Minecraft Skin Designer（Minecraft 64×64 皮肤设计 Agent Skill）

一个**零第三方依赖**的 Minecraft 皮肤设计 Agent Skill。它把社区高赞皮肤的像素工艺、离线 3D 五视图渲染器和自动化像素质检脚本打包成一套可复用的工作流，让 AI Agent（Claude Code、Cursor、Codex、Gemini 等）能够稳定生成**可直接导入游戏的 64×64 RGBA 皮肤**（支持 `Slim 3px Alex` 与 `Classic 4px Steve`）。

## 为什么做这个 Skill

直接让大模型“画一张 Minecraft 皮肤”通常会踩一堆经典坑：

- **UV 贴图错位**：把 Slim（3px 细臂）的透明列画满，导致导入游戏被误判成 Classic 粗臂；或者左右手、上下底面镜像颠倒。
- **外层皮肤（Hat Overlay）失效或厚重**：要么同色外层画在平脸内部完全看不见，要么全头糊满变成“大头盔”，或者在太阳穴/侧面错误复制出肉色悬浮块。
- **刘海发糊、眼睛千篇一律**：前额刘海色差跳变像棋盘格，或者所有角色都套同一套“上深下浅 2×2 大眼”模板，完全没有角色辨识度。
- **四肢“大片描边”**：手臂、腿部、裸露皮肤逐行左右包暗边（pillow-shading），在 3D 视角下显得又脏又糊。
- **后脑勺模板复读**：多角色批量生成时，每个人后脑勺都是完全一样的“上面两个小揪揪”。
- **只出图不自检**：生成完直接交付，不渲染 3D 视图、也不检查接缝与像素问题。

本 Skill 把这些问题全部拆解成了**可执行的三阶段像素工艺 + 自动化 Lint 拦截 + 离线 3D 闭环自检**。

## 核心特性

- **纯 Python 3 标准库，零外部依赖**：不依赖 Pillow、NumPy 或任何 Node 构建环境，只要本机有 Python 3 就能完整运行绘皮、质检与 3D 渲染。
- **基于社区实测的三阶段工艺（`references/pixel-craft-rules.md`）**：
  1. **Pass 1 头部优先**：低反差顺滑底层发丝（非正面 100% 覆发无裸肤）、3D 棱边包裹外层（要求 8 条头部棱边连续率 `>= 85%`）、6 种非重复后脑勺 3D 造型方案、多变且符合角色年龄气质的社区眼型画法、干净对称的 `r7` 下巴（不硬画歪嘴）。
  2. **Pass 2 服装剪裁**：先靠领口、衣襟、袖口、腰封、褶皱、堆堆袜、靴筒等真实结构打破单调，再配合克制的 `Jacket / Sleeve / Pants Overlay` 做局部立体层。
  3. **Pass 3 局部结构阴影与配色纪律**：通透低饱和配色（避免死黑 `#000000` 和死白 `#FFFFFF`），严格禁止四肢与裸肤双侧描边，只在衣领下、袖口下、肘膝折痕、靴缘等真实遮挡处落阴影。
- **4 套内置社区审美预设（`references/community-styles.md`）**：
  - LittleSkin / B 站日系与国风柔和氛围感
  - PlanetMinecraft / Skindex 欧美高对比质感像素风
  - NameMC 极简街头与现代日常风
  - 经典奇幻 RPG / 盔甲冒险风
- **7 项自动化像素质检（`scripts/lint_skin.py`）**：
  1. 64×64 RGBA 尺寸、透明度与 `Slim / Classic` UV 体型校验
  2. 头部 8 条 3D 棱边外层接缝连续率检测（`< 85%` 告警）
  3. 非正面（顶/背/侧）同色隐形内嵌外层占比检测（`> 30%` 告警）
  4. `HatFront r5` 鼻梁双格遮挡检测（防止刘海把双眼中间堵死）
  5. `HatFront r1..r3` 刘海横向亮度跳变检测（`> 15` 告警，防止棋盘格/锯齿感）
  6. 四肢双侧描边（Pillow-Shading）检测（逐行扫描双臂与双腿，左右边缘同时比中间暗即告警）
  7. 非正面外层肉色泄漏检测 & `BaseFront r7` 下巴/嘴部左右不对称检测
- **离线 3D 五视图与多套总览渲染（`scripts/render_skin_preview.py` / `scripts/skin_lib.py`）**：自动渲染前 3/4、正面、后 3/4、背面、纯底层正面共 5 个视角，并支持多角色总览拼图。
- **强制闭环自检（Step 4 Look-Critique-Revise）**：要求 Agent 每次生成后先跑质检、再渲染 3D 视图并亲自检查每个角度的观感，有瑕疵就自动改脚本重跑，直到零告警且观感过关再交付。

## 安装方式

本 Skill 遵循开放的 `SKILL.md` 规范，**直接通过 GitHub 仓库分发，无需发布到 npm**。

### 方式一：通用一键安装（推荐）

适用于 Claude Code、Cursor、Codex、Gemini CLI 等支持 Agent Skills 的主流工具：

```bash
npx skills add <你的GitHub用户名>/minecraft-skin-designer
```

### 方式二：Git 手动克隆（无需 Node.js）

直接克隆到你所用工具的技能目录即可：

```bash
# Claude Code 全局安装
git clone https://github.com/<你的GitHub用户名>/minecraft-skin-designer.git ~/.claude/skills/minecraft-skin-designer

# 项目级安装（适用于 Cursor / 通用 Agent）
git clone https://github.com/<你的GitHub用户名>/minecraft-skin-designer.git .agents/skills/minecraft-skin-designer
```

## 使用方法

### 1. 在 AI Agent 中直接对话使用

安装完成后，直接描述你想做的角色即可，例如：

- “用 minecraft-skin-designer 帮我做一套 Slim 细臂的深海观测员皮肤，深海军蓝大衣配铜色护目镜。”
- “参考 LittleSkin 国风审美，做一组 3 个不同发型的原创古风角色皮肤，输出 3D 五视图和总览图。”
- “帮我检查并修复这张 64×64 皮肤的刘海和四肢描边问题。”

Agent 会自动按 `SKILL.md` 的五步流程执行：锁定体型与风格 → 编写纯标准库生成脚本 → 跑 `lint_skin.py` 质检 → 渲染 3D 五视图并自检精修 → 整理游戏可用 PNG 与预览图交付。

### 2. 单独调用附带的命令行工具

即使不通过 AI，也可以直接用本仓库的脚本来质检或预览你自己的 Minecraft 皮肤：

```bash
# 自动化质检（--expect 可选 slim 或 classic）
python3 scripts/lint_skin.py path/to/skin.png --expect slim

# 生成 3D 自检五视图（可选 --slim 或 --wide 强制指定体型）
python3 scripts/render_skin_preview.py path/to/skin.png path/to/preview_3d.png
```

## 目录结构

```text
minecraft-skin-designer/
├── SKILL.md                       # Skill 核心工作流与强约束规范
├── README.md                      # 项目说明文档
├── LICENSE                        # MIT 开源协议
├── .gitignore                     # Git 忽略配置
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

## 开源协议

本项目基于 [MIT License](./LICENSE) 开源，欢迎自由使用、修改与二次分发。
