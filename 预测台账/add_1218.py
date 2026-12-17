# -*- coding: utf-8 -*-
import json, io

P = "/home/user/Doubao/chats/38445563529740290/预测台账/ledger.json"
d = json.load(io.open(P, encoding="utf-8"))
e = d["entries"]
ids = [x["id"] for x in e]


def find(i):
    for x in e:
        if x["id"] == i:
            return x
    raise SystemExit("missing " + i)


# ---------- 1) 结账 E-1217-02（12-18 到期）----------
x = find("E-1217-02")
x["status"] = "不成立"
x["actual"] = ("12-17 两市成交 13514 亿（沪 6242.71 + 深 7271.46），高于 13000；"
               "通信板块 +1.53% 居首（122 只中 88 涨、6 涨停），未转跌；上证 −0.17%、涨 2726 家跌 2613 家。"
               "pass_if 三条件全未满足，fail_if 的 14000 亿亦未达到（落在 13000–14000 的中间带）。")
x["verdict"] = "不成立"
x["lesson"] = ("连续第二天在同一个坑上摔：把同日判断写成双边阈值（跌破 13000 / ≥14000），结果读数落在中间带，"
               "两个方向都不能判，'成交缩'这个前提根本没发生。教训：同日判断只许设单一可判条件，"
               "不许用'跌破 A 或高于 B'的夹逼写法。上一日 E-1216-02 属同一类错误，此次复犯。")
x["bias"] = "threshold_loose"

# ---------- 2) 新增 E-1218 四条 ----------
new = [
    {
        "id": "E-1218-01", "date": "2026-12-18", "source": "艾丽卡片", "horizon": "5日",
        "claim": "资本成本压过 AI 需求：到 12-23，美债 10Y 仍在 4.9% 以上且费半站不上 10500",
        "metric": "美债 10Y 收益率 / 费城半导体指数",
        "pass_if": "12-23 收盘 10Y ≥4.90% 且费半 <10500",
        "fail_if": "12-23 收盘 10Y <4.75% 或费半 ≥10500",
        "verify_on": "2026-12-23", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1218-02", "date": "2026-12-18", "source": "艾丽卡片", "horizon": "1日",
        "claim": "美光盘后 −3% 属情绪错杀，12-18 美股收盘修复（收涨）",
        "metric": "美光 12-18 收盘涨跌",
        "pass_if": "12-18 美光收涨（涨幅 >0）",
        "fail_if": "12-18 美光收跌且跌幅超过 2%",
        "verify_on": "2026-12-19", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1218-03", "date": "2026-12-18", "source": "艾丽卡片", "horizon": "3日",
        "claim": "A 股是换手式再平衡而非撤资：12-21 成交仍 >1.3 万亿且通信板块为正收益",
        "metric": "两市成交额 / 通信板块区间涨跌",
        "pass_if": "12-21 两市成交 >13000 亿且通信板块当日为正",
        "fail_if": "12-21 两市成交 <11000 亿",
        "verify_on": "2026-12-21", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1218-04", "date": "2026-12-18", "source": "艾丽卡片", "horizon": "3日",
        "claim": "日银加息不等于日元走强：到 12-21，USDJPY 不跌破 159",
        "metric": "USDJPY 收盘",
        "pass_if": "12-21 前任一交易日收盘 USDJPY ≥159",
        "fail_if": "12-18 至 12-21 收盘 USDJPY 跌破 157.5",
        "verify_on": "2026-12-21", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
]

for n in new:
    if n["id"] in ids:
        raise SystemExit("dup " + n["id"])
    e.append(n)

# 老仇第 39 期两条季度判断（R5 要求老仇侧不少于 2 条）
lq = [
    {
        "id": "E-LQ39-01", "date": "2026-12-18", "source": "老仇评价", "horizon": "一年",
        "claim": "电力与并网是本轮 AI 扩张的第一约束：2027 年美国数据中心实际新增电力容量低于 20 吉瓦",
        "metric": "美国数据中心年度新增电力容量（高盛/项目级口径）",
        "pass_if": "2027 年实际新增 <20 吉瓦",
        "fail_if": "2027 年实际新增 ≥28 吉瓦",
        "verify_on": "2028-01-31", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-LQ39-02", "date": "2026-12-18", "source": "老仇评价", "horizon": "一年",
        "claim": "中国人口进入加速减量期：2026 年出生人口低于 750 万",
        "metric": "2026 年出生人口（国家统计局年度公报）",
        "pass_if": "2026 年出生人口 <750 万",
        "fail_if": "2026 年出生人口 ≥800 万",
        "verify_on": "2027-02-28", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
]

for n in lq:
    if n["id"] in ids:
        raise SystemExit("dup " + n["id"])
    e.append(n)

d["meta"]["updated"] = "2026-12-18"
io.open(P, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2))

# ---------- 3) 复核 ----------
from collections import Counter
d2 = json.load(io.open(P, encoding="utf-8"))
e2 = d2["entries"]
cnt = Counter(i["status"] for i in e2)
done = cnt.get("成立", 0) + cnt.get("不成立", 0)
print("总条数:", len(e2), "状态:", dict(cnt))
print("已结:", done, "成立:", cnt.get("成立", 0), "不成立:", cnt.get("不成立", 0))
print("对错率:", round(100.0 * cnt.get("成立", 0) / done, 1), "%")
print("12-18 新增:", [i["id"] for i in e2 if i["date"] == "2026-12-18"])
print("E-1217-02:", [i["status"] + " / " + i["bias"] for i in e2 if i["id"] == "E-1217-02"])
