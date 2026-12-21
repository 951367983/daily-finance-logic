# -*- coding: utf-8 -*-
"""补结 3 条逾期项（验证日已过但未结）"""
import json, io

P = "/home/user/Doubao/chats/38445563529740290/预测台账/ledger.json"
d = json.load(io.open(P, encoding="utf-8"))
e = d["entries"]


def find(i):
    for x in e:
        if x["id"] == i:
            return x
    raise SystemExit("missing " + i)


a = find("E-1215-05")
a["status"] = "不成立"
a["actual"] = ("12-18 日银加息 25bp 至 1.5% 兑现，但日元没有升值：USDJPY 由决议前 160.77 升至 161.78 收盘，"
               "12-21 亚洲时段仍在 161 附近，12-22 05:25 报 161.69；美元指数同期偏强，黄金反而下跌（伦敦金约 3612，-1%）。"
               "原判断的三段（加息→日元升破 160→美元先跌、黄金先弹）第一段成立、后两段全反。")
a["verdict"] = "不成立"
a["lesson"] = ("错在把'加息'直接映射成'货币升值'。资金看的是实际利率差与套息成本，不是名义加息幅度；"
               "250bp 以上的利差面前，25bp 的加息不构成方向。同一错误在 E-1218-04 里被反向验证了一次——"
               "那条判断'不跌破 159'成立，恰恰因为它看的是利差而不是决议。教训：同一件事，用名义变量推会错，用实际变量推会对。")
a["bias"] = "narrative_over_data"

b = find("E-1217-01")
b["status"] = "不成立"
b["actual"] = ("财报次日（12-18）存储链全线下跌：美光 -6.22%（盘中一度 -11%）、闪迪 -4.38%、西数 -3.93%、"
               "SK 海力士 -3.33%、希捷 -2.73%，费半同日仅 +0.14%，'仍有动量'不成立。")
b["verdict"] = "不成立"
b["lesson"] = ("把'财报前的强势'外推成'财报后的动量'，是把趋势当成了惯性。"
               "存储链的下跌不是情绪，是对 2027 年扩产与价格见顶的定价——属于叙事内生的估值修正。"
               "与 E-1218-02 同源，两条一起构成了本周最贵的一课。")
b["bias"] = "narrative_over_data"

c = find("E-1217-03")
c["status"] = "成立"
c["actual"] = ("日银 12-18 加息至 1.5% 后，USDJPY 由 160.77 升至 161.78 收盘，12-19、12-20 周末无交易，"
               "12-21 亚洲时段仍在 161 附近，12-22 05:25 报 161.69。全区间未跌破 160，套息盘未散。")
c["verdict"] = "成立"
c["lesson"] = ("与 E-1215-05 互为镜像：同一件日银加息，'日元升值'错、'套息不散'对。"
               "差别在于一个看名义动作，一个看实际利差。这条口径可以长期复用。")
c["bias"] = ""

d["meta"]["updated"] = "2026-12-22"
json.dump(d, io.open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

tot = len(e)
done = [x for x in e if x["status"] in ("成立", "不成立")]
hit = [x for x in done if x["status"] == "成立"]
print("补结 3 条；总", tot, "；已结", len(done), "；命中", len(hit),
      "；命中率 %.1f%%" % (100.0 * len(hit) / len(done) if done else 0),
      "；待验", len([x for x in e if x["status"] == "待验"]))
