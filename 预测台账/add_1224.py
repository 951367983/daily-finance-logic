# -*- coding: utf-8 -*-
import json, io

P = "/home/user/Doubao/chats/38445563529740290/预测台账/ledger.json"
d = json.load(io.open(P, encoding="utf-8"))
e = d["entries"]
have = {x["id"] for x in e}

new = [
    {
        "id": "E-1224-01", "date": "2026-12-24", "source": "艾丽卡片", "horizon": "1日",
        "claim": "12-23 的缩量是假期效应而非买盘消失：12-25 A 股独开日成交不低于 1.2 万亿",
        "metric": "沪深两市日成交额",
        "pass_if": "12-25 成交额 ≥12000 亿",
        "fail_if": "12-25 成交额 <12000 亿",
        "verify_on": "2026-12-25", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1224-02", "date": "2026-12-24", "source": "艾丽卡片", "horizon": "7日",
        "claim": "港股这波是外资买应用端的结构性配置，不是内地资金推动：12-31 前恒指收盘不跌破 22000 点",
        "metric": "恒生指数收盘价",
        "pass_if": "12-24 至 12-31 每日收盘 ≥22000",
        "fail_if": "任一日收盘 <22000",
        "verify_on": "2026-12-31", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1224-03", "date": "2026-12-24", "source": "艾丽卡片", "horizon": "1日",
        "claim": "本轮成品油下调幅度落在 0.15 元以上：12-24 24 时起 92 号汽油降幅 ≥0.15 元/升",
        "metric": "国家发改委成品油调价通知 92 号汽油降幅",
        "pass_if": "92 号汽油降幅 ≥0.15 元/升",
        "fail_if": "降幅 <0.15 元/升 或调价搁浅",
        "verify_on": "2026-12-25", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1224-04", "date": "2026-12-24", "source": "艾丽卡片", "horizon": "7日",
        "claim": "股债背离的脆弱性会在年内先体现在利率端：12-31 前 10 年期美债收益率收盘不跌破 4.95%",
        "metric": "美国 10 年期国债收益率收盘",
        "pass_if": "12-24 至 12-31 每日收盘 ≥4.95%",
        "fail_if": "任一日收盘 <4.95%",
        "verify_on": "2026-12-31", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-LQ43-01", "date": "2026-12-24", "source": "老仇评价", "horizon": "三个季度",
        "claim": "AI 资本开支仍在吃现金流：2027 年二季度财报季，美国五大云厂合计自由现金流仍为负",
        "metric": "五大云厂（微软、亚马逊、谷歌、Meta、甲骨文）合计自由现金流",
        "pass_if": "2027 年二季度（或最近可得季度）合计自由现金流 <0",
        "fail_if": "合计自由现金流 ≥0",
        "verify_on": "2027-08-31", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-LQ43-02", "date": "2026-12-24", "source": "老仇评价", "horizon": "两个季度",
        "claim": "付息挤压还在加深：2027 年上半年专项债付息额占本级政府性基金收入比重仍高于 18%",
        "metric": "专项债付息额 / 地方政府性基金预算本级收入",
        "pass_if": "2027 年 1–6 月累计口径该比重 >18%",
        "fail_if": "≤18%",
        "verify_on": "2027-07-31", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
]

added = 0
for x in new:
    if x["id"] in have:
        print("跳过已存在", x["id"])
        continue
    e.append(x)
    added += 1

d["meta"]["updated"] = "2026-12-24"
json.dump(d, io.open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

st = {}
for x in e:
    st[x["status"]] = st.get(x["status"], 0) + 1
print("新增", added, "条；总计", len(e), "条；", st)
