#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""拼装 2026-12-24 卡片：复用 12-23 的 head（含全部 CSS），替换 title，拼上新正文"""
import io, re, sys

BASE = "/home/user/Doubao/chats/38445563529740290/daily/"
SRC = BASE + "2026-12-23.html"
BODY = BASE + "body_1224.html"
OUT = BASE + "2026-12-24.html"

TITLE = "2026-12-24 金融日更 · “只封最顶级的芯片”让英伟达涨了 4.36%，让 A 股光模块跌回年内新低"

with io.open(SRC, encoding="utf-8") as f:
    src = f.read()

idx = src.find("<body>")
if idx < 0:
    sys.exit("no <body> found in source")
head = src[:idx]

# 替换 title
head, n = re.subn(r"<title>.*?</title>", "<title>" + TITLE + "</title>", head, flags=re.S)
if n != 1:
    sys.exit("title replaced %d times" % n)

with io.open(BODY, encoding="utf-8") as f:
    body = f.read()

out = head + body
with io.open(OUT, "w", encoding="utf-8") as f:
    f.write(out)

# 校验标签配平（只统计主要块级标签）
def count(tag, s):
    o = len(re.findall(r"<" + tag + r"[\s>]", s))
    c = len(re.findall(r"</" + tag + r">", s))
    return o, c

ok = True
for tag in ["div", "table", "tr", "td", "th", "h2", "h3", "h4", "p", "span", "body", "html"]:
    o, c = count(tag, out)
    flag = "OK" if o == c else "MISMATCH"
    if o != c:
        ok = False
    print("%-6s open=%-4d close=%-4d %s" % (tag, o, c, flag))

print("chars:", len(out), "bytes:", len(out.encode("utf-8")))
print("balanced:", ok)
