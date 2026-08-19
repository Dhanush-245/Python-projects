import argparse

from organizer.logger import get_logger
from organizer.mover import FileMover
from organizer.scanner import DirectoryScanner


def main():
    parser = argparse.ArgumentParser(description="Organize files by extension")
    parser.add_argument("directory", nargs="?", default="sample_downloads")
    parser.add_argument("--recursive", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    scanner = DirectoryScanner(args.directory)
    mover = FileMover(args.directory)
    logger = get_logger()
    files = scanner.scan(recursive=args.recursive)

    for source in files:
        destination = mover.move(source, dry_run=args.dry_run)
        action = "Would move" if args.dry_run else "Moved"
        logger.info("%s %s -> %s", action, source, destination)

    logger.info("Processed %d file(s)", len(files))


if __name__ == "__main__":
    main()
