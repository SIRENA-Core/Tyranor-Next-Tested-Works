# Tyranor-Next-Tested-Works

[Tyranor Next](https://github.com/SIRENA-Core/Tyranor-Next) 引擎页的名单：已测试游戏、哪些引擎都支持，以及还没接入的引擎。App 直接读取 `main` 分支的 [`tested-works.json`](tested-works.json)，合并到 `main` 后一般几分钟内生效，不需要更新 App。

列入名单只表示在 Android 上实测过，不表示能完整通关。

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

引擎下的 `source` 是实测记录的出处，指向固定提交的 GitHub 链接。加游戏时改成新记录所在的提交。

只收在 Android 上实测过的作品。只在电脑上测过、只能识别，或者在 VNDB 查不到的，都不收。

删游戏时直接删掉那一条。某个引擎的游戏全删了，就把整段引擎一起删掉。

## 改引擎

`engines` 的键是引擎编号，每个引擎可以写这些字段，都可以不写：

| 字段 | 说明 |
| --- | --- |
| `works`、`source` | 实测作品和出处 |
| `fullySupported` | 写 `true` 表示作品都支持：App 不再显示「已测试游戏」，VNDB 作品列表下注明「都支持」。`works` 可以留着，改回 `false` 就恢复。`EASYRPG`、`GODOT3`、`GODOT4`、`NINTENDO_SWITCH`、`PSP`、`RPGMAKER`、`RPG_MV`、`RUFFLE`、`TYRANO`、`WEB_OTHER` 没有自带 VNDB 作品列表，要同时写 `vndbListUrl` |
| `vndbListUrl` | VNDB 作品列表的地址。已接入的引擎不写就用 App 自带的 |
| `name`、`category` | 只对新引擎有用，见下文 |

例如 CatSystem2 改为都支持：

```json
"CATSYSTEM2": {
  "fullySupported": true
}
```

这份名单对所有版本的 App 生效，旧版 App 也会显示「都支持」。

已接入的引擎编号：

`AGE`、`AI5WIN`、`ARTEMIS`、`AVG32`、`CATSYSTEM2`、`CMVS`、`EASYRPG`、`ETHORNELL`（BGI）、`FVP`、`GODOT3`、`GODOT4`、`IMPACTO`（MAGES.）、`KIRIKIRI`、`MAJIRO`、`MINORI`、`N2SYSTEM`、`NINTENDO_SWITCH`、`ONS`、`PSP`、`QLIE`、`REALLIVE`、`RENPY`、`RPGMAKER`、`RPG_MV`（MV/MZ）、`RUFFLE`、`SHIINARIO`、`SIGLUS`、`SOFTPAL`、`SYSTEMNNN`、`TYRANO`、`UK2`、`WEB_OTHER`（WebOther/VN）、`XSYS35`、`XSYS4`、`YURIS`

## 新增引擎

用一个新编号，写上 `name` 和 `vndbListUrl`，App 不升级也会在引擎页显示它：

```json
"NEW_ENGINE": {
  "name": "New Engine",
  "category": "GAL",
  "vndbListUrl": "https://vndb.org/r?f=fwNewEngine-"
}
```

- `category` 是引擎页的分类：`GAL`（视觉小说，默认）、`RPGM`、`CONSOLE`（主机）、`WEB`（网页）。
- `vndbListUrl` 在 [VNDB 引擎列表](https://vndb.org/r/engines) 点开对应引擎后，从地址栏复制。
- 有实测作品时再加 `source` 和 `works`。

这样只是把引擎列出来，App 会注明当前版本还不支持运行。扫描和启动游戏仍然要等 App 接入后发版。接入时 `EngineType` 的名字要和这里的编号一致，新版 App 会自动把它当成已接入的引擎；`name` 和 `vndbListUrl` 要留着给旧版 App 用。

App 会忽略格式不对的引擎和条目，其余内容照常显示。

## 检查

提交前运行（只需要 Python 3）：

```
python scripts/validate.py
```

PR 和 `main` 会自动运行同一个检查。`main` 检查通过后，还会刷新备用下载地址 jsDelivr 的缓存。

## 兼容

已发布的 App 只认 `schemaVersion` 为 `1` 的文件。可以增加新字段，但不要改名、移动或删除现有字段，也不要移动这个文件。必须做不兼容改动时，另建一个新文件，并保留现在这份。
