import pytest

from organizer.scanner import DirectoryScanner


def test_scanner_skips_hidden_files_and_supports_recursion(tmp_path):
    (tmp_path / "visible.txt").write_text("x")
    (tmp_path / ".hidden").write_text("x")
    nested = tmp_path / "nested"
    nested.mkdir()
    (nested / "child.txt").write_text("x")

    assert [p.name for p in DirectoryScanner(tmp_path).scan()] == ["visible.txt"]
    assert {p.name for p in DirectoryScanner(tmp_path).scan(recursive=True)} == {"visible.txt", "child.txt"}


def test_scanner_rejects_missing_directory(tmp_path):
    with pytest.raises(FileNotFoundError):
        DirectoryScanner(tmp_path / "missing").scan()
