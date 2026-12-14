"""_grants/*.md 의 front matter를 읽어 grants.json, grants.csv, index.html 을 만든다.
사용: python scripts/build.py   (저장소 루트에서 실행)
"""
import csv, glob, html, json, os, re, datetime, yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIELDS = ["id","category","ministry","agency","program","summary","apply_unit","cycle","round","status","announce_date","apply_start","apply_end",
          "scale","eligibility","tags","expected_2027","expected_basis","sources","last_checked","note","watch"]
REQUIRED = ["id","category","ministry","agency","program","summary","apply_unit","summary","apply_unit","cycle","status","expected_basis","last_checked"]

def load():
    items = []
    for p in sorted(glob.glob(os.path.join(ROOT, "_grants", "*.md"))):
        txt = open(p, encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
        if not m:
            raise SystemExit(f"front matter 없음: {p}")
        d = yaml.safe_load(m.group(1))
        miss = [k for k in REQUIRED if d.get(k) in (None, "")]
        if miss:
            raise SystemExit(f"{p}: 필수 항목 누락 {miss}")
        if os.path.basename(p)[:-3] != d["id"]:
            raise SystemExit(f"{p}: 파일명과 id 불일치")
        for k in FIELDS:
            v = d.get(k)
            if isinstance(v, (datetime.date, datetime.datetime)):
                d[k] = v.isoformat()
            d.setdefault(k, None)
        items.append({k: d[k] for k in FIELDS})
    items.sort(key=lambda x: (str(x["announce_date"] or "9999"), x["id"]))
    return items

def main():
    items = load()
    updated = max(str(i["last_checked"]) for i in items)
    meta = {"title": "학술연구 공고 트래커", "scope": "2025-11 ~ 2026-11 개시 공고, 2027 공고 시기 예상",
            "updated": updated, "count": len(items), "schema_version": 2}
    nt = open(os.path.join(ROOT, "_notes", "watch.md"), encoding="utf-8").read()
    notes = yaml.safe_load(re.match(r"^---\n(.*?)\n---\n", nt, re.S).group(1))["items"]
    payload = {"meta": meta, "notes": notes, "items": items}
    with open(os.path.join(ROOT, "grants.json"), "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    with open(os.path.join(ROOT, "grants.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for i in items:
            row = dict(i); row["tags"] = ";".join(i["tags"] or []); row["sources"] = " ".join(i["sources"] or []); row["watch"] = " | ".join(i["watch"] or [])
            w.writerow(row)
    tpl = open(os.path.join(ROOT, "scripts", "template.html"), encoding="utf-8").read()
    out = tpl.replace("/*__DATA__*/null", json.dumps(payload, ensure_ascii=False))
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(out)
    print(f"{len(items)}건, 갱신일 {updated}")

if __name__ == "__main__":
    main()
