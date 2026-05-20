import json
from collections import defaultdict

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"

with open(file_path, "r", encoding="utf-8") as f:
    data = json.load(f)

print(f"Total clusters before dedup: {len(data)}")

# --- 1. Deduplicate by ID ---
seen_ids = {}
dupes_by_id = []
for c in data:
    if c["id"] in seen_ids:
        dupes_by_id.append(c["id"])
    else:
        seen_ids[c["id"]] = c
unique_by_id = list(seen_ids.values())
print(f"Duplicate IDs found: {len(dupes_by_id)} → {dupes_by_id}")

# --- 2. Deduplicate by Name (case-insensitive) ---
seen_names = {}
dupes_by_name = []
for c in unique_by_id:
    key = c["name"].strip().lower()
    if key in seen_names:
        dupes_by_name.append(c["name"])
    else:
        seen_names[key] = c
unique_data = list(seen_names.values())
print(f"Duplicate Names found: {len(dupes_by_name)} → {dupes_by_name}")
print(f"Total after dedup: {len(unique_data)}")

# --- 3. Re-sequence IDs cleanly ---
for i, c in enumerate(unique_data):
    c["id"] = f"cluster_{str(i+1).zfill(3)}"

# --- 4. Quality check: flag missing required fields ---
required_fields = ["name","location","category","products","major_trading_partners",
                    "business_size_approx","major_players","cluster_synergies","year_of_existence_origin"]
# Phase-2 enrichment fields (optional but reported if missing)
enrichment_fields = ["federations","all_sectors","private_sector_players","public_sector_players"]
issues = []
enrichment_missing = 0
for c in unique_data:
    for field in required_fields:
        if field not in c or not c[field]:
            issues.append(f"[{c['id']}] {c['name']} → missing '{field}'")
    loc = c.get("location", {})
    if not loc.get("approx_lat") or not loc.get("approx_lng"):
        issues.append(f"[{c['id']}] {c['name']} → missing lat/lng")
    if not all(f in c for f in enrichment_fields):
        enrichment_missing += 1

if issues:
    print(f"\n⚠ Quality issues ({len(issues)}):")
    for i in issues:
        print(f"  {i}")
else:
    print("\n✅ All quality checks passed!")

if enrichment_missing:
    print(f"ℹ  {enrichment_missing}/{len(unique_data)} clusters not yet enriched (run enrich_clusters.py)")
else:
    print(f"✅ All clusters have Phase-2 enrichment fields")

# --- 5. Save cleaned file ---
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(unique_data, f, indent=4, ensure_ascii=False)

# --- 6. State coverage report ---
state_counts = defaultdict(int)
category_counts = defaultdict(int)
for c in unique_data:
    state_counts[c["location"].get("state","Unknown")] += 1
    category_counts[c.get("category","Unknown")] += 1

print(f"\n📊 State Coverage ({len(state_counts)} states/UTs):")
for st, cnt in sorted(state_counts.items(), key=lambda x: -x[1]):
    print(f"  {st}: {cnt}")

print(f"\n📊 Category Breakdown ({len(category_counts)} categories):")
for cat, cnt in sorted(category_counts.items(), key=lambda x: -x[1]):
    print(f"  {cat}: {cnt}")

print(f"\n✅ Final validated dataset: {len(unique_data)} clusters saved.")
