#!/usr/bin/env python3
"""Turn the saved artifact page into a plain index.html.
Usage: python3 -I scripts/from-artifact.py <artifact.html> <out index.html>"""
import re, sys

src = open(sys.argv[1], encoding="utf-8").read()
# Drop the artifact runtime wrapper (outer doctype/head/body skeleton).
m = re.search(r"<body[^>]*>", src)
if m and "<title>" in src[m.end():]:
    src = src[m.end():]
src = re.sub(r"\s*</body>\s*</html>\s*$", "", src)
title = re.search(r"<title>.*?</title>", src, re.S).group(0)
src = src.replace(title, "", 1)
split = src.find('<div class="wrap">')
head_extra, body = src[:split].strip(), src[split:].strip()
out = (
    '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
    f"{title}\n{head_extra}\n</head>\n<body>\n{body}\n</body>\n</html>\n"
)
open(sys.argv[2], "w", encoding="utf-8").write(out)
print(len(re.findall(r'"n": \d+', out)), "listings")
