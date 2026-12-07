<div align="center">

# 🌙 Dreaming Wiki

**An LLM-maintained personal knowledge base that "dreams" to consolidate its own memory.**

![AI Powered](https://img.shields.io/badge/AI-Powered-8A2BE2?style=for-the-badge&logo=openai&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-Flash%20Lite-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)
![OpenAI SDK](https://img.shields.io/badge/OpenAI%20SDK-compatible-412991?style=for-the-badge&logo=openai&logoColor=white)
![Markdown](https://img.shields.io/badge/Markdown-knowledge%20base-000000?style=for-the-badge&logo=markdown&logoColor=white)
![Obsidian](https://img.shields.io/badge/Obsidian-compatible-7C3AED?style=for-the-badge&logo=obsidian&logoColor=white)
![dotenv](https://img.shields.io/badge/python--dotenv-config-ECD53F?style=for-the-badge&logo=dotenv&logoColor=black)
![License: MIT](https://img.shields.io/badge/License-MIT-2EA043?style=for-the-badge)

</div>

---

## 📖 Table of Contents

- [What it is](#-what-it-is)
- [Why "Dreaming"](#-why-dreaming)
- [Features](#-features)
- [Architecture](#-architecture)
- [How it works](#-how-it-works)
- [Observability](#-observability)
- [Tech stack](#-tech-stack)
- [Getting started](#-getting-started)
- [Usage](#-usage)
- [Project structure](#-project-structure)
- [Inspiration](#-inspiration)
- [License](#-license)

---

## 💡 What it is

**Dreaming Wiki** turns loose notes (meetings, study notes, articles, ideas) into an **organized, interlinked Markdown wiki**, written and maintained by an LLM.

Instead of retrieving chunks from a vector store on every question, as traditional RAG does, knowledge is **compiled** into human-readable topic pages. This gives you:

- **Readable and auditable**: every page is a plain `.md` file you can open, edit and version.
- **Traceable**: the LLM is instructed to cite the source of each piece of information (`(source: file.md)`), and the original text is kept untouched in `raw/`.
- **Navigable as a graph**: pages are connected through `[[wikilinks]]`, compatible with Obsidian.

The design builds on Andrej Karpathy's **LLM Wiki** pattern and on Anthropic's **Dreams** for agent memory. See [Inspiration](#-inspiration).

## 🧠 Why "Dreaming"

In the human brain, sleep is when the day's memories get **consolidated**: what matters is reinforced, what's redundant is dropped, and conflicting information is reconciled.

This project mimics that process. Ingesting new sources over time inevitably leads to:

- **contradictions**: "the project uses PostgreSQL" and, weeks later, "we migrated to MongoDB";
- **duplicates**: `risk_management.md` and `quality_risk_management.md` covering the same topic;
- **broken links**: `[[page_that_was_never_created]]`.

The **Dreaming cycle** is a maintenance pass that reviews the whole knowledge base and fixes these three problems, keeping the wiki consistent as it grows.

## ✨ Features

| Feature | Description |
|---|---|
| 📥 **Batch ingestion** | Processes every `.txt` and `.md` file in `input/` in one go |
| ✍️ **Quick note** | Paste or type text directly into the console (input ends at the first blank line) |
| 🔗 **Self-organizing wiki** | The LLM decides whether to extend an existing page or create a new one, and links pages together |
| 📎 **Source citations** | The LLM is instructed to reference the source file preserved in `raw/` |
| ❓ **Two-step querying** | Uses the index to pick only the relevant pages before answering, saving tokens |
| 🌙 **Dreaming** | Resolves contradictions, merges duplicates and fixes links |
| 📊 **Observability dashboard** | Token and latency telemetry, plus a deterministic graph lint |
| 📜 **Operations log** | Human-readable history of everything that happened, in `wiki/log.md` |

## 🏗 Architecture

```mermaid
flowchart TB
    U([User]) --> MAIN[main.py<br/>console menu]

    MAIN -->|options 1-5| ENG
    MAIN -->|option 6| O

    subgraph ENG[Engines]
        direction LR
        W[wiki_engine.py<br/>ingest_source · query_wiki]
        D[dreaming_engine.py<br/>run_dreaming]
    end

    ENG <-->|prompt / JSON| LLM{{Google Gemini<br/>OpenAI-compatible API}}
    ENG <-->|read / write| ST[storage.py<br/>file I/O layer]
    ENG -->|telemetry events| O[observability.py<br/>telemetry + lint]

    subgraph FS[File system]
        direction LR
        IN[(input/)]
        R[(raw/)]
        K[(wiki/<br/>pages · index.md · log.md)]
        M[(wiki/metrics.jsonl)]
    end

    ST <--> IN
    ST -->|write only| R
    ST <--> K
    O -->|reads pages via storage| ST
    O -.->|reads directly| R
    O <-->|append / aggregate| M
```

The project follows a simple separation of concerns:

- **`main.py`**: presentation layer (console menu). Reads batch files from `input/` through `storage.py`.
- **`wiki_engine.py` / `dreaming_engine.py`**: business logic and LLM call orchestration. All file access goes through `storage.py`; telemetry goes through `observability.py`.
- **`storage.py`**: I/O layer for `input/`, `raw/` and `wiki/` (pages, index and log).
- **`observability.py`**: telemetry and auditing, no LLM dependency. Reads wiki pages through `storage.py`, but reads `raw/` and reads/writes `wiki/metrics.jsonl` directly.

### LLM contract

Ingestion, Dreaming and the selection step of querying use **JSON mode** (`response_format={"type": "json_object"}`). The model returns a predictable structure that the code applies straight to disk:

```jsonc
// Ingestion
{
  "updated_pages": { "file.md": "full markdown content" },
  "new_index": "full content of index.md",
  "log_summary": "short sentence describing what was done"
}

// Dreaming
{
  "consolidated_pages": { "file.md": "clean content" },
  "files_to_remove": ["duplicate.md"],
  "new_index": "updated index.md",
  "dream_report": "summary of the contradictions resolved"
}
```

## 🔄 How it works

### 1. Ingestion (`ingest_source`)

```mermaid
sequenceDiagram
    participant U as User
    participant E as wiki_engine
    participant S as storage
    participant L as Gemini
    participant O as observability

    U->>E: new source (name + text)
    E->>S: save_raw_source() → raw/{name}.md
    E->>S: read_index() + read_all_wiki_pages()
    S-->>E: index.md + all pages
    E->>L: prompt (index + pages + new source + rules)
    L-->>E: JSON {updated_pages, new_index, log_summary}
    E->>S: save_wiki_page() / save_index() / write_log("INGEST")
    E->>O: record_telemetry_event("INGEST")
    O->>O: append to metrics.jsonl
```

Rules given to the model:

1. **Extend** existing pages when the topic already exists; only create new pages for new entities or projects (as `snake_case.md`).
2. Use `[[page_name]]` to link pages.
3. Cite the origin inline: `(source: source_name.md)`.

In batch mode, each file in `input/` is processed sequentially and **deleted** from there right after ingestion. The text is preserved in `raw/<name>.md`, always with a `.md` extension, even if the original was `.txt`.

### 2. Querying (`query_wiki`)

Querying uses **index-guided retrieval**, in two LLM calls:

```mermaid
sequenceDiagram
    participant U as User
    participant E as wiki_engine
    participant S as storage
    participant L as Gemini
    participant O as observability

    U->>E: question
    E->>S: read_index()
    S-->>E: index.md
    E->>L: Step 1: index + question
    L-->>E: {"files": ["a.md", "b.md"]}
    E->>S: read_all_wiki_pages()
    S-->>E: all pages
    E->>E: keep only the selected pages
    E->>L: Step 2: selected pages + question
    L-->>E: answer with citations
    E->>O: record_telemetry_event("QUERY", savings %)
    O->>O: append to metrics.jsonl
    E->>S: write_log("QUERY")
    E-->>U: answer (receipt printed to console)
```

The model never needs the whole wiki to answer a question: only the pages picked in step 1 go into the step 2 prompt. At the end, the console prints a receipt:

```
[RECEIPT] Read 2 of 8 pages (75% savings) in 3.41s
```

### 3. Dreaming (`run_dreaming`)

The model receives **the index + the last 2,000 characters of the log + every page**, and the prompt asks for three tasks:

| Task | Behavior |
|---|---|
| **Contradictions** | Keeps the most recent fact as current and moves the old one to a `## History / Obsolete` section at the end of the page, so no history is lost |
| **Duplicates** | Merges pages on the same topic and lists the redundant ones in `files_to_remove`, which are deleted from disk |
| **Links** | Checks that `[[wikilinks]]` point to pages that actually exist |

## 📊 Observability

Menu option **6** opens a dashboard with three sections:

### 1. Storage and compilation

- Count and size of sources in `raw/` compared to pages in `wiki/`.
- **Wiki/raw ratio**, showing how much the knowledge has been condensed.

### 2. Graph integrity (deterministic lint, zero token cost)

Regex-only, no LLM calls:

- **Broken links**: `[[x]]` where `x.md` doesn't exist.
- **Citations found**: every `(source: y.md)` or `(fonte: y.md)`, case-insensitive. If the wiki has pages but zero citations, the dashboard shows a warning, since that usually means the citation format drifted.
- **Broken citations**: a citation where `y.md` isn't in `raw/`.
- **Orphan pages**: pages no `[[link]]` points to (links in `index.md` don't count).

This lint acts as an independent check on the LLM's work. For example, it lets you confirm whether Dreaming actually fixed the links.

### 3. Operations telemetry

Each operation (`INGEST`, `QUERY`, `DREAMING`) appends a structured line to `wiki/metrics.jsonl`. For queries, tokens from both LLM calls are summed into a single line:

```json
{
  "timestamp": "2026-12-06 22:10:31",
  "operation": "QUERY",
  "target": "What are the DORA metrics?...",
  "duration_sec": 3.41,
  "input_tokens": 2150,
  "output_tokens": 412,
  "total_tokens": 2562,
  "details": {
    "files_read": ["dora_metrics.md"],
    "total_existing_pages": 8,
    "context_savings_pct": 87.5
  }
}
```

The dashboard aggregates this data: total operations, cumulative tokens, average latency, average read savings for queries, and the last 5 operations.

## 🧰 Tech stack

| Layer | Technology | Purpose |
|---|---|---|
| Language | **Python 3.12** | The whole application |
| LLM | **Google Gemini** (`gemini-flash-lite-latest`) | Ingestion, querying and consolidation |
| LLM client | **OpenAI Python SDK** | Talks to Gemini through its [OpenAI-compatible endpoint](https://ai.google.dev/gemini-api/docs/openai), making it easy to swap providers |
| Structured output | **JSON mode** | Predictable contract between the LLM and the code |
| Config | **python-dotenv** | Loads the API key from `.env` |
| Persistence | **File system + Markdown** | No database; everything is versionable plain text |
| Telemetry | **JSON Lines** | Structured metrics log, easy to import into other tools |
| Visualization (optional) | **Obsidian** | Browse the wiki and view the link graph |

## 🚀 Getting started

**Prerequisites:** Python 3.12 (the version used in development) and a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/jnmoreno/project_wiki_dreaming.git
cd project_wiki_dreaming

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
```

Edit `.env`:

```env
GEMINI_API_KEY=your-key-here
```

### Running the tests

The tests don't call the LLM and need no API key.

```bash
pip install -r requirements-dev.txt
pytest
```

They include a contract test that fails if the citation format in the ingestion prompt and the one the lint looks for ever drift apart. Both come from `citations.py`.

## 🕹 Usage

```bash
python main.py
```

```
=============================================
      LLM-WIKI + DREAMING (CONSOLE)
=============================================
1. Ingest all files from the 'input/' folder
2. Type/paste a quick note manually
3. Ask the Wiki a question
4. Run Dreaming cycle (Cleanup and Consolidation)
5. View current Wiki summary (index.md)
6. Observability and Monitoring Dashboard
0. Exit
=============================================
```

### Recommended workflow

1. Drop your notes (`.txt` or `.md`) into `input/`.
2. Run option **1** to ingest everything.
3. Ask questions with option **3**.
4. After several ingestions, run **Dreaming** (option **4**) to consolidate the knowledge base.
5. Check the wiki's health with option **6**.

> 💡 **Tip:** open the `wiki/` folder as an [Obsidian](https://obsidian.md) vault to browse pages and visualize the knowledge graph.

### Switching model or provider

The client and the `MODEL` constant are each defined in both `wiki_engine.py` and `dreaming_engine.py`. Since the client is the OpenAI SDK, you only need to change `base_url`, `api_key` and `MODEL` in both files to use any OpenAI-compatible provider (OpenAI, local Ollama, OpenRouter, etc.).

## 📁 Project structure

```
project_wiki_dreaming/
├── main.py               # Console menu and entry point
├── wiki_engine.py        # Source ingestion and two-step querying
├── dreaming_engine.py    # Memory consolidation cycle
├── storage.py            # I/O layer (input/, raw/, wiki/)
├── observability.py      # Telemetry, graph lint and dashboard
├── citations.py          # Citation format shared by the prompt and the lint
├── requirements.txt
├── requirements-dev.txt  # Adds pytest
├── tests/                # pytest suite (citations and lint)
├── .env.example
│
├── input/                # (generated) queue of files to ingest
├── raw/                  # (generated) preserved original sources
└── wiki/                 # (generated) the knowledge base
    ├── index.md          #   LLM-maintained index
    ├── log.md            #   operations history
    ├── metrics.jsonl     #   telemetry
    └── *.md              #   topic pages
```

The `input/`, `raw/` and `wiki/` folders are created automatically on first run if missing. This repo ships with a sample knowledge base on software quality: the source notes in `raw/` and the wiki the LLM generated from them in `wiki/`. `input/` is kept empty with a `.gitkeep`.

## 📚 Inspiration

This project combines two ideas:

| Source | What it proposes | Where it shows up here |
|---|---|---|
| [**LLM Wiki**](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), by Andrej Karpathy | Instead of RAG over raw documents on every query, an LLM incrementally builds and maintains a persistent, interlinked Markdown wiki: immutable raw sources, an LLM-owned wiki, and the operations *ingest*, *query* and *lint* | The `raw/` → `wiki/` split, ingestion that extends existing pages, `[[wikilinks]]`, source citations, querying and the deterministic lint |
| [**Dreams**](https://platform.claude.com/docs/en/managed-agents/dreams), Claude Platform docs (Anthropic) | An asynchronous job that reviews an agent's memory store and past sessions, merges duplicates, replaces stale or contradicted entries with the latest value and surfaces new insights | The Dreaming cycle: resolving contradictions (keeping the latest fact), merging duplicate pages and fixing links |
| [**Memory and dreaming for self-learning agents**](https://www.youtube.com/watch?v=RtywqDFBYnQ), Anthropic (video) | Memory as a primitive for agents that keep learning over long horizons, and dreaming as an out-of-band batch process that finds patterns in recent sessions and updates memory | The idea of consolidation as a separate maintenance pass, outside the ingest and query flow |

Dreaming Wiki is an independent project, not affiliated with Anthropic or Andrej Karpathy.

## 📄 License

Released under the [MIT License](LICENSE). You are free to use, modify and distribute this project, as long as the copyright notice is kept.
