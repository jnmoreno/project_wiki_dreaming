import os

import pytest

import observability
import storage


@pytest.fixture
def workspace(tmp_path, monkeypatch):
    raw = tmp_path / "raw"
    wiki = tmp_path / "wiki"
    raw.mkdir()
    wiki.mkdir()
    monkeypatch.setattr(storage, "RAW_FOLDER", str(raw))
    monkeypatch.setattr(storage, "WIKI_FOLDER", str(wiki))
    return raw, wiki


def test_counts_portuguese_and_english_citations(workspace):
    raw, wiki = workspace
    (raw / "note_a.md").write_text("a", encoding="utf-8")
    (raw / "note_b.md").write_text("b", encoding="utf-8")
    (wiki / "page.md").write_text(
        "Fact (fonte: note_a.md). Other fact (source: note_b.md). [[page]]",
        encoding="utf-8",
    )

    lint = observability.audit_wiki_integrity()

    assert lint["total_citations"] == 2
    assert lint["broken_citations"] == []


def test_flags_citation_to_missing_raw_file(workspace):
    raw, wiki = workspace
    (wiki / "page.md").write_text("Fact (fonte: missing.md).", encoding="utf-8")

    lint = observability.audit_wiki_integrity()

    assert lint["total_citations"] == 1
    assert lint["broken_citations"] == ["In 'page.md': missing source 'missing.md'"]


def test_ignores_index_and_log(workspace):
    raw, wiki = workspace
    (wiki / "index.md").write_text("(fonte: missing.md)", encoding="utf-8")
    (wiki / "log.md").write_text("(fonte: missing.md)", encoding="utf-8")

    lint = observability.audit_wiki_integrity()

    assert lint["total_pages"] == 0
    assert lint["total_citations"] == 0


def test_report_warns_when_pages_have_no_citations(workspace, monkeypatch, capsys):
    raw, wiki = workspace
    (wiki / "page.md").write_text("A page without any citation.", encoding="utf-8")
    monkeypatch.setattr(observability, "METRICS_FILE", str(wiki / "metrics.jsonl"))

    observability.generate_monitoring_report()

    assert "no citations were found" in capsys.readouterr().out


# Regression guard on the sample wiki shipped with the repo.
def test_sample_wiki_has_citations_and_none_broken(monkeypatch):
    monkeypatch.chdir(os.path.join(os.path.dirname(__file__), ".."))
    lint = observability.audit_wiki_integrity()

    assert lint["total_pages"] > 0
    assert lint["total_citations"] > 0
    assert lint["broken_citations"] == []
