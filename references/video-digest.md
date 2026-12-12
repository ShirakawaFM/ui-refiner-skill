# 看视频能力 — video-digest

来源仓库：https://github.com/Mo1ssanite/video-digest （MIT）
定位：**资料获取层**。本 skill 的三份"视频来源"文档此前只靠文字简介，video-digest 让 agent 能真正把视频内容抽帧、读字幕、画字互校地消化掉——补上"信息来源"这块短板。

## 它是什么

面向 AI Agent 的轻量看视频 Skill & CLI。丢进 B 站、抖音、YouTube 或本地视频，省流取帧、默认免本地转录、画字互校，不绑特定客户端。

## 核心优势

- **省流直达**：长片低清探路 + 高清按需 Range 截单帧；小/近体积短片直接合并直拉。不拖无用高清整片。
- **低本机开销**：优先读平台字幕与硬字幕，默认不跑本地 Whisper/OCR；只依赖 ffmpeg + 3 个轻量 Python 包，带 `--doctor` 体检。轻薄本无感。
- **省 Token 读图**：8×8 分块检测 + 视觉指向词加权 + 动态窗口轮转选点 + 6 帧去重；60s 内封顶 8–18 帧，20m+ 阶梯 54–90 帧并附 `index.md` 行号导读表，支持 `--range` 局部下钻。
- **AI 字幕画字互校**：无 OCR 探测底部硬字幕，拼 ≤3 张条带图，专治专有名词/英文/数字同音误识。
- **口令直塞跨端**：直接粘 B 站/抖音分享口令；B 站多 P 自动目录；抖音免登录；扫码一次维持数月。

## 支持来源

| 来源 | 默认能力 | 可选增强 |
| --- | --- | --- |
| B 站（链接/b23.tv/口令/?p=N） | 免登录抽帧、多 P 目录、章节、官方 AI 总结、热评、公开字幕 | 扫码登录解锁 AI 字幕与稳定 1080p |
| 抖音（口令/短链/视频/图文） | 免登录直连；图文免 ffmpeg | 无字幕视频加 `--whisper` |
| YouTube 等 | 需 `yt-dlp` 提取字幕/直链 | `--whisper` 兜底 |
| 本地视频 | 分块抽帧、联系表、硬字幕条带 | `--whisper` 转录 |

## 安装（用户明确要求看视频时用；遵守工程纪律，别默认装重依赖）

按仓库"Agent 看这里"5 步：
1. `npx skills add Mo1ssanite/video-digest`，无 npx 则 clone 到 `skills/video-digest`（国内按 `mirrors.md`）
2. `pip install -r requirements.txt`（仅 numpy/Pillow/qrcode）。**不要默认装 faster-whisper / yt-dlp**，按需再装
3. 检查 ffmpeg/ffprobe 在 PATH；缺失征得同意后装（Windows `winget install Gyan.FFmpeg`）
4. `python scripts/video_digest.py --doctor --json` + `python -m unittest discover -s tests` 验证。**严禁打印任何 Cookie/密钥**
5. 公开链接免登录；仅在用户要 B 站 AI 字幕/1080p 时才引导扫码（`bili_login.py --start --json` → `--poll`）

## 常用命令

```bash
python scripts/video_digest.py --doctor --json                    # 体检
python scripts/video_digest.py "https://www.bilibili.com/video/BV1xx..." --list-pages --json
python scripts/video_digest.py "B站链接"                          # 生成完整档案
python scripts/video_digest.py "抖音口令" --json
python scripts/video_digest.py "./demo.mp4" --json
python scripts/video_scene_frames.py "视频" --find "可疑词" --crop bottom --json
python scripts/video_scene_frames.py "长视频" --range "35:00-55:00" --json
```

输出目录：`video-digest-out/<视频名>/` 下有 `index.md`（元数据/章节/总结/热评/分段字幕/帧清单）、`meta.json`、`frames/`、`sheets/`、`crops/`。

## 与本 skill 的关系

- **强化资料获取**：用户再丢来一个视频链接（像本 skill 依赖的三个 B 站视频），可用它按帧+字幕精读，而不是只拿文字简介。
- **省 token 契合**：它的"少拉流、少推理、少量拼图看清重点"与本 skill 的省交互、少打扰理念一致。
- **材料分级**：`index.md` 区分「原始材料 / 机械加工 / AI 推断」，与本 skill "诚实报告未验证项"一致——引用视频结论时可据此标注来源是字幕原文还是 AI 总结。
- 不擅自安装，用户要看视频/明确要求时才启用；不突破私密权限、不绕验证码。

## 合规边界

只访问公开可见内容，不提供私密突破或人机验证绕过。私密/删除/风控作品明确报错。
