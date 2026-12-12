# 国内下载加速与镜像策略

用户是中国用户，下载 GitHub 上的 skill / 仓库 / Release / Raw 文件时必须保证速度与成功率。

## 硬性策略（顺序不可颠倒）

1. **先试源站** — 任何下载都先尝试 `https://github.com/...` 原地址。能直连、速度可接受就用源站，不绕镜像。
2. **失败或过慢则上镜像** — 超时、连接重置、速度长时间低于可用阈值时，切换到镜像重试。
3. **至少准备 5 个候选镜像** — 不能只挂一个。镜像站随时失效，必须多备。
4. **逐个探测、按可用选择** — 不要假设某个镜像一定活着；快速探测后再用，失败就换下一个。
5. **确保下载成功** — 全部候选都失败时，改用替代获取路径（Gitee 导入、包管理器、网页下载），不要直接放弃。

## 镜像候选清单（至少 5 个，按用途分类）

> 镜像站生命周期短，以下为常见候选，**每次使用前先探测可用性**，不要盲信。以实时可达为准。

### 仓库克隆 / 网页浏览（域名替换法）
把 `https://github.com/user/repo.git` 中的 `github.com` 替换为：

| # | 镜像域名 | 用法 |
| --- | --- | --- |
| 1 | `kgithub.com` | `git clone https://kgithub.com/user/repo.git` |
| 2 | `hub.fastgit.org` | `git clone https://hub.fastgit.org/user/repo.git` |
| 3 | `github.com.cnpmjs.org` | `git clone https://github.com.cnpmjs.org/user/repo.git` |
| 4 | `gitclone.com` | 网页粘贴仓库地址生成国内加速下载链接，支持 ZIP |
| 5 | `gh-proxy.com` | 通用代理，见下方文件下载 |

### 文件下载 / Raw / Release（前缀法）
| # | 形式 | 示例 |
| --- | --- | --- |
| A | 代理前缀 | `https://gh-proxy.com/https://github.com/user/repo/releases/download/v1/app.zip` |
| B | CDN 前缀 | `https://mirror.ghproxy.com/https://github.com/...` |
| C | jsDelivr（仅 Raw 文件） | `https://cdn.jsdelivr.net/gh/user/repo@tag/path/file` |
| D | raw 加速 | `https://raw.githubusercontent.com/...` 走代理前缀 |

### Git 全局重写（长期使用，可选）
```bash
git config --global url."https://kgithub.com/".insteadOf "https://github.com/"
# 取消：git config --global --unset url."https://kgithub.com/".insteadOf
```

## 探测与切换流程

```bash
# 1. 先探测源站与候选镜像（超时 8 秒）
for u in \
  https://github.com/user/repo \
  https://kgithub.com/user/repo \
  https://hub.fastgit.org/user/repo \
  https://github.com.cnpmjs.org/user/repo \
  https://gitclone.com/github.com/user/repo \
  https://gh-proxy.com/https://github.com/user/repo; do
  echo "== $u"; curl -sS -m 8 -o /dev/null -w "%{http_code} %{time_total}s\n" "$u" || echo FAIL
done

# 2. 选返回 200 且耗时最短的，执行实际下载
git clone <选中的地址>
```

探测命令中的 6 个地址即"1 个源站 + 5 个候选镜像"，满足最低备份要求。可根据探测结果增减。

## 兜底手段（全部镜像失败时）

- **Gitee 导入**：把 GitHub 仓库导入 Gitee 后从 Gitee 克隆（需用户账号）。
- **包管理器**：优先用官方 npm / pip / npx 渠道（如 `npx skills@latest add ...`），它们通常有国内 CDN。
- **网页手动下载**：给出直链，让用户在浏览器下载 ZIP 后本地解压。
- **系统代理**：若用户本地有代理（Clash 等），提示配置 `http.proxy`，这是最稳的方式。

## 安全提醒

- 镜像站是第三方，可能同步滞后或被篡改；**下载后核对 commit / 校验和 / 署名注释**。
- 只从可信镜像获取代码，敏感操作（登录、凭证）绝不在镜像站网页进行。
- 优先官方包管理器渠道，其次才是域名替换镜像。

## 在本 skill 中的落地点

- `preflight.md` 第 1 步搜索到相似项目后，下载走本文件的策略。
- `component-library.md` 的 `lucian.py` 走官方 API；若 API 不可达，可按本策略找镜像或改用本地目录快照 `assets/catalog-en.tsv`（检索仍可用）。
- 任何"下载失败"都要换镜像重试，不得直接告诉用户"下载不了"。
