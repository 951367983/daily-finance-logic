# -*- coding: utf-8 -*-
import io, json, re

SOP = "/home/user/Doubao/chats/38445563529740290/预测台账/判断台账·结账流程.md"
LED = "/home/user/Doubao/chats/38445563529740290/预测台账/ledger.json"

# 1. 偏差字典加第 6 类
sop = io.open(SOP, encoding="utf-8").read()
old = "- `over_precision`：数字给得太细，超出可验证精度。"
new = old + "\n- `self_scope_reduction`：自行缩减既定口径（减事件位、删章节、改频次）而未先问用户；这是流程偏差，不是判断偏差。"
if "self_scope_reduction" not in sop:
    assert old in sop
    sop = sop.replace(old, new, 1)
    io.open(SOP, "w", encoding="utf-8").write(sop)
    print("SOP: 已加 self_scope_reduction")

# 2. 台账新增一条口径承诺
d = json.load(io.open(LED, encoding="utf-8"))
if not any(e["id"] == "E-OPS-1216-01" for e in d["entries"]):
    d["entries"].append({
        "id": "E-OPS-1216-01",
        "date": "2026-12-16",
        "source": "流程自查",
        "horizon": "日级",
        "claim": "老仇评价事件位固定 5 件，章节不少于 18 个 h2；撑不起的位置写“本日无新增”，不得删栏或减事件位",
        "metric": "第 38 期 md 的 h2 计数与事件位计数",
        "pass_if": "第 38 期事件位 = 5 件，且 h2 ≥ 18，无自行删减章节",
        "fail_if": "第 38 期事件位 < 5 件，或 h2 < 18，或未经用户同意缩减任何既定栏目",
        "verify_on": "2026-12-17",
        "status": "待验",
        "actual": "",
        "verdict": "",
        "lesson": "",
        "bias": ""
    })
    d["meta"]["updated"] = "2026-12-16"
    json.dump(d, io.open(LED, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("LEDGER: entries =", len(d["entries"]))
else:
    print("LEDGER: 已存在，跳过")
