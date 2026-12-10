#!/usr/bin/env python3
"""檢查 data/lessons 與 data/vocab 的每日講義，並重建 data/index.json。

用法：python3 scripts/build_index.py
有錯誤時會列出並以代碼 1 結束（不會寫入 index.json）。
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CATS = ["動詞", "い形容詞", "な形容詞", "片假名", "副詞"]
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
errors = []


def err(f, msg):
    errors.append(f"{f}: {msg}")


def check_ruby(f, s):
    if s.count("{") != s.count("}"):
        err(f, f"讀音標記大括號不成對：{s[:40]}")


def walk_strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, list):
        for x in o:
            yield from walk_strings(x)
    elif isinstance(o, dict):
        for x in o.values():
            yield from walk_strings(x)


def check_words(f, words, n):
    if len(words) != n:
        err(f, f"單字數應為 {n}，實際 {len(words)}")
    for w in words:
        for k in ("word", "reading", "explain_ja", "meaning_zh", "examples"):
            if not w.get(k):
                err(f, f"單字 {w.get('word')} 缺少 {k}")
        if len(w.get("examples", [])) != 3:
            err(f, f"單字 {w.get('word')} 例句應為 3 句")


def check_choice(f, q, i):
    if len(q.get("options", [])) != 4:
        err(f, f"第 {i+1} 題選項應為 4 個")
    if q.get("answer") not in (0, 1, 2, 3):
        err(f, f"第 {i+1} 題 answer 應為 0–3")


def load(p):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        err(p.name, f"JSON 無法解析：{e}")
        return None


days = {}
for p in sorted((DATA / "lessons").glob("*.json")):
    d = load(p)
    if d is None:
        continue
    f = f"lessons/{p.name}"
    if d.get("date") != p.stem or not DATE.match(p.stem):
        err(f, "date 欄位必須和檔名相同（YYYY-MM-DD）")
    if not str(d.get("url", "")).startswith("https://"):
        err(f, "url 必須是 https:// 開頭")
    check_words(f, d.get("vocab", []), 5)
    qs = d.get("quiz", [])
    if len(qs) != 5:
        err(f, f"新聞測驗應為 5 題，實際 {len(qs)}")
    for i, q in enumerate(qs):
        check_choice(f, q, i)
    for s in walk_strings(d):
        check_ruby(f, s)
    days.setdefault(p.stem, {})["news"] = {"title_ja": d.get("title_ja", ""), "title_zh": d.get("title_zh", "")}

for p in sorted((DATA / "vocab").glob("*.json")):
    d = load(p)
    if d is None:
        continue
    f = f"vocab/{p.name}"
    if d.get("date") != p.stem or not DATE.match(p.stem):
        err(f, "date 欄位必須和檔名相同（YYYY-MM-DD）")
    words = d.get("words", [])
    # 舊格式：每類 1 個（5 個字、10 題）；新格式：每類 3 個（15 個字、20 題）
    per = 3 if len(words) == 15 else 1
    check_words(f, words, 5 * per)
    if [w.get("cat") for w in words] != [c for c in CATS for _ in range(per)]:
        err(f, f"單字類別順序必須是：{'、'.join(CATS)}（每類 {per} 個，依序排列）")
    qs = d.get("quiz", [])
    if len(qs) != 10 * (2 if per == 3 else 1):
        err(f, f"單字測驗應為 {10 * (2 if per == 3 else 1)} 題，實際 {len(qs)}")
    for i, q in enumerate(qs):
        t = q.get("type", "choice")
        if t == "choice":
            check_choice(f, q, i)
            if q.get("kind") == "listen" and not q.get("say"):
                err(f, f"第 {i+1} 題聽音題缺少 say")
        elif t in ("speak", "write"):
            if not q.get("ref"):
                err(f, f"第 {i+1} 題缺少參考答案 ref")
        else:
            err(f, f"第 {i+1} 題 type 不正確：{t}")
    for s in walk_strings(d):
        check_ruby(f, s)
    days.setdefault(p.stem, {})["words"] = [
        {"word": w.get("word"), "reading": w.get("reading"), "meaning_zh": w.get("meaning_zh"), "cat": w.get("cat")}
        for w in words
    ]

if errors:
    print("發現錯誤：")
    print("\n".join("  - " + e for e in errors))
    sys.exit(1)

(DATA / "index.json").write_text(
    json.dumps({"days": dict(sorted(days.items()))}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
)
print(f"OK：共 {len(days)} 天，已更新 data/index.json")
