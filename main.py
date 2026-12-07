import os
from dotenv import load_dotenv

load_dotenv()

import storage
import wiki_engine
import dreaming_engine
import observability


def main_menu():
    print("\n" + "=" * 45)
    print("      LLM-WIKI + DREAMING (CONSOLE)      ")
    print("=" * 45)
    print("1. Ingest all files from the 'input/' folder")
    print("2. Type/paste a quick note manually")
    print("3. Ask the Wiki a question")
    print("4. Run Dreaming cycle (Cleanup and Consolidation)")
    print("5. View current Wiki summary (index.md)")
    print("6. Observability and Monitoring Dashboard")
    print("0. Exit")
    print("=" * 45)


# Reads and ingests every file you dropped into the input/ folder.
def process_input_batch():
    files = storage.list_input_files()

    if len(files) == 0:
        print("\n[WARNING] No .txt or .md files found in the 'input/' folder.")
        print("Drop your files in there and try again.")
        return

    print(f"\n[BATCH] Found {len(files)} file(s) to process...")

    for file_name in files:
        print(f"\n---> Reading '{file_name}'...")
        content = storage.read_input_file(file_name)
        # Strip the extension (.txt or .md) to use as the source name
        name_without_extension = os.path.splitext(file_name)[0]

        wiki_engine.ingest_source(name_without_extension, content)
        storage.move_to_processed(file_name)

    print("\n[BATCH] All files were ingested and archived in 'raw/'!")


def ingest_manual_note():
    source_name = input(
        "\nGive this note a short name (e.g. client_meeting): "
    ).strip()
    print("Paste or type the text below (press ENTER twice to finish):")

    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)

    full_text = "\n".join(lines)
    if full_text.strip() != "":
        wiki_engine.ingest_source(source_name, full_text)
    else:
        print("[WARNING] Empty text, cancelled.")


def main():
    storage.init_folders()

    while True:
        main_menu()
        option = input("Choose an option: ").strip()

        if option == "1":
            process_input_batch()
        elif option == "2":
            ingest_manual_note()
        elif option == "3":
            question = input("\nWhat is your question for the Wiki? ")
            print("\nQuerying pages...")
            answer = wiki_engine.query_wiki(question)
            print("\n--- AGENT ANSWER ---")
            print(answer)
        elif option == "4":
            dreaming_engine.run_dreaming()
        elif option == "5":
            print("\n--- CURRENT INDEX (wiki/index.md) ---")
            print(storage.read_index())
        elif option == "6":
            observability.generate_monitoring_report()
        elif option == "0":
            print("Closing console...")
            break
        else:
            print("[ERROR] Invalid option. Enter a number from 0 to 6.")


if __name__ == "__main__":
    main()
