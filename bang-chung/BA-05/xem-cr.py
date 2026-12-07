import glob, re, sys
sys.stdout.reconfigure(encoding='utf-8')
r = lambda n: open(glob.glob(f'tai-lieu/DOC-{n}*.md')[0], encoding='utf-8').read()
sq = lambda t: re.sub(r'-{4,}', '---', re.sub(r'  +', ' ', t))
def block(t, i):
    a = t.index('### ' + i)
    m = re.search(r'\n##', t[a + 5:])
    return t[a:a + 5 + m.start()]
d3, d4, d5 = r('03'), r('04'), r('05')
for l in d4.split('\n'):
    if re.match(r'\| *(CA-BR-00[27]|MENU-BR-007) +\|', l) or re.match(r'\| *12 +\| *CA-BR-002', l):
        print(sq(l.strip()))
print(sq(block(d4, 'CA-BR-007')))
for i in ('CA-UC-001', 'CA-UC-002', 'CA-UC-003', 'TT-UC-001', 'MENU-UC-001'):
    print(sq(block(d5, i)))
for l in d5.split('\n'):
    if re.match(r'\| *(MENU-BRD-006|CA-BRD-005|MENU-BRD-001|CA-BRD-001) +\|', l):
        print(sq(l.strip()))
print([x for x in ('C-008', 'MENU-BRD-007', 'MENU-BR-008', 'CA-BR-008') if x in d3 + d4 + d5])
