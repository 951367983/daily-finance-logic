# -*- coding: utf-8 -*-
import json, io

P = "/home/user/Doubao/chats/38445563529740290/预测台账/ledger.json"
d = json.load(io.open(P, encoding="utf-8"))
e = d["entries"]
have = {x["id"] for x in e}


def find(i):
    for x in e:
        if x["id"] == i:
            return x
    raise SystemExit("missing " + i)


# ---------- 1) 结账 E-1218-03（12-21 收盘结算）----------
x = find("E-1218-03")
x["status"] = "成立"
x["actual"] = ("12-21 三市成交 13685 亿（>13000 亿，且较 12-18 的 13564 亿放量 121 亿）；"
               "通信板块当日为正收益（约 +0.80%），未出现 fail_if 的 <11000 亿情形。")
x["verdict"] = "成立"
x["lesson"] = ("'换手式再平衡'的判断成立，关键是把'钱去哪了'和'钱走没走'分开看："
               "成交没缩、板块间有正有负，说明是仓位搬家，不是资金撤离。"
               "可复用口径：先看总量（成交是否守住），再看结构（谁正谁负），两者不一致时优先信总量。")
x["bias"] = ""

# ---------- 2) 结账 E-1221-03（LPR 12-21 09:15 公布）----------
y = find("E-1221-03")
y["status"] = "成立"
y["actual"] = ("12-21 09:00 公布：1Y LPR 3.00%、5Y 以上 3.50%，两个期限均维持不变，"
               "为连续第 19 个月按兵不动。")
y["verdict"] = "成立"
y["lesson"] = ("判断成立。此处同时纠正一处表述错误：12-21 卡片正文曾写'连续 18 个月'，"
               "台账口径的 19 个月才是对的，已在 12-22 卡片中主动更正并留痕。"
               "教训：月度计数类表述必须回查上一期台账原文，不能凭印象续写。")
y["bias"] = ""

# ---------- 3) 新增 12-22 四条（卡片） + 两条（老仇第 41 期）----------
new = [
    {
        "id": "E-1222-01", "date": "2026-12-22", "source": "艾丽卡片", "horizon": "4日",
        "claim": "计算机的强势不是一日游：本周内至少两个交易日主力净流入为正",
        "metric": "计算机行业主力净流入（证券时报口径）",
        "pass_if": "12-22 至 12-25 期间，计算机至少两日净流入 >0",
        "fail_if": "期间计算机净流入为正的交易日不足两日",
        "verify_on": "2026-12-25", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1222-02", "date": "2026-12-22", "source": "艾丽卡片", "horizon": "10日",
        "claim": "通胀型战争逻辑下黄金继续承压：12-31 前伦敦金现不跌破 3500 美元/盎司",
        "metric": "伦敦金现收盘价",
        "pass_if": "12-22 至 12-31 每日收盘均 ≥3500",
        "fail_if": "任一日收盘 <3500",
        "verify_on": "2026-12-31", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1222-03", "date": "2026-12-22", "source": "艾丽卡片", "horizon": "4日",
        "claim": "抗量子密码仍停留在预期阶段：本周内三未信安、安恒信息不发抗量子收入确认类公告",
        "metric": "两家公司临时公告/互动易披露",
        "pass_if": "12-22 至 12-25 两家均未发布抗量子相关收入确认或大额中标公告",
        "fail_if": "任一家发布抗量子收入确认或中标金额公告",
        "verify_on": "2026-12-25", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1222-04", "date": "2026-12-22", "source": "艾丽卡片", "horizon": "4日",
        "claim": "霍尔木兹冲击是脉冲不是趋势：本周布伦特原油收盘不破 85 美元",
        "metric": "布伦特原油近月收盘价",
        "pass_if": "12-22 至 12-25 每日收盘均 <85",
        "fail_if": "任一日收盘 ≥85",
        "verify_on": "2026-12-25", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-LQ41-01", "date": "2026-12-22", "source": "老仇评价", "horizon": "三个月",
        "claim": "实际利率仍在上行通道：2027 年一季度末 30 年期通胀保值债实际收益率站上 3.5%",
        "metric": "30 年期 TIPS 实际收益率（美国财政部日度曲线 / FRED DFII30）",
        "pass_if": "2027-03-31 前任一日 ≥3.5%",
        "fail_if": "2027-03-31 前始终 <3.3%",
        "verify_on": "2027-04-05", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-LQ41-02", "date": "2026-12-22", "source": "老仇评价", "horizon": "半年",
        "claim": "隐债清零是搬家不是消失：2026 年末全口径城投有息债务不低于 70 万亿",
        "metric": "全口径城投有息债务余额（研报口径）",
        "pass_if": "2026 年末口径 ≥70 万亿",
        "fail_if": "2026 年末口径 <68 万亿",
        "verify_on": "2027-06-30", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
]

added = 0
for n in new:
    if n["id"] in have:
        continue
    e.append(n)
    added += 1

d["meta"]["updated"] = "2026-12-22"
d["meta"]["remark"] = ("每条判断必须带 verify_on 与 fail_if 才能入档；入档后不改口径，只追加 actual/verdict。"
                       "R2 例外说明：依赖当日收盘或当日公布数据的条目，在 05:30 发布时点尚未产生，"
                       "按'数据未产生不结账'处理，次日补结。")

json.dump(d, io.open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

tot = len(e)
done = [x for x in e if x["status"] in ("成立", "不成立")]
hit = [x for x in done if x["status"] == "成立"]
print("新增", added, "条；总", tot, "条；已结", len(done), "条；命中", len(hit),
      "；命中率 %.1f%%" % (100.0 * len(hit) / len(done) if done else 0))
print("待验", len([x for x in e if x["status"] == "待验"]), "条")
