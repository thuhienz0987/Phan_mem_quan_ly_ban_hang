def add(p, t):
    with open(p, 'a', encoding='utf-8') as f:
        f.write(t)
add('bang-chung/BA-05/README.md', '\n## Áp CR-009, 010, 011 (2026-12-04)\n- Chủ quán "Duyệt cả 3". DOC-03 1.4 (C-008, MENU-BRD-007, MENU-BR-008, CA-BR-008); DOC-04, DOC-05 0.5; 6 mục hỏi lại trở về ok; DOC-19 0.6. ap-cr.py; bản trước: truoc-ap-cr009-011/.\n- truy-vet: 4 lỗi có từ trước. Không chạy lại checklist đọc cho DOC-03/04/05.\n')
add('ghi-chu/chung/nhat-ky.md', '- 2026-12-04: Chủ quán duyệt CR-009, 010, 011 ("Duyệt cả 3"); đã áp: DOC-03 1.4, DOC-04/05 0.5, DOC-19 0.6.\n')
add('ghi-chu/nhanh/BA/tom-tat.md', '- 2026-12-04: CR-009..011 Approved, đã áp. DOC-19 0.6 chờ chủ quán chốt.\n')
