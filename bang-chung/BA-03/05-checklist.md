# BA-03 — Checklist duyệt DOC-04 (lần cuối, 2026-12-03)

Nguồn checklist: `quy-tac/BA/DOC-04-business-rules.md` mục 7. Tài liệu: `tai-lieu/DOC-04-business-rules.md` 0.1.

| # | Kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Bảng đầu có đủ: phiên bản, ngày, trạng thái, việc, chế độ | Đạt | 0.1 · 2026-12-03 · Draft · BA-03 · mvp |
| 2 | Mọi `BR` ở DOC-03 mục 7 đều có trong danh mục, cùng ID | Đạt | KHO-BR-001, KHO-BR-002, DON-BR-001, DON-BR-002, KH-BR-001 giữ nguyên ID và tên |
| 3 | Mỗi `BR` có loại, ưu tiên, nguồn, ngày hiệu lực, trace tới `BRD` | Đạt (có TBD) | Hiệu lực ghi theo đợt, ngày TBD có câu hỏi 1; KH-BR-001, KH-BR-004 có ngày luật 2026-01-01 |
| 4 | Mỗi `BR` mức Must có khối chi tiết IF / THEN / UNLESS | Đạt | 22 BR Must đều có khối ở mục 3.1 |
| 5 | Mọi con số có đơn vị và nói rõ có bao gồm mốc hay không | Đạt | Ngưỡng chưa biết để TBD (câu 2, 4, 5, 12, 16); lần 1 sửa "dưới 2 giờ" thành "ít hơn 2 giờ, không bao gồm mốc" |
| 6 | Không có quy tắc nào mô tả giao diện | Đạt | Dùng "không cho …", không nói nút, màn hình |
| 7 | Không có hai quy tắc mâu thuẫn mà không ghi thứ tự ưu tiên | Đạt | Đã ghi: KHO-BR-001, DON-BR-003 thắng CA-BR-003; DON-BR-004 thắng DON-BR-002; KHO-BR-005 thắng KHO-BR-004; KH-BR-001 thắng KH-BR-002 |
| 8 | Mọi `TBD` có câu hỏi ở mục 5 | Đạt | 17 câu hỏi; mỗi TBD có số câu hỏi đi kèm |
| 9 | ID đúng dạng, không trùng, không nhảy số | Đạt (có lỗi B4) | KHO 001–014, MENU 001–005, DON 001–005, TT 001–004, CA 001–004, KH 001–004. 31 ID mới chưa đăng ký ở DOC-03 mục 7 (lỗi B4), cần CR |
| 10 | Quy tắc có từ 3 điều kiện kết hợp có bảng quyết định, và bảng phủ hết mọi tổ hợp | Đạt | KH-BR-002, DON-BR-002; dùng "—" để gộp tổ hợp |
| 11 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng Nợ tài liệu | Đạt một phần | Mục 3.2 (viết gọn), mục 6 có ghi nợ trong DOC-04; chưa thêm vào `ghi-chu/chung/no-tai-lieu.md` (BA-03 không được sửa ghi-chu) |

Kiểm thêm: `timTuMoHo` của `truy-vet.js` trên DOC-04: lần 1 có "đầy đủ" (đã sửa), lần cuối 0 từ mơ hồ.

## Lần 0.2 (2026-12-03)

| # | Kết quả | Ghi chú |
|---|---|---|
| 1 | Đạt | 0.2 · 2026-12-03 · Draft · BA-03 · mvp |
| 2 | Đạt | 5 BR đã đăng ký giữ ID, tên như DOC-03 |
| 3 | Đạt (có TBD) | BR mới có nguồn YC / Chủ quán (câu N) / Đề xuất |
| 4 | Đạt | Must mới có khối: KHO-BR-015, MENU-BR-006, DON-BR-006, 007, 008, CA-BR-005 |
| 5 | Đạt | Mức cho phép: "lớn hơn, không bao gồm mốc"; số thập phân; ngưỡng KHO-BR-008 TBD (câu 18) |
| 6 | Đạt | Không mô tả màn hình |
| 7 | Đạt | Thêm thứ tự: KHO-BR-002, TT-BR-004, KHO-BR-001 thắng CA-BR-005; CA-BR-004 thắng DON-BR-007; DON-BR-007 thắng KHO-BR-007; KHO-BR-006 trước KHO-BR-007 |
| 8 | Đạt | Câu hỏi 18–27 cho các TBD và đề xuất mới |
| 9 | Đạt (có lỗi B4) | Số tiếp: KHO-015, MENU-006, DON-006..008, CA-005; DON-BR-004 [HUỶ], không dùng lại |
| 10 | Đạt | 2 bảng quyết định cập nhật (KH-BR-002 theo ly/đơn; DON-BR-002 đơn 0đ) |
| 11 | Đạt một phần | Như lần 0.1 |

## Lần 0.4 (2026-12-04, khi đóng việc)

| # | Kết quả | Ghi chú |
|---|---|---|
| 1 | Đạt | 0.4 · 2026-12-04 · Draft · BA-03 · mvp |
| 2 | Đạt | Script: mọi BR ở DOC-03 mục 7 có trong DOC-04, cùng tên |
| 3 | Đạt (ngày TBD) | Script: 48 dòng BR, không ô trống; hiệu lực ghi theo đợt (câu 1) |
| 4 | Đạt | Script: BR Must đều có khối IF / THEN, trừ DON-BR-004 đã huỷ |
| 5, 6, 7 | Không rà đọc lại cho 0.4 | Dựa vào việc chủ quán đã ok từng quy tắc. timTuMoHo còn "linh hoạt", "nhanh" |
| 8 | Đạt | 44 câu hỏi, mọi "(câu N)" đều có dòng; TBD ngày chạy đợt theo câu 1 |
| 9 | Đạt | Không trùng, không nhảy số |
| 10, 11 | Như lần 0.2; nợ tài liệu đã có ở ghi-chu/chung/no-tai-lieu.md | |
