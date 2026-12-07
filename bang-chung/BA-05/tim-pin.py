import glob, re, sys
sys.stdout.reconfigure(encoding='utf-8')
for n in ('03', '04', '05'):
    sec = block = ''
    for k, l in enumerate(open(glob.glob(f'tai-lieu/DOC-{n}*.md')[0], encoding='utf-8'), 1):
        if l.startswith('## '): sec = l.strip(); block = ''
        elif l.startswith('### '): block = l.split()[1]
        if re.search(r'\bPIN\b|đăng nhập bằng', l):
            c = [x.strip() for x in l.strip().split('|')]
            print(n, k, sec[:6], block, '|', c[1][:14] if len(c) > 2 else '', '|', re.sub(r'  +', ' ', l.strip())[:230])
