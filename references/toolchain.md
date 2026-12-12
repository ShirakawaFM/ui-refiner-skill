# 工具链地图 — 视频2的 17 个开源库怎么用

来源：B 站视频《AI写网页一眼假？近115万星17个开源库》。按实战四步分组，标注每个库解决什么、何时用、与本 skill 的关系。

**星标数为视频发布时（2026-12）的大约值，会变化，以仓库实时为准。**

## 第一步：审美与动效技能包（4 个）— 开工前先挂上

| 库 | 解决什么 | 何时用 |
| --- | --- | --- |
| UI UX Pro Max | 按行业定配色字体，生成设计系统（194 行业规则 / 194 色板 / 74 字体组合 / 80 风格） | 新项目开工定调，见 `design-system.md` 路径 A |
| Taste Skill（Leonxlnx/taste-skill） | 艺术指导，戒掉模板味，参考图 + 浏览器验收 | 从零拼落地页、需要参考图时 |
| Emil Kowalski Skills | 微交互动效，调准弹簧曲线 | 交互手感、spring 参数 |
| Impeccable（pbakaus/impeccable，约12.5万星） | critique 打分 + audit 分级 + 63 条确定性 slop 检测 | 写完后的质检，见 `anti-slop.md` |

## 第二步：高命中率主力底座（5 个）— 写页面的地基

| 库 | 解决什么 | 何时用 |
| --- | --- | --- |
| Penpot | 画原型导代码 | 需要先出原型再落地 |
| shadcn/ui | 组件源码拷进项目随便改，不是黑盒依赖 | 业务系统的按钮/表单/弹窗底座 |
| Tailwind CSS | 原子化样式，与 shadcn 配套 | 大多数新项目 |
| Radix UI | 无样式但可访问性完备的原语（焦点、键盘、ARIA） | 需要下拉/对话框/-tabs 且要无障碍 |
| Lucide | 统一线性图标集 | 替换 Emoji 和彩色图标砖 |

## 第三步：微交互与高频控件（6 个）

| 库 | 解决什么 | 何时用 |
| --- | --- | --- |
| Motion（motion.dev） | 主动画库，弹簧、手势、布局动画 | 全站动效基础 |
| Magic UI | 炫酷首屏与光效卡片 | 落地页 hero、展示型区块 |
| Floating UI | 悬浮菜单/气泡防溢出定位 | 下拉、tooltip、popover |
| Sonner | 丝滑轻提示 toast | 操作反馈 |
| dnd kit | 看板拖拽 | 任务板、排序列表 |
| Recharts | React 数据图表 | dashboard 图表 |

## 第四步：预览与自动验收（2 个）— 让智能体自己查

| 库 | 解决什么 | 何时用 |
| --- | --- | --- |
| Storybook | 单独调组件各状态（hover/loading/error 等） | 组件库开发、遍历状态 |
| Playwright | 智能体开真实浏览器点击、截图、查排版，修好再交付 | 交付前自动验收，本 skill 的强推荐项 |

Playwright 是本 skill 任务完善流程里"浏览器验收"一层的首选工具。若用户环境有 Node，可建议 `npx playwright` 截图核对；否则用文件预览人工核对。

## 视频没列但同样值得知道（社区补充）

| 库 | 定位 |
| --- | --- |
| unslop（heydamir/unslop，约2.9万星） | 审计已有页面的 slop，按 spacing→color→icons→copy→type→layout 改造 |
| awesome-design-md（VoltAgent，约13.5万星） | 134 套大厂 DESIGN.md，换皮肤 |
| Stitch Skills（google-labs-code） | 谷歌官方设计技能包，从头画原型更规范 |
| Hallmark（Nutlope） | 从主题材料做新页并在真浏览器 lint 机器味 |

## 新手黄金组合（视频原话）

不想一次装齐，先配这四个就够打：
**UI UX Pro Max + Impeccable + shadcn/ui + Playwright**
→ 分别覆盖：定调 / 质检 / 底座 / 验收。

## 与 480 组件库（视频1）的互补关系

| 维度 | 视频1：Lucian 480 组件 | 视频2：17 个库 |
| --- | --- | --- |
| 强项 | 即取即用的交互组件源码，中文检索，离线目录 | 审美定调、质检规则、无障碍底座、自动验收 |
| 弱项 | 不负责整站定调，无自动验收，需自己映射主题 | 偏工具/规范，现成炫酷零件相对少 |
| 在 skill 中的角色 | 零件层（`scripts/lucian.py`） | 定调层 + 质检层 + 验收层（`design-system.md` / `anti-slop.md`） |

组合打法：**先用视频2定调并定规矩 → 用视频1的组件库填零件 → 再用视频2的 Playwright/Impeccable 验收。**

## 选用原则

- 这些绝大多数是给 Claude Code / Codex / Cursor 等编程工具装的技能包或 npm 库，**不是本 skill 的内置依赖**。本 skill 只内置方法论（清单与流程）和可离线检索的组件目录。
- 只在用户明确要求、或环境已具备时才推荐安装具体库；不要擅自替用户装一堆工具。
- 小白用户优先走内置清单 + 480 组件库，零配置即可见效。
