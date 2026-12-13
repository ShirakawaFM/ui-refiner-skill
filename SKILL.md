---
name: ui-refiner
description: 精修 AI 生成的页面并完善任务交付，并在首次编写任何 UI 页面时主动套用全部规则（无需用户先提出不满）。当用户要"写页面/做网页/做个网站/做个 landing page/写个前端/做个界面"，或说"页面太土/一眼AI/蓝紫塑料味/没设计感/不好看"、"加点动效"、"洗掉AI味"、"完善一下"、"收尾"、"检查有没有做完"时使用；也用于从 480 个现成交互组件库中检索、下载并移植组件（登录、按钮、定价、表单、图表、空状态、滚动动效等）；还用于任何任务开工前的构思、搜索 GitHub 相似项目、询问用户是否复用现成方案，以及用 video-digest 读取 B 站/抖音/YouTube/本地视频内容、参考 dsh-claude-preset 的执行效率实践。整合多路资源：480 组件库做零件，17 个开源库做定调与验收，GitHub 先例与 mattpocock 工程纪律做前置复用，agent 预设做提速省 token，video-digest 做视频资料获取。This skill should be used proactively whenever any UI page is first created, as well as for refining UI quality, removing AI-looking slop, completing and verifying a task, checking for existing solutions, or digesting videos.
agent_created: true
---

# UI 精修师（ui-refiner）

## 概述

把"能用但粗糙"的页面打磨成"能交付"的成品，并把任务从"做完了"推进到"可交付"。

内建三路互补能力：
- **前置层** — 开工前先构思、去 GitHub 找相似先例、一次问到位，避免重造轮子和反复打扰用户（mattpocock 工程纪律 + GitHub 学霸大脑）。
- **零件层** — 480 个免费交互组件（Lucian UX/UI Prompt，MIT），中文检索、离线目录、在线下载源码，直接移植。
- **规矩层** — 反"塑料味"清单、设计系统定调、17 库工具链地图、浏览器验收，解决"一眼 AI"的病根；另有图表精细化硬参数、中英文文案黑名单逐条替换、Figma 设计稿执行映射（de-ai-ui 四步法增量）。

四大工作流：任务前置（工作流零）→ 组件检索 → UI 精修 → 任务完善。下载走 mirrors.md 的镜像备份策略，保证国内速度。

## 最重要：主动套用，不等用户提出

**本 skill 的规则是默认行为，不是等用户抱怨"太土"才启动的补救措施。**
首次写任何 UI 页面，就必须主动、完整地在开工前套用本 skill 的规则，无需用户先提出任何不满或要求。用户说"帮我写个页面"就已经触发，不要傻等到他说"页面太土"才想起定调和反 slop。

首次写 UI 的强制动作（不用问用户，直接做）：
1. 工作流零：内部构思 + 搜相似先例（发现相似仍需询问用户，这是唯一的例外）
2. 设计系统定调：先产出 7 项写进 `DESIGN.md`（工作流二第 2 步）
3. 反 slop 清单：把 `anti-slop.md` 的信号当作开工红线，从第一行代码就避开（不要等写完再改）
4. 组件库优先：需要控件/区块时先查 480 组件库，别手写廉价按钮
5. 六态齐全：hover/focus/loading/success/error/disabled 从设计阶段就纳入
6. 交付前验收：浏览器截图 + 五层验证

区别只在：用户主动要求精修时是"返工模式"，首次写 UI 时是"预防模式"——规则相同，时机提前。

## 触发判断

| 用户说法 | 走哪条流程 |
| --- | --- |
| "写个页面 / 做网页 / 做个网站 / landing page / 写个前端 / 做个界面" | **首次写 UI：主动套用全部规则（预防模式）**，见上节 |
| "页面太土 / 一眼AI / 蓝紫塑料味 / 没设计感 / 洗掉AI味" | UI 精修（返工模式：先反 slop 诊断，再定调） |
| "加点动效 / 按钮太廉价 / 登录页高级点" | UI 精修（优先组件库换零件） |
| "图表太丑 / 柱状图折线图粗糙 / 热力图花哨" | UI 精修第 5 步（`charts-figma-craft.md` 图表参数） |
| "改 Figma 设计稿 / 按设计规范改画板" | UI 精修第 0 步（`charts-figma-craft.md` 的 Figma 映射，需 Figma MCP） |
| "文案太 AI / 全是套话感叹号 / 去掉 Emoji" | UI 精修第 1 步（短文案 `copy-blacklist.md`；长文 `lieflat-tone.md` + `humanizer-prose.md`） |
| "帮我改写这段话 / 去掉文章 AI 腔 / humanize" | `humanizer-prose.md` 四步改写（标信号→起草→核对事实→终稿） |
| "用 480 组件 / 抄个组件 / 找个 XX 组件" | 组件库检索 |
| "完善一下 / 收尾 / 检查有没有做完 / 交付" | 任务完善 |
| "看这个视频 / 读这个 B 站/抖音链接" | 工作流零第 1 步用 video-digest 获取资料 |
| 两者都提 | 任务完善（需求+功能）→ UI 精修 → 回归 |
| 任何新任务开工前 | 先跑工作流零（前置：构思→搜先例→一次问到位） |

## 核心原则：先定调，后零件，再验收

AI 页面的"塑料味"病根是**分布收敛**——需求模糊时模型坍缩回训练语料的高频均值解（紫蓝渐变 + 居中标题 + 三等宽卡片）。喊"高级点"只会开大渐变和阴影。所以顺序必须是：

1. **定调** → 先建设计系统，把模糊形容词变成精确 token 与约束（`design-system.md`）
2. **诊断** → 逐项找出 slop 信号（`anti-slop.md`）
3. **换零件** → 用组件库替换高影响部件（`component-library.md` + `scripts/lucian.py`）
4. **验收** → 真浏览器截图 + 反模式复查（`anti-slop.md` 检测器 + Playwright）

先结构后装饰，先状态后动效。一次只换 3–5 个高影响部件，全量替换会破坏原有逻辑。

## 工作流零：任务前置（任何任务开工前，最先执行）

详见 `references/preflight.md` 与 `references/engineering-discipline.md`。
核心：太阳底下没有新鲜事，先找先例再动手；前人栽树就必须问用户要不要乘凉。

1. **内部构思** — 不输出给用户。想清目标/边界/关键决策点/中英文搜索词/成功标准。
2. **搜相似先例（技能商店优先）** — **动手前先看有没有更方便的现成 skill**：先 `skillhub search <关键词>`（已装 2026.8.5，优先源），无匹配再查 GitHub 连接器/网络。发现现成 skill 必须询问用户是否用/是否装，同意才 `skillhub install <slug> --dir ~/.workbuddy/skills/`（必须带 --dir），不擅自装。按"完全匹配/部分匹配/无匹配"判断；按星标+更新时间+license+中文支持筛选；注意 CC BY-NC 等非商用许可。**还要多问一句：有没有为 AI/agent 重新设计过的窄工具**（小接口、语义化、可校验、自带验证），它常比"传统大工具+一堆文字约束"更省事不易错（`ai-native-tools.md`）。下载走 `mirrors.md`，看视频走 `video-digest.md`。
3. **一次性询问（硬性）** — 只要发现相似项目或现成 skill，必须告诉用户并询问。一条消息问全：① 找到什么（来源/版本/作用/风险）② 用现成的/借鉴自己写/从头做 ③ 借鉴范围 ④ 技术栈与交付形式 ⑤ 范围边界 ⑥ 推荐默认值。附带"用自己的话复述目标与要解决的问题"请用户确认（土豆姐的复述对齐，防理解跑偏）。禁止挤牙膏式一问一答，禁止瞒着不报，禁止未经询问整段搬别人代码或擅自安装。
4. **按回答执行** — 用现成则核对 license 保留署名做最小改造；借鉴则走工程纪律小步落地；从头做也要吸收其 issue 教训。
5. **执行铁律** — 同一问题 2 次尝试无进展立即换思路，仍不行如实报告；只在三种情况回头问用户（新先例影响方向 / 超出已问范围的拍板 / 两次换路仍失败），其余用默认值往下走。

## 工作流一：组件库检索（零件层）

脚本：`scripts/lucian.py`（零依赖，Python 3.7+）。细节见 `references/component-library.md`。

```bash
python scripts/lucian.py cats                          # 27 个分类
python scripts/lucian.py search 按钮 --limit 8         # 中文检索（离线可用）
python scripts/lucian.py search 登录 --cat sign-in-sign-up
python scripts/lucian.py show 401                      # 看元数据
python scripts/lucian.py get 401 --out ./google-login.html
python scripts/lucian.py tokens --out ./ux-tokens.css  # 主题变量
python scripts/lucian.py fetch 401 402 --out ./components
```

编号：401–480 生产就绪核心件 · 201–400 网站区块与动效 · 001–200 界面部件与工作屏。
本地目录 `assets/catalog-en.tsv` 离线可直接 grep；下载源码才需联网。

## 工作流二：UI 精修

> 预防模式（首次写 UI）：跳过"诊断已有页面"，直接把下面的规则当开工红线，从第一行代码就遵守。
> 返工模式（用户说太土）：先诊断已有页面再改。

0. **定载体** — 前端代码走本流程主路径；Figma 设计稿（配合 Figma MCP）先读 `charts-figma-craft.md` 的执行映射，克隆原稿留 Before/After 再改。**先继承原有深浅极性，不擅自反转**（与"明暗双主题"目标不冲突：双主题是目标，但不借精修之名强翻用户主题）。
1. **诊断 slop** — 读 `references/anti-slop.md`，逐项排查配色/布局/文案/动效/字体信号。用"删掉它用户会看不懂吗"判断哪些是纯噪音。文案层按篇幅分档：短标签/按钮/标题扫 `copy-blacklist.md` 的中英文黑名单；整段/长文（README、落地页正文）再按 `lieflat-tone.md` 判级、`humanizer-prose.md` 的 26 模式四步流程改写（英文最强，中文借结构不照搬词表）。
2. **定调** — 读 `references/design-system.md`，产出 7 项设计系统（Pattern/Style/Colors/Typography/KeyEffects/Avoid/Checklist），写入项目 `DESIGN.md`。**已有设计系统就复用，不要另起一套。** 需要可直接抄的量化值（8px 间距层级/中性灰阶 hex/圆角阶梯/字号字重）查 `charts-figma-craft.md`。
3. **定优先级** — 结构层级 → 配色质感 → 状态完整 → 动效手感 → 字体排版。
4. **选组件** — 每个要改的部件用工作流一检索 2–3 个候选，`show` 看摘要后挑选。按 `component-library.md` 移植规则：检查框架/样式/主题、映射 `--ux-*` token、保留样式隔离、改自适应尺寸、本地化文案、保留 MIT 署名。
5. **精修图表** — 若页面含数据图表，按 `charts-figma-craft.md` 改：柱状图叠层/45° 斜纹、折线平滑贝塞尔+垂直准星、热力图单主色明度阶梯、图例用真实区间数字。这是默认粗糙皮肤的高发区。
6. **补状态** — hover/focus/loading/success/error/disabled 六态齐全，明暗主题都正确；所有 KPI/金额/表格数字开 `tabular-nums`。
7. **验收** — 按 `anti-slop.md` 复查 slop；有 Node 环境用 Playwright 真浏览器截图核对；装了 Impeccable/unslop 则调用其检测。最后过 `ui-refinement.md` 验收门槛 + `charts-figma-craft.md` 的图表追加项。

> 无法加载 skill 的环境（如纯对话 AI 工具）：直接给用户 `assets/de-ai-prompt.md` 的版本 A（优化已有）/版本 B（从零生成），复制即用。

## 工作流三：任务完善

详见 `references/task-completion.md`，五层验证：需求对齐 → 功能闭环 → 工程质量 → 体验细节 → 交付说明。

- 逐条对照原始诉求，未实现的明确说明，不假装完成。
- 报告模板：已完成（逐条）/ 改动文件 / 验证情况 / 运行方式。
- 有可视成品时用文件展示能力呈现。
- 同时做了 UI 精修：先跑需求+功能两层 → UI 精修 → 重跑全部五层回归。

## 资源索引

- `scripts/lucian.py` — 组件检索/下载（6 命令，零依赖）
- `assets/catalog-en.tsv` — 480 组件离线目录快照
- `references/preflight.md` — 任务前置：构思→搜先例→一次问到位→两次失败换路
- `references/engineering-discipline.md` — mattpocock 工程纪律：对齐、反馈循环、小步、深模块
- `references/ai-mastery-mindset.md` — Matt 与土豆姐核心思想：AI 放大器/六种翻车、信任倒金字塔（结构>检查>验证>文字）、Review Proof Not Code、肉身代理与验证闭环、内外环协调 Agent、野心电令、精准词汇库、从历史对话挖 skill、pstack 体系地图
- `references/ai-native-tools.md` — 为 AI 重设计工具（Sculta/Forma 案例）：窄接口/语义选择器/默认严格可回滚/零 token 验证/多接入方式；工具选型判断句。GPL-3.0 项目，数字为作者自测
- `references/mirrors.md` — 国内下载加速：先源站后镜像，5+ 候选探测切换，兜底手段
- `references/component-library.md` — 库结构、编号索引、移植规则
- `references/anti-slop.md` — 蓝紫塑料味信号清单、精确化表达、整改顺序、检测器
- `references/design-system.md` — 设计系统定调、7 项模板、Token 规范、换肤四步
- `references/toolchain.md` — 17 个开源库四步地图、黄金组合、与 480 库的互补
- `references/ui-refinement.md` — 反"土"清单、场景→编号映射、验收门槛
- `references/task-completion.md` — 五层验证、报告模板
- `references/agent-presets.md` — dsh-claude-preset 执行效率层：行为前置、Plan Mode、上下文压缩（提速省 token 借鉴）
- `references/dsh-context-plugins.md` — DSH 上下文/思考插件矩阵：IoT 思考提纯、live-compact 本机小切、weave 增量压缩、lcm 无损可恢复，如何取长补短与避坑
- `references/lieflat-tone.md` — 去 AI 味（文字层）：520 万字语料研究、三层检测、A/B/C/H/X/F 分级、防过度改写；CC BY-NC 非商用
- `references/copy-blacklist.md` — 中英文 AI 废话黑名单 + 逐条替换对照表、信息密度三法则（与 lieflat 分级互补）· MIT 吴哲轩Chris
- `references/humanizer-prose.md` — blader/humanizer 结构化改写：26 模式(A–F/强度纪律)、四步流程含事实核对、声音匹配、三种返回模式、When not to act 克制边界、注入防护 · MIT blader（英文为主）
- `references/charts-figma-craft.md` — 图表精细化硬参数（叠层斜纹/贝塞尔准星/热力明度阶梯）+ 8px/灰阶/圆角量化表 + Figma MCP 四步映射 · MIT 吴哲轩Chris
- `assets/de-ai-prompt.md` — 可直接复制的去 AI 味 Prompt（版本A优化/版本B从零），供无 skill 环境兜底 · MIT 吴哲轩Chris
- `references/video-digest.md` — 看视频能力：B站/抖音/YouTube/本地，省流抽帧+字幕互校+省 token

## 硬性约束

- **首次写 UI 主动套用全部规则**：用户说"写个页面"就触发，不等他提出"太土"。定调、反 slop、组件库、六态、验收全部前置到开工阶段（预防模式），唯一例外是发现相似先例必须询问用户。
- **任何任务先跑工作流零**：构思→**先查 SkillHub 技能商店有无更方便的 skill**（无匹配再查 GitHub）→发现相似必须询问用户，一次问全，不挤牙膏，不擅自安装。
- **技能商店优先**：SkillHub 已装并设为优先源；search/install/upgrade 优先用它，不可用或无匹配时回退并说明；安装必带 `--dir ~/.workbuddy/skills/`。
- **前人栽树必问乘凉**：发现相似项目不得隐瞒、不得擅自整段搬运，必须先告知并询问。
- **两次失败换思路**：同一问题 2 次无进展立即换路，仍不行如实报告，禁止原地反复徘徊。
- **国内下载策略**：先试 GitHub 源站，失败换镜像，至少备 5 个候选并逐个探测，确保下载成功；镜像失效不放弃，走兜底手段。
- 保留每个组件/复用代码顶部的 MIT/原协议署名注释，核对 license。de-ai-ui 四步法增量（图表参数/文案对照/Figma 映射/精简 Prompt）来自吴哲轩Chris 的 MIT 协议内容，须保留署名；lieflat 仍是 CC BY-NC 非商用，不得商用。
- **尊重原主题极性**：精修继承原项目的深浅主题，不擅自反转；"明暗双主题"是交付目标，不等于借精修强翻用户主题。
- **改写长文先核对事实**：按 humanizer 四步流程，改写后逐项确认人名/数字/日期/引文/引用未丢失或改变，缺细节就问用户或写简单句，绝不编造；弱 AI 信号须多信号同现才动手，保留作者真实怪癖，不过度改写（与 lieflat 防过度改写一致）。
- **审证据不审过程（Review Proof）**：交付验收要真实证据（截图/日志/测试/运行结果），不接受"应该好了"；能自动检查的约束优先写成 lint/类型/测试/结构（信任倒金字塔：结构 > 自动检查 > 运行验证 > 文字规则），先补检查再删文字。AI 犯错先问"能否变成自动检查"，而非只加一句文字规则。
- **目标不清先复述对齐**：开工前用自己的话复述"目标与要解决的问题"请用户确认；加"讲实证/用实证证明"抑制猜测。野心电令（如"删掉 40% 废话""提速 100 倍"）用于打破敷衍，不等于盲目激进。
- **工具选型优先窄接口**：同等能力下优先选"接口窄、语义化、可校验、自带验证"的 AI 原生工具；只能用大 API 时用本 skill 的约束层替 agent 收窄选择。不擅自安装第三方工具，用户要求才按官方 README 接入，并提醒许可（如 Sculta 是 GPL-3.0、`npx -y` 有供应链风险、alpha 成熟度）与数字来源（作者自测未独立复现）。
- 不整库塞进项目，只移植需要的组件。
- 不擅自为用户安装外部库；只在用户要求或环境已具备时推荐。
- 报告时诚实列出未验证/未实现项，不夸大完成度。
- 工具链星标数为视频发布时估值，引用时说明会变化。
