import re, io

base = open('daily/2026-12-22.html', encoding='utf-8').read()
body = open('daily/body_1223.html', encoding='utf-8').read()

head_end = base.find('</head>')
head = base[:head_end]

old_title = re.search(r'<title>.*?</title>', head, re.S).group(0)
new_title = '<title>2026-12-23 金融日更 · 4404 只股票在跌，砸盘的不是那份法案；是一份把硬件成本砍掉 72% 的模型稿</title>'
head = head.replace(old_title, new_title)

html = head + '</head>\n\n' + body
open('daily/2026-12-23.html', 'w', encoding='utf-8').write(html)

# 校验标签配平
for tag in ['div', 'h1', 'h2', 'h3', 'h4', 'table', 'tr', 'td', 'th', 'p', 'span', 'a']:
    o = len(re.findall(r'<' + tag + r'[\s>]', html))
    c = len(re.findall(r'</' + tag + r'>', html))
    flag = 'OK' if o == c else 'MISMATCH'
    print(tag, o, c, flag)

print('len', len(html))
print('title_ok', '2026-12-23' in html, html.count('<title>'))
