import re

# Single source of truth for the citation format.
# The ingestion prompt (wiki_engine.py) and the lint (observability.py) both use
# this module, so the format the LLM is asked to write and the format the lint
# looks for cannot drift apart.

# Format the LLM is asked to write.
CITATION_TEMPLATE = "(source: {name}.md)"

# Formats the lint accepts. The LLM may translate the prefix to the language of
# the notes (e.g. "fonte" in Portuguese), so both prefixes are accepted,
# case-insensitive.
CITATION_PREFIXES = ("source", "fonte")
CITATION_PATTERN = re.compile(
    r"\((?:" + "|".join(CITATION_PREFIXES) + r"):\s*([^\)]+)\)",
    re.IGNORECASE,
)


# Returns the citation the LLM should write for a given raw source.
def format_citation(source_name):
    return CITATION_TEMPLATE.format(name=source_name)


# Returns the cited file names found in a Markdown text, stripped.
def find_citations(content):
    return [source.strip() for source in CITATION_PATTERN.findall(content)]
