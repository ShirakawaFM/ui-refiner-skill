# 图表精细化与 Figma 执行 — 四步法的硬参数层

来源：`github.com/tinydesign-wq/chris-skills`（de-ai-ui，吴哲轩Chris，MIT License, (c) 2026）。
本文件只收录 ui-refiner 尚缺的两块增量：**数据图表的精细化参数** 与 **Figma 设计稿的执行映射**。四步法本身（间距→降噪→图标→文案）已融进 `anti-slop.md` / `design-system.md` / `ui-refinement.md`，不在此重复。

> 与现有文档的分工：`design-system.md` 管"定调与 token 语义"，本文件管"落到具体数字和 Figma API"。`lieflat-tone.md` 管文字语料分级，`copy-blacklist.md` 管逐条替换。

## 载体判断（进入精修前先定）

1. **前端代码**（React / Vue / HTML / Tailwind / CSS）→ 直接改样式、token、图标组件、图表配置、文案。走 `ui-refinement.md` 主流程。
2. **Figma 设计稿**（需 Figma MCP）→ 先加载环境里的 figma 类 skill（若有），再按本文「Figma 执行映射」落地。未经用户要求不克隆/覆盖原稿——先复制画板留 Before/After 对比。
3. **不锁死深浅极性**：这是本源最有用的纠偏——**先继承原项目/原画板的深浅主题，不擅自反转**。改造只做"去色偏 + 拉明度差 + 控主色面积"。注意这与 `design-system.md`「明暗双主题一开始就要有」不冲突：双主题是目标，但不借精修之名把用户的浅色站强翻成深色。

## 一、量化硬参数（可直接抄，避免"差不多"）

### 8px 栅格与间距层级（由外向内递减）
| 层级 | 数值 | Tailwind | 用途 |
| --- | --- | --- | --- |
| 页面外边距 | 20 / 24 / 32px | p-5 / p-6 / p-8 | 桌面画布四周，四边对称 |
| 主模块间距 | 16 / 20px | gap-4 / gap-5 | 主卡之间，横纵统一 |
| 卡片内边距 | 16 / 20 / 24px | p-4 / p-5 / p-6 | 同级卡片内边距一致 |
| 紧凑分组 | 8 / 12px | gap-2 / gap-3 | KPI 叠排、列表行距、标题副标 |
| 微距 | 4 / 6px | gap-1 / gap-1.5 | 仅图标紧邻文字、数字与涨跌箭头 |

**对称列宽铁律**：多列一律用等分轨道（`grid-cols-2/3/12`、Figma `FILL`），禁止硬编码 412/456/414 这种肉眼几乎一样却参差的宽度。

### 中性灰阶（去蓝紫偏色，仅靠明度差分层）
| 层级 | 深色极性 | 浅色极性 |
| --- | --- | --- |
| L0 画布 | #0A0A0A ~ #0F0F10 | #F5F5F7 ~ #F7F7F8 |
| L1 卡片 | #141415 ~ #1B1B1D | #FFFFFF |
| L2 悬浮/高亮行 | #222225 ~ #262629 | #EFEFF1 ~ #F2F2F5 |
| 极弱分割线 | rgba(255,255,255,.06) | rgba(15,23,42,.07) |
| 主/次/辅文字 | #FAFAFA / #A1A1AA / #71717A | #111827 / #4B5563 / #8E95A2 |

**90/8/2 单主色原则**：约 90% 中性底色与文字 + 8% 次级表面 + 仅 1 个产品主色（≤2–5% 面积）用于激活态、主 CTA、核心数据；语义色（成功/警示/错误）降饱和，用 `emerald/amber/rose` 的低透明度弱底（如深色 `bg-emerald-500/12 text-emerald-400`），禁止荧光发光块与主色抢戏。

### 同心圆角阶梯（R_outer ≈ R_inner + padding）
外层窗口 20–24px → 主卡 14–20px → 按钮/输入框 8–12px → 徽章/图表柱 4–8px → `999px` 仅限高度 ≤40px 的紧凑 Tab/Pill。禁止大内容卡 32–40px 肥胶囊。

### 字号字重基准（Dashboard / SaaS）
页面标题 24–30px / 600 / 字距 -0.02em · 卡片标题 15–16px / 500 · KPI 大数 32–44px / 600 且 tabular-nums（货币符号降 opacity 至 .45） · 表头微标签 11–12px 低对比灰，仅此处可 uppercase + 微字距。
字体栈：`"Plus Jakarta Sans","Inter","Geist","MiSans","PingFang SC","HarmonyOS Sans SC","Noto Sans SC",system-ui`。等宽数字铁律：`font-variant-numeric: tabular-nums lining-nums; font-feature-settings:"tnum" 1,"lnum" 1;`

## 二、数据图表精细化（我们此前完全缺失的一层）

总原则：拒绝 AI 默认皮肤（高饱和单色块 + 粗钝圆角 + 生硬折线 + 花哨弹窗）。

### 柱状图 / 叠层柱
- ❌ 单色肥粗圆头柱。✅ 结构化分段叠层：底层实色主数据 + 中层半透明主色 + 顶层容量/目标用 **45° 斜线纹理**区分。
- 单柱圆角 4–6px，柱间隙为柱宽 10–15%，去掉沉重网格，仅留 ≤6% 透明度水平虚线参考或不画网格。
- 可复用的斜纹 pattern（Recharts / ECharts / SVG 通用）：
```svg
<defs>
  <pattern id="diagHatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <line x1="0" y1="0" x2="0" y2="8" stroke="currentColor" stroke-width="2" stroke-opacity="0.32" />
  </pattern>
</defs>
```

### 折线 / 面积图
- 曲线用平滑样条（Recharts `type="monotone"` / ECharts `smooth: 0.4`），线宽 1.5–2px。
- 默认隐藏普通数据点，仅焦点显示 1 个描边光点 + 贯穿纵轴的 **1px 半透明垂直准星线**。
- 曲线下叠加极淡垂直渐变（顶部 12–18% → 底部 0%）。
- Tooltip：L2 表面色 + 轻阴影 + 8–12px 圆角，只放小灰日期 + 色点标签 + tabular-nums 加粗主数值，0 Emoji 0 感叹号。

### 热力图 / 活跃矩阵
- 收敛到单一主色 4–5 档透明度阶梯（12% / 30% / 55% / 85% / 100%），空值格用 45° 淡斜纹或 L2 中性底弱化。
- 格圆角 4–6px，行列间距 4/6px，坐标轴标签降对比并用简写（Sun–Sat、10am–5pm）。
- 图例用真实区间数字（500+ / 1,000+）替代模糊形容词（低 / 中 / 高 / 爆火）。

## 三、Figma 执行映射（配合 Figma MCP，按需加载）

执行前：只读盘点画板（尺寸/位置/Auto Layout/Fills/Strokes/圆角/文本）；克隆原稿留对比；读根 Frame fills 判断深浅极性，按上表对应灰阶提纯，不反转。

| 四步 | Figma API 操作 |
| --- | --- |
| 1 间距栅格 | 根与主要行列启用 Auto Layout（`layoutMode: VERTICAL/HORIZONTAL`）；padding 收紧到 8px 倍数；`itemSpacing` 统一 16（紧凑列 8）；并列卡 `layoutSizingHorizontal='FILL'` 消除不等宽 |
| 2 视觉降噪 | 替换 `GRADIENT_LINEAR` 与偏色 `SOLID` 为中性灰；装饰性 `strokes=[]`、清彩色 `DROP_SHADOW` 光晕；根 `cornerRadius=24`、主卡 16–22、小按钮 8–12；全画板仅留 1 个主色 |
| 3 图标图表 | 改 TEXT 前先 `getStyledTextSegments(['fontName'])` 且 `await figma.loadFontAsync(font)`，再用正则剥 Emoji；`createVector` 画 1.5px 描边线性图标替换；柱 `cornerRadius=5` 叠层；折线用贝塞尔 `C` 指令 + 1px 准星；热力格 4–5 档透明度 |
| 4 文案字体 | `listAvailableFontsAsync()` 确认字体后替换 Arial；标题 `textCase='ORIGINAL'`、仅极小表头 `UPPER`；KPI/金额/表格列开 OpenType `tnum` 对齐 |

视觉验收：`await frame.screenshot({scale:1})` 或 `get_screenshot` 实际看画板成图，按 6 项自检逐条核对，发现裁切/遗漏立即修。

## 交付自检（图表 + Figma 追加项）
- [ ] 图表无默认粗糙皮肤：柱有叠层/斜纹、线平滑有准星、热力是单主色明度阶梯
- [ ] 并列元素等宽对齐，间距落在 8px 栅格
- [ ] 保留原深浅极性，仅 1 个主色、0 荧光发光、0 装饰 Emoji
- [ ] 所有 KPI/金额/表格数字已 tabular-nums
- [ ] Figma 改造前已克隆原稿留 Before/After，改造后已截图目视验收

---
<sub>参数与映射整理自 吴哲轩Chris《de-ai-ui》· MIT License (c) 2026 · https://github.com/tinydesign-wq/chris-skills — 已按 ui-refiner 体系重组并标注来源，未重新授权原作者内容。</sub>
