# 工程纪律 — mattpocock/skills 的实战原则

来源：mattpocock/skills（"Skills For Real Engineers"，做真实工程而非 vibe coding）。
仓库：https://github.com/mattpocock/skills
这些原则用于提升任务执行质量，与视频里的"复用先例"互补：先例解决"抄什么"，纪律解决"怎么把活干对"。

## 四条核心理念

### 1. 对齐优先：先深挖，再动手
最常见的失败是"做错了"——你以为 AI 懂了，结果完全不同。解法是开工前把需求问透（grilling）：
- 直到设计树的每个分支都被确认，才开始实现
- 用具体的、穷尽的问题，而不是"还要别的吗"
- 本 skill 的 `preflight.md` 第 2 步就是这套做法的落地：**一次问全**

配套：建立共享语言（GLOSSARY）。把项目里的术语、黑话、难解释的决策写进 `GLOSSARY.md` 和 ADR。
好处：变量/函数/文件命名一致、代码更好导航、AI 思考用更少 token。

### 2. 反馈循环：没有反馈就是盲飞
对齐了也可能产出烂代码，因为缺反馈。必须有：
- 静态类型
- 浏览器访问（真页面截图核对，对应本 skill 的 Playwright 验收）
- 自动化测试
- **红灯-绿灯-重构**：先写失败的测试，再修到通过。每个垂直切片走一遍

对 UI 任务的映射：改完一段就用文件预览/截图看一眼，不要攒到最后一起看。

### 3. 小步慢走：小而有意的步骤
> 反馈频率就是你的速度上限。永远不要承担太大的任务。

把任务切成能独立验证的小步，每步都能看到结果。不要一口气重写整个页面/项目。

### 4. 每天投资架构：对抗软件熵
AI 加速写码，也加速代码腐烂。要持续深模块设计：
- 小接口背后藏大行为（deep modules）
- 模块放在干净的接缝处
- 可通过接口测试
- 定期审视架构加深机会（不必一次重构完）

## 可借鉴的 skills（按需，不内置）

mattpocock/skills 是给 Claude Code / Codex / Copilot / Gemini 等装的技能包，**本 skill 不内置安装**。若用户环境已装或明确要求，可用：

| skill | 用途 | 对应本 skill 场景 |
| --- | --- | --- |
| grill-me / grill-with-docs | 把计划问透，后者还建共享语言 | preflight 的一次性询问 |
| to-spec / to-tickets | 对话转规格、拆成可追踪任务 | 大任务拆解 |
| research | 对高可信一手源调研并产出带引用的 Markdown | 搜相似先例 |
| prototype | 做一次性 HTML 原型回答设计问题 | UI 方案验证 |
| tdd | 红灯-绿灯-重构 | 功能闭环验证 |
| diagnosing-bugs | 分阶段的严格调试循环 | 失败 2 次换思路前的诊断 |
| code-review | 双轴审查（标准 + 规格） | 交付前复查 |

安装（若用户要）：`npx skills@latest add mattpocock/skills`，装后跑 `/setup-matt-pocock-skills` 配置一次。
需先跑 setup-matt-pocock-skills 配置 issue tracker 等。

## 在本 skill 中的固化

以下已写进硬性行为，无需额外安装：
- 开工前一次问到位（preflight 第 2 步）
- 一次只改 3–5 个部件、每步验证（ui-refinement.md）
- 两次失败换思路（preflight 铁律一）
- 交付前逐层复查（task-completion.md 五层验证）
- 诚实报告未验证项，不假装完成
