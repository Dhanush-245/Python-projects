from organizer.mover import FileMover


def test_move_uses_category_and_preserves_existing_file(tmp_path):
    source = tmp_path / "photo.jpg"
    source.write_text("new")
    destination_dir = tmp_path / "Images"
    destination_dir.mkdir()
    (destination_dir / "photo.jpg").write_text("existing")

    destination = FileMover(tmp_path).move(source)

    assert destination.name == "photo_1.jpg"
    assert destination.read_text() == "new"
    assert (destination_dir / "photo.jpg").read_text() == "existing"
