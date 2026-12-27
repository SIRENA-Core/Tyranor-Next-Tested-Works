# Tyranor-Next-Tested-Works

[Tyranor Next](https://github.com/SIRENA-Core/Tyranor-Next) 引擎页「已测试游戏」的名单。App 直接读取 `main` 分支的 [`tested-works.json`](tested-works.json)，合并到 `main` 后一般几分钟内生效，不需要更新 App。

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

## 引擎编号

`engines` 的键是 Tyranor Next 内部的引擎编号，区分大小写。以下引擎目前可用：

`AGE`、`AI5WIN`、`EASYRPG`、`GODOT3`、`GODOT4`、`IMPACTO`（MAGES.）、`MAJIRO`、`MINORI`、`N2SYSTEM`、`QLIE`、`RENPY`、`RPGMAKER`、`RUFFLE`、`SHIINARIO`、`YURIS`

App 会忽略不认识的引擎编号和格式不对的条目，其余条目照常显示。App 新接入的外置引擎要先发版，才能显示它的名单；同时把编号加进 `scripts/validate.py`。

## 检查

提交前运行（只需要 Python 3）：

```
python scripts/validate.py
```

PR 和 `main` 会自动运行同一个检查。`main` 检查通过后，还会刷新备用下载地址 jsDelivr 的缓存。

## 兼容

已发布的 App 只认 `schemaVersion` 为 `1` 的文件。可以增加新字段，但不要改名、移动或删除现有字段，也不要移动这个文件。必须做不兼容改动时，另建一个新文件，并保留现在这份。
