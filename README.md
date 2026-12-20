<div align="center">

<img src=".github/media/cover.svg" width="100%" alt="UI Refiner · Audit / Refine / Review" />

**给 WorkBuddy 的界面精修工具。先看同一个订阅页的两种设计，再从 480 个组件里挑选合适的交互。**

[演示](#演示)　 · 　[安装](#安装)　 · 　[四大工作流](#四大工作流)

</div>

[打开演示源码](demo/ui-refiner-demo.html) · 下载后用浏览器打开，左右两版共用同一份数据，可以同步操作。

它把三路资源拼成一条完整工作流：

- **前置层** — 开工前先构思、去 GitHub / SkillHub 找相似先例、一次把问题问到位；前人栽树必问乘凉，两次失败换思路，国内下载走镜像备份。
- **零件层** — 480 个免费交互组件（Lucian UX/UI Prompt，MIT），中文检索、离线目录、在线下载源码，直接移植。
- **规矩层** — 反"塑料味"清单、设计系统定调、17 库工具链地图、浏览器验收，解决"一眼 AI"的病根。

## 什么时候用

| 用户说法 | 走哪条流程 |
| --- | --- |
| 写个页面 / 做网页 / 做个网站 / landing page / 写个前端 / 做个界面 | **首次写 UI：主动套用全部规则（预防模式）** |
| 页面太土 / 一眼AI / 蓝紫塑料味 / 没设计感 / 洗掉AI味 | UI 精修（返工模式：先反 slop 诊断，再定调） |
| 加点动效 / 按钮太廉价 / 登录页高级点 | UI 精修（优先组件库换零件） |
| 用 480 组件 / 抄个组件 / 找个 XX 组件 | 组件库检索 |
| 完善一下 / 收尾 / 检查有没有做完 / 交付 | 任务完善 |
| 看这个视频 / 读这个 B 站/抖音链接 | 工作流零第 1 步用 video-digest 获取资料 |
| 任何新任务开工前 | 先跑工作流零（构思 → 搜先例 → 一次问到位） |

## 四大工作流

1. **工作流零 · 任务前置**（最先执行）— 内部构思 → 先查 SkillHub 技能商店（无匹配再查 GitHub）→ 发现相似项目或现成 skill 必须一次问到位 → 按回答执行 → 执行铁律（同一问题 2 次无进展换思路，仍不行如实报告）。
2. **工作流一 · 组件库检索** — `scripts/lucian.py` 六个命令，离线目录 + 在线下载。
3. **工作流二 · UI 精修** — 诊断 slop → 7 项设计系统定调 → 定优先级 → 换组件 → 补六态 → 验收。
4. **工作流三 · 任务完善** — 五层验证：需求对齐 → 功能闭环 → 工程质量 → 体验细节 → 交付说明。

核心理念：**先定调，后零件，再验收**。AI 页面的"塑料味"病根是分布收敛——需求模糊时模型坍缩回训练语料的高频均值解（紫蓝渐变 + 居中标题 + 三等宽卡片）。喊"高级点"只会把渐变和阴影开得更大。

## 安装

把 `SKILL.md`、`scripts/`、`references/`、`assets/` 拷到 WorkBuddy 的用户级 skills 目录：

```
~/.workbuddy/skills/ui-refiner/
```

本项目即完整的 skill 目录结构，可直接复制使用。也可下载 `ui-refiner.zip` 解压到上述位置。

## 组件库脚本

```bash
python scripts/lucian.py cats                          # 27 个分类
python scripts/lucian.py search 按钮 --limit 8         # 中文检索（离线可用）
python scripts/lucian.py show 401                      # 看元数据
python scripts/lucian.py get 401 --out ./google-login.html
python scripts/lucian.py tokens --out ./ux-tokens.css  # 主题变量
python scripts/lucian.py fetch 401 402 --out ./components
```

编号：401–480 生产就绪核心件 · 201–400 网站区块与动效 · 001–200 界面部件与工作屏。`assets/catalog-en.tsv` 是 480 组件的离线目录快照，断网也能检索。

## 目录结构

```
SKILL.md                          主指令（触发判断 + 四工作流 + 硬性约束）
scripts/lucian.py                 组件检索/下载（零依赖，Python 3.7+）
assets/catalog-en.tsv             480 组件离线目录快照
references/preflight.md           任务前置：构思→找先例→一次问到位→两次失败换路
references/engineering-discipline.md  工程纪律：对齐、反馈循环、小步、深模块
references/mirrors.md             国内下载加速：先源站后镜像，5+ 候选探测
references/component-library.md   480 组件库：编号索引、脚本用法、移植规则
references/anti-slop.md           反塑料味清单：信号、精确化表达、整改顺序
references/design-system.md       设计系统定调：7 项模板、Token 规范、换肤四步
references/toolchain.md           17 个开源库四步地图、黄金组合、互补关系
references/ui-refinement.md       反"土"清单、场景→编号映射、验收门槛
references/task-completion.md     五层验证、报告模板
references/agent-presets.md       dsh-claude-preset 执行效率实践
references/ai-mastery-mindset.md  Matt 与土豆姐核心思想：放大器/信任倒金字塔/验证闭环/pstack
references/ai-native-tools.md    为 AI 重设计工具：Sculta/Forma 窄接口原则与工具选型
references/lieflat-tone.md        去 AI 味（文字层）研究与分级
references/copy-blacklist.md      中英文 AI 废话黑名单 + 逐条替换对照表
references/humanizer-prose.md     26 模式结构化改写 + 事实核对 + 声音匹配（英文长文）
references/charts-figma-craft.md  图表精细化参数 + 8px/灰阶量化表 + Figma 映射
assets/de-ai-prompt.md            可直接复制的去 AI 味 Prompt（无 skill 环境兜底）
references/video-digest.md        看视频能力：B站/抖音/YouTube/本地
references/dsh-context-plugins.md DSH 上下文/思考插件矩阵
demo/ui-refiner-demo.html         精修前后同页对比（Before/After）
```

## 演示

`demo/ui-refiner-demo.html` 是**同一个订阅功能（周期切换 / 方案选择 / 实时价格 / 订阅状态流转 / 键盘操作）的两种 UI**：左边是默认 AI 生成观感（紫蓝渐变、三等宽卡片、Emoji 徽章、发光），右边是应用本 skill 逐项精修后的版本（中性色 + 单主色 + 细描边 + 组件 #015 交互）。两版共用同一份数据与逻辑，操作任一侧另一侧同步——证明精修只改外观、功能完整保留。自包含单文件，无外部依赖，可切换明暗主题。

## 许可与署名（重要）

**本仓库自身代码与原创文档采用 [MIT License](LICENSE)。**

但本 skill 是**方法论的整理与再组织**，其中引用的第三方规则、组件与数据**归各自原作者所有，按各自许可证使用**；本仓库不重新授权、不改变其许可条款。使用前请自行核对：

| 内容 | 来源 | 许可 | 要求 |
| --- | --- | --- | --- |
| 480 组件目录/代码 | Lucian UX/UI Prompt | MIT © 2026 Seokwoooo | 复制组件须保留顶部一行署名注释 |
| 去 AI 味文字层规则 | lieflat-less-ai-tone | **CC BY-NC 4.0** | **非商业使用**；商用需向原作者购买授权；引用须署名 |
| 图表参数/文案对照表/Figma 映射/精简 Prompt | chris-skills (de-ai-ui, 吴哲轩Chris) | MIT © 2026 吴哲轩Chris | 保留署名；不得重新授权原作者内容 |
| 26 模式结构化改写流程 | blader/humanizer | MIT © blader | 保留署名；规则源自 Wikipedia:Signs of AI writing；英文词表不适用于中文 |
| AI 工程思想（放大器/倒金字塔/验证闭环） | mattpocock/skills + Lauren Tan(poteto)/pstack | 见各原仓库 | 引用注明出处；PR/token 数字为作者自述非独立验证 |
| AI 原生工具设计原则 | wrong-nebula/sculta（原 Forma） | **GPL-3.0-or-later** | 强 copyleft；仅内化原则不引入代码；性能数字为项目自测未独立复现 |
| 设计质检规则 | Impeccable | Apache 2.0 | 保留署名 |
| 页面去 slop 规则 | unslop | CC BY 4.0 | 署名 + 链接回原仓库 |
| 大厂设计规范思路 | awesome-design-md | MIT | 保留署名 |
| 工程纪律方法论 | mattpocock/skills | 见原仓库 | 引用注明出处 |
| 视频拆解能力 | video-digest | MIT | 保留署名 |
| DSH 插件矩阵资料 | IoT / live-compact / compaction-weave / dsh-lcm | 各自许可（多为 MIT） | 以原仓库为准 |
| SkillHub 安装说明 | 官方安装文档 | 见官方文档 | 按官方文档使用 |

**CC BY-NC 的 lieflat 内容不得用于商业目的**——若你的用途涉及商用，请移除 `references/lieflat-tone.md` 或向原作者取得商业授权。

## 相关项目

- [prentice7725/ui-refiner](https://github.com/prentice7725/ui-refiner) — 基于韩日站点统计的设计主题 + AI 味检测 CLI
- [dotoridot/ui-refiner](https://github.com/dotoridot/ui-refiner) — 检测并修复 AI 味网页设计（已归档）

本项目与它们目标相近但覆盖不同：这里是一套面向 WorkBuddy 的完整 skill（含前置复用、480 组件库、17 库定调、视频与 DSH 扩展），非 fork、非派生，仅在此致意。

## 诚实边界

- 这是一套**方法论与检索工具**，不内置安装任何外部库；外部 skill/npm 包只在用户明确要求或环境已具备时推荐。
- 文中星标数为资料查询时的快照，会变化，以仓库实时为准。
- 引用视频与开源项目结论时注明来源，不夸大完成度，未验证项如实说明。

<img src=".github/media/signature.svg" width="100%" alt="ShirakawaFM" />
