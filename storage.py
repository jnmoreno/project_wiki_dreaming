import os
from datetime import datetime

INPUT_FOLDER = "input"
RAW_FOLDER = "raw"
WIKI_FOLDER = "wiki"
INDEX_FILE = "wiki/index.md"
LOG_FILE = "wiki/log.md"
LOG_CHAR_LIMIT = 2000  # Only take the last 2000 characters so the prompt doesn't get bloated


# Creates the initial folders and files if they don't exist yet.
def init_folders():
    if not os.path.exists(INPUT_FOLDER):
        os.makedirs(INPUT_FOLDER)

    if not os.path.exists(RAW_FOLDER):
        os.makedirs(RAW_FOLDER)

    if not os.path.exists(WIKI_FOLDER):
        os.makedirs(WIKI_FOLDER)

    if not os.path.exists(INDEX_FILE):
        with open(INDEX_FILE, "w", encoding="utf-8") as file:
            file.write("# Wiki Index\n\n*No pages created yet.*\n")

    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", encoding="utf-8") as file:
            file.write("# Operations Log\n\n")


# Saves the original text inside the raw/ folder.
def save_raw_source(source_name, content):
    full_path = os.path.join(RAW_FOLDER, source_name + ".md")
    with open(full_path, "w", encoding="utf-8") as file:
        file.write(content)


# Reads every .md page in the wiki/ folder and returns a dictionary.
def read_all_wiki_pages():
    pages = {}
    all_files = os.listdir(WIKI_FOLDER)

    for file_name in all_files:
        # Skip files that aren't Markdown or that are control files
        if not file_name.endswith(".md"):
            continue
        if file_name == "index.md" or file_name == "log.md":
            continue

        full_path = os.path.join(WIKI_FOLDER, file_name)
        with open(full_path, "r", encoding="utf-8") as file:
            pages[file_name] = file.read()

    return pages


# Creates or updates a Markdown page inside the wiki/ folder.
def save_wiki_page(file_name, content):
    full_path = os.path.join(WIKI_FOLDER, file_name)
    with open(full_path, "w", encoding="utf-8") as file:
        file.write(content)


# Deletes a duplicate or obsolete page from the wiki/ folder.
def delete_wiki_page(file_name):
    full_path = os.path.join(WIKI_FOLDER, file_name)
    if os.path.exists(full_path):
        os.remove(full_path)


def read_index():
    with open(INDEX_FILE, "r", encoding="utf-8") as file:
        return file.read()


def save_index(content):
    with open(INDEX_FILE, "w", encoding="utf-8") as file:
        file.write(content)


def read_recent_logs():
    with open(LOG_FILE, "r", encoding="utf-8") as file:
        full_text = file.read()
        return full_text[-LOG_CHAR_LIMIT:]


# Appends a new entry to the end of log.md.
def write_log(operation, details):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    log_line = f"## [{now}] {operation}\n- {details}\n\n"

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(log_line)


# Lists all .txt and .md files placed in the input/ folder.
def list_input_files():
    found_files = []
    for file_name in os.listdir(INPUT_FOLDER):
        if file_name.endswith(".txt") or file_name.endswith(".md"):
            found_files.append(file_name)
    return found_files


# Reads the full content of a file from the input/ folder.
def read_input_file(file_name):
    path = os.path.join(INPUT_FOLDER, file_name)
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


# Removes the file from input/ after it has been saved to raw/ and ingested.
def move_to_processed(file_name):
    path = os.path.join(INPUT_FOLDER, file_name)
    if os.path.exists(path):
        os.remove(path)
