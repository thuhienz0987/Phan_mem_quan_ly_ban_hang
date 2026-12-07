Checklist duyệt DOC-05 (`quy-tac/BA/DOC-05-use-cases.md` mục 7), chạy trên `tai-lieu/DOC-05-use-cases.md` 0.1, 2026-12-03.

| # | Kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Bảng đầu đủ: phiên bản, ngày, trạng thái, việc, chế độ | đạt | 0.1, 2026-12-03, Draft, BA-04, mvp; truy-vet.js không báo A2 |
| 2 | Mỗi ACT là vai trò, có mô tả, có SH hoặc là hệ thống ngoài | đạt (có ngoại lệ) | 4 ACT. Chế độ mvp không có DOC-02 nên chưa có mã SH; cột SH ghi tên bên liên quan theo DOC-03 mục 3.3. ACT-004 là hệ thống ngoài |
| 3 | Mỗi UC có tác nhân chính, ưu tiên, trace ít nhất một BRD | đạt | 25 UC, đều có Trace BRD; truy-vet.js không báo B2 cho DOC-05 |
| 4 | Mọi BRD Must có trong bảng phủ, được UC phủ hoặc có lý do | đạt | 13/13 BRD Must được UC phủ; bảng phủ có đủ 24 BRD (cả Should, Could); truy-vet.js không báo C3 |
| 5 | Mọi UC Must có đặc tả đầy đủ | đạt | 12 UC Must đều có đủ: kích hoạt, điều kiện trước, sau (thành công / thất bại), luồng chính, thay thế, ngoại lệ. 13 UC Should / Could viết rút gọn |
| 6 | Không bước nào mô tả giao diện | đạt | Tự đọc; đã sửa "sơ đồ 12 bàn" thành "trạng thái 12 bàn" ở DON-UC-003. Dùng "hiện", "chọn", "xác nhận", không nêu nút, tab |
| 7 | Bước áp dụng quy tắc có ghi BR, BR có trong DOC-03 / DOC-04 | đạt | Chỉ dẫn chiếu 5 BR đã đăng ký ở DOC-03 mục 7 (KHO-BR-001, KHO-BR-002, DON-BR-001, DON-BR-002, KH-BR-001). Quy tắc chưa có ID ghi TBD kèm câu 1 |
| 8 | Luồng thay thế / ngoại lệ ghi rõ rẽ từ bước nào, quay về đâu | đạt | Mọi AF, EF có cột Từ bước và Quay về / Kết thúc ở. DON-UC-001/AF-2 (mất internet) rẽ từ bất kỳ bước nào, ghi "Bước đang làm" |
| 9 | Mọi TBD có câu hỏi ở mục 5 | đạt | TBD trỏ tới câu 1, 2, 3, 9, 11; truy-vet.js không báo E4 |
| 10 | ID đúng dạng, không trùng, không nhảy số | đạt | ACT-001..004; MENU-UC-001..004, DON-UC-001..004, TT-UC-001..003, CA-UC-001..004, KHO-UC-001..006, KH-UC-001..004; AF/EF đánh số lại trong từng UC; truy-vet.js không báo B1 |
| 11 | Có sơ đồ use case cho mỗi module (full) | không áp dụng | Chế độ mvp; mục 3 giữ tiêu đề, có dòng Nợ tài liệu |
| 12 | Mục full bỏ vẫn giữ tiêu đề và có dòng Nợ tài liệu | đạt | Mục 3 |

Lệch so với mẫu (ghi để người duyệt biết): thêm cột "Đợt" ở cuối bảng danh sách UC và dòng "Đợt" trong bảng đặc tả, theo yêu cầu ghi rõ đợt 1/2/3. Không đổi thứ tự hay tên các cột có sẵn.
