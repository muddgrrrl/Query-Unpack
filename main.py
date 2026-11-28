import argparse
import sys
from pathlib import Path
import json
import urllib.parse

parser = argparse.ArgumentParser(description='List URL query parameters as JSON pairs, retaining repeated keys and empty values.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    url = urllib.parse.urlsplit(data.strip())
    pairs = urllib.parse.parse_qsl(url.query, keep_blank_values=True)
    print(json.dumps(pairs, ensure_ascii=False))
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
