#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""到期核验入口：每日链路第 0 步跑一次。
用法：python3 verify.py [YYYY-MM-DD]
输出：逾期未结 / 今日到期 / 7 日内到期 / 命中率；有逾期时退出码 1。
"""
import json, sys, datetime, os

BASE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(BASE, "ledger.json"), encoding="utf-8"))
today = datetime.date(*map(int, sys.argv[1].split("-"))) if len(sys.argv) > 1 else datetime.date.today()


def dd(s):
    return datetime.date(*map(int, s.split("-")))


E = D["entries"]
done = [e for e in E if e["status"] in ("成立", "不成立")]
wait = [e for e in E if e["status"] == "待验"]
ok = [e for e in done if e["status"] == "成立"]
hit = round(len(ok) / len(done) * 100) if done else 0

overdue = [e for e in wait if dd(e["verify_on"]) < today]
due_today = [e for e in wait if dd(e["verify_on"]) == today]
due_7 = [e for e in wait if 0 < (dd(e["verify_on"]) - today).days <= 7]

print("=== 判断台账结账 · %s ===" % today)
print("已结账 %d（对 %d / 错 %d，命中率 %d%%）｜在验 %d" % (len(done), len(ok), len(bad := [e for e in done if e["status"] == "不成立"]), hit, len(wait)))
print("\n[逾期未结 %d]" % len(overdue))
for e in overdue:
    print("  ! %s %s｜验证日 %s｜%s" % (e["id"], e["source"], e["verify_on"], e["claim"][:46]))
print("\n[今日到期 %d]" % len(due_today))
for e in due_today:
    print("  * %s %s｜%s" % (e["id"], e["source"], e["claim"][:52]))
print("\n[7 日内到期 %d]" % len(due_7))
for e in due_7:
    print("  - %s %s｜%s" % (e["verify_on"], e["id"], e["claim"][:46]))
sys.exit(1 if overdue else 0)
