#!/usr/bin/env python3
"""Select Batch 18 outline headwords after bean curd.

Frequency is wordfreq 3.1.1 zipf_frequency(word, "en"). Hyphenated or
multi-word headwords also try the spaced or hyphenated twin, and the higher
Zipf wins. Sort key is Zipf rounded to two decimals, then id alphabetical.

Six outline rows are already on main under another spelling or an existing
card. They are skips, not new headwords:

  P.E.        -> PE
  Moslem      -> Muslim
  centimetre  -> centimeter
  VCD         -> versatile compact disk
  kilogramme  -> kilogram
  gramme      -> gram

The script does not invent headwords and does not write catalog cards.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

import openpyxl
from wordfreq import zipf_frequency

ROOT = Path(__file__).resolve().parents[1]
OUTLINE = Path("/tmp/outline/gaokao.txt")
CEFRJ_XLSX = Path("/tmp/cefrj/CEFR-J Wordlist Ver1.6.xlsx")
BATCH17 = ROOT / "data" / "batch-17-selection.json"
INDEX = ROOT / "public" / "atlas" / "index.json"
OUT = ROOT / "data" / "batch-18-selection.json"
WINDOW = ROOT / "data" / "batch-18-window.json"
HEADER_RE = re.compile(r"#[A-Z]")
# Outline id -> catalog id already on main. These are not new cards.
ALIASES = {
    "p-e": "pe",
    "moslem": "muslim",
    "centimetre": "centimeter",
    "vcd": "versatile-compact-disk",
    "kilogramme": "kilogram",
    "gramme": "gram",
}
EXPECTED = [
    "shopkeeper", "forgetful", "spoonful", "pollute", "grandparent", "punctual", "scold",
    "radium", "terrify", "washroom", "shaver", "overcoat", "bridegroom", "toothache",
    "changeable", "minibus", "oilfield", "woollen", "congratulation", "fingernail",
    "dictation", "headmistress", "raincoat", "dumpling", "thermos", "ripen", "typist",
    "stewardess", "shortcoming", "dustbin", "policewoman", "sharpener", "westwards",
    "airmail", "astonish", "centigrade", "seashell", "sunburnt", "schoolmate",
    "saleswoman", "semicircle", "retell", "trolleybus", "greengrocer", "schoolbag",
    "salesgirl", "videophone", "ambassadress", "stateswoman",
]
CLOSED = [
    "a", "an", "and", "are", "be", "being", "but", "he", "her", "him", "his", "i", "is",
    "it", "its", "me", "my", "of", "or", "our", "she", "the", "their", "them", "they",
    "to", "us", "we", "you", "your",
]


def make_id(word: str) -> str:
    text = word.strip().lower().replace("é", "e").replace("'", "-").replace(".", "-").replace(" ", "-")
    text = re.sub(r"-+", "-", text).strip("-")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", text):
        raise SystemExit(f"unsafe id for {word!r}: {text!r}")
    return text


def zipf_lookup(word: str) -> tuple[float, float, str]:
    forms = [word.lower()]
    if "-" in word:
        forms.append(word.lower().replace("-", " "))
    if " " in word:
        forms.append(word.lower().replace(" ", "-"))
    best_z = None
    best_via = None
    raw_self = zipf_frequency(word.lower(), "en")
    for form in forms:
        score = zipf_frequency(form, "en")
        if best_z is None or score > best_z:
            best_z = score
            best_via = form
    assert best_z is not None and best_via is not None
    return round(best_z + 1e-9, 2), raw_self, best_via


def load_outline() -> list[dict]:
    raw = OUTLINE.read_bytes()
    if raw.count(b"\n") != 3530 or raw.endswith(b"\n"):
        raise SystemExit(f"outline newline count {raw.count(b'\n')}, expected wc -l 3530 with no final newline")
    lines = raw.decode("utf-8").splitlines()
    if len(lines) != 3531:
        raise SystemExit(f"outline content lines {len(lines)}, expected 3531")
    headers = 0
    seen: set[str] = set()
    rows = []
    for line in lines:
        text = line.strip()
        if not text:
            continue
        if HEADER_RE.fullmatch(text):
            headers += 1
            continue
        key = text.lower()
        if key in seen:
            continue
        seen.add(key)
        rows.append({"w": text, "id": make_id(text)})
    if headers != 26:
        raise SystemExit(f"expected 26 letter headers, found {headers}")
    if len(rows) != 3487:
        raise SystemExit(f"expected 3487 unique headwords, found {len(rows)}")
    return rows


def load_catalog() -> tuple[set[str], set[str], set[str]]:
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    words = {row[1].lower() for row in index["words"]}
    ids = {row[0] for row in index["words"]}
    if len(index["words"]) != 3397:
        raise SystemExit(f"catalog is {len(index['words'])}, expected 3397 at the Batch 17 merge")
    merged = set()
    data = json.loads((ROOT / "data" / "word-atlas.json").read_text(encoding="utf-8"))
    for entry in data:
        for item in (entry.get("meta") or {}).get("mergedFrom") or []:
            merged.add(str(item))
    if merged != {"o-k", "p-c", "pm"}:
        raise SystemExit(f"unexpected mergedFrom ids: {sorted(merged)}")
    for alias, catalog_id in ALIASES.items():
        if catalog_id not in ids:
            raise SystemExit(f"alias target missing on main: {alias} -> {catalog_id}")
    return words, ids, merged


def load_cefrj() -> dict[str, list[dict]]:
    book = openpyxl.load_workbook(CEFRJ_XLSX, read_only=True, data_only=True)
    if "ALL_sep" not in book.sheetnames:
        raise SystemExit(f"ALL_sep missing: {book.sheetnames}")
    sheet = book["ALL_sep"]
    tags: dict[str, list[dict]] = {}
    seen = set()
    for i, row in enumerate(sheet.iter_rows(values_only=True)):
        if i == 0:
            if row[:3] != ("headword", "pos", "CEFR"):
                raise SystemExit(f"unexpected ALL_sep header {row}")
            continue
        head, pos, level = row[0], row[1], row[2]
        if not head or not pos or not level:
            continue
        key = str(head).strip().lower()
        item = {"pos": str(pos).strip(), "cefr": str(level).strip(), "headword": str(head).strip()}
        marker = (key, item["pos"], item["cefr"])
        if marker in seen:
            continue
        seen.add(marker)
        tags.setdefault(key, []).append(item)
    book.close()
    return tags


def attach(rows: list[dict], cefrj: dict[str, list[dict]]) -> None:
    for row in rows:
        z, raw, via = zipf_lookup(row["w"])
        row["zipf"] = z
        row["zipfRaw"] = raw
        row["zipfVia"] = via
        keys = [row["w"].lower()]
        via_note = None
        if "-" in row["w"] or " " in row["w"]:
            twin = row["w"].lower().replace("-", " ") if "-" in row["w"] else row["w"].lower().replace(" ", "-")
            if twin not in keys:
                keys.append(twin)
        found = []
        for key in keys:
            hit = cefrj.get(key) or []
            if hit and key != row["w"].lower():
                via_note = key
            found.extend(hit)
        uniq = []
        seen = set()
        for item in found:
            marker = (item["pos"], item["cefr"], item["headword"].lower())
            if marker in seen:
                continue
            seen.add(marker)
            uniq.append(item)
        row["cefrj"] = uniq
        row["cefrj_via"] = via_note


def skip_reason(row: dict, words: set[str], ids: set[str], merged: set[str]) -> str | None:
    if row["id"] in ALIASES:
        return "already-on-main-as-another-spelling"
    if row["id"] in merged:
        return "merged-into-existing-card"
    if row["w"].lower() in words or row["id"] in ids:
        return "already-on-main"
    return None


def main() -> None:
    outline = load_outline()
    words, ids, merged = load_catalog()
    attach(outline, load_cefrj())
    outline.sort(key=lambda row: (-row["zipf"], row["id"]))
    by_id = {row["id"]: row for row in outline}

    batch17 = json.loads(BATCH17.read_text(encoding="utf-8"))
    bean = by_id["bean-curd"]
    shopkeeper = by_id["shopkeeper"]
    applaud = by_id["applaud"]
    if bean["zipf"] != 2.88 or shopkeeper["zipf"] != 2.88 or applaud["zipf"] != 3.46:
        raise SystemExit(f"zipf anchor drift bean {bean['zipf']} shopkeeper {shopkeeper['zipf']} applaud {applaud['zipf']}")
    start17 = outline.index(applaud)
    end17 = outline.index(bean)
    expected17 = [item["id"] for item in batch17]
    window17 = [row["id"] for row in outline[start17 : end17 + 1] if row["id"] in set(expected17)]
    if window17 != expected17:
        raise SystemExit("Batch 17 order was not reproduced")
    for old in batch17:
        if by_id[old["id"]]["zipf"] != old["zipf"]:
            raise SystemExit(f"Zipf drift {old['id']}: {by_id[old['id']]['zipf']} != {old['zipf']}")

    chosen = []
    last_index = None
    for offset, row in enumerate(outline[end17 + 1 :]):
        if skip_reason(row, words, ids, merged):
            continue
        chosen.append(row)
        last_index = end17 + 1 + offset
    chosen_ids = [row["id"] for row in chosen]
    if chosen_ids != EXPECTED:
        raise SystemExit(f"window changed:\n got {chosen_ids}\n want {EXPECTED}")
    if len(chosen_ids) != 49 or len(set(chosen_ids)) != 49:
        raise SystemExit(f"expected 49 unique ids, got {len(chosen_ids)}")
    overlap = sorted(set(chosen_ids) & ids)
    if overlap:
        raise SystemExit(f"selected id already catalogued: {overlap}")
    leaked = sorted(set(chosen_ids) & set(CLOSED) & set(ALIASES))
    if leaked:
        raise SystemExit(f"closed-class or alias leaked: {leaked}")

    first = chosen[0]
    last = chosen[-1]
    first_i = outline.index(first)
    in_window_skips = []
    for row in outline[first_i : last_index + 1]:
        reason = skip_reason(row, words, ids, merged)
        if reason:
            in_window_skips.append({
                "id": row["id"],
                "w": row["w"],
                "zipf": row["zipf"],
                "reason": reason,
                "catalogId": ALIASES.get(row["id"]),
            })

    leftovers = []
    for row in outline[last_index + 1 :]:
        if row["zipf"] != last["zipf"]:
            break
        if not skip_reason(row, words, ids, merged):
            leftovers.append({"id": row["id"], "w": row["w"], "zipf": row["zipf"]})
    next_new = None
    for row in outline[last_index + 1 :]:
        if not skip_reason(row, words, ids, merged):
            next_new = {"id": row["id"], "w": row["w"], "zipf": row["zipf"]}
            break

    still_missing = []
    for row in outline:
        if skip_reason(row, words, ids, merged):
            continue
        if row["id"] not in set(chosen_ids):
            still_missing.append({"id": row["id"], "w": row["w"], "zipf": row["zipf"]})

    pub = ROOT / "public" / "atlas"
    media = []
    for row in chosen:
        entry_id = row["id"]
        media.append({
            "id": entry_id,
            "img": (pub / "img" / f"{entry_id}.webp").is_file() and (pub / "thumb" / f"{entry_id}.webp").is_file(),
            "uk": (pub / "audio" / "uk" / f"{entry_id}.mp3").is_file(),
            "us": (pub / "audio" / "us" / f"{entry_id}.mp3").is_file(),
            "ex": (pub / "audio" / "ex" / f"{entry_id}.mp3").is_file(),
            "ex2": (pub / "audio" / "ex2" / f"{entry_id}.mp3").is_file(),
        })

    selection = []
    for row in chosen:
        selection.append({
            "id": row["id"],
            "w": row["w"],
            "zipf": row["zipf"],
            "zipfRaw": row["zipfRaw"],
            "zipfVia": row["zipfVia"],
            "cefrj": row["cefrj"],
            "cefrj_via": row["cefrj_via"],
        })
    OUT.write_text(json.dumps(selection, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    report = {
        "outlineLinesWc": 3530,
        "uniqueHeadwords": 3487,
        "catalogBefore": 3397,
        "selected": len(chosen),
        "catalogAfter": 3397 + len(chosen),
        "first": {"id": first["id"], "w": first["w"], "zipf": first["zipf"]},
        "last": {"id": last["id"], "w": last["w"], "zipf": last["zipf"]},
        "zipfCounts": dict(sorted(Counter(row["zipf"] for row in chosen).items(), reverse=True)),
        "inWindowSkips": in_window_skips,
        "aliasSkips": [
            {"id": key, "w": by_id[key]["w"], "zipf": by_id[key]["zipf"], "catalogId": value}
            for key, value in ALIASES.items()
        ],
        "closedClassNotAdded": CLOSED,
        "stillMissingOutsideWindow": still_missing,
        "leftoversSameZipf": leftovers,
        "nextNewHeadword": next_new,
        "media": {
            "plate": sum(1 for item in media if item["img"]),
            "missingPlate": [item["id"] for item in media if not item["img"]],
            "uk": sum(1 for item in media if item["uk"]),
            "us": sum(1 for item in media if item["us"]),
            "missingUk": [item["id"] for item in media if not item["uk"]],
            "missingUs": [item["id"] for item in media if not item["us"]],
            "unusedEx": sum(1 for item in media if item["ex"]),
            "unusedEx2": sum(1 for item in media if item["ex2"]),
        },
        "zipfViaNotSelf": [
            {"id": row["id"], "zipf": row["zipf"], "zipfRaw": row["zipfRaw"], "zipfVia": row["zipfVia"]}
            for row in chosen
            if row["zipfVia"] != row["w"].lower()
        ],
        "batch17Check": "applaud→bean-curd reproduced; shopkeeper is the first new headword",
    }
    WINDOW.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({
        "selected": report["selected"],
        "first": report["first"],
        "last": report["last"],
        "skips": report["inWindowSkips"],
        "stillMissing": still_missing,
        "leftovers": leftovers,
        "next": next_new,
        "media": report["media"],
    }, ensure_ascii=False, indent=1))
    print("---WORDS---")
    for row in chosen:
        tags = ",".join(f"{t['pos']}:{t['cefr']}" for t in row["cefrj"]) or "-"
        print(f"{row['zipf']:.2f}\t{row['id']}\t{row['w']}\t{tags}")


if __name__ == "__main__":
    main()
