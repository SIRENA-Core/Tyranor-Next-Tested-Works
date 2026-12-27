#!/usr/bin/env python3
"""检查 tested-works.json 的格式，规则与 Tyranor Next 的解析保持一致。"""
import json
import re
import sys
from pathlib import Path

# Tyranor Next 已接入的引擎。其他编号当作新引擎，需要写 name 和 vndbListUrl。
ENGINES = {
    "AGE", "AI5WIN", "ARTEMIS", "AVG32", "CATSYSTEM2", "CMVS", "EASYRPG", "ETHORNELL", "FVP", "GODOT3", "GODOT4",
    "IMPACTO", "KIRIKIRI", "MAJIRO", "MINORI", "N2SYSTEM", "NINTENDO_SWITCH", "ONS", "PSP", "QLIE", "REALLIVE",
    "RENPY", "RPGMAKER", "RPG_MV", "RUFFLE", "SHIINARIO", "SIGLUS", "SOFTPAL", "SYSTEMNNN", "TYRANO", "UK2",
    "WEB_OTHER", "XSYS35", "XSYS4", "YURIS",
}
# App 自带 VNDB 作品列表的只有视觉小说引擎，这些引擎没有。
NO_VNDB_LIST = {
    "EASYRPG", "GODOT3", "GODOT4", "NINTENDO_SWITCH", "PSP", "RPGMAKER", "RPG_MV", "RUFFLE", "TYRANO", "WEB_OTHER",
}
# App 内部编号，引擎页上没有单独的条目，写了也不会显示。
HIDDEN = {
    "RPG_MZ": "请写在 RPG_MV 里", "VN": "请写在 WEB_OTHER 里",
    "PC": "App 不显示它", "ANDROID_APP": "App 不显示它", "RUNTIME_MODULE": "App 不显示它", "UNKNOWN": "App 不显示它",
}
ENGINE_FIELDS = {"name", "category", "vndbListUrl", "fullySupported", "source", "works"}
CATEGORIES = ("GAL", "RPGM", "CONSOLE", "WEB")
ENGINE_ID = re.compile(r"[A-Z][A-Z0-9_]{1,31}")
VNDB_LIST = re.compile(r"https://vndb\.org/r\?f=[A-Za-z0-9_-]{2,200}")
FIELDS = ("title", "latinTitle", "chineseTitle", "releaseYear", "developer", "vndbId")
NULLABLE = {"chineseTitle", "developer"}
SOURCE = re.compile(r"https://github\.com/[\w.-]+/[\w.-]+/blob/[0-9a-f]{40}/\S+")
VNDB_ID = re.compile(r"[vr][1-9][0-9]{0,8}")


def reject_duplicate_keys(pairs):
    keys = [key for key, _ in pairs]
    repeated = {key for key in keys if keys.count(key) > 1}
    if repeated:
        raise ValueError(f"重复的键：{', '.join(sorted(repeated))}")
    return dict(pairs)


def check_work(work, where):
    if not isinstance(work, dict):
        return [f"{where}：应为对象"]
    errors = [f"{where}：缺少 {field}" for field in FIELDS if field not in work]
    for field in FIELDS:
        if field not in work or (work[field] is None and field in NULLABLE):
            continue
        value = work[field]
        if field == "releaseYear":
            if type(value) is not int or not 1980 <= value <= 2100:
                errors.append(f"{where}：releaseYear 应为 1980 到 2100 的整数")
        elif not isinstance(value, str) or not value.strip() or value != value.strip():
            errors.append(f"{where}：{field} 应为非空文字，首尾不能有空格")
        elif field == "vndbId" and not VNDB_ID.fullmatch(value):
            errors.append(f"{where}：vndbId 应为 v 或 r 加数字")
    return errors


def check_engine(engine, record):
    """检查引擎本身的字段；作品在 check 里逐条检查。"""
    errors = []
    unknown = sorted(set(record) - ENGINE_FIELDS)
    if unknown:
        errors.append(f"{engine}：不认识的字段 {', '.join(unknown)}")
    if not ENGINE_ID.fullmatch(engine):
        errors.append(f"{engine}：引擎编号只能用大写字母、数字和下划线，以字母开头")
    if engine in HIDDEN:
        errors.append(f"{engine}：不能用这个编号，{HIDDEN[engine]}")
    elif engine not in ENGINES and ("name" not in record or "vndbListUrl" not in record):
        errors.append(f"{engine}：不在已接入的引擎里。新引擎要写 name 和 vndbListUrl，否则请检查编号是否写错")
    name = record.get("name", "-")
    if not isinstance(name, str) or not name.strip() or name != name.strip():
        errors.append(f"{engine}：name 应为非空文字，首尾不能有空格")
    if record.get("category", "GAL") not in CATEGORIES:
        errors.append(f"{engine}：category 只能是 {'、'.join(CATEGORIES)}")
    if "vndbListUrl" in record and not VNDB_LIST.fullmatch(str(record["vndbListUrl"])):
        errors.append(f"{engine}：vndbListUrl 应为 https://vndb.org/r?f= 开头的发行列表链接")
    if not isinstance(record.get("fullySupported", False), bool):
        errors.append(f"{engine}：fullySupported 只能是 true 或 false")
    if record.get("fullySupported") is True and engine in NO_VNDB_LIST and "vndbListUrl" not in record:
        errors.append(f"{engine}：App 没有自带它的 VNDB 作品列表，写 fullySupported 时要同时写 vndbListUrl")
    works = record.get("works", [])
    if not isinstance(works, list) or ("works" in record and not works):
        errors.append(f"{engine}：works 应为非空列表，没有实测游戏就不写")
    if works and not SOURCE.fullmatch(str(record.get("source"))):
        errors.append(f"{engine}：有 works 时，source 应为固定到提交号的 GitHub 文件链接")
    if engine in ENGINES and not works and "vndbListUrl" not in record and record.get("fullySupported") is not True:
        errors.append(f"{engine}：没有任何有效内容，请删掉整段")
    return errors


def check(data):
    if not isinstance(data, dict) or type(data.get("schemaVersion")) is not int or data["schemaVersion"] != 1:
        return ["schemaVersion 必须是 1"]
    engines = data.get("engines")
    if not isinstance(engines, dict) or not engines:
        return ["engines 不能为空"]
    errors = []
    seen = {}
    names = {}
    for engine, record in engines.items():
        if not isinstance(record, dict):
            errors.append(f"{engine}：应为对象")
            continue
        errors += check_engine(engine, record)
        name = str(record.get("name", engine)).casefold()
        if name in names:
            errors.append(f"{engine}：name 与 {names[name]} 重复")
        names.setdefault(name, engine)
        works = record.get("works", [])
        if not isinstance(works, list):
            continue
        for index, work in enumerate(works, 1):
            title = work.get("title") if isinstance(work, dict) else None
            where = f"{engine} 第 {index} 条（{title}）"
            work_errors = check_work(work, where)
            errors += work_errors
            if work_errors:
                continue
            if work["vndbId"] in seen:
                errors.append(f"{where}：vndbId 与 {seen[work['vndbId']]} 重复")
            seen.setdefault(work["vndbId"], where)
        years = [w["releaseYear"] for w in works if isinstance(w, dict) and type(w.get("releaseYear")) is int]
        if years != sorted(years):
            errors.append(f"{engine}：works 应按 releaseYear 从早到晚排列")
    return errors


def main():
    path = Path(__file__).resolve().parent.parent / "tested-works.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
    except ValueError as error:
        print(f"JSON 无法解析：{error}")
        return 1
    errors = check(data)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"通过：{len(data['engines'])} 个引擎，{sum(len(r.get('works', [])) for r in data['engines'].values())} 部作品")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
