from __future__ import annotations

CATEGORIES: dict[str, set[str]] = {
    "Documents": {".pdf", ".txt", ".doc", ".docx", ".csv", ".xls", ".xlsx", ".ppt", ".pptx"},
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".m4a"},
    "Video": {".mp4", ".mov", ".avi", ".mkv", ".webm"},
    "Archives": {".zip", ".tar", ".gz", ".7z", ".rar"},
    "Code": {".py", ".js", ".ts", ".java", ".c", ".cpp", ".html", ".css"},
}

DEFAULT_CATEGORY = "Other"
