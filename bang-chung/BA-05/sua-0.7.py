p = 'bang-chung/BA-05/sinh-doc19.py'
t = open(p, encoding='utf-8').read()
def sub(a, b):
    global t
    assert t.count(a) == 1, a
    t = t.replace(a, b)
# mục 7, 8 là của chủ quán: giữ nguyên văn từ file hiện có
a = t.index("w('## 6. Trạng thái màn hình"); b = t.index("doc = '\\n'.join(D)", a)
t = t[:a] + '''old = open('tai-lieu/DOC-19-prototype.md', encoding='utf-8').read()
w('## 6. Trạng thái màn hình ▸ full\\n\\n> Nợ tài liệu: chế độ mvp.\\n')
w(old[old.index('## 7. Câu hỏi mở'):].rstrip())
''' + t[b:]
sub("[['0.6', '2026-12-04'", "[['0.7', '2026-12-04'")
sub('DOC-05 phiên bản 0.5, DOC-04 phiên bản 0.5', 'DOC-05 phiên bản 0.6, DOC-04 phiên bản 0.6')
sub('ảnh món tải lên lưu dưới 1 MB (MENU-BR-008).', 'ảnh món tối đa 4, mỗi ảnh lưu dưới 1 MB (MENU-BR-008).')
sub('mật khẩu từ 6 ký tự. Người duyệt', 'mật khẩu 6–50 ký tự, sai 5 lần khoá 15 phút, có nút con mắt, tự đổi được (CA-BR-009); ngưỡng tự chi quản trị cấu hình (TT-BR-005). Người duyệt')
sub("('DON-SCR-002', 'DON-SCR-004')", "('DON-SCR-002', 'DON-SCR-004', 'CA-SCR-006')")
open(p, 'w', encoding='utf-8').write(t)

open('bang-chung/BA-05/v05.py', 'a', encoding='utf-8').write("\nexec(open('bang-chung/BA-05/v06.py', encoding='utf-8').read())\n")

p = 'tai-lieu/DOC-04-business-rules.md'
d = open(p, encoding='utf-8', newline='').read()
a = 'Ảnh món lưu dưới 1 MB (đề xuất: ảnh lớn hơn thì thu n'
for line in d.splitlines():
    if line.startswith('| 15 ') and a in line:
        c = line.split('|'); c[4] = ' Mỗi món tối đa 4 ảnh, mỗi ảnh dưới 1 MB, ảnh lớn tự thu nhỏ '
        d = d.replace(line, '|'.join(c))
open(p, 'w', encoding='utf-8', newline='').write(d)
