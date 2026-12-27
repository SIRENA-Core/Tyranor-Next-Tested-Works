#!/usr/bin/env python3
"""检查 tested-works.json 的格式，规则与 Tyranor Next 的解析保持一致。"""
import json
import re
import sys
from pathlib import Path

# TYN 的引擎编号（EngineType 的名字）。TYN 接入新引擎时在这里加上。
ENGINES = {
    "AGE", "AI5WIN", "ARTEMIS", "AVG32", "CATSYSTEM2", "CMVS", "EASYRPG", "ETHORNELL", "FVP", "GODOT3", "GODOT4",
    "IMPACTO", "KIRIKIRI", "MAJIRO", "MINORI", "N2SYSTEM", "NINTENDO_SWITCH", "ONS", "PSP", "QLIE", "REALLIVE",
    "RENPY", "RPGMAKER", "RPG_MV", "RUFFLE", "SHIINARIO", "SIGLUS", "SOFTPAL", "SYSTEMNNN", "TYRANO", "UK2",
    "WEB_OTHER", "XSYS35", "XSYS4", "YURIS",
}
ENGINE_FIELDS = {"minAppVersion", "source", "works"}
APP_VERSION = re.compile(r"[0-9]+(\.[0-9]+){1,2}")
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


def check(data):
    if not isinstance(data, dict) or type(data.get("schemaVersion")) is not int or data["schemaVersion"] != 1:
        return ["schemaVersion 必须是 1"]
    engines = data.get("engines")
    if not isinstance(engines, dict) or not engines:
        return ["engines 不能为空"]
    errors = []
    seen = {}
    for engine, record in engines.items():
        if engine not in ENGINES:
            errors.append(f"{engine}：不认识的引擎编号。新引擎请先加进 scripts/validate.py 的 ENGINES")
        if not isinstance(record, dict):
            errors.append(f"{engine}：应为对象")
            continue
        unknown = sorted(set(record) - ENGINE_FIELDS)
        if unknown:
            errors.append(f"{engine}：不认识的字段 {', '.join(unknown)}")
        version = record.get("minAppVersion", "0.0")
        if not isinstance(version, str) or not APP_VERSION.fullmatch(version):
            errors.append(f"{engine}：minAppVersion 应为加引号的版本号，如 \"1.90\"")
        if not SOURCE.fullmatch(str(record.get("source"))):
            errors.append(f"{engine}：source 应为固定到提交号的 GitHub 文件链接")
        works = record.get("works")
        if not isinstance(works, list) or not works:
            errors.append(f"{engine}：works 不能为空，没有实测游戏的引擎不用写")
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
    print(f"通过：{len(data['engines'])} 个引擎，{sum(len(r['works']) for r in data['engines'].values())} 部作品")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
