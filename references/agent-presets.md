# Agent 预设与执行效率 — dsh-claude-preset

来源仓库：https://github.com/killher1/dsh-claude-preset
定位：**执行效率层**。前面几份文档解决"做什么、怎么写"，这份解决"怎么让 agent 跑得更快、更省 token、上下文更稳"。

## 它是什么

为 DeepSeek Harness（DSH）打造的 Claude Code 智能体预设插件。把 Claude Code 的行为系统提示词、11 项核心工具描述、Plan Mode 规划结构和 9 段式上下文压缩接入 DSH，同时保留 DSH 原生沙箱策略、扩展工具与运行时上下文。

## 实测收益（DeepSeek V4.1 1017，同一任务"鹈鹕骑自行车交互网页"）

| 指标 | 标准模式 | 插件模式 | 提升 |
| --- | --- | --- | --- |
| 任务总耗时 | 11m26s（686s） | 6m23s（383s） | 快 44.2% |
| Token 总用量 | 5,370,913 | 2,292,784 | 省 57.3% |
| 输出 Token | 83,010 | 56,574 | 省 31.8% |

数据来自作者实测，仅作量级参考，因任务与环境而异。

## 四项核心改动（理念可借鉴，不依赖 DSH 也能用）

1. **行为系统提示词** — 注入完整行为规范：任务处理、代码风格、谨慎执行、完整交付、沟通汇报、安全边界。
   → 对本 skill 的启发：把"一次问到位、少打扰、两次失败换路、诚实报告"写进系统级行为，而不是靠用户每次提醒。
2. **工具描述覆盖** — 仅覆盖 11 个核心工具描述，保留原生 glob/grep 以维持溢出写盘机制。
   → 启发：精确控制 agent 的工具行为边界，不破坏宿主原生能力。
3. **Plan Mode 规划增强** — 结构为 Context → 单一推荐方案 → 关键文件 → 复用工具 → Verification 验证闭环。
   → 启发：本 skill 的 preflight 构思卡与这套规划结构一致，可对齐。
4. **9 段式上下文压缩** — 结构化摘要，剥离分析草稿，无法加载基类时安全降级。
   → 启发：长任务里保持上下文不膨胀，重要结论落到文件（如 DESIGN.md / handoff）而非留在对话里。

## 安装（仅当用户用 DSH 且明确要求时）

- DSH 插件界面：插件 → + 添加插件 → 填 `dsh-claude-preset`
- 本地克隆：`git clone ... && dsh plugin --profile web add ./dsh-claude-preset`
- npm CLI：`dsh plugin --profile web add dsh-claude-preset`（需先装 pnpm）
- 桌面端需在界面内插件市场安装；锁版本避免自动更新覆盖：`dsh plugin add dsh-claude-preset@1.0.3`
- 上下文压缩模式可在 `~/.dsh/settings.yaml` 配 `claude-code-preset.compaction`（claude/weave/basic/off）

国内下载按 `mirrors.md` 策略走。

## 与本 skill 的关系

- **不是本 skill 的依赖**：它作用于 DSH 宿主环境，WorkBuddy 用不上它的插件本体。
- **可借鉴的是方法论**：行为规范前置、Plan Mode 的 Verification 闭环、上下文压缩与落盘、精确的工具边界。
- 本 skill 已把这些理念中的"行为规范前置"落到 SKILL.md 硬性约束，"Verification 闭环"落到 task-completion 五层验证，"落盘"落到 DESIGN.md/MASTER.md。
- 不擅自替用户安装；只在用户用 DSH 且明确要求时推荐。

## 边界

授权确认：提示词改编自 Claude Code v2.1.329，做了模板变量字面化、工具名映射、CLAUDE.md→AGENTS.md、去掉 hooks/output styles/持久内存/Chrome 自动化等 DSH 不具备的能力。引用时说明来源与改编性质。
