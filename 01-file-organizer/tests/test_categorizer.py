from organizer.categorizer import categorize


def test_known_and_unknown_extensions():
    assert categorize("photo.JPG") == "Images"
    assert categorize("report.pdf") == "Documents"
    assert categorize("file.unknown") == "Other"
