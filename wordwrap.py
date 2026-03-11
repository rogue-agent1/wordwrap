#!/usr/bin/env python3
"""Smart word wrap preserving paragraphs."""
import sys, textwrap
width = 80
args = sys.argv[1:]
if args and args[0].startswith('-w'): width = int(args[0][2:] or args.pop(1)); args = args[1:]
text = open(args[0]).read() if args else sys.stdin.read()
for para in text.split('\n\n'):
    if para.strip(): print(textwrap.fill(para.strip(), width=width))
    print()
