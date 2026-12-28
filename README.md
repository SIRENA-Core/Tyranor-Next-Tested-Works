# Tyranor-Next-Tested-Works

[Tyranor Next](https://github.com/SIRENA-Core/Tyranor-Next) 引擎页「已测试游戏」的名单。App 直接读取 `main` 分支的 [`tested-works.json`](tested-works.json)，合并到 `main` 后一般几分钟内生效，不需要更新 App。

列入名单只表示对应引擎或其含 Android 实现的上游已有可运行实测记录，不表示所有设备或完整剧情均无问题。

## 添加游戏

在 `tested-works.json` 对应引擎的 `works` 里按发售年份加一条：

```json
{
  "title": "戦女神ZERO",
  "latinTitle": "Ikusa Megami Zero",
  "chineseTitle": "战女神ZERO",
  "releaseYear": 2008,
  "developer": "Eushully",
  "vndbId": "v768"
}
```

| 字段 | 说明 |
| --- | --- |
| `title` | 原名，日文界面显示 |
| `latinTitle` | 罗马字或英文名，英文界面显示 |
| `chineseTitle` | 中文名；没有就写 `null`，中文界面改用原名 |
| `releaseYear` | 首次发售年份，以 VNDB 为准，不写汉化版或 Steam 版的年份 |
| `developer` | 主要开发会社，写法照 VNDB；不确定就写 `null` |
| `vndbId` | VNDB 作品页 `v…` 或发行页 `r…` 的编号，全表不能重复；点条目会打开这个页面 |

引擎下的 `source` 是实测记录的出处，指向固定 40 位提交号的 GitHub 文件链接。加游戏时改成新记录所在的提交。

只收实际可玩且有 VNDB 条目的作品。未测试、仅基础档案、缺 key、不可运行，或在 VNDB 查不到的，都不收。同作不同译版、试玩版或重制合集按 VNDB 去重，避免重复收录。

删游戏时直接删掉那一条。某个引擎的游戏全删了，就把整段引擎一起删掉。

## 上游数据来源与更新说明

当引擎的 TYN 专用仓库或**本身包含 Android 实现的上游引擎仓库**维护有实测/兼容表时，可以直接复用其实际可玩目录来更新 `tested-works.json`（面向 AI Agent 的完整维护手册见 [`AGENTS.md`](AGENTS.md)）：

| 引擎编号 | 上游仓库与兼容表文件 | 收录筛选规则 | 状态 |
| --- | --- | --- | --- |
| `AGE` | [SIRENA-Core/Tyranor-Next-AGE](https://github.com/SIRENA-Core/Tyranor-Next-AGE) — `README.md` | 实测通过作品 | 已收录 |
| `AI5WIN` | [SIRENA-Core/Tyranor-Next-AI5WIN](https://github.com/SIRENA-Core/Tyranor-Next-AI5WIN) — `CHANGELOG.md` | 实测通过作品 | 已收录 |
| `ARTEMIS` | [SIRENA-Core/artemis-compat](https://github.com/SIRENA-Core/artemis-compat) — `docs/verification.md` | 「已实测游戏」中实际可玩作品 | 已收录 |
| `CMVS` | [Weiss-UltimateSavior/cmvs-rs](https://github.com/Weiss-UltimateSavior/cmvs-rs) — `docs/games/README.md` | 已适配可运行作品（排除「仅基础档案，尚未适配运行」） | 已收录 |
| `IMPACTO` | [SIRENA-Core/Tyranor-Next-MAGES](https://github.com/SIRENA-Core/Tyranor-Next-MAGES) — `README.md` | 实测通过作品 | 已收录 |
| `MAJIRO` | [SIRENA-Core/Tyranor-Next-Majiro](https://github.com/SIRENA-Core/Tyranor-Next-Majiro) — `README.md` | 实测通过作品 | 已收录 |
| `MINORI` | [SIRENA-Core/Tyranor-Next-Minori](https://github.com/SIRENA-Core/Tyranor-Next-Minori) — `README.md` | 实测通过作品 | 已收录 |
| `N2SYSTEM` | [SIRENA-Core/Tyranor-Next-N2System](https://github.com/SIRENA-Core/Tyranor-Next-N2System) — `docs/validation.md` | 实测通过作品 | 已收录 |
| `QLIE` | [SIRENA-Core/Tyranor-Next-QLIE](https://github.com/SIRENA-Core/Tyranor-Next-QLIE) — `SUPPORTED-WORKS.md` | 实测通过作品 | 已收录 |
| `SHIINARIO` | [kagaminehaku/OpenShiina](https://github.com/kagaminehaku/OpenShiina) — `docs/compatibility.md`（另可参考 [Tyranor-Next-ShiinaRio](https://github.com/SIRENA-Core/Tyranor-Next-ShiinaRio)） | 仅收 `✅ Plays through` 与 `🟢 Plays`（排除 `🔒 No keys`、试玩版及重复译版） | 已收录 |
| `SYSTEMNNN` | [SIRENA-Core/SystemNNN-Emberfall](https://github.com/SIRENA-Core/SystemNNN-Emberfall) — `README.md` | 「移植测试游戏」中实测可玩作品 | 已收录 |
| `XSYS35` | [kichikuou/xsystem35-sdl2](https://github.com/kichikuou/xsystem35-sdl2) — `game_compatibility.md` | 仅收 `Supported` 行，按 VNDB 去重 | 已收录 |
| `XSYS4` | [nunuhara/xsystem4](https://github.com/nunuhara/xsystem4) — `game_compatibility.md`（Android 端：[xsystem4-android](https://github.com/kichikuou/xsystem4-android)） | 仅收 `Supported` 行，按 VNDB 去重 | 已收录 |
| `CATSYSTEM2` | [SIRENA-Core/ocs2](https://github.com/SIRENA-Core/ocs2) — `README.md` | 实测可玩作品 | 待主线接入（接入后需写 `minAppVersion`） |
| `IKURAGDL` | [VienDesuPorting/ikuradroid](https://github.com/VienDesuPorting/ikuradroid) — `COMPATIBILITY.en.md` | 仅收可运行/可玩行 | 待主线接入（接入后需同步加入 `validate.py` 的 `ENGINES`） |

## 新增引擎

TYN 新版接入引擎后，在 `engines` 里加一段，键用 TYN 里 `EngineType` 的名字，同时把它加进 `scripts/validate.py` 的 `ENGINES`。还没更新、不认识这个引擎的旧版 TYN 会直接跳过它，引擎页不会多出条目。

## 引擎换了支持方式

旧版 TYN 已经有这个引擎的条目，但这些游戏要新版才能玩时，写上 `minAppVersion`。比如 CatSystem2 从 1.90 开始内置支持：

```json
"CATSYSTEM2": {
  "minAppVersion": "1.90",
  "source": "...",
  "works": [ ... ]
}
```

- 1.90 及以上：显示「已测试游戏」。
- 低于 1.90：不显示「已测试游戏」。

VNDB 作品列表是 TYN 自带的，不受影响，新旧版本长按都能打开。

不写 `minAppVersion` 就对所有版本显示。

## 引擎编号

`AGE`、`AI5WIN`、`ARTEMIS`、`AVG32`、`CATSYSTEM2`、`CMVS`、`EASYRPG`、`ETHORNELL`（BGI）、`FVP`、`GODOT3`、`GODOT4`、`IMPACTO`（MAGES.）、`KIRIKIRI`、`MAJIRO`、`MINORI`、`N2SYSTEM`、`NINTENDO_SWITCH`、`ONS`、`PSP`、`QLIE`、`REALLIVE`、`RENPY`、`RPGMAKER`、`RPG_MV`（MV/MZ）、`RUFFLE`、`SHIINARIO`、`SIGLUS`、`SOFTPAL`、`SYSTEMNNN`、`TYRANO`、`UK2`、`WEB_OTHER`（WebOther/VN）、`XSYS35`、`XSYS4`、`YURIS`

App 会忽略不认识的引擎和格式不对的条目，其余条目照常显示。

## 检查

提交前运行（只需要 Python 3）：

```
python3 scripts/validate.py
```

PR 和 `main` 会自动运行同一个检查。`main` 检查通过后，还会刷新备用下载地址 jsDelivr 的缓存。

## 兼容

已发布的 App 只认 `schemaVersion` 为 `1` 的文件。可以增加新字段，但不要改名、移动或删除现有字段，也不要移动这个文件。必须做不兼容改动时，另建一个新文件，并保留现在这份。
