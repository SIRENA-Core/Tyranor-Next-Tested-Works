# AGENTS.md — Tyranor-Next-Tested-Works 维护指南

本文件面向负责更新本仓库的 AI Agent 与维护者，提供上游名单来源、收录口径、VNDB 查询规范与提交前必跑检查，确保每次更新可复现、零编造、一次过 CI。

## 1. 仓库定位与核心文件

- **`tested-works.json`**：[Tyranor Next](https://github.com/SIRENA-Core/Tyranor-Next) App 直接拉取的「已测试游戏」数据文件（`schemaVersion: 1`）。合并到 `main` 后由 CI 自动刷新 jsDelivr 缓存。
- **`scripts/validate.py`**：唯一权威格式校验脚本，与 App 端解析规则保持一致。包含 `ENGINES` 白名单、字段必填/可空校验、`source` 固定提交正则、`vndbId` 全局唯一校验与 `releaseYear` 升序校验。
- **`.github/workflows/validate.yml`**：PR 与 `main` 推送时自动运行 `python3 scripts/validate.py`；`main` 通过后刷新 jsDelivr。
- **`.gitattributes`**：全仓库强制 LF 换行（`* text=auto eol=lf`）。

> **兼容红线**：不要修改 `schemaVersion`，不要重命名/删除已有字段，也不要移动 `tested-works.json`。

## 2. 各引擎上游名单来源总表

### 2.1 主线已接入、已收录的 13 个引擎

| 引擎 ID | TYN 形态 | 上游仓库 URL | 实测 / 兼容表文件路径 | 收录筛选规则 | 主线状态 |
| --- | --- | --- | --- | --- | --- |
| `AGE` | 外置模块 | `https://github.com/SIRENA-Core/Tyranor-Next-AGE` | `README.md` | 实测通过作品 | 已接入 |
| `AI5WIN` | 外置模块 | `https://github.com/SIRENA-Core/Tyranor-Next-AI5WIN` | `CHANGELOG.md` | 实测通过作品 | 已接入 |
| `ARTEMIS` | 外置/兼容层 | `https://github.com/SIRENA-Core/artemis-compat` | `docs/verification.md` | 「已实测游戏」中实际可玩作品 | 已接入 |
| `CMVS` | 外置模块 | `https://github.com/Weiss-UltimateSavior/cmvs-rs` | `docs/games/README.md` | 已适配可运行作品；**排除**「仅基础档案，尚未适配运行」 | 已接入 |
| `IMPACTO` | 外置模块 | `https://github.com/SIRENA-Core/Tyranor-Next-MAGES` | `README.md` | 实测通过作品 | 已接入 |
| `MAJIRO` | 外置模块 | `https://github.com/SIRENA-Core/Tyranor-Next-Majiro` | `README.md` | 实测通过作品 | 已接入 |
| `MINORI` | 外置模块 | `https://github.com/SIRENA-Core/Tyranor-Next-Minori` | `README.md` | 实测通过作品 | 已接入 |
| `N2SYSTEM` | 外置模块 | `https://github.com/SIRENA-Core/Tyranor-Next-N2System` | `docs/validation.md` | 实测通过作品 | 已接入 |
| `QLIE` | 外置模块 | `https://github.com/SIRENA-Core/Tyranor-Next-QLIE` | `SUPPORTED-WORKS.md` | 实测通过作品 | 已接入 |
| `SHIINARIO` | 外置模块 | `https://github.com/kagaminehaku/OpenShiina`（TYN 包装仓：`SIRENA-Core/Tyranor-Next-ShiinaRio`） | `docs/compatibility.md` | 仅收主表 `✅ Plays through` 与 `🟢 Plays`；**排除** `🔒 No keys`、`[Trial]` 试玩版及重复英文/译版 | 已接入 |
| `SYSTEMNNN` | 外置模块 | `https://github.com/SIRENA-Core/SystemNNN-Emberfall` | `README.md` | 「移植测试游戏」中实测可玩作品 | 已接入 |
| `XSYS35` | 内置/原生 | `https://github.com/kichikuou/xsystem35-sdl2` | `game_compatibility.md` | 仅收 `Supported` 行；**排除** `Unknown` / `Unsupported`；同作译版按 VNDB 去重 | 已接入 |
| `XSYS4` | 内置/原生 | `https://github.com/nunuhara/xsystem4`（Android 端：`https://github.com/kichikuou/xsystem4-android`） | `game_compatibility.md` | 仅收 `Supported` 行；**排除** `Unknown` / `Unsupported`；同作译版与扩展包按 VNDB 去重 | 已接入 |

### 2.2 有上游 Android 实测表、待 TYN 主线接入的引擎

| 引擎 ID | 预期 TYN 形态 | 上游仓库 URL | 实测 / 兼容表文件路径 | 收录筛选规则 | 接入时注意事项 |
| --- | --- | --- | --- | --- | --- |
| `CATSYSTEM2` | 内置原生（`ocs2`） | `https://github.com/SIRENA-Core/ocs2` | `README.md` | 实测可玩作品 | TYN 主线切到 `ocs2` 后补充，并务必设置 `minAppVersion` |
| `IKURAGDL` | 待定（外置/内置） | `https://github.com/VienDesuPorting/ikuradroid` | `COMPATIBILITY.en.md` | 仅收实际可玩/可运行行 | TYN 主线接入 `EngineType` 后，先将引擎 ID 加入 `scripts/validate.py` 的 `ENGINES` |

### 2.3 目前无结构化上游作品表的其余引擎

`scripts/validate.py` 中其余引擎（`AVG32`、`EASYRPG`、`ETHORNELL`、`FVP`、`GODOT3`、`GODOT4`、`KIRIKIRI`、`NINTENDO_SWITCH`、`ONS`、`PSP`、`REALLIVE`、`RENPY`、`RPGMAKER`、`RPG_MV`、`RUFFLE`、`SIGLUS`、`SOFTPAL`、`TYRANO`、`UK2`、`WEB_OTHER`、`YURIS`）目前上游没有可直接复用的结构化 Android 实测作品表；若未来出现官方或上游维护的 Android 实测清单，再按本文规范补充并同步更新本表与 `README.md`。

## 3. 收录与去重口径

1. **只收实际可玩**：严格按上游状态筛选（如 `Supported`、`✅ Plays through`、`🟢 Plays`、实测通过），不收未测试、`Unknown`、`Unsupported`、`🔒 No keys` 或「仅基础档案，尚未适配运行」的作品。
2. **上游含 Android 实现即可复用**：只要引擎上游仓库本身具备 Android 实现（APK / Android 后端 / 独立 Android 包装仓），即可直接复用该上游的实测/兼容表。
3. **`source` 必须锁定 40 位 Commit SHA**：
   - 格式必须严格匹配 `https://github.com/<owner>/<repo>/blob/<40位小写十六进制SHA>/<path>`。
   - 禁止使用 `main`、`master` 或 tag 名。每次更新某引擎名单时，把 `source` 更新到所读取文件对应的最新 40 位 commit SHA。
4. **去重与全局唯一**：
   - 同一部作品的不同语言译版（EN / CN / FanTL / MangaGamer / Steam）、试玩版（`[Trial]`）、资料片合集或重制版若指向同一 VNDB 作品，仅保留一条。
   - `vndbId` 必须**全文件跨引擎唯一**；若新引擎与已有引擎撞车，保留原有引擎条目并在 PR 说明中记录跳过原因。
5. **VNDB 查不到的不收**：同人迷你游戏、附赠小工具或非 VN 条目若在 VNDB 无对应条目，一律跳过，并在 PR 说明里列出跳过清单，**严禁编造 `vndbId` 或元数据**。

## 4. VNDB API v2 查询与字段规范

所有元数据必须通过官方 VNDB API v2 查询核验，禁止凭记忆手填：

- **作品查询**：`POST https://api.vndb.org/kana/vn`
  - 请求体示例：
    ```json
    {
      "filters": ["id", "=", "v768"],
      "fields": "id,title,alttitle,titles{lang,title,latin,official,main},released,developers{name,original}",
      "results": 100
    }
    ```
  - 批量按 ID 查询可用 `["or", ["id", "=", "v1"], ["id", "=", "v2"], ...]`（每批 50 条以内）；按开发商全量拉取可用 `["developer", "=", ["id", "=", "p120"]]`；按标题搜索可用 `["search", "=", "关键词"]`，并对模糊结果核对开发商、年份与别名。
- **发行页查询（仅当上游使用 `r…` 且对应独立合集/版本时）**：`POST https://api.vndb.org/kana/release`
  - 推荐 `fields`：`id,title,alttitle,released,producers{name,original,developer},vns{id,title,alttitle,released}`。
- **请求礼仪**：复用 HTTPS Keep-Alive 连接，请求间隔 0.15–0.3s，遇到 HTTP 429 自动退避重试。

### 字段映射规则

每条作品对象**必须包含全部 6 个键**（即使可空字段为 `null` 也不能省略键）：

| 字段 | 类型 | 取值规范 |
| --- | --- | --- |
| `title` | `string`（必填，去首尾空格） | 优先 `titles` 中 `lang == "ja" && main == true` 的 `title`；否则取 `alttitle`，再回退到顶层 `title` |
| `latinTitle` | `string`（必填，去首尾空格） | VNDB 顶层 `title`（罗马字或官方英文名） |
| `chineseTitle` | `string | null` | 优先 `titles` 中 `lang == "zh-Hans" && official == true`，其次首个 `lang == "zh-Hans"`；VNDB 无简体中文名时写 `null` |
| `releaseYear` | `int`（1980–2100） | VNDB `released` 字段前 4 位数字（首次发售年份，不用汉化版/Steam 移植版年份） |
| `developer` | `string | null` | VNDB `developers[0].name`（发行页则优先 `developer == true` 的 producer）；无则写 `null` |
| `vndbId` | `string`（必填，全局唯一） | 匹配 `^[vr][1-9][0-9]{0,8}$` |

### 排序与 JSON 格式

- 每个引擎的 `works` **必须按 `releaseYear` 升序排列**；同一年份建议按 `vndbId` 数值升序排列以保证 diff 稳定。
- `tested-works.json` 使用 2 空格缩进、UTF-8 原样输出中文/日文（`ensure_ascii=False`）、LF 换行且文件末尾保留一个换行符。

## 5. 提交前必跑检查

```bash
python3 scripts/validate.py
```

确认满足以下全部条件后再提交 PR：
1. `python3 scripts/validate.py` 退出码为 `0`，输出引擎数与作品总数与预期一致。
2. `git diff --stat` 仅包含预期修改的文件（`tested-works.json`、`README.md`、`AGENTS.md`，新引擎才改 `scripts/validate.py`）。
3. 所有新增/更新引擎的 `source` 均为真实存在的 40 位 commit SHA GitHub `blob` 链接。
4. PR 说明中清晰列出：各引擎新增/更新作品数、跳过的条目及原因（不可玩 / 重复 VNDB ID / VNDB 未收录）。
