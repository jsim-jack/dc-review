import os
import shutil
import sys
import json
import statistics
from datetime import datetime, timedelta, timezone
from collections import defaultdict, Counter

KST = timezone(timedelta(hours=9))

def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def parse_dt(val):
    if not val:
        return None
    val = str(val).strip()
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            dt = datetime.strptime(val, fmt)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=KST)
            return dt
        except ValueError:
            continue
    return None

def is_broken(item, broken_keywords):
    text = f"{item.get('title', '')} {item.get('description', '')}".lower()
    return any(kw.lower() in text for kw in broken_keywords)

def deduplicate_resellers(items, window_days=7):
    """동일 플랫폼 + 동일 판매자 + 동일 모델의 N일 이내 반복 게시물은 최신 1건만 유지."""
    grouped = defaultdict(list)
    no_seller = []
    for it in items:
        seller = str(it.get("seller_id") or it.get("seller") or "").strip()
        platform = str(it.get("platform") or "").strip()
        model_key = str(it.get("model_key") or "").strip()
        if not seller:
            no_seller.append(it)
            continue
        grouped[(platform, seller, model_key)].append(it)

    kept = list(no_seller)
    dedup_count = 0
    for key, group in grouped.items():
        group.sort(key=lambda x: parse_dt(x.get("posted_at")) or datetime.min.replace(tzinfo=KST), reverse=True)
        selected = []
        for it in group:
            dt = parse_dt(it.get("posted_at"))
            if not selected or dt is None:
                selected.append(it)
                continue
            last_dt = parse_dt(selected[-1].get("posted_at"))
            if last_dt is not None and abs((last_dt - dt).days) <= window_days:
                dedup_count += 1
            else:
                selected.append(it)
        kept.extend(selected)
    return kept, dedup_count

def find_latest_raw_dir(raw_root="data/raw"):
    if not os.path.exists(raw_root):
        return None, None
    dirs = [d for d in os.listdir(raw_root) if os.path.isdir(os.path.join(raw_root, d))]
    if not dirs:
        return None, None
    dirs.sort(reverse=True)
    return dirs[0], os.path.join(raw_root, dirs[0])

def main():
    now = datetime.now(KST)
    today_str = now.strftime("%Y-%m-%d")

    docs_config_dir = os.path.join("docs", "config")
    os.makedirs(docs_config_dir, exist_ok=True)
    shutil.copyfile(
        os.path.join("config", "ui_fields.json"),
        os.path.join(docs_config_dir, "ui_fields.json")
    )

    filter_rules = load_json("config/filter_rules.json", {})
    target_models_cfg = load_json("config/target_models.json", {"models": []})
    models_map = {m["model_key"]: m for m in target_models_cfg.get("models", [])}

    date_folder, raw_dir = find_latest_raw_dir("data/raw")
    if not raw_dir:
        print("[INFO] No data/raw/YYYY-MM-DD directory found. Skipping ranking build.")
        return 0

    broken_kw = filter_rules.get("exclude_broken_keywords", [])
    dedup_days = int(filter_rules.get("reseller_dedup_window_days", 7))
    min_tx_6m = int(filter_rules.get("min_transactions_6m", 3))
    median_days = int(filter_rules.get("median_window_days", 30))

    raw_listings = []
    new_prices_map = {}
    danawa_specs_map = {}
    fraud_map = defaultdict(int)
    reviews_map = defaultdict(lambda: {"kr": [], "global": []})

    # Load all JSON files in the latest raw folder (pickle.json, muse.json, etc.)
    loaded_files = []
    for fn in sorted(os.listdir(raw_dir)):
        if not fn.endswith(".json"):
            continue
        path = os.path.join(raw_dir, fn)
        payload = load_json(path, {})
        loaded_files.append(fn)

        raw_listings.extend(payload.get("used_listings", []))
        for mk, np_info in payload.get("new_prices", {}).items():
            new_prices_map[mk] = np_info
        for mk, sp_info in payload.get("danawa_specs", {}).items():
            danawa_specs_map[mk] = sp_info
        for mk, cnt in payload.get("fraud_reports", {}).items():
            fraud_map[mk] += int(cnt)
        for mk, rv in payload.get("reviews", {}).items():
            reviews_map[mk]["kr"].extend(rv.get("kr", []))
            reviews_map[mk]["global"].extend(rv.get("global", []))

    # 1) Filter broken items
    normal_listings = []
    broken_excluded = 0
    for it in raw_listings:
        if is_broken(it, broken_kw):
            broken_excluded += 1
        else:
            normal_listings.append(it)

    # 2) Deduplicate resellers within N days
    clean_listings, reseller_excluded = deduplicate_resellers(normal_listings, window_days=dedup_days)

    # 3) Group by model_key and calculate metrics
    by_model = defaultdict(list)
    for it in clean_listings:
        mk = it.get("model_key")
        if mk:
            by_model[mk].append(it)

    categories = {c: {"hot": [], "rare": [], "popular": [], "classic": []}
                  for c in ["mirrorless", "dslr", "film", "action", "lens"]}

    dt_6m = now - timedelta(days=180)
    dt_3m = now - timedelta(days=90)
    dt_1m = now - timedelta(days=median_days)
    dt_1w = now - timedelta(days=7)

    processed_models = 0
    for mk, items in by_model.items():
        meta = models_map.get(mk, {})
        cat = meta.get("category") or items[0].get("category") or "mirrorless"
        if cat not in categories:
            continue

        items_6m = [x for x in items if (parse_dt(x.get("posted_at")) or now) >= dt_6m]
        if len(items_6m) < min_tx_6m:
            continue

        processed_models += 1
        items_3m = [x for x in items_6m if (parse_dt(x.get("posted_at")) or now) >= dt_3m]
        items_1m = [x for x in items_6m if (parse_dt(x.get("posted_at")) or now) >= dt_1m]
        items_1w = [x for x in items_6m if (parse_dt(x.get("posted_at")) or now) >= dt_1w]

        price_pool = [int(x["price"]) for x in items_1m if x.get("price")]
        if not price_pool:
            price_pool = [int(x["price"]) for x in items_6m if x.get("price")]
        if not price_pool:
            continue

        used_median = int(statistics.median(price_pool))
        used_min = min(price_pool)
        used_max = max(price_pool)

        # Platform breakdown (SLR클럽 < 중고나라 < 당근 등)
        plat_prices = defaultdict(list)
        for x in (items_1m or items_6m):
            if x.get("price") and x.get("platform"):
                plat_prices[x["platform"]].append(int(x["price"]))
        by_platform = {
            p: {"min": min(vals), "max": max(vals), "median": int(statistics.median(vals))}
            for p, vals in plat_prices.items()
        }

        # Lowest links per site (active / unsold preferred)
        lowest_by_site = {}
        for x in (items_1m or items_6m):
            p = x.get("platform")
            pr = x.get("price")
            url = x.get("url")
            if not (p and pr and url):
                continue
            if p not in lowest_by_site or int(pr) < lowest_by_site[p]["price"]:
                lowest_by_site[p] = {"site": p, "price": int(pr), "url": url}

        # Condition distribution (%)
        cond_counter = Counter()
        for x in items_6m:
            codes = x.get("condition_codes") or ["FULL_BOX"]
            for c in codes:
                cond_counter[c] += 1
        total_cond = sum(cond_counter.values()) or 1
        cond_dist = {k: round(v * 100 / total_cond) for k, v in cond_counter.most_common()}

        np_info = new_prices_map.get(mk, {})
        msrp = int(np_info.get("msrp") or 0)
        new_status = np_info.get("status", "ON_SALE")
        premium_pct = round(((used_median - msrp) / msrp) * 100, 1) if msrp > 0 else 0.0

        record = {
            "model_key": mk,
            "display_name": meta.get("display_name", mk),
            "danawa_specs": danawa_specs_map.get(mk, {}),
            "new_price": {
                "msrp": msrp,
                "min": int(np_info.get("min") or msrp),
                "max": int(np_info.get("max") or msrp),
                "status": new_status,
                "url": np_info.get("url", "")
            },
            "used_price": {
                "median": used_median,
                "min": used_min,
                "max": used_max,
                "premium_pct": premium_pct,
                "by_platform": by_platform
            },
            "stats": {
                "listed": {"6m": len(items_6m), "3m": len(items_3m), "1m": len(items_1m), "1w": len(items_1w)},
                "sold": {
                    "6m": sum(1 for x in items_6m if x.get("sold")),
                    "3m": sum(1 for x in items_3m if x.get("sold")),
                    "1m": sum(1 for x in items_1m if x.get("sold")),
                    "1w": sum(1 for x in items_1w if x.get("sold")),
                }
            },
            "condition_dist": cond_dist,
            "fraud_reports": fraud_map.get(mk, 0),
            "lowest_links": sorted(lowest_by_site.values(), key=lambda x: x["price"]),
            "reviews": reviews_map.get(mk, {"kr": [], "global": []})
        }

        is_classic = bool(meta.get("classic_history", False))
        # Classify into 4 themes
        if msrp > 0 and used_median > msrp:
            if new_status == "ON_SALE":
                categories[cat]["hot"].append(record)
            elif new_status == "DISCONTINUED":
                categories[cat]["rare"].append(record)
        elif msrp == 0 or used_median <= msrp:
            categories[cat]["popular"].append(record)
            if new_status == "DISCONTINUED" and is_classic:
                categories[cat]["classic"].append(record)

    # Sort and keep TOP 5
    for cat, themes in categories.items():
        themes["hot"].sort(key=lambda x: x["used_price"]["premium_pct"], reverse=True)
        themes["rare"].sort(key=lambda x: x["used_price"]["premium_pct"], reverse=True)
        themes["popular"].sort(key=lambda x: x["stats"]["listed"]["6m"], reverse=True)
        themes["classic"].sort(key=lambda x: x["stats"]["listed"]["6m"], reverse=True)
        for tname in themes:
            themes[tname] = themes[tname][:5]
            for idx, r in enumerate(themes[tname], start=1):
                r["rank"] = idx

    output = {
        "generated_at": now.isoformat(),
        "source_date": date_folder,
        "loaded_files": loaded_files,
        "summary": {
            "raw_total": len(raw_listings),
            "broken_excluded": broken_excluded,
            "reseller_excluded": reseller_excluded,
            "clean_total": len(clean_listings),
            "qualified_models": processed_models
        },
        "categories": categories
    }

    out_dir = os.path.join("data", "rankings", date_folder)
    os.makedirs(out_dir, exist_ok=True)
    dated_path = os.path.join(out_dir, "top5.json")
    latest_path = os.path.join("data", "rankings", "latest.json")

    with open(dated_path, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    with open(latest_path, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    docs_rankings_dir = os.path.join("docs", "data", "rankings")
    os.makedirs(docs_rankings_dir, exist_ok=True)
    docs_latest_path = os.path.join(docs_rankings_dir, "latest.json")
    shutil.copyfile(latest_path, docs_latest_path)

    # This script is the sole writer of logs/daily/YYYY-MM-DD.md.
    log_dir = os.path.join("logs", "daily")
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(log_dir, f"{today_str}.md")
    log_entry = (
        f"\n### [{now.strftime('%H:%M')} KST] GitHub Actions Python (`build_rankings.py`) — 자동 집계·랭킹\n"
        f"- **입력 파일:** `{', '.join(loaded_files)}` (`data/raw/{date_folder}/`)\n"
        f"- **정제 결과:** 원본 {len(raw_listings)}건 → 고장/파손 제외 {broken_excluded}건, 리셀러(7일) 중복 제외 {reseller_excluded}건 → 유효 {len(clean_listings)}건\n"
        f"- **산출 모델:** 6개월 3건 이상 통과 {processed_models}개 모델\n"
        f"- **산출물:** `{dated_path}`, `{latest_path}`, `{docs_latest_path}`\n"
        f"- **핸드오프:** GitHub Issue 자동 생성 → **제미나이 팀장(웹 Gem)** 검수 및 요약 보고 대기\n"
    )
    if not os.path.exists(log_path):
        header = f"# Daily Ranking Build Log — {today_str}\n\n## Python 집계 실행 로그\n"
        with open(log_path, "w", encoding="utf-8") as f:
            f.write(header + log_entry)
    else:
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(log_entry)

    print(f"[OK] Built rankings -> {dated_path}, {latest_path} & {docs_latest_path} (models={processed_models})")
    return 0

if __name__ == "__main__":
    sys.exit(main())
