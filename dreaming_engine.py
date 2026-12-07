import os
import json
import time
from openai import OpenAI
import storage
import observability

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
MODEL = "gemini-flash-lite-latest"


# Runs in the background to resolve contradictions and clean up duplicates.
def run_dreaming():
    print("\n[DREAMING] Starting nightly memory consolidation cycle...")
    start = time.time()  # <--- MONITORING: start the timer

    current_index = storage.read_index()
    recent_logs = storage.read_recent_logs()
    wiki_pages = storage.read_all_wiki_pages()
    formatted_pages = json.dumps(wiki_pages, ensure_ascii=False, indent=2)

    dream_prompt = f"""
    You are the 'Dreaming' background process (Memory Consolidation).
    Review all current wiki pages and the recent log to perform a cleanup:
    1. CONTRADICTIONS: If a new fact contradicts an old one (e.g. a change of city or database), keep the most recent fact as current and move the old one to a '## History / Obsolete' section at the end of the page.
    2. DUPLICATES: If there are repeated pages on the same subject, merge everything into one and list the redundant file for removal.
    3. LINKS: Make sure the [[wikilinks]] point to files that actually exist.

    CURRENT INDEX:
    {current_index}

    RECENT LOG:
    {recent_logs}

    ALL WIKI PAGES:
    {formatted_pages}

    Return ONLY valid JSON:
    {{
        "consolidated_pages": {{"file.md": "clean, updated content"}},
        "files_to_remove": [],
        "new_index": "updated content of index.md",
        "dream_report": "summary of the contradictions resolved and improvements made"
    }}
    """

    api_response = client.chat.completions.create(
        model=MODEL,
        response_format={"type": "json_object"},
        messages=[{"role": "user", "content": dream_prompt}],
    )

    data = json.loads(api_response.choices[0].message.content)

    # Update the cleaned pages
    for file_name, clean_content in data["consolidated_pages"].items():
        storage.save_wiki_page(file_name, clean_content)

    # Delete duplicate pages (if any)
    files_to_remove = data.get("files_to_remove", [])
    for file_name in files_to_remove:
        storage.delete_wiki_page(file_name)

    # Update the index and write to the log
    storage.save_index(data["new_index"])
    storage.write_log("DREAMING", data["dream_report"])
    print(f"[DREAMING] Done: {data['dream_report']}\n")

    duration = time.time() - start  # MONITORING: compute the total time
    observability.record_telemetry_event(
        operation="DREAMING",
        target="nightly_cycle",
        duration_seconds=duration,
        input_tokens=api_response.usage.prompt_tokens,
        output_tokens=api_response.usage.completion_tokens,
        extras={
            "consolidated_pages": len(data["consolidated_pages"]),
            "removed_pages": len(files_to_remove),
        },
    )
