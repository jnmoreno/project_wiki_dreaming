import citations


# Contract test: the citation the prompt asks the LLM to write must be
# recognized by the lint. This is the test that would have caught the
# (source:)/(fonte:) mismatch.
def test_prompt_citation_is_recognized_by_lint():
    example = citations.format_citation("my_note")
    assert citations.find_citations(f"Some fact {example}.") == ["my_note.md"]


def test_recognizes_english_and_portuguese_prefixes():
    text = "A (source: a.md). B (fonte: b.md)."
    assert citations.find_citations(text) == ["a.md", "b.md"]


def test_is_case_insensitive():
    text = "(Source: a.md) (FONTE: b.md) (Fonte:c.md)"
    assert citations.find_citations(text) == ["a.md", "b.md", "c.md"]


def test_strips_whitespace():
    assert citations.find_citations("(fonte:   a.md  )") == ["a.md"]


def test_ignores_unrelated_parentheses():
    assert citations.find_citations("(see also: a.md) (a.md) text") == []
