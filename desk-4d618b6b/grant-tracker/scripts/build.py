"""_grants/*.md 의 front matter를 읽어 grants.json, grants.csv, index.html 을 만든다.
사용: python scripts/build.py   (저장소 루트에서 실행)
"""
import csv, glob, html, json, os, re, datetime, yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIELDS = ["id","category","ministry","agency","program","summary","apply_unit","cycle","round","status","announce_date","apply_start","apply_end",
          "scale","eligibility","tags","expected_2027","expected_basis","research_start","sources","last_checked","note","watch"]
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

AREA = {"뇌":"뇌","신경":"뇌","치매":"뇌","세포":"세포","줄기세포":"세포","오가노이드":"세포",
        "유전자":"유전자","유전체":"유전자","RNA":"유전자","재생의료":"재생","면역":"면역","암":"암",
        "감염병":"감염","백신":"감염","신약":"신약","의료기기":"의료기기","노화":"노화",
        "의사과학자":"의사과학자","임상":"임상","소아":"소아","희귀":"희귀"}

def load_ntis():
    path = os.path.join(ROOT, "ntis", "ntis.tsv")
    if not os.path.exists(path):
        return []
    rows = []
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            kw = [k for k in (r["kw"] or "").split("|") if k]
            areas = sorted({AREA[k] for k in kw if k in AREA})
            rows.append({"uid": r["uid"], "ministry": r["ministry"], "title": r["title"],
                         "open": r["open"].replace(".", "-"), "close": r["close"].replace(".", "-"),
                         "dup": int(r["dup"] or 1), "kw": kw, "areas": areas,
                         "url": "https://www.ntis.go.kr/rndgate/eg/un/ra/view.do?roRndUid=" + r["uid"]})
    rows.sort(key=lambda x: x["open"], reverse=True)
    return rows

def main():
    items = load()
    ntis = load_ntis()
    updated = max(str(i["last_checked"]) for i in items)
    meta = {"title": "학술연구 공고 트래커", "scope": "2025-11 ~ 2026-11 개시 공고, 2027 공고 시기 예상",
            "updated": updated, "count": len(items), "ntis_count": len(ntis), "schema_version": 3}
    nt = open(os.path.join(ROOT, "_notes", "watch.md"), encoding="utf-8").read()
    notes = yaml.safe_load(re.match(r"^---\n(.*?)\n---\n", nt, re.S).group(1))["items"]
    payload = {"meta": meta, "notes": notes, "items": items, "ntis": ntis}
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
    print(f"정밀 {len(items)}건 + NTIS {len(ntis)}건, 갱신일 {updated}")

if __name__ == "__main__":
    main()
