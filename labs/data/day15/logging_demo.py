"""Starter for the Day 15 logging exercise. Copy before editing."""

import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s:%(message)s",
)


def process_rows(path):
    logging.info("Processing started")
    try:
        with open(path, encoding="utf-8") as handle:
            for line_number, line in enumerate(handle, start=1):
                line = line.strip()
                if not line:
                    # TODO: log a WARNING for this skipped row.
                    continue
                parts = line.split(",")
                if len(parts) != 2:
                    # TODO: log a WARNING for this skipped row.
                    continue
                name, score_text = parts
                try:
                    int(score_text)
                except ValueError:
                    # TODO: log a WARNING for this skipped row.
                    continue
                _ = name
    except OSError:
        # TODO: log an ERROR for the unreadable input, then return.
        return
    logging.info("Processing completed")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 logging_demo.py ROWS_FILE")
        sys.exit(1)
    process_rows(sys.argv[1])
