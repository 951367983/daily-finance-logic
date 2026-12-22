# -*- coding: utf-8 -*-
import json, io, shutil

P = "/home/user/Doubao/chats/38445563529740290/预测台账/ledger.json"
shutil.copy(P, "/home/user/Doubao/chats/38445563529740290/预测台账/ledger_backup_1223.json")
d = json.load(io.open(P, encoding="utf-8"))
e = d["entries"]
have = {x["id"] for x in e}

new = [
    {
        "id": "E-1223-01", "date": "2026-12-23", "source": "艾丽卡片", "horizon": "3日",
        "claim": "光模块与通信的杀跌是一次性重定价，不是持续流出：本周内通信板块不再出现单日主力净流入 ≥50 亿的抢筹",
        "metric": "通信（申万一级）单日主力净流入",
        "pass_if": "12-23 至 12-25 每日主力净流入均 <50 亿",
        "fail_if": "任一日主力净流入 ≥50 亿",
        "verify_on": "2026-12-25", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1223-02", "date": "2026-12-23", "source": "艾丽卡片", "horizon": "7日",
        "claim": "425 亿量级的撤离不会一步砸穿指数：12-31 前上证收盘不跌破 3550 点",
        "metric": "上证指数收盘价",
        "pass_if": "12-23 至 12-31 每日收盘均 ≥3550",
        "fail_if": "任一日收盘 <3550",
        "verify_on": "2026-12-31", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1223-03", "date": "2026-12-23", "source": "艾丽卡片", "horizon": "1日",
        "claim": "核心通胀在 3% 上方粘住：12-23 公布的美国 11 月核心 PCE 环比不低于 0.3%",
        "metric": "美国核心 PCE 环比（BEA）",
        "pass_if": "11 月核心 PCE 环比 ≥0.3%",
        "fail_if": "环比 ≤0.2%",
        "verify_on": "2026-12-24", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1223-04", "date": "2026-12-23", "source": "艾丽卡片", "horizon": "3日",
        "claim": "澄清公告之后题材不会立刻复活：本周内二六三、格尔软件均不再出现涨停",
        "metric": "二六三（002467）、格尔软件（603232）收盘涨跌幅",
        "pass_if": "12-23 至 12-25 两只均未涨停",
        "fail_if": "任一只涨停",
        "verify_on": "2026-12-25", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-LQ42-01", "date": "2026-12-23", "source": "老仇评价", "horizon": "一个月",
        "claim": "利率是平台不是山顶：2027-01-27 美联储会议再加息 25bp，目标区间升至 4.25%–4.50%",
        "metric": "FOMC 声明目标区间",
        "pass_if": "2027-01-27 会后声明区间为 4.25%–4.50%",
        "fail_if": "维持 4.00%–4.25% 或降息",
        "verify_on": "2027-01-29", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-LQ42-02", "date": "2026-12-23", "source": "老仇评价", "horizon": "半年",
        "claim": "借新还旧通道在收：2027 年上半年城投债月度净融资始终为负，不出现单月转正",
        "metric": "城投债月度净融资（Wind / 研报口径）",
        "pass_if": "2027 年 1–6 月各月净融资均 <0",
        "fail_if": "任一月净融资 ≥0",
        "verify_on": "2027-07-05", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
]

added = 0
for x in new:
    if x["id"] in have:
        print("跳过已存在:", x["id"])
        continue
    e.append(x)
    added += 1

d["meta"]["updated"] = "2026-12-23"
json.dump(d, io.open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

st = {}
for x in e:
    st[x["status"]] = st.get(x["status"], 0) + 1
print("新增", added, "条；总", len(e), "条；状态", st)
