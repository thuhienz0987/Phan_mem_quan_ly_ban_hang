import shutil
shutil.copy('tai-lieu/DOC-19-prototype.md', 'bang-chung/BA-05/DOC-19-0.3.md')
shutil.copy('tai-lieu/prototype/index.html', 'bang-chung/BA-05/prototype-0.3.html')

def patch(p, a, b):
    s = open(p, encoding='utf-8').read()
    assert s.count(a) == 1, (a, s.count(a))
    open(p, 'w', encoding='utf-8').write(s.replace(a, b))

patch('bang-chung/BA-05/v03.py', "by = {x['i']: x for x in S}", "exec(open('bang-chung/BA-05/v04.py', encoding='utf-8').read())\n\nby = {x['i']: x for x in S}")
g = 'bang-chung/BA-05/sinh-doc19.py'
patch(g, "'0.3', '2026-12-04', 'Draft', 'BA-05'", "'0.4', '2026-12-04', 'Draft', 'BA-05'")
patch(g, "ảnh món tải lên lưu dưới 1 MB (CR-010).\\n", "ảnh món tải lên lưu dưới 1 MB (CR-010).\\n- Lý do (chat 2026-12-04, theo CA-BR-005): chọn bằng ô từ danh sách quản trị cấu hình, ô Khác thì nhập. Ô lý do và nút chỉ hiện hoặc mở khi cần (lệch tiền, trả sau, tặng, thiếu nguyên liệu).\\n")
