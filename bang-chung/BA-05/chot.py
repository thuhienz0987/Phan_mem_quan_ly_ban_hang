import re, shutil
def edit(p, fn):
    t = open(p, encoding='utf-8', newline='').read()
    t = fn(t)
    open(p, 'w', encoding='utf-8', newline='').write(t)
def sub(t, pat, rep, n=1):
    t, k = re.subn(pat, rep, t, count=n)
    assert k == n, pat
    return t

def doc(t):
    t = sub(t, r'(\| 0\.7 *\| 2026-12-04 *\| )Draft( *)', lambda m: m[1] + 'Approved' + m[2][3:])
    # 4 ý chính và câu 1: ok khi chủ quán chốt
    a = t.index('## Duyệt ý chính'); b = t.index('## 1. Phạm vi')
    s, k = re.subn(r'(?m)^(\| [1-4] \|.*\|)  \|(\r?)$', r'\1 ok |\2', t[a:b]); assert k == 4
    t = t[:a] + s + t[b:]
    t = sub(t, r'(?m)^(\| 1 +\| Máy quầy.*\|) {7}\|', r'\1 ok    |')
    a = t.index('## 8. Cổng chốt')
    s = t[a:]
    s = sub(s, r'(?m)^\|[ |]*Chờ chủ quán xem[ ]*\|', '| Chủ quán | 2026-12-04 | 0.7 | Chốt trong chat: "Chốt DOC-19" |')
    s = sub(s, r'- \[ \] Đã chốt', '- [x] Đã chốt')
    return t[:a] + s
edit('tai-lieu/DOC-19-prototype.md', doc)
shutil.copy('tai-lieu/DOC-19-prototype.md', 'bang-chung/BA-05/DOC-19-0.7-da-chot.md')
shutil.copy('tai-lieu/prototype/index.html', 'bang-chung/BA-05/prototype-0.7-da-chot.html')

def board(t):
    def f(m):
        c = m[0].split('|')
        c[4] = ' ok '; c[6] = ' DOC-19 0.7 đã chốt, tai-lieu/prototype/; bằng chứng: bang-chung/BA-05/; ok: chủ quán chốt trong chat 2026-12-04 '
        return '|'.join(c)
    return sub(t, r'(?m)^\| BA-05 \|[^\r\n]*', f)
edit('ghi-chu/nhanh/BA/dang-lam.md', board)
for p, s in [('ghi-chu/chung/nhat-ky.md', '- 2026-12-04: Chủ quán chốt DOC-19 0.7 ("Chốt DOC-19"); BA-05 ok, mở BA-06.\n'),
             ('ghi-chu/nhanh/BA/tom-tat.md', '- 2026-12-04: DOC-19 0.7 đã chốt. Không chạy lại sinh-doc19.py (sẽ ghi đè dấu ok). Việc kế: BA-06 SRS (Opus).\n'),
             ('bang-chung/BA-05/README.md', '\n## Chốt (2026-12-04)\n- "Chốt DOC-19": ghi mục 8, ý chính 1–4 và câu 1 ok. Bản chốt: DOC-19-0.7-da-chot.md, prototype-0.7-da-chot.html (chot.py).\n')]:
    open(p, 'a', encoding='utf-8').write(s)
print('ok')
