#!/usr/bin/env python3
"""
Convert a "/" delimited text file to JSON.

Usage:
    python text_to_json.py input.txt output.json
    python text_to_json.py input.txt output.json --no-header
"""

import json
import sys
import argparse


def parse_args():
    parser = argparse.ArgumentParser(description="Convert slash-delimited text file to JSON.")
    parser.add_argument("input_file", help="Path to the input text file")
    parser.add_argument("output_file", help="Path to the output JSON file")
    parser.add_argument(
        "--no-header",
        action="store_true",
        help="Treat the first row as data (not field names). Fields named field_1, field_2, ...",
    )
    parser.add_argument(
        "--delimiter",
        default="/",
        help="Field delimiter character (default: /)",
    )
    return parser.parse_args()


def row_to_dict(fields, headers):
    """Map a list of field values to a dict using headers as keys."""
    # If row has more fields than headers, use indexed keys for the extras
    result = {}
    for i, value in enumerate(fields):
        key = headers[i] if i < len(headers) else f"field_{i + 1}"
        result[key] = value.strip()
    return result


def process_file(input_path, output_path, has_header=True, delimiter="/"):
    records = []
    headers = []

    with open(input_path, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, start=1):
            line = line.rstrip("\n")

            # Skip blank lines
            if not line.strip():
                continue

            fields = line.split(delimiter)

            if has_header and line_num == 1:
                headers = [h.strip() for h in fields]
                continue

            # If no header was provided, generate headers on first data row
            if not headers:
                headers = [f"field_{i + 1}" for i in range(len(fields))]

            records.append(row_to_dict(fields, headers))

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)

    print(f"Wrote {len(records)} record(s) to {output_path}")


def main():
    args = parse_args()
    process_file(
        input_path=args.input_file,
        output_path=args.output_file,
        has_header=not args.no_header,
        delimiter=args.delimiter,
    )


if __name__ == "__main__":
    main()
