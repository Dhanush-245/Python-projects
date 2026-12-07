from organizer import history
from organizer.mover import FileMover


def test_undo_restores_without_overwriting(tmp_path):
    source = tmp_path / "notes.txt"
    source.write_text("old")
    history.save(tmp_path, [(source, FileMover(tmp_path).move(source))])
    source.write_text("new")

    assert history.undo(tmp_path) == 1
    assert source.read_text() == "new"
    assert (tmp_path / "notes_1.txt").read_text() == "old"
    assert history.undo(tmp_path) == 0
