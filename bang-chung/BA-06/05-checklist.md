# BA-06 — Checklist duyệt DOC-06 (quy-tac/BA/DOC-06-srs.md mục 7), lần cuối

| # | Kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Bảng đầu đủ phiên bản, ngày, trạng thái, việc, chế độ | đạt | 0.1, 2026-12-05, Draft, BA-06, mvp |
| 2 | Mỗi FR bắt đầu "Hệ thống phải", một hành vi, có ưu tiên và cách kiểm | đạt | 193 FR; Kiểm bằng không trống (truy-vet không có E2). Vài FR gom 2–3 kiểm của cùng một bước (ví dụ MENU-FR-002) |
| 3 | Mỗi FR có Nguồn là UC hoặc BRD có thật | đạt | truy-vet: 0 lỗi B2, 0 cảnh báo C5 |
| 4 | Bảng phủ: mọi bước hệ thống trong UC Must có FR | đạt | 17 UC Must; truy-vet: 0 cảnh báo C4 |
| 5 | Mọi FR Must có chi tiết: đầu vào, xử lý, đầu ra, điều kiện trước / sau, xử lý lỗi | đạt | 140 / 140. Gom theo nhóm UC: điều kiện trước / sau ghi một lần cho nhóm, mỗi FR một dòng; mô tả = câu ở mục 3.1 |
| 6 | Không có từ mơ hồ cấm | đạt | grep cả file và truy-vet E1: 0 |
| 7 | Không có chi tiết kỹ thuật ngoài ràng buộc | đạt | Không nêu công nghệ; "VietQR" là ràng buộc nghiệp vụ (TT-BR-002) |
| 8 | BR, SCR dẫn chiếu có thật | đạt | truy-vet B2 = 0 |
| 9 | Mục 5 có NFR bảo mật và hiệu năng cho Must | đạt | NFR-S01..S03, NFR-P01..P02; con số đề xuất chờ câu 8 |
| 10 | Mọi TBD có câu hỏi ở mục 7 | đạt | KHO-FR-039 → câu 2; KHO-FR-045 → câu 10; KH-FR-008 → câu 12 |
| 11 | ID đúng dạng, không trùng, không nhảy số | đạt | {MOD}-FR-NNN liên tục từng module; NFR 2 chữ số theo nhóm |
| 12 | Ma trận truy vết sinh bằng script | đạt | mục 6 trỏ tai-lieu/ma-tran-truy-vet.md; cột AC / TC trống vì chưa có DOC-07, DOC-16 (C6: 140 cảnh báo, đúng dự kiến) |
| 13 | Người ký ở mục 8 khớp RACI DOC-02 | bỏ qua | mục full; mvp ghi Nợ tài liệu |
| 14 | Mục full bỏ thì giữ tiêu đề và có "Nợ tài liệu" | đạt | mục 8 có dòng Nợ tài liệu; mục 1.1, 2, 4 viết gọn; mục 6 trỏ file script |

## Bản 0.2 (2026-12-05) — kiểm lại

| # | Kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Bảng đầu | đạt | 0.2 |
| 2 | FR "Hệ thống phải", ưu tiên, cách kiểm | đạt | 8 FR mới đủ cột |
| 3 | Nguồn UC / BRD có thật | không đạt (có lý do) | DON-FR-051..055, TT-FR-025 chưa có UC, BRD: nguồn ghi CR-019 / CR-017 (Proposed), C5 cảnh báo; không bịa ID UC. Hết khi CR được áp |
| 4 | Bảng phủ UC Must | đạt | C4 = 0 |
| 5 | Chi tiết FR Must | đạt | 146 / 146 |
| 6 | Từ mơ hồ | đạt | grep 0 |
| 8 | BR, SCR có thật | đạt | B2 = 0 |
| 9 | NFR bảo mật, hiệu năng | đạt | |
| 10 | TBD có câu hỏi | đạt | TBD cũ (câu 2, 10, 12) đã gỡ theo trả lời; cái mới là đề xuất, có câu 14-17 |
| 11 | ID không trùng, không nhảy | đạt | DON-FR-043 giữ dòng [HUỶ] |
| 14 | Nợ tài liệu | đạt | như 0.1 |

## Áp CR-013 … CR-023 (2026-12-07) — DOC-03 1.6, DOC-04 0.7, DOC-05 0.7, DOC-06 0.4, DOC-18 0.4

| # | Kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Bảng đầu đúng phiên bản, ngày | đạt | DOC-03 1.6, DOC-04/05 0.7, DOC-06 0.4, DOC-18 0.4, cùng 2026-12-07 |
| 2 | ID mới đúng dạng, không trùng, không dùng lại | đạt | DON-BRD-006, TT-BRD-005, DON-BR-009, TT-BR-006, DON-UC-006, TT-UC-004, TT-UC-005 |
| 3 | BR mới đăng ký ở DOC-03 mục 7 | đạt | DON-BR-009, TT-BR-006 (B4 chỉ còn DON-BR-004, có từ trước) |
| 4 | UC Must mới viết đầy đủ | đạt | 3 UC có kích hoạt, điều kiện trước / sau, luồng chính, AF, EF |
| 5 | FR có nguồn UC / BRD thật | đạt | truy-vet C5 = 0; DON-FR-056..059 nguồn CR-024 (Proposed) |
| 6 | Bảng phủ UC Must | đạt | C4 = 0; 20 UC Must |
| 7 | Dẫn chiếu có thật, không trỏ ID huỷ | đạt | B2 = 0, B5 = 0 |
| 8 | Phiên bản "Dựa trên" đúng | đạt (phần được sửa) | F1 còn 2 ở DOC-19 (người giao việc sửa) |
| 9 | Từ mơ hồ, TBD không câu hỏi | đạt | E1 = 0, E4 = 0 |
| 10 | Duyệt: chỉ ghi ok theo lời chủ quán | đạt | CR-013..023, câu 1, 12, mục mới / sửa theo CR; Duyệt khác giữ nguyên |
| 11 | Kiểu xuống dòng giữ nguyên | đạt | cả 6 file LF |
| 12 | Lưu bản trước | đạt | `truoc-ap-cr013-023/` |
