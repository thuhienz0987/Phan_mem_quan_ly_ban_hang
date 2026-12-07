with open('bang-chung/BA-05/v05.py', 'a', encoding='utf-8') as f:
    f.write(r'''
# ô tích cũ (class chk) đổi thành ô bấm tô nổi
for s in S:
    s['body'] = re.sub(r'<label class="chk"><input type="checkbox"( checked)?>(.*?)</label>',
                       lambda m: f'<label class="box"><input type="checkbox"{m[1] or ""}><span>{m[2]}</span></label> ', s['body'])
''')
