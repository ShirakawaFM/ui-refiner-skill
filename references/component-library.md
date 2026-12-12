# Lucian UX/UI Prompt 组件库指南（480 个交互组件）

来源：B 站视频《AI写的页面太土？480个组件免费抄》对应的开源项目。
线上画廊：https://lucianlabs.dev/uxui-prompt/ · 仓库：https://github.com/Seokwoooo/lucian-uxui-prompt
许可：MIT（c）2026 Seokwoooo，可个人及商用。**复制的每个组件顶部有一行署名注释，必须保留。**

## 库结构（编号即索引）

| 编号段 | 内容 | 典型例子 |
| --- | --- | --- |
| 401–480 | Essentials，生产就绪核心件（80 个） | Google/社交登录、Cookie 同意、Header/Footer、Hero、定价、FAQ、Toast、确认弹窗、日期选择、文件上传、商品卡、迷你购物车、AI Prompt 框、Agent 步骤、工具审批、签名板、颜色选择器、PIN 键盘 |
| 201–400 | 网站区块与动效（200 个） | 文字动效、Hero/背景、导航、滚动动效、内容区块、社会证明、电商定价、表单输入、App 界面、建站工具、光标悬停、促销奖励、数据动效 |
| 001–200 | 界面部件与工作屏（200 个） | 按钮、开关选择器、输入搜索、菜单标签、卡片内容、登录注册、提示反馈、加载进度、空/错误状态、组件图表、布局日程设计、文档编辑、分析数据、工作流系统 |

共 27 个分类。每个组件：**明暗双主题、支持鼠标/触摸/键盘、支持 reduced-motion、零依赖**。

## 用脚本检索（首选）

脚本位置：`scripts/lucian.py`（离线检索目录 + 在线下载代码）

```bash
# 列出 27 个分类及数量
python scripts/lucian.py cats

# 中文检索（内置中英映射，离线可用）
python scripts/lucian.py search 按钮 --limit 8
python scripts/lucian.py search 登录 --cat sign-in-sign-up
python scripts/lucian.py search "pricing card" --limit 5

# 查看单个组件元数据 / 带完整代码
python scripts/lucian.py show 401
python scripts/lucian.py show 401 --code

# 下载单个组件到文件
python scripts/lucian.py get 401 --out ./google-login.html

# 下载主题变量（任何组件都依赖它）
python scripts/lucian.py tokens --out ./ux-tokens.css

# 批量下载组件 + tokens.css 到一个目录
python scripts/lucian.py fetch 401 402 403 --out ./components
```

本地目录快照在 `assets/catalog-en.tsv`（480 行，含 id/分类/标题/标签/形状/摘要），**离线可直接 grep**。
在线 API 根地址：`https://lucianlabs.dev/uxui-prompt/api/v1/en`，路径 `{lang}/e/{id}.txt`、`{lang}/tokens.css`。

## 移植规则（必须遵守）

1. **先看现状，再移植。** 检查项目的框架（React/Vue/原生 HTML）、样式方案（Tailwind/CSS Modules/原生 CSS）、主题变量。不要盲目粘贴。
2. **主题变量映射。** 组件的配色全部来自 `--ux-*` token（如 `--ux-page`、`--ux-surface`、`--ux-ink`、`--ux-line`、`--ux-accent`、`--ux-mint`、`--ux-warn`、`--ux-danger`、`--ux-grad`、`--ux-ease`、`--ux-spring`）。移植时把项目已有主题变量映射到这些 token，或把 tokens.css 纳入项目。
3. **样式隔离。** 每个组件的 CSS 选择器都 scoped 在 `.uNNN` 下，脚本通过 `document.currentScript.previousElementSibling` 找根节点，不会互相污染。移植到框架时保留这个隔离，转成组件作用域样式。
4. **尺寸适配。** `shape` 为 `square` 或 `tall`，部分组件 `fluid`（宽度跟随容器）。放进真实页面时通常要去掉演示用的固定宽高，改为 100% 或自适应。
5. **文案本地化。** 组件默认英文/韩文，用 `@en` 的 map 或手动翻译改为项目语言。
6. **保留署名注释。** MIT 要求保留顶部一行 credit。
7. **验证降级。** 确认 reduced-motion、键盘焦点、触摸、明暗主题都正常。

## 交付前自检

- [ ] 只移植了需要的组件，没有整库塞进项目
- [ ] token 已映射到项目主题，页面配色统一
- [ ] 演示宽高已改为生产尺寸
- [ ] 文案已本地化
- [ ] 署名注释保留
- [ ] 四端验证通过（鼠标/键盘/触摸/读屏）
