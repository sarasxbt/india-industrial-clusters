#!/usr/bin/env python3
"""
enrich_clusters.py

Enriches each cluster in clusters.json with four new fields:
  - federations:            [{name, type, website}]  — all relevant industry bodies
  - all_sectors:            [str]  — every industry present at this cluster location
  - private_sector_players: [str]  — private companies (expands existing major_players)
  - public_sector_players:  [str]  — PSUs, govt agencies, development bodies

Uses Claude Haiku (cheapest/fastest) via Anthropic API.
Checkpoints to clusters_enriched.json after every batch so runs are restartable.

Usage:
  python3 enrich_clusters.py              # Full run
  python3 enrich_clusters.py --test       # Test: first 5 clusters only
  python3 enrich_clusters.py --resume     # Resume from checkpoint
"""

import json
import time
import sys
import os
import argparse
import anthropic

CLUSTERS_FILE  = "clusters.json"
ENRICHED_FILE  = "clusters_enriched.json"
BATCH_SIZE     = 5      # clusters per checkpoint save
SLEEP_SECS     = 1.5    # pause between batches to respect rate limits
MODEL          = "claude-haiku-4-5-20251001"

SYSTEM_PROMPT = (
    "You are an expert on Indian industrial clusters, industry federations, trade associations, "
    "and the Indian economy. You have deep knowledge of:\n"
    "- All major industry apex bodies in India (FICCI, CII, ASSOCHAM, etc.)\n"
    "- Sector Export Promotion Councils (GJEPC, AEPC, EPCH, TEXPROCIL, CHEMEXCIL, etc.)\n"
    "- State-level industry chambers and federations\n"
    "- Local cluster-level associations, cooperatives, and sanghas\n"
    "- Public sector undertakings (PSUs) and government agencies per industry\n"
    "You respond ONLY with valid JSON. No prose, no markdown, no code blocks."
)


def build_prompt(cluster: dict) -> str:
    return f"""Enrich this Indian industrial cluster with four new data fields.

CLUSTER:
{json.dumps(cluster, ensure_ascii=False, indent=2)}

Return ONLY a JSON object with exactly these four keys:

"federations"
  Array of ALL relevant federations/associations for this cluster's industries.
  Include: national apex bodies, sector Export Promotion Councils, state chambers, local associations/cooperatives.
  Each item must be: {{"name": "Official full name", "type": "National Apex Body|Sector Export Promotion Council|State Industry Body|Local Cluster Body", "website": "https://... or empty string"}}
  Rules: include minimum 2, maximum 6. Only real organizations. Set website to "" if you are not certain of the URL.

"all_sectors"
  Array of ALL industries and economic activities present at this cluster location — not just the primary category.
  Include primary, secondary, and supporting industries (e.g. logistics, packaging, finance if relevant).
  Keep each entry short (1-5 words). Minimum 2, maximum 8 entries.

"private_sector_players"
  Array of private company names. Start with the existing major_players list, then add other significant private firms if you know them with confidence. Omit if uncertain about additional names.

"public_sector_players"
  Array of government entities, PSUs, development agencies, skill councils, or government labs active in this cluster. Use [] if none are significant.

Output ONLY the JSON object. Nothing else."""


def parse_response(text: str, cluster_id: str) -> dict:
    text = text.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        start = 1
        end = len(lines) - 1 if lines[-1].strip() == "```" else len(lines)
        text = "\n".join(lines[start:end])
    data = json.loads(text)
    required = ["federations", "all_sectors", "private_sector_players", "public_sector_players"]
    for f in required:
        if f not in data:
            raise ValueError(f"Missing field '{f}' in response for {cluster_id}")
        if not isinstance(data[f], list):
            raise ValueError(f"Field '{f}' must be array for {cluster_id}")
    for fed in data["federations"]:
        if not isinstance(fed, dict) or "name" not in fed:
            raise ValueError(f"Bad federation structure for {cluster_id}")
        fed.setdefault("type", "")
        fed.setdefault("website", "")
    return data


def enrich_one(client: anthropic.Anthropic, cluster: dict) -> dict:
    resp = client.messages.create(
        model=MODEL,
        max_tokens=1200,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": build_prompt(cluster)}],
    )
    enrichment = parse_response(resp.content[0].text, cluster["id"])
    return {**cluster, **enrichment}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--test",   action="store_true", help="Process first 5 clusters only")
    parser.add_argument("--resume", action="store_true", help="Resume from checkpoint file")
    args = parser.parse_args()

    with open(CLUSTERS_FILE, "r", encoding="utf-8") as f:
        clusters = json.load(f)

    if args.test:
        clusters = clusters[:5]
        print(f"TEST MODE — {len(clusters)} clusters")
    else:
        print(f"Full run — {len(clusters)} clusters")

    # Load checkpoint if resuming
    enriched_all: list = []
    done_ids: set = set()
    if args.resume and os.path.exists(ENRICHED_FILE):
        with open(ENRICHED_FILE, "r", encoding="utf-8") as f:
            enriched_all = json.load(f)
        done_ids = {c["id"] for c in enriched_all}
        print(f"Resuming — {len(done_ids)} already done")

    todo = [c for c in clusters if c["id"] not in done_ids]
    print(f"To enrich: {len(todo)} clusters\n")

    if not todo:
        print("Nothing to do.")
        return

    client = anthropic.Anthropic()
    total_batches = (len(todo) + BATCH_SIZE - 1) // BATCH_SIZE

    for i in range(0, len(todo), BATCH_SIZE):
        batch = todo[i : i + BATCH_SIZE]
        batch_num = i // BATCH_SIZE + 1
        print(f"Batch {batch_num}/{total_batches}:")

        for cluster in batch:
            try:
                enriched = enrich_one(client, cluster)
                enriched_all.append(enriched)
                print(f"  ✓ {cluster['id']}  {cluster['name'][:55]}")
            except json.JSONDecodeError as e:
                enriched_all.append(cluster)
                print(f"  ✗ {cluster['id']}  JSON error: {e} — kept original")
            except Exception as e:
                enriched_all.append(cluster)
                print(f"  ✗ {cluster['id']}  Error: {e} — kept original")

        # Checkpoint after each batch
        with open(ENRICHED_FILE, "w", encoding="utf-8") as f:
            json.dump(enriched_all, f, ensure_ascii=False, indent=2)

        if i + BATCH_SIZE < len(todo):
            time.sleep(SLEEP_SECS)

    # Write final output
    if not args.test:
        with open(CLUSTERS_FILE, "w", encoding="utf-8") as f:
            json.dump(enriched_all, f, ensure_ascii=False, indent=2)
        print(f"\n✅ {len(enriched_all)} clusters enriched → clusters.json")
    else:
        print(f"\n✅ Test done — review {ENRICHED_FILE}")
        print("Run without --test to process all clusters and update clusters.json.")


if __name__ == "__main__":
    main()
