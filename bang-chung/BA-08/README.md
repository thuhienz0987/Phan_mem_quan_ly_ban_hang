# BA-08 — Áp CR-001 vào DOC-03 (bằng chứng)

- `truoc/DOC-03-brd.md`, `truoc/DOC-18-change-request.md`: bản trước khi áp CR-001 (sao lưu 2026-12-04).
- DOC-03 lên 1.1 (Draft): thêm 36 BR vào mục 7 lấy từ DOC-04 mục 2 (không có DON-BR-004 đã huỷ). Dòng mới để trống cột Duyệt. 5 BR cũ giữ nguyên, tên khớp DOC-04.
- DOC-18: CR-001 `ok` (nguồn ghi ở mục Quyết định); trạng thái giữ `Approved`, chưa `Implemented` vì quy tắc yêu cầu hồi quy đã chạy và DOC-16 chưa có.
- `truy-vet.txt`: đầu ra `node thong-ke/truy-vet.js` (4 lỗi: A3 x3, B4 x1; 16 cảnh báo: C4 x14, F1 x2).
- `thong-ke.txt`: đầu ra `node thong-ke/thong-ke.js`.

## CR-002..006
- `truoc-cr2-6/`: sao lưu DOC-03, DOC-05, DOC-18 trước khi áp CR-002..006 (sao lưu 2026-12-04).
- DOC-03 1.2 (Draft): thêm MENU-BRD-005, DON-BRD-005, CA-BRD-004 (Nguồn Chủ quán, Duyệt trống); sửa KHO-BRD-004, KHO-BRD-005 (Duyệt xoá).
- DOC-05: Trace và bảng phủ thêm 3 BRD mới; DOC-04, DOC-05 dòng Dựa trên sang DOC-03 1.2.
- DOC-18: CR-002..006 Approved (Chủ quán, 2026-12-04), chưa Implemented.
- `truy-vet-cr2-6.txt`, `thong-ke-cr2-6.txt`: đầu ra `node thong-ke/truy-vet.js` và `node thong-ke/thong-ke.js` sau khi áp.

## CR-007, CR-008 và đóng việc (2026-12-04)
- `truoc-cr7-8/`: sao lưu trước khi áp. DOC-03 1.3; Trace DOC-04, DOC-05; DOC-18 cập nhật Triển khai.
- `truy-vet-dong.txt`, `thong-ke-dong.txt`. Còn 4 lỗi: A3 x3, B4 DON-BR-004 (đã huỷ).
- Không chạy lại checklist đọc của DOC-03 cho 1.3; chủ quán đã ok các dòng yêu cầu.
- CR-001..008 chưa Implemented (cần hồi quy, DOC-16 chưa viết).
