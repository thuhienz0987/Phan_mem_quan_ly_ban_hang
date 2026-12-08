import io,re
p='tai-lieu/DOC-07-acceptance-criteria.md'
t=io.open(p,encoding='utf-8',newline='').read()
SRC='Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08)'
L=t.split('\n'); n=0
for i,l in enumerate(L):
    m=re.match(r'\| (\d+) \|',l)
    if m and int(m.group(1)) in (1,2,4,5,6,45,52,61,68,71,77,88,91) and l.rstrip().endswith('(chủ quán duyệt toàn bộ 2026-12-08) | ok |') and i>7000:
        extra=SRC+('; CA-AC-108, 109, 110, 111 và DON-AC-140 đổi chữ theo đó (v0.2, giữ ok)' if int(m.group(1)) in (45,77) else '')
        L[i]=l.rstrip()[:-len(' | ok |')]+'. '+extra+' | ok |'; n+=1
print(n)
t='\n'.join(L)
old=[x for x in t.split('\n') if x.startswith('> Ghi chú (2026-12-08, sau duyệt)')][0]
new=old+'\n> Bản 0.2 (2026-12-08, chủ quán nói trong chat 2026-12-08: "Sửa DOC-07"): chữ từ chối theo DOC-06 0.9 mục 3.3 và DOC-19 0.13 mục 5. Chỉ cấp, thu hồi quyền giữ "Chỉ Quản trị được cấp quyền." (CA-AC-107); các việc riêng quản trị đổi sang "Chỉ Quản trị làm được việc này." ở CA-AC-108, CA-AC-109 (đánh dấu "đã xem"), CA-AC-110, CA-AC-111 (chữ không được hiện) và DON-AC-140 (DON-FR-054). Các AC này giữ `ok` (chữ chỉ khớp tài liệu đã duyệt). Xoá các dòng ghi chú "DOC-06 mục 3 ghi chữ khác" đã khớp (câu 1, 2, 4, 5, 6). Chứng cứ: `bang-chung/BA-07/09-sua-doc07.md`.'
t=t.replace(old,new)
io.open(p,'w',encoding='utf-8',newline='').write(t)
