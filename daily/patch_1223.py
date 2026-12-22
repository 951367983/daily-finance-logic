# -*- coding: utf-8 -*-
import re, shutil

P = '艾丽财经分析方法论_普通人知识图谱.html'
shutil.copy(P, '艾丽图谱_backup_1223.html')
s = open(P, encoding='utf-8').read()
orig_len = len(s)

# ---------- 1. 索引行 ----------
idx_row = '''<tr>
        <td>2026-12-23</td>
        <td><b>4404 只股票在跌，砸盘的不是那份法案；是一份把硬件成本砍掉 72% 的模型稿</b><br>
        <span style="font-size:13px;"><b>数据归属</b>：A 股 = <b>12-22 周二收盘</b>；美股 / 美债 / VIX = <b>12-22 美东收盘</b>（今晨 05:00）；黄金 = 12-23 05:25 实时；原油 / 美元指数 / 离岸人民币 = <b>12-21 收盘</b>（12-22 未更新，标待观察）；<b>金店 = 12-23 挂牌</b>。<b>全文无 12-23 盘中数据</b>。<br>
        事件一（海外+国内）：美国 12-21 通过《2026 年出口管制现代化法案》（众议院 331 票，细则未落地），同日 OpenAI 发布 GPT-Ada——同等推理流量下硬件投入可从 <b>1 亿美元压到 2800 万（−72%）</b>。两件事被记成一笔账，但一件可谈、一件不可谈。A 股 12-22 <b>1081 涨 / 4404 跌</b>，上涨占比从 84.6% 掉到 <b>19.4%</b>，创业板 <b>−3.40%</b>、科创 50 <b>−3.73%</b>；中际旭创 <b>−9.91%</b> 成交 177.66 亿全市场第一，新易盛 <b>−11.06%</b>、天孚通信 <b>−10.15%</b>。主力净流出 <b>626.1 亿</b>，而食品饮料 +10.5 亿、银行 +8.6 亿——<b>19 亿接不住 626 亿，所谓高低切换多半是“高的在减仓、低的只是没跌”</b>。电子大单 <b>−274.8 亿</b>、小单 <b>+202.5 亿</b>：机构出、散户接。<br>
        事件二（国内）：二六三、格尔软件 12-21 晚公告“<b>无网络安全在手订单、未开展量子科技及抗量子密码业务</b>”，12-22 集体跌停（思特奇 −13%）。同一剧本一周演两遍（三未信安 12-04 已公告未规模化收入）。12-21 计算机净流入 104.74 亿，12-22 电子+通信+计算机净流出 <b>476.1 亿</b>。<br>
        政策反面：12-21 央行 <b>PSL 利率降至 1.50%</b>，支持范围首次纳入“<b>算力网</b>”，科创再贷款提至 1.4 万亿、支持比例 100%——<b>政策在给算力加钱，市场在给算力减价</b>。<br>
        债券：中国 10Y 重回 <b>1.5%</b>、30Y 重回 <b>1.9%</b>；上周 <b>60 只信用债取消发行 374.19 亿</b>，创近一年新高。<br>
        <b>F2 盯</b>：12-23 21:30 美国 11 月核心 PCE 环比（预期 +0.3%）。</span></td>
        <td>
        <span class="symbol-chip">GPT-Ada −72%</span>
        <span class="symbol-chip">4404 跌</span>
        <span class="symbol-chip">上涨占比 19.4%</span>
        <span class="symbol-chip">创业板 −3.40%</span>
        <span class="symbol-chip">主力 −626 亿</span>
        <span class="symbol-chip">大单 −274.8 亿</span>
        <span class="symbol-chip">小单 +202.5 亿</span>
        <span class="symbol-chip">PSL 纳入算力网</span>
        <span class="symbol-chip">10Y 5.01%</span>
        <span class="symbol-chip">30Y TIPS 3.2609%</span>
        <span class="symbol-chip">F2 盯核心 PCE</span>
        </td>
        <td><a href="daily/2026-12-23.html" style="color:var(--green);">打开卡片 →</a></td>
      </tr>
'''

anchor_row = '<td><a href="daily/2026-12-22.html" style="color:var(--green);">打开卡片 →</a></td>'
pos = s.find(anchor_row)
assert pos > 0, 'index anchor not found'
end_tr = s.find('</tr>', pos)
assert end_tr > 0
insert_at = end_tr + len('</tr>')
s = s[:insert_at] + '\n' + idx_row.rstrip('\n') + s[insert_at:]

# ---------- 2. 案例 T ----------
case = '''  <!-- 案例 T：2026-12-23 -->
  <article class="daily-card" data-date="2026-12-23" data-symbols="AI算力,光模块,CPO,GPT-Ada,出口管制法案,科创板,创业板,银行,白酒,抗量子密码,网络安全,PSL,算力网,核心PCE,实际利率">
    <header class="daily-card-header">
      <span class="daily-date">📅 2026-12-23</span>
      <h3 class="daily-title">🔀 案例 T：4404 只股票在跌——砸盘的不是那份法案，是一份把硬件成本砍掉 72% 的模型稿</h3>
      <div class="daily-symbols">
        <span class="symbol-chip">上证 3603.06（−0.59%）</span>
        <span class="symbol-chip">涨 1081 / 跌 4404</span>
        <span class="symbol-chip">上涨占比 19.4%</span>
        <span class="symbol-chip">创业板 −3.40%</span>
        <span class="symbol-chip">科创 50 −3.73%</span>
        <span class="symbol-chip">主力 −626.1 亿</span>
        <span class="symbol-chip">GPT-Ada −72%</span>
      </div>
    </header>
    <table class="macro-snapshot">
      <tr><th>关键读数</th><th>数值</th><th>归属</th></tr>
      <tr><td>上证 / 创业板 / 科创 50</td><td>3603.06（−0.59%）/ 2284.84（−3.40%）/ 1280.35（−3.73%）</td><td>12-22 收盘</td></tr>
      <tr><td>涨跌与成交</td><td>1081 涨 / 4404 跌，占比 19.4%；14432 亿（放量 741 亿）</td><td>前一日为 4714 涨 / 84.6%</td></tr>
      <tr><td>资金结构</td><td>主力 −626.1 亿；电子大单 −274.8 亿、小单 +202.5 亿</td><td>12-22，大单+超大单合计</td></tr>
      <tr><td>光模块三巨头</td><td>中际旭创 −9.91%（成交 177.66 亿）、新易盛 −11.06%、天孚通信 −10.15%</td><td>12-22 收盘</td></tr>
      <tr><td>美债</td><td>10Y 5.0115%（−0.2bp）、30Y 5.4117%（+1.38bp）、30Y TIPS 3.2609%</td><td>12-22 纽约尾盘</td></tr>
    </table>
    <div class="step"><h4>① 事件表象</h4>
      <p>A 股 12-22 放量普跌，创业板与科创 50 双双跌超 3%，4404 只个股收跌，上涨占比从前一天的 84.6% 掉到 <b>19.4%</b>。杀得最狠的是“卖铲子”的：中际旭创 −9.91%、新易盛 −11.06%、天孚通信 −10.15%、深南电路跌停。同一天，白酒 +1.69%、银行 +1.12%。</p></div>
    <div class="step"><h4>② 直接影响</h4>
      <p>两条线被砸在一起，但恢复速度不同：一条是“<b>能不能卖出去</b>”（出口管制），一条是“<b>还需不需要买这么多</b>”（硬件单位价值量）。同日美股杀硬件、涨核电（Vistra +6.46%、X-Energy +9.25%），说明钱在换口袋，不是在离场。</p></div>
    <div class="step"><h4>③ 连锁传导</h4>
      <p><b>政策与市场背向而行</b>：12-21 央行把 PSL 利率降到 1.50%，支持范围首次纳入“算力网”，科创再贷款提至 1.4 万亿、支持比例 100%——政策在给算力加钱，市场在给算力减价。</p>
      <p><b>F4 拥挤度</b>：12-21 是全年最挤的一次单日加仓（4714 涨、计算机净流入 104.74 亿、网络安全强度值 12666 为第二名两倍多）；24 小时后边际买盘反手卖，主力净流出 626.1 亿。</p>
      <p><b>G3 最先被冻住的人</b>：12-21 尾盘追涨停的小单（电子小单净流入 +202.5 亿，正好接了大单的货）；接着是光模块代工的加班班次、PCB 厂缓下来的设备采购、靠算力叙事融资的二线厂商——<b>融资窗口比订单先关</b>。</p></div>
    <div class="step"><h4>④ 深层目的</h4>
      <p><b>法案是政治变量，GPT-Ada 是技术变量。</b>前者 331 票通过但清单、过渡期全空，可谈、可缩水、可反复；后者把同等推理流量的硬件投入从 1 亿美元压到 2800 万（−72%），不需要任何政府批准，只需要客户算一遍账，只走一个方向。</p>
      <p><b>H1 · 头条没说的数字：</b>头条都在喊“法案砸盘 4400 股”，没说的是——接住资金的食品饮料 +10.5 亿、银行 +8.6 亿，加起来 <b>19.1 亿</b>，对面是 <b>626.1 亿</b>的净流出。<b>19 亿接不住 626 亿</b>，所以今天不是“钱从科技搬到消费”，是“钱从科技直接离场，只留一点在防御里做样子”。</p></div>
    <div class="step"><h4>⑤ 时间窗口</h4>
      <p>12-22 美东众议院对几个独立法案表决（可能缩水）；12-23 21:30 核心 PCE；12-24 至 12-25 圣诞前后流动性变薄，波动不代表趋势；<b>2027 年 1 月中下旬美股 Q4 财报季</b>才是“GPT-Ada 到底省了多少钱”的真验证点。</p></div>
    <div class="step"><h4>⑥ 普通人影响</h4>
      <p><b>钱包</b>：不相关。12-24 24 时成品油调价预计下调约 330 元/吨，加满一箱省十几块，与 A 股跌幅无关，别混着看。<br>
      <b>资产（F3 四档只讲攻守比例）</b>：保守型靠银行与现金流确定性，守多攻少；稳健型的黄金是当前压力最大的一档（两日跌 1.4%–1.7%，30Y TIPS 实际利率还在升），把金当保险不当进攻；平衡型的支撑来自 ETF 承接（估算净申购 +195.6 亿，宽基 +135.4 亿）；积极型压力最集中（创业板 −3.40%、科创 50 −3.73%、纳指 −1.08%），攻多守少的前提是能承受 3%–4% 的单日波动。</p></div>
    <p style="font-size:12px;color:#6b7280;">📌 方法论沉淀：<strong>①同一个交易日里，把两件事记成一笔账，是最常见的误判</strong>——政治变量可谈、技术变量不可谈，两者要分开估值；<strong>②技术降本不消灭需求，只转移需求</strong>——杀硬件、涨电力与软件，是同一件事的两面；<strong>③“高低切换”要看金额比</strong>——防御端只接住 19 亿，对面流出 626 亿，那就不是切换，是离场；<strong>④大单与小单反向时，先看谁在接货</strong>——机构出、散户接，通常意味着跌势未完；<strong>⑤叙事题材的保质期由公司公告决定，不由行情决定</strong>——一句“未开展相关业务”，比任何研报都有效。</p>
  </article>

'''

anchor_case = '  <!-- 案例 S：2026-12-22 -->'
assert anchor_case in s, 'case anchor not found'
s = s.replace(anchor_case, case + anchor_case, 1)

open(P, 'w', encoding='utf-8').write(s)

# ---------- 校验 ----------
for tag in ['div', 'article', 'table', 'tr', 'td', 'th', 'p', 'span', 'section', 'h2', 'h3', 'h4', 'a']:
    o = len(re.findall(r'<' + tag + r'[\s>]', s))
    c = len(re.findall(r'</' + tag + r'>', s))
    print(tag, o, c, 'OK' if o == c else 'MISMATCH')
print('len', orig_len, '->', len(s))
print('caseT', s.count('案例 T'), 'idx1223', s.count('daily/2026-12-23.html'))
