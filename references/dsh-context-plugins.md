# DSH 上下文/思考管理插件矩阵 — 取长补短

一组面向 DeepSeek Harness（DSH）的上下文与 thinking 管理插件。它们解决的是**长任务里上下文膨胀、思考冗余、摘要丢信息**的问题，与 UI 精修本身无关，但属于"执行效率层"的延伸，供用户按需选用。
统一原则：**这些是第三方 DSH 插件，本 skill 只做知识整理与选型建议，不擅自安装；用户用 DSH 且明确要求时才推荐。**

## 五个插件的分工（互补，非互斥替代）

| 插件 | 管什么 | 核心机制 | 是否调模型 | 关键取舍 |
| --- | --- | --- | --- | --- |
| dsh-claude-preset | 整体行为规范 | Claude Code 行为提示词 + Plan Mode + 9 段式压缩 | 否（提示词层） | 实测快 44%、省 57% token；见 `agent-presets.md` |
| Roninton/IoT-items-of-thoughts | **thinking 块** | 块结束时按档位原地改写 thinking，压成 `[支持][反对][权衡][决定][风险]` 推理节点 | 是（改写器调用） | 只改 thinking、正文/工具调用一个字节不动；失败回原文；负节点防止重走已否的路 |
| Tranquillitatis-Lab/dsh-live-compact | **轮末长输出** | 每轮结束本机就地小切，只换选中一段，保切点前 KV 缓存，切前落盘备份失败拒切 | **否**（本机） | 1.1.19 实测 68 刀省 112 万 token、缓存 93.22%；Windows 有专门 ACL 保护 |
| nightfrost42/dsh-compaction-weave | **整体历史** | 增量压缩复用摘要与稳定前缀；保留有效要求/进度/下一步；历史归档可检索；失败重试 | 是（摘要） | MIT，116 星，v0.8.7；最稳的"要求不丢"方案，触发 80%、最小压缩 20% |
| zy-xyz/dsh-lcm | **整体历史（无损可恢复）** | append-only 日志为真相、checkpoint 为视图；`seq N` 指针 + `lcm_expand`/`lcm_search` 精确恢复 | 是（结构化 leaf 摘要） | MIT；可发现恢复率 12.5%→100%，但成本约 basic 的 7.95×，安装会替换 `compaction-basic` |

## 各取所长：怎么选

- **只要行为更规范、更快省 token** → dsh-claude-preset（前置层，先装这个打底）。
- **思考链太长太贵、想提纯推理** → IoT-items-of-thoughts（只动 thinking，不动事实块；三档验证过 `iot-compact`/`iot-balanced`/`iot-full`，其余按自定义预设）。
- **长日志/工具输出堆积，想零成本就地瘦身** → dsh-live-compact（本机小切不调模型、保缓存、切前备份，性价比最高；适合 Windows 重度工具调用）。
- **怕压缩丢要求/进度，想能回查历史** → dsh-compaction-weave（要求保留 + 历史检索 + 失败重试，最省心）。
- **要严格无损、压缩后还能精确找回每个路径/命令/错误** → dsh-lcm（保真度最高，代价是 token 成本显著上升、独占 `ctx.compaction`）。

组合建议（都装 DSH 时）：
**dsh-claude-preset（行为打底）+ dsh-live-compact（每轮零成本小切）+ 按需 weave 或 lcm（阶段性大压缩）**。
IoT 可独立叠加（只管 thinking，不占 compaction seam）。

## 冲突与边界（关键，别装错）

- **一个 context 只能有一个 `ctx.compaction`**：dsh-compaction-weave 与 dsh-lcm 都走这个 seam，**二选一**，不能同时作为压缩后端。dsh-claude-preset 内置的 9 段压缩可在 `~/.dsh/settings.yaml` 用 `claude-code-preset.compaction: weave` 交给 weave，或 `: off` 让位给 lcm/billion-context。
- **lcm 安装会 disable `compaction-basic`**，是 profile 级替换（deliberate choice，不是默认增强），卸载用 `dsh plugin --profile web remove dsh-lcm`。
- **IoT 不 provide `ctx.compaction`**，不走 checkpoint，所以能与上述压缩插件共存；但多个插件同时挂 `llm/stream` 会 waterfall 嵌套、语义未定义——注意它注明"按会话身份在一个钩子内分派"。
- **国产网络**：IoT 的 README 明确 github.com:443 直连约 109s 超时，需给 git 与 profile 的 `.npmrc` 配代理；dsh-live-compact 有国内镜像与 `dsh-live-compact stats`。一律按 `mirrors.md` 策略走。

## 可迁移到本 skill 的通用经验（不依赖 DSH 也能用）

1. **只改该改的**：IoT"正文和工具结果一个字节不动"——对应本 skill "不擅自改用户没要求的内容"。
2. **失败回原文**：IoT/live-compact 都是"压缩/改写失败就保留原内容"——对应"两次失败换思路、不行如实报告，不硬改"。
3. **切前备份、失败拒切**：live-compact 的原子备份——对应动手前先备份、验证后再改。
4. **事实由工具渲染，不由模型编**：IoT 的裁定——对应报告里的"验证情况"必须来自真实命令/截图，不靠模型自述。
5. **日志是真相、checkpoint 是视图**：lcm 的理念——对应把关键结论落盘（DESIGN.md / 报告），不留在易失的对话里。
6. **可发现可恢复**：lcm 的 `seq` 指针——对应报告里标明改动文件与验证项，便于回溯。

## 安装命令速查（仅 DSH 用户、明确要求时）

```bash
# 行为预设
dsh plugin --profile web add dsh-claude-preset
# thinking 改写（填声明了 dsh.bundle 的那一层，不要填 /tree/main 子目录页）
dsh plugin --profile web add "<repo>\dsh-plugin-iot-thinking"
# 轮末本机小切
dsh plugin --profile headless add dsh-live-compact@1.1.19
# 增量压缩+要求保留（与 lcm 二选一）
dsh plugin --profile web add github:nightfrost42/dsh-compaction-weave
# 无损可恢复（替换 compaction-basic，需重启）
dsh plugin --profile web add github:zy-xyz/dsh-lcm
```

各插件的具体配置项、验证命令、账本路径见其仓库 README。星标/版本为查询时快照，会变化。
