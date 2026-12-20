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


# ---------- 1) 结账 E-1218-02（12-19 到期，美光 12-18 收盘）----------
x = find("E-1218-02")
x["status"] = "不成立"
x["actual"] = ("美光 12-18 收盘 −6.22%（盘中一度 −11%），费半同日仅 +0.14%；"
               "存储链同跌：闪迪 −4.38%、西数 −3.93%、SK 海力士 −3.33%、希捷 −2.73%。")
x["verdict"] = "不成立"
x["lesson"] = ("把'盘后跌 3% 是错杀'当成了均值回归的默认解。存储链下跌不是情绪，是"
               "对 2027 年存储扩产与价格见顶的定价，属于'叙事内生的估值修正'，不该按情绪错杀处理。"
               "教训：只有出现新增基本面信息否定原逻辑时，才可判'错杀'；否则盘后跌幅本身就是信息。")
x["bias"] = "narrative_over_data"

# ---------- 2) 结账 E-1218-04（12-21 到期，USDJPY 未跌破 159）----------
y = find("E-1218-04")
y["status"] = "成立"
y["actual"] = ("日银 12-18 加息 25bp 至 1.5% 后，USDJPY 由决议前 160.77 升至 161.78 收盘；"
               "12-19、12-20 为周末无交易，12-21 亚洲早盘仍在 161 附近。全区间未跌破 159，"
               "更未触及 fail_if 的 157.5。")
y["verdict"] = "成立"
y["lesson"] = ("对'加息≠货币升值'这条判断验证成功，原因是抓住了实际利率而非名义利率。"
               "可复用的口径：看利差看实际利率，看资金看套息成本；名义加息 25bp 在 250bp 以上的利差面前不构成方向。")
y["bias"] = ""

# ---------- 3) E-1218-03 说明：12-21 收盘才有成交数据，未结 ----------
z = find("E-1218-03")
z["actual"] = "12-21 收盘后结算。截至 05:40 发布时点，A 股未开盘，无量能数据，不以盘中预估替代。"

# ---------- 4) 新增 12-21 六条 ----------
new = [
    {
        "id": "E-1221-01", "date": "2026-12-21", "source": "艾丽卡片", "horizon": "4日",
        "claim": "美股这轮是超卖修复 + 被动买盘，不是需求转向：本周内费半跑不赢标普 500",
        "metric": "费城半导体指数与标普 500 周内涨幅",
        "pass_if": "12-21 至 12-24 期间，费半累计涨幅 < 标普 500 累计涨幅",
        "fail_if": "期间费半累计涨幅 ≥ 标普 500 累计涨幅",
        "verify_on": "2026-12-24", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1221-02", "date": "2026-12-21", "source": "艾丽卡片", "horizon": "2日",
        "claim": "美国通胀是外源点火、内源续烧：11 月核心 PCE 环比 ≥0.3%",
        "metric": "美国 11 月核心 PCE 环比",
        "pass_if": "公布值环比 ≥0.3%",
        "fail_if": "公布值环比 ≤0.2%",
        "verify_on": "2026-12-23", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1221-03", "date": "2026-12-21", "source": "艾丽卡片", "horizon": "1日",
        "claim": "12 月 LPR 两个期限均不变（连续第 19 个月）",
        "metric": "1Y / 5Y LPR 报价",
        "pass_if": "1Y 维持 3.0%、5Y 维持 3.5%",
        "fail_if": "任一期限下调",
        "verify_on": "2026-12-21", "status": "待验", "actual": "09:15 公布后结算。", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-1221-04", "date": "2026-12-21", "source": "艾丽卡片", "horizon": "5日",
        "claim": "A 股缩量结构市延续：本周日均成交低于 1.5 万亿",
        "metric": "沪深两市日成交额",
        "pass_if": "12-21 至 12-25 每日成交额均 <15000 亿",
        "fail_if": "任一日成交额 ≥15000 亿",
        "verify_on": "2026-12-25", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-LQ40-01", "date": "2026-12-21", "source": "老仇评价", "horizon": "九个月",
        "claim": "2027 年是名义收缩年：PPI 同比在 2027 年 9 月前落入负值（供给冲击退潮）",
        "metric": "国家统计局 PPI 当月同比",
        "pass_if": "2027-01 至 2027-09 任一月 PPI 同比 <0",
        "fail_if": "截至 2027-09 各月 PPI 同比均 ≥0.5%",
        "verify_on": "2027-10-15", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
    {
        "id": "E-LQ40-02", "date": "2026-12-21", "source": "老仇评价", "horizon": "一年",
        "claim": "AI 的账单开始进利润表：四大云厂合计「折旧/资本开支」比率在 2027 年内抬到 40% 以上",
        "metric": "微软/亚马逊/Alphabet/Meta 合计 PP&E 折旧 ÷ 现金资本开支",
        "pass_if": "2027 任一季度合计折旧/资本开支 ≥40%（2026Q3 为约 19%）",
        "fail_if": "2027 四个季度均 <30%",
        "verify_on": "2028-02-15", "status": "待验", "actual": "", "verdict": "", "lesson": "", "bias": ""
    },
]

added = 0
for n in new:
    if n["id"] in have:
        continue
    e.append(n)
    added += 1

d["meta"]["updated"] = "2026-12-21"
d["meta"]["remark"] = ("每条判断必须带 verify_on 与 fail_if 才能入档；入档后不改口径，只追加 actual/verdict。"
                       "R2 例外说明：E-1218-03 与 E-1221-03 的验证依赖当日收盘/当日 09:15 数据，"
                       "发布时点（05:40 前）尚未产生，按'数据未产生不结账'处理，当日盘中补齐。")

json.dump(d, io.open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

tot = len(e)
done = [x for x in e if x["status"] in ("成立", "不成立")]
hit = [x for x in done if x["status"] == "成立"]
print("新增", added, "条；总", tot, "条；已结", len(done), "条；命中", len(hit),
      "；命中率 %.1f%%" % (100.0 * len(hit) / len(done) if done else 0))
print("待验", len([x for x in e if x["status"] == "待验"]), "条")
