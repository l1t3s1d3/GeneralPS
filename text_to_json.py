#!/usr/bin/env python3
"""
Convert a "/" delimited text file to JSON.

Each row's first field is treated as "row_type". Remaining fields are named
field_1, field_2, ... A "source_line" field is added to each record with the
original line number from the source file.

Usage:
    python text_to_json.py input.txt output.json
    python text_to_json.py input.txt output.json --delimiter "|"
"""

import json
import argparse


def parse_args():
    parser = argparse.ArgumentParser(description="Convert slash-delimited text file to JSON.")
    parser.add_argument("input_file", help="Path to the input text file")
    parser.add_argument("output_file", help="Path to the output JSON file")
    parser.add_argument(
        "--delimiter",
        default="/",
        help="Field delimiter character (default: /)",
    )
    return parser.parse_args()


def row_to_dict(fields, source_line):
    """Convert a list of field values to a dict.

    The first field becomes 'row_type'. Remaining fields are 'field_1', 'field_2', etc.
    'source_line' records the originating line number in the source file.
    """
    record = {"source_line": source_line}
    for i, value in enumerate(fields):
        key = "row_type" if i == 0 else f"field_{i}"
        record[key] = value.strip()
    return record


def process_file(input_path, output_path, delimiter="/"):
    records = []

    with open(input_path, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, start=1):
            line = line.rstrip("\n")

            if not line.strip():
                continue

            fields = line.split(delimiter)
            records.append(row_to_dict(fields, source_line=line_num))

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)

    print(f"Wrote {len(records)} record(s) to {output_path}")


def main():
    args = parse_args()
    process_file(
        input_path=args.input_file,
        output_path=args.output_file,
        delimiter=args.delimiter,
    )


if __name__ == "__main__":
    main()
