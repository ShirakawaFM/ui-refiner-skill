# 文案提纯：AI 废话黑名单与逐条替换表（中英双语）

来源：`github.com/tinydesign-wq/chris-skills`（de-ai-ui，吴哲轩Chris，MIT License, (c) 2026）。
与 `lieflat-tone.md` 分工：lieflat 用 520 万字语料做**文字 AI 味分级检测**（A/B/C/H/X/F），本文件给**可直接查表替换的黑名单与对照**——发现即删或重写。两者配合：先用 lieflat 判断"像不像 AI 写的"，再用本表"具体改成什么"。

## 一、黑名单（发现即删）

### 英文高频 AI 废话
- **过度热情**：`Welcome Back!!`、`Awesome!`、`Great job!`、`!` / `!!`
- **强行贴 AI 标签**：`AI-powered`、`AI-generated`、`AI workspace`、`Total AI Orders`、`TOP AI CAMPAIGNS`、`View Full AI Report`、`Auto`
- **空洞营销大词**：`Empowering your all-in-one...`、`business intelligence`、`real-time synergy metrics`、`holistic position summary`、`comprehensive insights`、`supercharge`、`unlock next-gen`、`seamless workflow`
- **全大写嘶吼标题**：`OVERVIEW METRICS`、`REVENUE PERFORMANCE OVERVIEW`、`WEEKLY TRAFFIC ANALYTICS`、`CUSTOMER ACTIVITY MATRIX`

### 中文高频 AI 废话
- **营销大词堆砌**：「全链路赋能」「一站式智能商业洞察」「实时协同核心指标」「AI 驱动的智能化总览」「全面掌控您的业务脉搏」「一键开启高效未来」
- **强行加 AI 前缀**：「AI 订单总数」「AI 智能工作台」「AI 顶级活动榜单」「查看完整 AI 报告」
- **感叹号与鸡汤**：「欢迎回来，张三！！」「今天也要元气满满哦！」「已完成 72%，继续加油！」

## 二、逐条替换对照表

### 英文界面
| 位置 | ❌ AI 初稿 | ✅ 提纯后 | 逻辑 |
| --- | --- | --- | --- |
| 搜索框 | `Search AI workspace...` | `Search...` | 去 AI 前缀 |
| 主问候 | `👋 Welcome Back, Arthur!! ✨` + 冗长副标 | `Morning, Arthur` | 删空洞副标 |
| 概览卡 | `OVERVIEW METRICS` + `AI-generated holistic position overview summary!!` | `Overview` + `This is current position overview` | Title Case + 去套话 |
| 收入图 | `REVENUE PERFORMANCE OVERVIEW` / `Total Gross Revenue` / `Estimated Taxes` | `Revenue` / `Total Revenue` / `Taxes` | 去重复修饰 |
| KPI | `TOTAL USERS 🔥 +2.8%!!` | `Users 2.8% ↑` | 真业务名 + 方向箭头 |
| 折线图 | `WEEKLY TRAFFIC ANALYTICS` / `Comprehensive AI order insights!` | `Weekly Traffic` / `This is the total orders for this week` | 去冗余 |
| 热力图 | `CUSTOMER ACTIVITY MATRIX` / `Low·Mid·High·Peak🔥` | `Customer by Time` / `500> · 1,000> · 2,000>` | 区间数字替形容词 |
| 状态词 | `Done ✅` / `Wait ⏳` | `Achieved` / `On-Process` | 专业术语替口语+Emoji |

### 中文界面（SaaS / B 端 / Web 通用）
| 位置 | ❌ AI 初稿 | ✅ 提纯后 |
| --- | --- | --- |
| 顶部问候 | `👋 欢迎回来，陈总！！✨ 赋能您的一站式 AI 智能商业洞察` | `早上好，陈明` |
| 指标卡 | `✨ 智能营收表现全览` / `AI 生成综合状态摘要！` | `营收趋势` / `当前周期营收分布` |
| 图例区间 | `低 · 中 · 高 · 爆火🔥` | `500+ · 1,000+ · 2,000+ · 3,000+` |
| 数据对比 | `订单量：3,002（AI 统计）` | `3,002 单` · `较上周 +12.4%` |
| 状态标签 | `已完成 ✅` / `等待中 ⏳` / `超级达人 🌟` | `已达成` / `进行中` / `合作达人` |
| 操作按钮 | `🚀 查看完整 AI 智能报告` / `⚡ 智能管理` | `导出报表` 或简洁图标按钮 |

## 三、信息密度三法则

1. **具体区间/同比 替 空泛形容词**：能写 `500+/1,000+/2,000+` 就不写 `Low/Mid/High`；能写 `较上月 +2.8%` 就不写「表现优异」。
2. **统一数字格式**：金额千分位（`¥93,012.02`），货币符号降对比度；百分比保留 1 位小数（`+28.1%`），正负号与涨跌箭头风格全页统一。
3. **数值列对齐**：「实际值 vs 目标值」必须同列右对齐或等宽左对齐（`tabular-nums`），严禁混杂不同小数位。

## 硬性红线（任一命中即判仍有 AI 味）
- 文案、导航、标签、弹窗残留装饰性 Emoji 或 `!` / `!!`
- 标题/副标题残留 `AI-powered / holistic / synergy / 赋能 / 一站式智能` 等无信息量套话
- 全大写嘶吼标题（除 11–12px 低对比微表头外）

## 用法
精修工作流第二步"诊断 slop"时，逐项扫文案层：先 grep 黑名单关键词与 `!`/Emoji，命中即查上表替换；涉及"整段是否像 AI 写的"判断时转 `lieflat-tone.md` 做分级。交付前确认 0 Emoji、0 感叹号、0 套话。

---
<sub>黑名单与对照表整理自 吴哲轩Chris《de-ai-ui》· MIT License (c) 2026 · https://github.com/tinydesign-wq/chris-skills — 保留来源署名，未重新授权原作者内容。</sub>
