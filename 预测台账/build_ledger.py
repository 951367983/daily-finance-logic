#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成判断台账页：读 ledger.json，输出 预测台账.html（深墨绿+琥珀+砖红）"""
import json, datetime, os

BASE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(BASE, "ledger.json")
OUT = os.path.join(BASE, "预测台账.html")
TODAY = datetime.date(2026, 12, 15)

C = {"green": "#0f3d2e", "green2": "#1a5541", "amber": "#b8860b", "amber2": "#e0a33e",
     "brick": "#a63a2a", "paper": "#faf7ef", "ink": "#22302a", "grey": "#6b7a72"}


def d(s):
    return datetime.date(*map(int, s.split("-")))


def cls(st):
    return {"成立": "ok", "不成立": "bad", "待验": "wait"}.get(st, "wait")


D = json.load(open(LEDGER, encoding="utf-8"))
E = D["entries"]
done = [e for e in E if e["status"] in ("成立", "不成立")]
ok = [e for e in done if e["status"] == "成立"]
bad = [e for e in done if e["status"] == "不成立"]
wait = [e for e in E if e["status"] == "待验"]
hit = round(len(ok) / len(done) * 100) if done else 0
overdue = [e for e in wait if d(e["verify_on"]) < TODAY]

# ---- 记分牌 ----
score = """
<div class="score">
  <div><span class="n">%d</span><span class="l">已结账</span></div>
  <div class="g"><span class="n">%d</span><span class="l">判对</span></div>
  <div class="r"><span class="n">%d</span><span class="l">判错</span></div>
  <div><span class="n">%d%%</span><span class="l">命中率</span></div>
  <div><span class="n">%d</span><span class="l">在验队列</span></div>
  <div class="y"><span class="n">%d</span><span class="l">已逾期未结</span></div>
</div>
""" % (len(done), len(ok), len(bad), hit, len(wait), len(overdue))

# ---- 今日结账（最近发布的一批）----
recent = sorted(done, key=lambda e: (e["date"], e["id"]), reverse=True)[:5]
rows = []
for e in recent:
    rows.append("""
<div class="card %s">
  <div class="top"><span class="tag %s">%s</span><span class="id">%s</span><span class="src">%s · %s</span></div>
  <p class="claim">“%s”</p>
  <table>
    <tr><td class="k">当时成立的条件</td><td>%s</td></tr>
    <tr><td class="k">当时承认会错的条件</td><td>%s</td></tr>
    <tr><td class="k">实测（%s）</td><td>%s</td></tr>
    <tr><td class="k">判定</td><td><b>%s</b></td></tr>
  </table>
  %s
</div>""" % (cls(e["status"]), cls(e["status"]), e["status"], e["id"], e["source"], e["horizon"],
             e["claim"], e["pass_if"], e["fail_if"], e["verify_on"], e["actual"] or "（未填）",
             e["verdict"] or "（未填）",
             ('<p class="lesson"><b>错在哪：</b>' + e["lesson"] + '</p>') if e["lesson"] else ""))
check = "\n".join(rows)

# ---- 待验队列 ----
q = []
for e in sorted(wait, key=lambda x: x["verify_on"]):
    left = (d(e["verify_on"]) - TODAY).days
    q.append("""
<tr class="%s">
  <td class="dt">%s<small>%s</small></td>
  <td><span class="mini">%s</span>%s</td>
  <td class="th">%s</td>
  <td class="th">%s</td>
</tr>""" % ("od" if left < 0 else "", e["verify_on"],
            ("已逾期") if left < 0 else ("T+%d" % left),
            e["source"], e["claim"], e["pass_if"], e["fail_if"]))
queue = "\n".join(q)

# ---- 规则 ----
rules = "\n".join('<li>%s</li>' % r for r in D["meta"]["rules"])

HTML = """<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>判断台账 · 可回验清单</title>
<style>
:root{--g:__G__;--g2:__G2__;--a:__A__;--a2:__A2__;--r:__R__;--p:__P__;--i:__I__;--y:__Y__}
*{box-sizing:border-box}
body{margin:0;background:var(--p);color:var(--i);font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;line-height:1.75}
.wrap{max-width:1080px;margin:0 auto;padding:36px 20px 80px}
header{border-left:8px solid var(--g);padding:6px 0 6px 18px;margin-bottom:8px}
.kicker{font-size:12px;letter-spacing:.18em;color:var(--a);font-weight:700}
h1{font-size:30px;margin:6px 0 8px;color:var(--g)}
.sub{color:#68786f;font-size:14px;margin:0}
.score{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:26px 0 8px}
.score>div{background:#fff;border:1px solid #e6e0cf;border-top:4px solid var(--g);border-radius:10px;padding:14px 16px}
.score .n{display:block;font-size:30px;font-weight:800;color:var(--g);line-height:1.15}
.score .l{display:block;font-size:12px;color:#77857c;letter-spacing:.06em}
.score .g{border-top-color:var(--g2)}.score .g .n{color:var(--g2)}
.score .r{border-top-color:var(--r)}.score .r .n{color:var(--r)}
.score .y{border-top-color:var(--a)}.score .y .n{color:var(--a)}
h2{font-size:18px;margin:38px 0 12px;color:var(--g);padding-bottom:6px;border-bottom:2px solid #e6e0cf}
h2 span{color:var(--a);font-size:12px;letter-spacing:.12em;margin-left:10px;font-weight:600}
.card{background:#fff;border:1px solid #e6e0cf;border-radius:12px;padding:16px 18px;margin:12px 0}
.card.ok{border-left:6px solid var(--g2)}
.card.bad{border-left:6px solid var(--r);background:#fdf6f3}
.card.wait{border-left:6px solid var(--a)}
.top{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:6px}
.tag{font-size:11px;padding:2px 9px;border-radius:20px;color:#fff;font-weight:700;letter-spacing:.06em}
.tag.ok{background:var(--g2)}.tag.bad{background:var(--r)}.tag.wait{background:var(--a2)}
.id{font-family:ui-monospace,monospace;font-size:11px;color:#9aa8a0}
.src{font-size:12px;color:#7a887f}
.claim{font-size:16px;font-weight:600;margin:4px 0 10px;color:#1e2c26}
table{width:100%;border-collapse:collapse;font-size:13.5px}
td{padding:6px 8px;vertical-align:top;border-top:1px dashed #eee6d5}
td.k{width:150px;color:#7a887f;white-space:nowrap}
.lesson{margin:10px 0 0;padding:9px 12px;background:#fff8e9;border-left:3px solid var(--a);font-size:13px;color:#6a4b12;border-radius:0 6px 6px 0}
.qt{width:100%;border-collapse:collapse;font-size:13px;background:#fff;border:1px solid #e6e0cf;border-radius:10px;overflow:hidden}
.qt th{background:var(--g);color:#fff;font-weight:600;padding:9px 10px;text-align:left;font-size:12px;letter-spacing:.05em}
.qt td{padding:9px 10px;border-top:1px solid #f0ead9;vertical-align:top}
.qt tr.od{background:#fdf1ec}
.dt{white-space:nowrap;font-family:ui-monospace,monospace;font-size:12px;color:var(--g)}
.dt small{display:block;color:var(--a);font-size:10px;font-family:inherit}
.mini{display:inline-block;font-size:10px;background:#f0ece0;color:#6d7a72;padding:1px 6px;border-radius:4px;margin-right:6px}
.th{font-size:12.5px;color:#4c5c53}
ul.rl{background:#fff;border:1px solid #e6e0cf;border-radius:10px;padding:16px 18px 16px 36px;font-size:13.5px;margin:0}
ul.rl li{margin:5px 0}
footer{margin-top:44px;padding-top:14px;border-top:1px solid #e6e0cf;font-size:12px;color:#8a978f}
.big{background:var(--g);color:#f7f3e7;border-radius:12px;padding:16px 20px;margin:22px 0 0;font-size:14px}
.big b{color:var(--a2)}
</style></head><body><div class="wrap">
<header><div class="kicker">判断台账 · 可回验清单</div>
<h1>说出去的话，要能被自己抓回来</h1>
<p class="sub">每条判断都带“什么时候验、什么算错”。到期就结账，错了写明错在哪一类。更新：__DATE__</p></header>
__SCORE__
<div class="big">今天结的五条里错了三条。<b>命中率 __HIT__%</b>，这个数字不好看，但它是真的——所以它有用。</div>
<h2>一 · 今日结账：哪几条被打回来了<span>已填实测值</span></h2>
__CHECK__
<h2>二 · 在验队列：还没到日子的<span>按验证日排序</span></h2>
<table class="qt"><tr><th>验证日</th><th>判断</th><th>算对的条件</th><th>算错的条件</th></tr>
__QUEUE__
</table>
<h2>三 · 台账铁律：防止“慢慢跑丢”<span>规则先于结论</span></h2>
<ul class="rl">__RULES__</ul>
<footer>台账文件：ledger.json ｜ 生成脚本：build_ledger.py ｜ 到期核验：python3 verify.py<br>
本页由脚本生成，手改 HTML 会在下次生成时被覆盖——要改判断，改 ledger.json 的 actual / verdict 字段。</footer>
</div></body></html>"""

HTML = (HTML.replace("__G2__", C["green2"]).replace("__G__", C["green"]).replace("__A2__", C["amber2"])
        .replace("__A__", C["amber"]).replace("__R__", C["brick"]).replace("__P__", C["paper"])
        .replace("__I__", C["ink"]).replace("__Y__", C["grey"])
        .replace("__DATE__", TODAY.isoformat()).replace("__SCORE__", score)
        .replace("__HIT__", str(hit)).replace("__CHECK__", check)
        .replace("__QUEUE__", queue).replace("__RULES__", rules))
open(OUT, "w", encoding="utf-8").write(HTML)
print("OK", OUT, len(HTML), "经结账", len(done), "对", len(ok), "错", len(bad), "在验", len(wait))
