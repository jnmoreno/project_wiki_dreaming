import json
import os
import re
from datetime import datetime
import storage
import citations

METRICS_FILE = "wiki/metrics.jsonl"

# Writes a structured JSON line with performance and cost metrics.
def record_telemetry_event(operation, target, duration_seconds, input_tokens, output_tokens, extras=None):
    if extras is None:
        extras = {}

    event = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "operation": operation,
        "target": target,
        "duration_sec": round(duration_seconds, 2),
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens + output_tokens,
        "details": extras,
    }

    with open(METRICS_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(event, ensure_ascii=False) + "\n")


# Deterministic lint (ZERO token cost):
#    Checks for broken [[...]] links, broken citations (fonte:/source: ...) and orphan pages.
def audit_wiki_integrity():
    pages = storage.read_all_wiki_pages()
    raw_files = set(os.listdir(storage.RAW_FOLDER)) if os.path.exists(storage.RAW_FOLDER) else set()

    # Valid names without extension, used to check [[wikilinks]]
    valid_names = set()
    for file_name in pages.keys():
        valid_names.add(file_name.replace(".md", ""))

    broken_links = []
    broken_citations = []
    total_citations = 0
    referenced_pages = set()

    for file_name, content in pages.items():
        # 1. Find every [[page_name]] pattern in the text
        found_links = re.findall(r"\[\[(.*?)\]\]", content)
        for link in found_links:
            clean_link = link.strip().replace(".md", "")
            referenced_pages.add(clean_link + ".md")

            if clean_link not in valid_names:
                broken_links.append(f"In '{file_name}': broken link [[{link}]]")

        # 2. Find source citations (fonte: file.md) or (source: file.md)
        found_citations = citations.find_citations(content)
        total_citations += len(found_citations)
        for clean_source in found_citations:
            if clean_source not in raw_files:
                broken_citations.append(f"In '{file_name}': missing source '{clean_source}'")

    # 3. Orphan pages (nothing points to them via [[link]])
    orphan_pages = []
    for file_name in pages.keys():
        if file_name not in referenced_pages:
            orphan_pages.append(file_name)

    return {
        "total_pages": len(pages),
        "broken_links": broken_links,
        "total_citations": total_citations,
        "broken_citations": broken_citations,
        "orphan_pages": orphan_pages,
    }


# Computes and displays a full dashboard of the memory's health and effectiveness.
def generate_monitoring_report():
    print("\n" + "=" * 55)
    print("          MEMORY OBSERVABILITY DASHBOARD          ")
    print("=" * 55)

    # 1. Raw size (raw/) vs Compiled size (wiki/)
    raw_bytes = 0
    raw_count = 0
    if os.path.exists(storage.RAW_FOLDER):
        for file_name in os.listdir(storage.RAW_FOLDER):
            if file_name.endswith(".md"):
                raw_count += 1
                raw_bytes += os.path.getsize(os.path.join(storage.RAW_FOLDER, file_name))

    wiki_pages = storage.read_all_wiki_pages()
    wiki_bytes = sum(len(content.encode("utf-8")) for content in wiki_pages.values())

    compression_ratio = (wiki_bytes / raw_bytes * 100) if raw_bytes > 0 else 0

    print(f"\n[1. STORAGE & COMPILATION]")
    print(f"- Raw sources (raw/):      {raw_count} files ({raw_bytes:,} bytes)")
    print(f"- Wiki pages (wiki/):      {len(wiki_pages)} pages ({wiki_bytes:,} bytes)")
    print(f"- Wiki / Raw ratio:        {compression_ratio:.1f}%")

    # 2. Structural integrity (lint without LLM)
    lint = audit_wiki_integrity()
    print(f"\n[2. GRAPH INTEGRITY (DETERMINISTIC LINT)]")
    print(f"- Broken links [[...]]:    {len(lint['broken_links'])}")
    for error in lint["broken_links"]:
        print(f"    * {error}")

    print(f"- Citations found:         {lint['total_citations']}")
    if lint["total_pages"] > 0 and lint["total_citations"] == 0:
        print("    ! WARNING: the wiki has pages but no citations were found.")
        print("      Check that the citation format matches citations.py.")
    print(f"- Broken citations:        {len(lint['broken_citations'])}")
    for error in lint["broken_citations"]:
        print(f"    * {error}")

    print(f"- Orphan pages (no links): {len(lint['orphan_pages'])} -> {lint['orphan_pages']}")

    # 3. Execution telemetry (tokens, latency and context savings)
    print(f"\n[3. OPERATIONS & TOKEN TELEMETRY]")
    if not os.path.exists(METRICS_FILE):
        print("- No metrics recorded yet. Run an ingestion or query first.")
        print("=" * 55)
        return

    events = []
    with open(METRICS_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                events.append(json.loads(line))

    total_tokens = sum(e["total_tokens"] for e in events)
    average_time = sum(e["duration_sec"] for e in events) / len(events)

    # Analyze query efficiency
    queries = [e for e in events if e["operation"] == "QUERY"]
    if queries:
        savings = [e["details"].get("context_savings_pct", 0) for e in queries]
        average_savings = sum(savings) / len(savings)
    else:
        average_savings = 0

    print(f"- Total recorded operations:      {len(events)}")
    print(f"- Cumulative token usage:         {total_tokens:,} tokens")
    print(f"- Average latency per operation:  {average_time:.2f} seconds")
    if queries:
        print(f"- Average read savings (Query):   {average_savings:.1f}% of pages skipped")

    print("\n--- Last 5 operations ---")
    for ev in events[-5:]:
        print(
            f"  [{ev['timestamp']}] {ev['operation']:<8} | "
            f"{ev['duration_sec']}s | {ev['total_tokens']} tokens | Target: {ev['target']}"
        )
    print("=" * 55)
