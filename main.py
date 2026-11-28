import argparse
import sys
from pathlib import Path
import re
import html

parser = argparse.ArgumentParser(description='Extract readable text from numbered SRT subtitle blocks.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    for block in re.split(r'\n[ \t]*\n', data.strip()):
        lines = block.splitlines()
        if not lines or not lines[0].strip():
            continue
        if lines[0].lstrip('\ufeff').strip().isdigit():
            lines = lines[1:]
        if not lines or ' --> ' not in lines[0]:
            raise ValueError('Expected an SRT timing line')
        print(html.unescape(re.sub(r'</?(?:b|i|u)>', '', ' '.join(lines[1:]))))
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
