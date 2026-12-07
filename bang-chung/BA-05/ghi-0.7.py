def add(p, s):
    open(p, 'a', encoding='utf-8').write(s)
p = 'ghi-chu/nhanh/BA/tom-tat.md'
lines = [l for l in open(p, encoding='utf-8').read().rstrip().split('\n') if not l.startswith('- CR-012 Proposed')]
lines.append('- 2026-12-04: CR-012 Approved, đã áp (DOC-19 0.7, 20 màn). sinh-doc19.py giữ nguyên mục 7–8 của DOC-19; cột Duyệt khác bị ghi trống, chép ok vào script trước khi sinh lại.')
open(p, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
add('ghi-chu/chung/nhat-ky.md', '- 2026-12-04: Chủ quán duyệt CR-012 (khoá 15 phút, ngưỡng 10 triệu theo từng khoản); đã áp DOC-03 1.5, DOC-04/05 0.6, DOC-19 0.7.\n')
add('bang-chung/BA-05/README.md', '\n## Bản 0.7, CR-012 (2026-12-04)\n- ap-cr012.py, v06.py, sua-0.7.py; bản trước: truoc-cr012/, prototype-0.6.html. Mục 7–8 DOC-19 giữ nguyên (đã so).\n- Thử: tên "đỗ lan 1" thành DOLAN1; nút con mắt; chi 10.000.000 không đòi duyệt, 10.000.001 đòi duyệt; 5 ảnh chỉ nhận 4; 20 màn không tràn ở 320 px. Lỗi JS do ô duyệt trùng class "ask" đã sửa, bản v=8 không có lỗi mới.\n- Chưa thử: máy thật; khoá 15 phút và mở khoá chỉ là thông báo mẫu. truy-vet: 4 lỗi có từ trước. Không chạy lại checklist đọc.\n')
