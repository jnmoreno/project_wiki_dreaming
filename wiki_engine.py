import os
import json
from openai import OpenAI
import storage
import time
import observability
import citations

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
MODEL = "gemini-flash-lite-latest"


# Reads a new source and asks the LLM to update the wiki pages.
def ingest_source(source_name, raw_content):
    # 1. Save the original text untouched
    storage.save_raw_source(source_name, raw_content)

    # 2. Load what already exists in memory
    current_index = storage.read_index()
    existing_pages = storage.read_all_wiki_pages()
    formatted_pages = json.dumps(existing_pages, ensure_ascii=False, indent=2)

    # 3. Build the prompt for the LLM
    prompt = f"""
    You are the editor of an LLM-Wiki. Read the new raw source and update the Markdown knowledge base.

    CURRENT INDEX (index.md):
    {current_index}

    EXISTING WIKI PAGES:
    {formatted_pages}

    NEW RAW SOURCE ({source_name}.md):
    {raw_content}

    RULES:
    1. Extend existing pages if the subject already exists; only create new pages for new entities or projects (use snake_case.md).
    2. Use [[page_name]] to create links between pages.
    3. Cite the origin in the text: {citations.format_citation(source_name)}.
    4. Return ONLY valid JSON with this structure:
    {{
        "updated_pages": {{"file_name.md": "full markdown content"}},
        "new_index": "full updated content of index.md",
        "log_summary": "short sentence describing what was done"
    }}
    """

    start = time.time()
    api_response = client.chat.completions.create(
        model=MODEL,
        response_format={"type": "json_object"},
        messages=[{"role": "user", "content": prompt}],
    )
    duration = time.time() - start

    # Capture the actual tokens reported by the API
    tokens_in = api_response.usage.prompt_tokens
    tokens_out = api_response.usage.completion_tokens

    json_text = api_response.choices[0].message.content
    data = json.loads(json_text)

    # 4. Save each page returned by the LLM
    pages_to_save = data["updated_pages"]
    for file_name, page_content in pages_to_save.items():
        storage.save_wiki_page(file_name, page_content)

    # 5. Update the index and the log
    storage.save_index(data["new_index"])
    storage.write_log(f"INGEST | {source_name}", data["log_summary"])

    observability.record_telemetry_event(
        operation="INGEST",
        target=source_name,
        duration_seconds=duration,
        input_tokens=tokens_in,
        output_tokens=tokens_out,
        extras={"touched_pages": list(pages_to_save.keys())},
    )

    print(f"[WIKI INGEST] {data['log_summary']}")


# Answers in 2 steps: looks at the index first, then reads only the useful pages.
def query_wiki(question):
    start = time.time()
    index = storage.read_index()

    # Step 1: Figure out which files to open
    selection_prompt = f"""
    Looking at the index below, which .md files do I need to read to answer the question?
    INDEX:
    {index}
    QUESTION: {question}
    Return ONLY JSON: {{"files": ["file1.md"]}}
    """

    selection_resp = client.chat.completions.create(
        model=MODEL,
        response_format={"type": "json_object"},
        messages=[{"role": "user", "content": selection_prompt}],
    )
    selection_data = json.loads(selection_resp.choices[0].message.content)
    selected_files = selection_data.get("files", [])

    # Step 2: Read only the content of the selected files
    all_pages = storage.read_all_wiki_pages()
    relevant_texts = []

    for file_name in selected_files:
        if file_name in all_pages:
            block = f"\n--- FILE: {file_name} ---\n{all_pages[file_name]}"
            relevant_texts.append(block)

    final_context = "\n".join(relevant_texts)

    # Step 3: Answer based on the pages that were read
    answer_prompt = f"""
    Answer the question using ONLY the wiki pages below. Cite the sources mentioned.
    PAGES READ:
    {final_context}
    QUESTION: {question}
    """

    final_resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": answer_prompt}],
    )

    answer_text = final_resp.choices[0].message.content

    # MONITORING: Compute the metrics
    duration = time.time() - start
    total_wiki_pages = len(all_pages)
    read_count = len(selected_files)

    if total_wiki_pages > 0:
        savings_pct = ((total_wiki_pages - read_count) / total_wiki_pages) * 100
    else:
        savings_pct = 0

    tokens_in = selection_resp.usage.prompt_tokens + final_resp.usage.prompt_tokens
    tokens_out = (
        selection_resp.usage.completion_tokens + final_resp.usage.completion_tokens
    )

    observability.record_telemetry_event(
        operation="QUERY",
        target=question[:40] + "...",
        duration_seconds=duration,
        input_tokens=tokens_in,
        output_tokens=tokens_out,
        extras={
            "files_read": selected_files,
            "total_existing_pages": total_wiki_pages,
            "context_savings_pct": round(savings_pct, 1),
        },
    )
    print(
        f"[RECEIPT] Read {read_count} of {total_wiki_pages} pages ({savings_pct:.0f}% savings) in {duration:.2f}s"
    )

    storage.write_log(
        "QUERY", f"Question: '{question}' | Read: {selected_files}"
    )
    return answer_text
