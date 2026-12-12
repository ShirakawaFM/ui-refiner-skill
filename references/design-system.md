# 设计系统定调 — 先定调，再写代码

来源：视频2方法论 + nextlevelbuilder/ui-ux-pro-max-skill + VoltAgent/awesome-design-md + W3C DTCG。
核心结论：**页面从 60 分到 80 分，第一步不是加动画，而是先用 Design Token 给整站定调。**

## 为什么必须先定调

没有设计系统时，AI 对每一块都做"平均选择"，十个平均选择叠起来就是"一眼 AI"。
Design Token 是视觉层的全局语义配置表：把颜色、玻璃透明度、对比度阶梯、间距、圆角、缓动曲线抽象成与组件解耦的语义变量，全站只引用变量，不散落硬编码。

## 定调输出模板（开工前先产出这 7 项）

在任何页面代码之前，先确定：

1. **Pattern** — 页面结构模式（如 Hero-Centric + Social Proof）
2. **Style** — 视觉风格名（如 Soft UI Evolution / Minimalism / Bento Grid）
3. **Colors** — 主色 / 辅色 / CTA / 背景 / 文字，每个绑定用途
4. **Typography** — 字体组合 + 11 级字阶（display-xl → caption），含字号/字重/行高/字距
5. **Key Effects** — 关键视觉与交互效果（限 1–3 个）
6. **Avoid** — 本风格的反模式（对齐 `anti-slop.md`）
7. **Pre-delivery Checklist** — 对比度 / 键盘焦点 / 响应式 / reduced-motion / 文本溢出

把这些写入项目根目录的 `DESIGN.md` 或 `MASTER.md`，作为唯一事实源。之后所有组件都读它。

## 两条定调路径

### 路径 A：行业化生成（UI UX Pro Max 思路）
按产品类型/行业检索配色与字体。数据集规模参考：194 个产品类型、194 色板、74 字体组合、80 UI 风格（51 active）、141 UX 指南、34 落地页模式。
- 若用户装了该 skill：`uipro` CLI 或 `/ui-ux-pro-max` 生成后落 `design-system/<project>/MASTER.md`
- 未安装：按上面的 7 项模板手动产出，同样有效

### 路径 B：套大厂皮肤（awesome-design-md 思路）
从 134 套真实大厂 DESIGN.md 选一套（Linear / Apple / Anthropic / Stripe / Vercel 等），复制到项目根目录，让 AI 读取。每份遵循 9 大模块：
视觉主题 · 语义色板与角色 · 字体字阶 · 组件样式与交互态 · 栅格留白 · 深度阴影 · Do's & Don'ts · 响应式 · Agent 提示词速查。
换皮肤时只换这一个文件，无需重写页面。

## Token 命名规范（W3C DTCG 风格）

```
--color-canvas        # 最深背景
--color-surface-1     # 卡片层
--color-hairline      # 1px 描边
--color-primary       # 唯一强调色（克制，不铺大面积）
--color-ink           # 主文字
--color-success / warn / danger
--font-display-xl / title / body / caption
--space-1..12         # 4px 倍数
--radius-sm / md / lg
--shadow-1 / 2        # 优先细描边，慎用弥散阴影
--ease / --spring
```

与组件库对接：`lucian.py tokens` 下载的 `--ux-*` token 是组件自带的一套。移植时把项目 token 映射到 `--ux-*`（或反向），不要维护两套并行主题。

## 主题迁移四步（给已有项目换肤时用）

1. **Audit** — 找出硬编码样式（`bg-blue-600`、`#1e293b` 等）
2. **Map** — 映射到语义角色（background / surface / foreground / primary / border / ring）
3. **Migrate** — 小批量逐组件替换为 token 引用，保留结构与业务逻辑
4. **Verify** — 对比度、hover/focus/disabled、响应式、明暗双主题

## 硬性红线

- 一个强调色即可，禁止用于大面积装饰背景
- 用细描边和明度阶梯区分层级，不用厚重弥散阴影
- 明暗双主题从一开始就要有，不要事后补
- 正文与背景对比度达标（WCAG AA），不要灰蒙蒙
