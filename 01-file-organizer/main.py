import argparse

from organizer import history
from organizer.logger import get_logger
from organizer.mover import FileMover
from organizer.scanner import DirectoryScanner


def main():
    parser = argparse.ArgumentParser(description="Organize files by extension")
    parser.add_argument("directory", nargs="?", default="sample_downloads")
    parser.add_argument("--recursive", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--undo", action="store_true", help="reverse the last run")
    args = parser.parse_args()
    if args.undo:
        get_logger().info("Restored %d file(s)", history.undo(args.directory))
        return

    scanner = DirectoryScanner(args.directory)
    mover = FileMover(args.directory)
    logger = get_logger()
    files = scanner.scan(recursive=args.recursive)

    moves = []
    try:
        for source in files:
            destination = mover.move(source, dry_run=args.dry_run)
            moves.append((source, destination))
            action = "Would move" if args.dry_run else "Moved"
            logger.info("%s %s -> %s", action, source, destination)
    finally:  # keep partial runs undoable
        if moves and not args.dry_run:
            history.save(args.directory, moves)

    logger.info("Processed %d file(s)", len(files))


if __name__ == "__main__":
    main()
