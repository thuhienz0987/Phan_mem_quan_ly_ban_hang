# DOC-18 — Sổ yêu cầu thay đổi: Phần mềm quản lý bán hàng quán HIÊN

| Phiên bản | Ngày       | Trạng thái | Việc  | Chế độ |
| --------- | ---------- | ---------- | ----- | ------ |
| 0.6       | 2026-12-07 | Draft      | BA-06 | mvp    |

> Nguyên tắc: `quy-tac/BA/DOC-18-change-request.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.

## 1. Tổng quan

**Baseline hiện tại**

| Tài liệu   | Phiên bản baseline | Ngày       |
| ---------- | ------------------ | ---------- |
| DOC-03 BRD | 1.0                | 2026-12-03 |

**Người duyệt CR**: Chủ quán (mvp không có DOC-02 nên chưa có mã SH).

CR-001 đã áp vào DOC-03 1.1 (2026-12-04); CR-002 đến CR-006 Approved (2026-12-04, Chủ quán), đã áp vào DOC-03 1.2 (Draft, BA-08), chưa Implemented (chưa có ca kiểm thử).
Thêm ngày 2026-12-04: CR-007, CR-008 (BA-09), Approved 2026-12-04, đã áp vào DOC-03 1.3 (BA-08), chưa Implemented.
Thêm ngày 2026-12-05: CR-013 đến CR-023 (BA-06), Proposed, lập theo trả lời của chủ quán cho DOC-06 mục 7 (13 câu). Tách mỗi thay đổi một CR theo quy tắc của DOC-18. DOC-06 0.2 đã viết theo các trả lời; DOC-03/04/05/19 chưa sửa.
Ngày 2026-12-07: chủ quán duyệt CR-013 đến CR-023 trong chat ("Duyệt tất cả"), Approved; đã áp vào DOC-03 1.6, DOC-04 0.7, DOC-05 0.7, DOC-06 0.4 (BA-06); DOC-19 chưa vẽ lại; chưa Implemented.
Ngày 2026-12-07: chủ quán duyệt CR-024 và CR-025 trong chat ("duyệt cr24 và cr25"), Approved; đã áp vào DOC-03 1.7, DOC-04 0.8, DOC-05 0.8, DOC-06 0.5 (BA-06); DOC-19 0.9 đã vẽ (BA-05); chưa Implemented. Mục `ok` bị đổi chuyển `hỏi lại`: DON-BRD-003, DON-UC-001, DON-UC-003, DON-FR-040 (chi tiết: `bang-chung/BA-06/09-ap-cr024-025.md`).
Ngày 2026-12-07 (sau đó): chủ quán duyệt trong chat ("Đã duyệt" tất cả): các mục `hỏi lại` do CR-024/025 (DON-BRD-003, DON-UC-001, DON-UC-003, DON-FR-001, 040, 041, 042), mục mới (DON-BRD-007, DON-BR-010, DON-UC-007, DON-FR-056 … 070), DOC-04 câu 45, DOC-05 câu 34–37 và DOC-19 0.9 → `ok`.
Ngày 2026-12-07: thêm CR-026 (Proposed, chưa áp) theo yêu cầu mới của chủ quán: tiền vốn chỉ quản trị xem; nhân viên đối soát, chốt ca theo số lượng.
Ngày 2026-12-07 (sau đó): chủ quán trả lời 9 câu của CR-026 trong chat; ghi vào CR-026 mục 3 (dòng "Đã chốt", "Tác động đợt 1"); câu 7 đưa trừ kho, nhập hàng, đối soát số lượng vào đợt 1. CR-026 vẫn Proposed, chưa áp; còn câu A … G. Cùng ngày chủ quán chốt lại DOC-05 câu 37 (mọi nhân viên mở lại nhóm về nhầm, không cần quyền): đã sửa DOC-05 0.9, DOC-06 0.6, DOC-19 0.10; không cần CR vì câu 37 là câu hỏi mở đã `ok` và chủ quán tự quyết (`bang-chung/BA-06/11-cau37-va-cr026.md`).
Ngày 2026-12-07 (sau đó nữa): chủ quán trả lời 7 câu A–G của CR-026; ghi vào CR-026 (dòng "Đã chốt", "ID phải đổi", "Mục ok bị ảnh hưởng", rủi ro, công). CR-026 vẫn Proposed, chưa áp; D1, D2, H đã chốt; chờ chủ quán duyệt CR-026.
Ngày 2026-12-07 (sau cùng): chủ quán duyệt CR-026 trong chat ("Duyệt, áp luôn") → Approved; đã áp vào DOC-03 1.8, DOC-04 0.9, DOC-05 0.10, DOC-06 0.7; DOC-19 0.11 đã vẽ (`bang-chung/BA-05/v11.py`); chưa Implemented. Chi tiết: `bang-chung/BA-06/12-ap-cr026.md`.
Ngày 2026-12-08: ghi trả lời của chủ quán (chat 2026-12-07) cho 5 câu còn mở sau khi áp CR-026 (DOC-04 câu 46–48, DOC-06 câu 19, 20) và áp hệ quả vào DOC-04 0.10, DOC-05 0.11, DOC-06 0.8, DOC-19 0.12, trong phạm vi CR-026 (không lập CR mới: các mục đổi là mục mới của CR-026 chưa duyệt hoặc đã `hỏi lại`, chưa baseline). Câu 46c: chủ quán không chấp nhận đề xuất, còn món Chờ pha thì chặn đếm và chốt ca. Chi tiết: `bang-chung/BA-06/13-tra-loi-cau-mo.md`.
Ngày 2026-12-08 (sau duyệt DOC-07): chủ quán quyết sửa trong chat ("quyết sửa doc 6 và 19") để DOC-06, DOC-19 khớp DOC-07 đã duyệt: DOC-06 0.9, DOC-19 0.13. DON-SCR-001 nay đúng CR-013 (mọi người báo hết, mở bán lại cần quyền). Không lập CR mới: chưa baseline DOC-06/19, chữ chỉ khớp tài liệu đã duyệt. Chi tiết: `bang-chung/BA-06/18-sua-doc06-doc19.md`.

## 2. Nhật ký CR

Trạng thái: Proposed · Approved · Rejected · Deferred · Implemented.
Loại: Thêm · Sửa · Bỏ · Biên tập · Lớn.

| ID     | Ngày       | Tiêu đề                                                                 | Loại | Người yêu cầu (SH) | Trạng thái | Người quyết | Ngày quyết | Trace (ID bị ảnh hưởng)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Duyệt |
| ------ | ---------- | ----------------------------------------------------------------------- | ---- | ------------------ | ---------- | ----------- | ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----- |
| CR-001 | 2026-12-03 | Đăng ký các BR mới của DOC-04 vào DOC-03 mục 7                          | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-03 | KHO-BR-003, KHO-BR-004, KHO-BR-005, KHO-BR-006, KHO-BR-007, KHO-BR-008, KHO-BR-009, KHO-BR-010, KHO-BR-011, KHO-BR-012, KHO-BR-013, KHO-BR-014, KHO-BR-015, MENU-BR-001, MENU-BR-002, MENU-BR-003, MENU-BR-004, MENU-BR-005, MENU-BR-006, DON-BR-003, DON-BR-005, DON-BR-006, DON-BR-007, DON-BR-008, TT-BR-001, TT-BR-002, TT-BR-003, TT-BR-004, CA-BR-001, CA-BR-002, CA-BR-003, CA-BR-004, CA-BR-005, KH-BR-002, KH-BR-003, KH-BR-004                                                                 | ok    |
| CR-002 | 2026-12-03 | Thêm BRD tuỳ chọn gia giảm món                                          | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | MENU-BR-006, MENU-BRD-001, MENU-BRD-002, KHO-BRD-002                                                                                                                                                                                                                                                                                                                                                                                                                                                     | ok    |
| CR-003 | 2026-12-03 | Thêm BRD bán khi thiếu nguyên liệu                                      | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | DON-BR-008, DON-BRD-001, KHO-BRD-002                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | ok    |
| CR-004 | 2026-12-03 | Thêm BRD cấu hình danh sách lý do                                       | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | CA-BR-005, CA-BRD-003, KHO-BRD-004                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | ok    |
| CR-005 | 2026-12-03 | Sửa KHO-BRD-005: đối soát theo khoảng thời gian bất kỳ                  | Sửa  | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | KHO-BRD-005                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | ok    |
| CR-006 | 2026-12-03 | Sửa KHO-BRD-004: món tặng trên bill, ly làm lại ghi riêng               | Sửa  | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | KHO-BRD-004                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | ok    |
| CR-007 | 2026-12-04 | Thêm BRD cấp quyền cho nhân viên và báo hết món; sửa CA-BRD-003         | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | CA-BRD-003, CA-BR-003, CA-BR-006, CA-BR-007, MENU-BR-007, MENU-BRD-001, DON-BRD-001, CA-BRD-001                                                                                                                                                                                                                                                                                                                                                                                                          | ok    |
| CR-008 | 2026-12-04 | Thêm BRD nguyên liệu nhân viên tự kiểm soát                             | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | KHO-BRD-002, KHO-BRD-005, MENU-BRD-003, KHO-BR-016, KHO-BR-017, KHO-BR-018                                                                                                                                                                                                                                                                                                                                                                                                                               | ok    |
| CR-009 | 2026-12-04 | Thêm ràng buộc: giao diện co giãn theo mọi cỡ màn hình                  | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | C-007                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | ok    |
| CR-010 | 2026-12-04 | Thêm yêu cầu ảnh món, lưu dưới 1 MB                                     | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | MENU-BRD-001                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | ok    |
| CR-011 | 2026-12-04 | Đăng nhập bằng tài khoản và mật khẩu thay mã PIN                        | Sửa  | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | CA-BR-002, CA-BR-007, CA-UC-001, CA-UC-002, CA-UC-003, TT-UC-001                                                                                                                                                                                                                                                                                                                                                                                                                                         | ok    |
| CR-012 | 2026-12-04 | Bổ sung theo trả lời DOC-19 câu 5–8 (tài khoản, ngưỡng chi, ảnh món)    | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | CA-BR-008, MENU-BR-008, MENU-BRD-007, CA-UC-001, CA-UC-003, TT-UC-001, MENU-UC-001                                                                                                                                                                                                                                                                                                                                                                                                                       | ok    |
| CR-013 | 2026-12-05 | Mọi nhân viên báo hết; mở bán lại phải được chủ quán cấp quyền          | Sửa  | Chủ quán           | Approved   | Chủ quán    | 2026-12-07 | MENU-BR-007, CA-BR-003, CA-BRD-005, MENU-UC-005, MENU-SCR-003, CA-SCR-003, MENU-FR-015, MENU-FR-018, CA-FR-031, CA-FR-033                                                                                                                                                                                                                                                                                                                                                                                | ok    |
| CR-014 | 2026-12-05 | Báo cuối ngày và đối soát: chỉ nhắc khi chốt ca, không mốc ngày cố định | Sửa  | Chủ quán           | Approved   | Chủ quán    | 2026-12-07 | KHO-BRD-005, KHO-BRD-008, KHO-BR-012, KHO-BR-017, KHO-UC-004, KHO-UC-009, TT-UC-002, KHO-SCR-005, TT-SCR-002, KHO-FR-026, KHO-FR-032, KHO-FR-039                                                                                                                                                                                                                                                                                                                                                         | ok    |
| CR-015 | 2026-12-05 | Làm lại ly: lý do luôn bắt buộc                                         | Sửa  | Chủ quán           | Approved   | Chủ quán    | 2026-12-07 | CA-BR-005, DON-BR-007, DON-UC-002, CA-UC-005, CA-SCR-005, CA-FR-028, DON-FR-033                                                                                                                                                                                                                                                                                                                                                                                                                          | ok    |
| CR-016 | 2026-12-05 | Ghi công thức tạm cho dòng món thiếu công thức                          | Sửa  | Chủ quán           | Approved   | Chủ quán    | 2026-12-07 | MENU-BR-002, KHO-BR-008, DON-UC-002, DON-SCR-003, DON-FR-039                                                                                                                                                                                                                                                                                                                                                                                                                                             | ok    |
| CR-017 | 2026-12-05 | Thêm báo cáo ngày gộp các báo cáo ca                                    | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-07 | TT-BRD-004, KHO-BRD-005, TT-BR-004, TT-UC-002, TT-SCR-002, TT-FR-025, TT-BRD-005, TT-BR-006, TT-UC-004                                                                                                                                                                                                                                                                                                                                                                                                   | ok    |
| CR-018 | 2026-12-05 | Quản trị khai tối đa 3 tài khoản nhận chuyển khoản                      | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-07 | TT-BRD-002, TT-BR-002, CA-BR-007, DON-UC-001, CA-SCR-002, DON-SCR-002, TT-FR-021, DON-FR-009, TT-UC-005                                                                                                                                                                                                                                                                                                                                                                                                  | ok    |
| CR-019 | 2026-12-05 | In hoá đơn và phiếu pha theo mẫu; quản trị sửa nội dung mẫu             | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-07 | C-001, C-007, DON-BRD-001, DON-BRD-002, CA-BR-007, DON-UC-001, DON-UC-002, DON-SCR-002, DON-SCR-003, CA-SCR-002, DON-FR-051, DON-FR-052, DON-FR-053, DON-FR-054, DON-FR-055, DON-BRD-006, DON-BR-009, DON-UC-006                                                                                                                                                                                                                                                                                         | ok    |
| CR-020 | 2026-12-05 | Bỏ nhắc bàn có khách quá lâu                                            | Bỏ   | Chủ quán           | Approved   | Chủ quán    | 2026-12-07 | DON-UC-003, DON-BRD-003                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | ok    |
| CR-021 | 2026-12-05 | Gợi ý mua: món sắp hết nguyên liệu, số cần mua theo số ly dự kiến       | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-07 | KHO-BRD-006, KHO-BR-013, KHO-UC-005, KHO-FR-045, KHO-FR-052, KHO-FR-053                                                                                                                                                                                                                                                                                                                                                                                                                                  | ok    |
| CR-022 | 2026-12-05 | Dấu topping khi khai báo nguyên liệu                                    | Sửa  | Chủ quán           | Approved   | Chủ quán    | 2026-12-07 | DON-BR-008, KHO-BR-003, MENU-UC-002, DON-UC-001, DON-UC-002, MENU-SCR-002, MENU-FR-012, DON-FR-023                                                                                                                                                                                                                                                                                                                                                                                                       | ok    |
| CR-023 | 2026-12-05 | Hạn điểm 3 tháng từ lần tích gần nhất; phần thưởng là món tự chọn       | Sửa  | Chủ quán           | Approved   | Chủ quán    | 2026-12-07 | KH-BRD-002, KH-BR-003, KH-UC-002, KH-UC-003, KH-FR-005, KH-FR-007, KH-FR-008                                                                                                                                                                                                                                                                                                                                                                                                                             | ok    |
| CR-024 | 2026-12-05 | Nhiều nhóm ngồi chung bàn; nhóm đông ghép bàn                           | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-07 | DON-BRD-003, DON-UC-001, DON-UC-003, DON-SCR-001, DON-FR-001, DON-FR-041, DON-FR-042, DON-FR-056, DON-FR-057, DON-FR-058, DON-FR-059                                                                                                                                                                                                                                                                                                                                                                     | ok    |
| CR-025 | 2026-12-07 | Xem bàn nào có khách và tổng quan tình hình quán trên một màn           | Sửa  | Chủ quán           | Approved   | Chủ quán    | 2026-12-07 | DON-BRD-003, DON-UC-003, DON-FR-040, DON-FR-041, DON-FR-042, DON-SCR-001, DON-SCR-006                                                                                                                                                                                                                                                                                                                                                                                                                    | ok    |
| CR-026 | 2026-12-07 | Tiền vốn chỉ quản trị xem; nhân viên đối soát theo số lượng | Sửa | Chủ quán | Approved | Chủ quán | 2026-12-07 | CA-BRD-003, MENU-BRD-003, KHO-BRD-004, KHO-BRD-001, KHO-BRD-002, KHO-BRD-005, KHO-BRD-008, CA-BR-003, CA-BR-006, MENU-BR-004, DON-BR-006, KHO-BR-008, ACT-001, ACT-002, MENU-UC-003, KHO-UC-001, KHO-UC-003, KHO-UC-004, KHO-UC-008, KHO-UC-009, DON-UC-002, CA-UC-006, TT-UC-002, TT-UC-004, MENU-FR-019, MENU-FR-020, MENU-FR-021, KHO-FR-006, KHO-FR-007, KHO-FR-015, KHO-FR-050, CA-FR-031, CA-FR-033, TT-FR-016, TT-FR-018, TT-FR-025, CA-SCR-003, KHO-SCR-001, KHO-SCR-003, TT-SCR-002, TT-SCR-003, KHO-BRD-009, CA-BR-010, KHO-BR-019, CA-BR-005, TT-BR-006, MENU-BR-006, DON-BR-007, DON-BR-008, TT-FR-007, TT-FR-026, TT-FR-027, TT-FR-028, TT-FR-029, TT-FR-030, CA-FR-036, KHO-FR-054, KHO-FR-055, KHO-FR-056, KHO-FR-057 | ok |

## 3. Chi tiết CR

### CR-001 — Đăng ký các BR mới của DOC-04 vào DOC-03 mục 7

**Mô tả**

| Trường   | Nội dung                                                                                                             |
| -------- | -------------------------------------------------------------------------------------------------------------------- |
| Đổi gì   | Thêm 36 dòng vào DOC-03 mục 7 (ID, tên, nguồn, Trace lấy theo DOC-04 mục 2). Không đăng ký dòng đã huỷ trong DOC-04. |
| Lý do    | DOC-03 đã baseline; BR mới chưa đăng ký bị script báo lỗi B4 và DOC-04 chưa được `ok`.                               |
| Loại     | Thêm                                                                                                                 |
| Mức khẩn | Cao                                                                                                                  |

**Ảnh hưởng**

| ID bị ảnh hưởng                                                                                                                                                                                                                                                                                                                                                                                                                          | Tài liệu | Phiên bản hiện tại → mới | Thay đổi cụ thể              |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ------------------------ | ---------------------------- |
| KHO-BR-003, KHO-BR-004, KHO-BR-005, KHO-BR-006, KHO-BR-007, KHO-BR-008, KHO-BR-009, KHO-BR-010, KHO-BR-011, KHO-BR-012, KHO-BR-013, KHO-BR-014, KHO-BR-015, MENU-BR-001, MENU-BR-002, MENU-BR-003, MENU-BR-004, MENU-BR-005, MENU-BR-006, DON-BR-003, DON-BR-005, DON-BR-006, DON-BR-007, DON-BR-008, TT-BR-001, TT-BR-002, TT-BR-003, TT-BR-004, CA-BR-001, CA-BR-002, CA-BR-003, CA-BR-004, CA-BR-005, KH-BR-002, KH-BR-003, KH-BR-004 | DOC-03   | 1.0 → 1.1                | Thêm 36 dòng đăng ký ở mục 7 |

**Phân tích tác động** (chuỗi truy vết: `bang-chung/BA-03/08-anh-huong-0.3.txt`)

| Mặt             | Tác động (có con số)                                                                                                                                     |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Phạm vi         | +36 dòng đăng ký; không thêm BRD                                                                                                                         |
| Thời gian       | +0,25 ngày công sửa tài liệu (ước lượng); chưa có mốc nào để lùi                                                                                         |
| Chi phí         | 0đ tiền ngoài (chủ quán tự làm, C-006)                                                                                                                   |
| NFR / Kiến trúc | Không                                                                                                                                                    |
| Rủi ro          | Chủ quán trả lời "oke" khi DOC-04 mới ở bản 0.1; các quy tắc thêm hoặc đổi nội dung ở 0.2, 0.3 chưa được duyệt từng mục (cột Duyệt của DOC-04 còn trống) |

**Kiểm thử hồi quy phải chạy lại:** chưa có (chưa viết DOC-16).

**Quyết định**

| Trạng thái | Người quyết (SH) | Ngày       | Lý do                                                                                                                         | Ngày xem lại (nếu Deferred) |
| ---------- | ---------------- | ---------- | ----------------------------------------------------------------------------------------------------------------------------- | --------------------------- |
| Approved   | Chủ quán         | 2026-12-03 | Chủ quán trả lời "oke" ở DOC-04 mục 5 câu 17. Nguồn duyệt: người dùng xác nhận trong chat 2026-12-04, gồm cả quy tắc thêm sau |                             |

**Triển khai**

| Việc sinh ra (bảng việc) | Việc `ok` bị trả lại                          | Tài liệu đã cập nhật (phiên bản) | Hồi quy đạt | Ngày Implemented |
| ------------------------ | --------------------------------------------- | -------------------------------- | ----------- | ---------------- |
| BA-08                    | BA-02 (DOC-03 đang ok): cần phiên chính xử lý | DOC-03 1.1 (Draft)               | ☐           |                  |

### CR-002 — Thêm BRD tuỳ chọn gia giảm món

**Mô tả**

| Trường   | Nội dung                                                                                                                                                                                                                                              |
| -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Đổi gì   | Thêm một BRD module MENU (ID cấp khi áp): "Quán cần cho khách chọn gia giảm (đường, đá, topping) theo món; topping thêm thì cộng tiền; kho trừ theo lượng thực". Ưu tiên đề xuất: Must. Tiêu chí: đơn ghi đúng lựa chọn, giá cộng thêm và lượng dùng. |
| Lý do    | Yêu cầu bổ sung YC4 của chủ quán và câu 21; DOC-04 MENU-BR-006 chưa có BRD riêng.                                                                                                                                                                     |
| Loại     | Thêm                                                                                                                                                                                                                                                  |
| Mức khẩn | Trung bình                                                                                                                                                                                                                                            |

**Ảnh hưởng**

| ID bị ảnh hưởng          | Tài liệu | Phiên bản hiện tại → mới | Thay đổi cụ thể                              |
| ------------------------ | -------- | ------------------------ | -------------------------------------------- |
| MENU-BR-006              | DOC-04   | 0.3 → 0.4                | Đổi Trace sang BRD mới                       |
| MENU-UC-002, DON-UC-001  | DOC-05   | 0.3 → 0.4                | Thêm Trace tới BRD mới, thêm dòng ở bảng phủ |
| (BRD mới, cấp ID khi áp) | DOC-03   | 1.0 → 1.1                | Thêm 1 dòng ở mục 6                          |

**Phân tích tác động** (chuỗi truy vết: `bang-chung/BA-03/08-anh-huong-0.3.txt`)

| Mặt             | Tác động (có con số)                                                                            |
| --------------- | ----------------------------------------------------------------------------------------------- |
| Phạm vi         | +1 BRD                                                                                          |
| Thời gian       | +0,25 ngày công sửa tài liệu (ước lượng); công lập trình chưa ước lượng; chưa có mốc nào để lùi |
| Chi phí         | 0đ tiền ngoài (chủ quán tự làm, C-006)                                                          |
| NFR / Kiến trúc | Ảnh hưởng mô hình dữ liệu dòng món (chưa viết)                                                  |
| Rủi ro          | Danh sách nhóm tuỳ chọn và kho đá chưa chốt (DOC-04 câu 28)                                     |

**Kiểm thử hồi quy phải chạy lại:** chưa có (chưa viết DOC-16).

**Quyết định**

| Trạng thái | Người quyết (SH) | Ngày       | Lý do                                     | Ngày xem lại (nếu Deferred) |
| ---------- | ---------------- | ---------- | ----------------------------------------- | --------------------------- |
| Approved   | Chủ quán         | 2026-12-04 | Người dùng xác nhận trong chat 2026-12-04 |                             |

**Triển khai**

| Việc sinh ra (bảng việc) | Việc `ok` bị trả lại | Tài liệu đã cập nhật (phiên bản) | Hồi quy đạt | Ngày Implemented |
| ------------------------ | -------------------- | -------------------------------- | ----------- | ---------------- |
| BA-08                    |                      | DOC-03 1.2 (Draft)               | ☐           |                  |

### CR-003 — Thêm BRD bán khi thiếu nguyên liệu

**Mô tả**

| Trường   | Nội dung                                                                                                                                                                                                                                                                                        |
| -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Đổi gì   | Thêm một BRD module DON (ID cấp khi áp): "Quán cần bán được món khi hết hoặc thiếu nguyên liệu nếu khách đồng ý: mặc định làm thiếu, không tự thay; đổi chỉ khi nhân viên chấp nhận thủ công; giá giữ nguyên". Ưu tiên đề xuất: Must. Tiêu chí: dòng món ghi thay đổi, kho trừ theo lượng thực. |
| Lý do    | YC3 của chủ quán, câu 21 và 22.                                                                                                                                                                                                                                                                 |
| Loại     | Thêm                                                                                                                                                                                                                                                                                            |
| Mức khẩn | Trung bình                                                                                                                                                                                                                                                                                      |

**Ảnh hưởng**

| ID bị ảnh hưởng          | Tài liệu | Phiên bản hiện tại → mới | Thay đổi cụ thể                     |
| ------------------------ | -------- | ------------------------ | ----------------------------------- |
| DON-BR-008               | DOC-04   | 0.3 → 0.4                | Đổi Trace sang BRD mới              |
| DON-UC-001, DON-UC-002   | DOC-05   | 0.3 → 0.4                | Thêm Trace tới BRD mới (AF-7, AF-4) |
| (BRD mới, cấp ID khi áp) | DOC-03   | 1.0 → 1.1                | Thêm 1 dòng ở mục 6                 |

**Phân tích tác động** (chuỗi truy vết: `bang-chung/BA-03/08-anh-huong-0.3.txt`)

| Mặt             | Tác động (có con số)                                                                            |
| --------------- | ----------------------------------------------------------------------------------------------- |
| Phạm vi         | +1 BRD                                                                                          |
| Thời gian       | +0,25 ngày công sửa tài liệu (ước lượng); công lập trình chưa ước lượng; chưa có mốc nào để lùi |
| Chi phí         | 0đ tiền ngoài (chủ quán tự làm, C-006)                                                          |
| NFR / Kiến trúc | Ảnh hưởng mô hình dữ liệu dòng món (chưa viết)                                                  |
| Rủi ro          | Thay nguyên liệu không phải topping chưa chốt (DOC-04 câu 29)                                   |

**Kiểm thử hồi quy phải chạy lại:** chưa có (chưa viết DOC-16).

**Quyết định**

| Trạng thái | Người quyết (SH) | Ngày       | Lý do                                     | Ngày xem lại (nếu Deferred) |
| ---------- | ---------------- | ---------- | ----------------------------------------- | --------------------------- |
| Approved   | Chủ quán         | 2026-12-04 | Người dùng xác nhận trong chat 2026-12-04 |                             |

**Triển khai**

| Việc sinh ra (bảng việc) | Việc `ok` bị trả lại | Tài liệu đã cập nhật (phiên bản) | Hồi quy đạt | Ngày Implemented |
| ------------------------ | -------------------- | -------------------------------- | ----------- | ---------------- |
| BA-08                    |                      | DOC-03 1.2 (Draft)               | ☐           |                  |

### CR-004 — Thêm BRD cấu hình danh sách lý do

**Mô tả**

| Trường   | Nội dung                                                                                                                                                                                                                                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Đổi gì   | Thêm một BRD module CA (ID cấp khi áp): "Quản trị cần tự cấu hình danh sách lý do theo loại thao tác và bật/tắt bắt buộc; lệch quỹ, huỷ đơn hoặc món, dòng điều chỉnh kho, chênh lệch đối soát vượt mức luôn bắt buộc". Ưu tiên đề xuất: Must. Tiêu chí: đổi lý do không cần sửa phần mềm; dòng cũ giữ lý do cũ. |
| Lý do    | YC1 của chủ quán và câu 19.                                                                                                                                                                                                                                                                                      |
| Loại     | Thêm                                                                                                                                                                                                                                                                                                             |
| Mức khẩn | Trung bình                                                                                                                                                                                                                                                                                                       |

**Ảnh hưởng**

| ID bị ảnh hưởng          | Tài liệu | Phiên bản hiện tại → mới | Thay đổi cụ thể        |
| ------------------------ | -------- | ------------------------ | ---------------------- |
| CA-BR-005                | DOC-04   | 0.3 → 0.4                | Đổi Trace sang BRD mới |
| CA-UC-005                | DOC-05   | 0.3 → 0.4                | Thêm Trace tới BRD mới |
| (BRD mới, cấp ID khi áp) | DOC-03   | 1.0 → 1.1                | Thêm 1 dòng ở mục 6    |

**Phân tích tác động** (chuỗi truy vết: `bang-chung/BA-03/08-anh-huong-0.3.txt`)

| Mặt             | Tác động (có con số)                                                                            |
| --------------- | ----------------------------------------------------------------------------------------------- |
| Phạm vi         | +1 BRD                                                                                          |
| Thời gian       | +0,25 ngày công sửa tài liệu (ước lượng); công lập trình chưa ước lượng; chưa có mốc nào để lùi |
| Chi phí         | 0đ tiền ngoài (chủ quán tự làm, C-006)                                                          |
| NFR / Kiến trúc | Không                                                                                           |
| Rủi ro          | Lý do của ly làm lại có khoá hay không chưa chốt (DOC-04 câu 34)                                |

**Kiểm thử hồi quy phải chạy lại:** chưa có (chưa viết DOC-16).

**Quyết định**

| Trạng thái | Người quyết (SH) | Ngày       | Lý do                                     | Ngày xem lại (nếu Deferred) |
| ---------- | ---------------- | ---------- | ----------------------------------------- | --------------------------- |
| Approved   | Chủ quán         | 2026-12-04 | Người dùng xác nhận trong chat 2026-12-04 |                             |

**Triển khai**

| Việc sinh ra (bảng việc) | Việc `ok` bị trả lại | Tài liệu đã cập nhật (phiên bản) | Hồi quy đạt | Ngày Implemented |
| ------------------------ | -------------------- | -------------------------------- | ----------- | ---------------- |
| BA-08                    |                      | DOC-03 1.2 (Draft)               | ☐           |                  |

### CR-005 — Sửa KHO-BRD-005: đối soát theo khoảng thời gian bất kỳ

**Mô tả**

| Trường   | Nội dung                                                                                                                                                                                                                                                                                         |
| -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Đổi gì   | KHO-BRD-005 từ "đối soát tồn thực với tồn tính mỗi ngày" thành "Quản trị cần đối soát tồn thực với tồn tính cho khoảng thời gian bất kỳ; cuối ngày được nhắc đối soát để có báo cáo ngày". Tiêu chí: biết đối soát từ lúc nào đến lúc nào; chênh lệch có dòng điều chỉnh, vượt mức thì có lý do. |
| Lý do    | Chủ quán trả lời DOC-04 câu 6.                                                                                                                                                                                                                                                                   |
| Loại     | Sửa                                                                                                                                                                                                                                                                                              |
| Mức khẩn | Trung bình                                                                                                                                                                                                                                                                                       |

**Ảnh hưởng**

| ID bị ảnh hưởng                                                                    | Tài liệu       | Phiên bản hiện tại → mới | Thay đổi cụ thể                                     |
| ---------------------------------------------------------------------------------- | -------------- | ------------------------ | --------------------------------------------------- |
| KHO-BRD-005                                                                        | DOC-03         | 1.0 → 1.1                | Đổi nội dung và tiêu chí                            |
| KHO-BR-001, KHO-BR-002, KHO-BR-011, KHO-BR-012, KHO-BR-015, KHO-UC-004, KHO-UC-008 | DOC-04, DOC-05 | 0.3 (soát)               | Trỏ trực tiếp: đã viết theo hướng mới, chỉ cần soát |

**Phân tích tác động** (chuỗi truy vết: `bang-chung/BA-03/08-anh-huong-0.3.txt`)

| Mặt             | Tác động (có con số)                                            |
| --------------- | --------------------------------------------------------------- |
| Phạm vi         | 1 BRD đổi; 7 ID trỏ trực tiếp, 42 ID theo mọi tầng truy vết     |
| Thời gian       | +0,25 ngày công sửa và soát (ước lượng); chưa có mốc nào để lùi |
| Chi phí         | 0đ tiền ngoài (chủ quán tự làm, C-006)                          |
| NFR / Kiến trúc | Không                                                           |
| Rủi ro          | Không đối soát lâu ngày thì khó truy nguyên nhân lệch           |

**Kiểm thử hồi quy phải chạy lại:** chưa có (chưa viết DOC-16).

**Quyết định**

| Trạng thái | Người quyết (SH) | Ngày       | Lý do                                     | Ngày xem lại (nếu Deferred) |
| ---------- | ---------------- | ---------- | ----------------------------------------- | --------------------------- |
| Approved   | Chủ quán         | 2026-12-04 | Người dùng xác nhận trong chat 2026-12-04 |                             |

**Triển khai**

| Việc sinh ra (bảng việc) | Việc `ok` bị trả lại | Tài liệu đã cập nhật (phiên bản) | Hồi quy đạt | Ngày Implemented |
| ------------------------ | -------------------- | -------------------------------- | ----------- | ---------------- |
| BA-08                    |                      | DOC-03 1.2 (Draft)               | ☐           |                  |

### CR-006 — Sửa KHO-BRD-004: món tặng trên bill, ly làm lại ghi riêng

**Mô tả**

| Trường   | Nội dung                                                                                                                                                                                                                                                                                                                                                                                     |
| -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Đổi gì   | KHO-BRD-004 thành "Nhân viên cần ghi hao hụt, đổ vỡ, ly làm lại và món tặng kèm lý do hoặc loại tặng: món tặng nằm trên bill với giá bán 0đ; ly làm đổ, bù, pha sai ghi riêng, gắn đơn gốc, không ra bill cho khách; cả hai trừ kho và tính tiền nguyên liệu". Tiêu chí: không có khoản trừ thiếu lý do hoặc loại tặng (trừ loại quản trị đã tắt bắt buộc); ly làm lại truy được về đơn gốc. |
| Lý do    | Chủ quán trả lời DOC-04 câu 23 và 24.                                                                                                                                                                                                                                                                                                                                                        |
| Loại     | Sửa                                                                                                                                                                                                                                                                                                                                                                                          |
| Mức khẩn | Cao                                                                                                                                                                                                                                                                                                                                                                                          |

**Ảnh hưởng**

| ID bị ảnh hưởng                                                                                                                  | Tài liệu       | Phiên bản hiện tại → mới | Thay đổi cụ thể                                              |
| -------------------------------------------------------------------------------------------------------------------------------- | -------------- | ------------------------ | ------------------------------------------------------------ |
| KHO-BRD-004                                                                                                                      | DOC-03         | 1.0 → 1.1                | Đổi nội dung và tiêu chí                                     |
| CA-BR-005, DON-BR-006, DON-BR-007, KHO-BR-007, KHO-BR-008, KHO-BR-010, CA-UC-005, DON-UC-001, DON-UC-002, KHO-UC-003, KHO-UC-007 | DOC-04, DOC-05 | 0.3 (soát)               | Trỏ trực tiếp: đã sửa ở DOC-04, DOC-05 bản 0.3, chỉ cần soát |

**Phân tích tác động** (chuỗi truy vết: `bang-chung/BA-03/08-anh-huong-0.3.txt`)

| Mặt             | Tác động (có con số)                                                                |
| --------------- | ----------------------------------------------------------------------------------- |
| Phạm vi         | 1 BRD đổi; 11 ID trỏ trực tiếp, 44 ID theo mọi tầng truy vết                        |
| Thời gian       | +0,25 ngày công sửa và soát (ước lượng); chưa có mốc nào để lùi                     |
| Chi phí         | 0đ tiền ngoài (chủ quán tự làm, C-006)                                              |
| NFR / Kiến trúc | Thêm bản ghi làm lại trong mô hình dữ liệu (chưa viết)                              |
| Rủi ro          | Tiêu chí cũ "không thiếu lý do" mâu thuẫn với việc quản trị được tắt bắt buộc lý do |

**Kiểm thử hồi quy phải chạy lại:** chưa có (chưa viết DOC-16).

**Quyết định**

| Trạng thái | Người quyết (SH) | Ngày       | Lý do                                     | Ngày xem lại (nếu Deferred) |
| ---------- | ---------------- | ---------- | ----------------------------------------- | --------------------------- |
| Approved   | Chủ quán         | 2026-12-04 | Người dùng xác nhận trong chat 2026-12-04 |                             |

**Triển khai**

| Việc sinh ra (bảng việc) | Việc `ok` bị trả lại | Tài liệu đã cập nhật (phiên bản) | Hồi quy đạt | Ngày Implemented |
| ------------------------ | -------------------- | -------------------------------- | ----------- | ---------------- |
| BA-08                    |                      | DOC-03 1.2 (Draft)               | ☐           |                  |

### CR-007 — Thêm BRD cấp quyền cho nhân viên và báo hết món; sửa CA-BRD-003

**Mô tả**

| Trường   | Nội dung                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Đổi gì   | (1) Thêm một BRD module CA (ID cấp khi áp): "Quản trị cần cấp và thu hồi từng quyền cho từng nhân viên để họ làm việc của quản trị; mọi thao tác vẫn ghi người và giờ". Ưu tiên đề xuất: Must. Tiêu chí: nhân viên chỉ làm được việc đang được cấp. (2) Thêm một BRD module MENU (ID cấp khi áp): "Quán cần báo hết món, hết nguyên liệu và mở bán lại". Ưu tiên đề xuất: Must. Tiêu chí: món báo hết không vào đơn mới. (3) Sửa CA-BRD-003 thành "Quản trị cần toàn quyền xem và quản lý mọi dữ liệu và quyết định nhân viên được làm việc nào"; tiêu chí "Nhân viên không làm được việc của quản trị khi chưa được cấp quyền". (4) Ở mục 7: đổi tên CA-BR-003 theo DOC-04; đăng ký CA-BR-006, CA-BR-007, MENU-BR-007. |
| Lý do    | Chủ quán nhắn trong chat 2026-12-04.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Loại     | Thêm                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Mức khẩn | Cao                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

**Ảnh hưởng**

| ID bị ảnh hưởng                                                      | Tài liệu       | Phiên bản hiện tại → mới | Thay đổi cụ thể                            |
| -------------------------------------------------------------------- | -------------- | ------------------------ | ------------------------------------------ |
| CA-BRD-003                                                           | DOC-03         | 1.1 → 1.2                | Đổi nội dung và tiêu chí                   |
| (2 BRD mới, cấp ID khi áp)                                           | DOC-03         | 1.1 → 1.2                | Thêm 2 dòng ở mục 6                        |
| CA-BR-003, CA-BR-006, CA-BR-007, MENU-BR-007                         | DOC-03         | 1.1 → 1.2                | Đổi tên 1 dòng, thêm 3 dòng ở mục 7        |
| CA-BR-003, CA-BR-006, CA-BR-007, MENU-BR-007, CA-UC-006, MENU-UC-005 | DOC-04, DOC-05 | 0.4                      | Đã soạn; khi áp thì thêm Trace tới BRD mới |

**Phân tích tác động** (chuỗi truy vết: `bang-chung/BA-09/anh-huong.txt`)

| Mặt             | Tác động (có con số)                                                                                          |
| --------------- | ------------------------------------------------------------------------------------------------------------- |
| Phạm vi         | +2 BRD, 1 BRD đổi, +3 BR, +2 UC                                                                               |
| Thời gian       | +0,5 ngày công sửa và soát tài liệu (ước lượng); công lập trình chưa ước lượng; chưa có mốc nào để lùi        |
| Chi phí         | 0đ tiền ngoài (chủ quán tự làm, C-006)                                                                        |
| NFR / Kiến trúc | Phân quyền theo từng quyền, từng người; nhật ký ghi thêm quyền đã dùng (chưa viết)                            |
| Rủi ro          | Nhân viên được cấp nhiều quyền thì giảm tác dụng kiểm soát; danh sách không cấp chưa chốt (DOC-04 câu 35, 36) |

**Kiểm thử hồi quy phải chạy lại:** chưa có (chưa viết DOC-16).

**Quyết định**

| Trạng thái | Người quyết (SH) | Ngày | Lý do | Ngày xem lại (nếu Deferred) |
| ---------- | ---------------- | ---- | ----- | --------------------------- |
| Approved   | Chủ quán         | 2026-12-04 | Chủ quán duyệt trong chat |                   |

**Triển khai**

| Việc sinh ra (bảng việc) | Việc `ok` bị trả lại | Tài liệu đã cập nhật (phiên bản)                               | Hồi quy đạt | Ngày Implemented |
| ------------------------ | -------------------- | -------------------------------------------------------------- | ----------- | ---------------- |
| BA-08 |                      | DOC-03 1.3 (CA-BRD-003, 005, MENU-BRD-006, KHO-BRD-008, mục 7); Trace ở DOC-04, DOC-05 | ☐           |                  |

### CR-008 — Thêm BRD nguyên liệu nhân viên tự kiểm soát

**Mô tả**

| Trường   | Nội dung                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Đổi gì   | (1) Thêm một BRD module KHO (ID cấp khi áp): "Quán cần theo dõi nguyên liệu không đo được theo ly (ví dụ đá mua theo bao) bằng báo cáo cuối ngày của nhân viên: còn, đã hết, đã dùng". Ưu tiên đề xuất: Must. Tiêu chí: mỗi ngày có số còn và đã dùng theo đơn vị mua; số không khớp thì thấy chênh. (2) Thêm ngoại lệ "trừ nguyên liệu nhân viên tự kiểm soát" vào KHO-BRD-002, KHO-BRD-005, MENU-BRD-003 (KHO-BRD-005 áp sau CR-005). (3) Đăng ký KHO-BR-016, KHO-BR-017, KHO-BR-018 ở mục 7. |
| Lý do    | Chủ quán nhắn trong chat 2026-12-04; trả lời một phần DOC-04 câu 28.                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Loại     | Thêm                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Mức khẩn | Cao                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

**Ảnh hưởng**

| ID bị ảnh hưởng                                                                                             | Tài liệu       | Phiên bản hiện tại → mới | Thay đổi cụ thể                            |
| ----------------------------------------------------------------------------------------------------------- | -------------- | ------------------------ | ------------------------------------------ |
| KHO-BRD-002, KHO-BRD-005, MENU-BRD-003                                                                      | DOC-03         | 1.1 → 1.2                | Thêm ngoại lệ                              |
| (BRD mới, cấp ID khi áp)                                                                                    | DOC-03         | 1.1 → 1.2                | Thêm 1 dòng ở mục 6                        |
| KHO-BR-016, KHO-BR-017, KHO-BR-018                                                                          | DOC-03         | 1.1 → 1.2                | Thêm 3 dòng ở mục 7                        |
| KHO-BR-002, KHO-BR-006, KHO-BR-007, KHO-BR-011, KHO-BR-015, MENU-BR-004, KHO-UC-004, KHO-UC-008, KHO-UC-009 | DOC-04, DOC-05 | 0.4                      | Đã soạn; khi áp thì thêm Trace tới BRD mới |

**Phân tích tác động** (chuỗi truy vết: `bang-chung/BA-09/anh-huong.txt`)

| Mặt             | Tác động (có con số)                                                                                          |
| --------------- | ------------------------------------------------------------------------------------------------------------- |
| Phạm vi         | +1 BRD, 3 BRD đổi, +3 BR, +1 UC                                                                               |
| Thời gian       | +0,5 ngày công sửa và soát tài liệu (ước lượng); công lập trình chưa ước lượng; chưa có mốc nào để lùi        |
| Chi phí         | 0đ tiền ngoài (chủ quán tự làm, C-006)                                                                        |
| NFR / Kiến trúc | Thêm bản ghi báo cuối ngày và cách kiểm soát của nguyên liệu (chưa viết)                                      |
| Rủi ro          | Phụ thuộc số nhân viên báo, thất thoát loại này khó phát hiện; giá vốn món thiếu phần này (DOC-04 câu 40, 43) |

**Kiểm thử hồi quy phải chạy lại:** chưa có (chưa viết DOC-16).

**Quyết định**

| Trạng thái | Người quyết (SH) | Ngày | Lý do | Ngày xem lại (nếu Deferred) |
| ---------- | ---------------- | ---- | ----- | --------------------------- |
| Approved   | Chủ quán         | 2026-12-04 | Chủ quán duyệt trong chat |                   |

**Triển khai**

| Việc sinh ra (bảng việc) | Việc `ok` bị trả lại | Tài liệu đã cập nhật (phiên bản)                               | Hồi quy đạt | Ngày Implemented |
| ------------------------ | -------------------- | -------------------------------------------------------------- | ----------- | ---------------- |
| BA-08 |                      | DOC-03 1.3 (CA-BRD-003, 005, MENU-BRD-006, KHO-BRD-008, mục 7); Trace ở DOC-04, DOC-05 | ☐           |                  |

### CR-009 — Thêm ràng buộc giao diện co giãn theo mọi cỡ màn hình

| Trường | Nội dung |
|---|---|
| Đổi gì | Thêm một ràng buộc ở DOC-03 mục 8 (ID cấp khi áp): giao diện dùng được trên mọi cỡ màn hình. Khoảng thử đề xuất: rộng 320 px đến 1920 px |
| Lý do | Chủ quán yêu cầu trong chat 2026-12-04 |
| Ảnh hưởng | DOC-03 mục 8 (1.3 → 1.4); C-007 giữ nguyên; DOC-19 0.2 đã vẽ theo; DOC-06 và kiểm thử chưa viết |
| Công, chi phí | Thêm công thử giao diện ở nhiều cỡ (chưa ước lượng); 0đ tiền ngoài |
| Trạng thái | Approved (Chủ quán, 2026-12-04, trong chat); đã áp: DOC-03 1.4 (C-008); chưa Implemented |

### CR-010 — Thêm yêu cầu ảnh món, lưu dưới 1 MB

| Trường | Nội dung |
|---|---|
| Đổi gì | Thêm một BRD module MENU (ID cấp khi áp): món có ảnh do người có quyền tải lên; file lưu nhỏ hơn 1 MB (đề xuất: ảnh lớn hơn tự thu nhỏ) |
| Lý do | Chủ quán yêu cầu trong chat 2026-12-04 |
| Ảnh hưởng | DOC-03 mục 6; DOC-04, DOC-05 (MENU-UC-001) cần thêm quy tắc và bước; DOC-19 0.3 đã vẽ; DOC-06 chưa viết |
| Công, chi phí | Thêm lưu trữ và thu nhỏ ảnh (chưa ước lượng); 0đ tiền ngoài |
| Trạng thái | Approved (Chủ quán, 2026-12-04, trong chat); đã áp: DOC-03 1.4 (MENU-BRD-007, MENU-BR-008); DOC-04, DOC-05 0.5; chưa Implemented |

### CR-011 — Đăng nhập bằng tài khoản và mật khẩu thay mã PIN

| Trường | Nội dung |
|---|---|
| Đổi gì | Quản trị tạo tài khoản nhân viên. Đăng nhập bằng tên tài khoản và mật khẩu, bỏ mã PIN. Tên tài khoản mặc định viết hoa, từ 4 đến 20 ký tự (gồm mốc). Mật khẩu từ 6 ký tự (gồm mốc). Thêm quy tắc mới ở DOC-04 và DOC-03 mục 7 (ID cấp khi áp) |
| Lý do | Chủ quán yêu cầu trong chat 2026-12-04 |
| Ảnh hưởng | CA-BR-002, CA-BR-007, CA-UC-001, 002, 003, TT-UC-001 (đã đánh hỏi lại); DOC-19 CA-SCR-001, 002, TT-SCR-001 đã vẽ theo. Chuỗi gián tiếp: bang-chung/BA-05/anh-huong-cr011.txt |
| Công, chi phí | Sửa tài liệu khoảng 0,5 ngày (ước lượng); lập trình chưa ước lượng; 0đ tiền ngoài |
| Rủi ro | Gõ mật khẩu chậm hơn PIN khi đổi người ở quầy (C-003) |
| Trạng thái | Approved (Chủ quán, 2026-12-04, trong chat); đã áp: DOC-03 1.4 (CA-BR-008); DOC-04, DOC-05 0.5; chưa Implemented |

### CR-012 — Bổ sung theo trả lời DOC-19 câu 5–8

| Trường | Nội dung |
|---|---|
| Đổi gì | (a) Tên tài khoản chỉ gồm chữ không dấu và số, không khoảng trắng; mật khẩu tối đa 50 ký tự (gồm mốc); sai 5 lần thì khoá; ô mật khẩu có nút con mắt để xem hoặc ẩn. (b) Nhân viên tự đổi được mật khẩu, không bắt đổi ở lần đăng nhập đầu. (c) Chủ quán cấu hình ngưỡng nhân viên được tự chi, mặc định 10.000.000đ. (d) Mỗi món tối đa 4 ảnh, ảnh lớn tự thu nhỏ, mỗi ảnh dưới 1 MB |
| Lý do | Chủ quán trả lời DOC-19 mục 7, câu 5–8 (2026-12-04) |
| Ảnh hưởng | CA-BR-008, MENU-BR-008, MENU-BRD-007, CA-UC-001, CA-UC-003, TT-UC-001, MENU-UC-001 (đang ok, sửa khi áp); cần thêm quy tắc và bước cho đổi mật khẩu, cấu hình ngưỡng chi; DOC-19 vẽ thêm đổi mật khẩu, cấu hình ngưỡng, nút con mắt, 4 ảnh |
| Đã chốt thêm | Khoá tự mở sau 15 phút, quản trị mở sớm được. Ngưỡng 10.000.000đ tính theo từng khoản |
| Công, chi phí | Chưa ước lượng; 0đ tiền ngoài |
| Trạng thái | Approved (Chủ quán, 2026-12-04, trong chat); đã áp: DOC-03 1.5, DOC-04, DOC-05 0.6, DOC-19 0.7; chưa Implemented |

Chung cho CR-013 đến CR-023: Phiên bản khi áp: DOC-03 1.5 → 1.6; DOC-04, DOC-05 0.6 → 0.7; DOC-19 0.7 → 0.8 (mục nào đang `ok` thì đổi `hỏi lại` khi áp). CR-024, CR-025 áp sau: DOC-03 1.6 → 1.7; DOC-04, DOC-05 0.7 → 0.8; DOC-06 0.4 → 0.5; DOC-19 chưa vẽ lại. Công lập trình chưa ước lượng; 0đ tiền ngoài trừ khi ghi khác (C-006).

### CR-013 — Mọi nhân viên báo hết; mở bán lại phải được chủ quán cấp quyền

| Trường | Nội dung |
|---|---|
| Đổi gì | Ai đang đăng nhập cũng báo hết món, nguyên liệu được. Mở bán lại chỉ quản trị hoặc nhân viên được quản trị cấp quyền mới làm được. Việc 4 trong danh sách quyền cấp được đổi từ "báo hết, mở bán lại" thành "mở bán lại" (vẫn 17 việc) |
| Lý do | Chủ quán trả lời DOC-06 mục 7 câu 1 (chat 2026-12-05): "mọi người có quyền"; chủ quán sửa lại sau đó trong chat: "nhân viên báo mở phải được chủ quán cấp quyền" ("báo mở" hiểu là mở bán lại). Giải mâu thuẫn DOC-05 câu 29, DOC-04 câu 37 với CA-BR-003 |
| ID phải đổi | DOC-04: MENU-BR-007 (tách: báo hết ai cũng làm, mở bán lại cần quyền), CA-BR-003 (đổi tên việc 4). DOC-05: MENU-UC-005 (tác nhân, điều kiện trước; EF-1 chỉ áp cho mở bán lại). DOC-19: MENU-SCR-003 (nút mở bán lại chỉ hiện cho người có quyền), CA-SCR-003 (đổi tên quyền). DOC-06 0.3 đã viết theo: MENU-FR-015, MENU-FR-018, CA-FR-031, CA-FR-033 |
| Công, chi phí | Sửa tài liệu khoảng 0,2 ngày (ước lượng) |
| Rủi ro | Báo hết nhầm khi không có ai được cấp quyền trong ca thì món bị khoá bán tới khi quản trị mở |
| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt tất cả"); đã áp: DOC-03 1.6, DOC-04 0.7, DOC-05 0.7, DOC-06 0.4; DOC-19 chưa vẽ lại; chưa Implemented |

### CR-014 — Báo cuối ngày và đối soát: chỉ nhắc khi chốt ca, không mốc ngày cố định

| Trường | Nội dung |
|---|---|
| Đổi gì | Chưa báo cuối ngày, chưa đối soát thì hệ thống chỉ nhắc khi chốt ca, không chặn ai. Không dùng mốc giờ hay ngày cố định; ngày quán nghỉ không tính là thiếu; lần báo sau tính từ lần báo trước |
| Lý do | Chủ quán trả lời DOC-06 mục 7 câu 2 (chat 2026-12-05): "nhắc, phải linh hoạt vì đôi khi quán được nghỉ". Giải mâu thuẫn DOC-05 câu 30 (chặn nhân viên) với DOC-04 câu 39, KHO-BR-017 (nhắc) |
| ID phải đổi | DOC-03: KHO-BRD-005 ("cuối ngày được nhắc đối soát" → nhắc khi chốt ca), KHO-BRD-008 ("mỗi ngày" → mỗi lần báo, tính từ lần báo trước). DOC-04: KHO-BR-017 (ghi rõ chỉ nhắc, không chặn, kỳ tính từ lần báo trước), KHO-BR-012 (nhắc đối soát khi có mặt hàng tới lịch đếm). DOC-05: KHO-UC-009 (kích hoạt, bỏ ý chặn chốt ca), KHO-UC-004 (kích hoạt), TT-UC-002 (thêm bước nhắc trước khi xác nhận chốt). DOC-19: TT-SCR-002 (thêm dòng nhắc), KHO-SCR-005 (danh sách "chưa báo kể từ lần trước"). DOC-06 0.2 đã viết theo: KHO-FR-026, KHO-FR-032, KHO-FR-039 |
| Công, chi phí | Sửa tài liệu khoảng 0,3 ngày (ước lượng) |
| Rủi ro | Không chặn thì có thể nhiều ngày không báo; chênh dồn vào một lần báo |
| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt tất cả"); đã áp: DOC-03 1.6, DOC-04 0.7, DOC-05 0.7, DOC-06 0.4; DOC-19 chưa vẽ lại; chưa Implemented |

### CR-015 — Làm lại ly: lý do luôn bắt buộc

| Trường | Nội dung |
|---|---|
| Đổi gì | Thêm "làm lại" vào các loại thao tác luôn bắt buộc lý do (không tắt được); lý do chọn từ danh sách sẵn |
| Lý do | Chủ quán trả lời DOC-06 mục 7 câu 3 (chat 2026-12-05): "có, chọn từ lý do sẵn". Giải mâu thuẫn DOC-05 câu 26 với CA-BR-005 |
| ID phải đổi | DOC-04: CA-BR-005 (danh sách loại luôn bắt buộc thêm "làm lại"), DON-BR-007 (soát). DOC-05: CA-UC-005 (EF-1 thêm loại), DON-UC-002 (AF-2 ghi lý do bắt buộc). DOC-19: CA-SCR-005 (ô bắt buộc của loại "làm lại" khoá bật). DOC-06 0.2 đã viết theo: CA-FR-028 |
| Công, chi phí | Sửa tài liệu khoảng 0,1 ngày (ước lượng) |
| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt tất cả"); đã áp: DOC-03 1.6, DOC-04 0.7, DOC-05 0.7, DOC-06 0.4; DOC-19 chưa vẽ lại; chưa Implemented |

### CR-016 — Ghi công thức tạm cho dòng món thiếu công thức

| Trường | Nội dung |
|---|---|
| Đổi gì | Món lỡ vào đơn mà thiếu công thức: nhân viên ghi công thức tạm (chọn nguyên liệu, lượng) cho riêng dòng món đó; không tạo món mới trong menu; dòng vào danh sách riêng cho quản trị |
| Lý do | Chủ quán trả lời DOC-06 mục 7 câu 4 (chat 2026-12-05): "ghi tạm", theo DOC-05 câu 12 |
| ID phải đổi | DOC-04: MENU-BR-002 (thêm ngoại lệ công thức tạm cho dòng món), KHO-BR-008 (thêm loại dòng vào danh sách riêng). DOC-05: DON-UC-002 (EF-3: thay chỗ đang để ngỏ bằng cách xử lý này). DOC-19: DON-SCR-003 (hộp ghi công thức tạm). DOC-06 0.2 đã viết theo: DON-FR-039 |
| Công, chi phí | Sửa tài liệu khoảng 0,2 ngày (ước lượng) |
| Rủi ro | Công thức tạm làm trừ kho lệch thật; quản trị cần xem danh sách riêng |
| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt tất cả"); đã áp: DOC-03 1.6, DOC-04 0.7, DOC-05 0.7, DOC-06 0.4; DOC-19 chưa vẽ lại; chưa Implemented |

### CR-017 — Thêm báo cáo ngày gộp các báo cáo ca

| Trường | Nội dung |
|---|---|
| Đổi gì | Thêm yêu cầu báo cáo ngày: gộp số liệu các báo cáo ca đã chốt trong ngày; ngày không có ca ghi "không có ca" |
| Lý do | Chủ quán trả lời DOC-06 mục 7 câu 5 (chat 2026-12-05): "gộp các báo cáo ca trong ngày". DOC-03 mục 3.1 đã có "báo cáo ngày" ở đợt 1 nhưng chưa có BRD (DOC-05 câu 8) |
| ID phải đổi | DOC-03: mục 3.1 (trỏ BRD mới), KHO-BRD-005 (soát chữ "để có báo cáo ngày"), mục 7 (đăng ký BR mới). DOC-04: TT-BR-004 (soát). DOC-05: TT-UC-002 (soát; báo cáo ngày làm UC mới). DOC-19: TT-SCR-002 hoặc màn mới. DOC-06 0.2 đã viết theo: TT-FR-025 (nguồn tạm là CR này) |
| Thêm mới (ID cấp khi áp) | DOC-03: 1 BRD module TT, ưu tiên đề xuất Must, đợt 1. DOC-04: 1 BR (ca tính vào ngày mở ca: đề xuất, DOC-06 câu 16). DOC-05: 1 UC "Xem báo cáo ngày" (rút gọn). DOC-19: 1 màn hoặc 1 thẻ trên TT-SCR-002 |
| Công, chi phí | Sửa tài liệu khoảng 0,3 ngày (ước lượng) |
| ID đã cấp khi áp | DOC-03: TT-BRD-005 (Must, đợt 1). DOC-04: TT-BR-006 (ca tính vào ngày mở ca). DOC-05: TT-UC-004 "Xem báo cáo ngày" (viết đầy đủ vì Must, không rút gọn). DOC-19: chưa vẽ |
| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt tất cả"); đã áp: DOC-03 1.6, DOC-04 0.7, DOC-05 0.7, DOC-06 0.4; DOC-19 chưa vẽ lại; chưa Implemented |

### CR-018 — Quản trị khai tối đa 3 tài khoản nhận chuyển khoản

| Trường | Nội dung |
|---|---|
| Đổi gì | Quản trị khai tối đa 3 tài khoản ngân hàng nhận chuyển khoản (ngân hàng, số tài khoản, tên chủ) để tạo mã VietQR và chọn khi xác nhận tiền về; chỉ quản trị làm |
| Lý do | Chủ quán trả lời DOC-06 mục 7 câu 6 (chat 2026-12-05): "quản trị khai tối đa 3". Trước đây chưa tài liệu nào ghi chỗ khai tài khoản nhận |
| ID phải đổi | DOC-03: TT-BRD-002 (soát). DOC-04: TT-BR-002 (thêm tài khoản nhận, tối đa 3), CA-BR-007 (thêm vào việc chỉ quản trị làm). DOC-05: DON-UC-001 (AF-1 chọn tài khoản nhận), thêm bước hoặc UC khai tài khoản. DOC-19: CA-SCR-002 (phần khai tài khoản nhận), DON-SCR-002 (chọn tài khoản). DOC-06 0.2 đã viết theo: TT-FR-021 |
| Công, chi phí | Sửa tài liệu khoảng 0,2 ngày (ước lượng) |
| ID đã cấp khi áp | DOC-05: TT-UC-005 "Khai báo tài khoản nhận chuyển khoản" (Must, đầy đủ). DOC-04: không thêm BR, sửa TT-BR-002, CA-BR-007 (e). DOC-19: chưa vẽ |
| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt tất cả"); đã áp: DOC-03 1.6, DOC-04 0.7, DOC-05 0.7, DOC-06 0.4; DOC-19 chưa vẽ lại; chưa Implemented |

### CR-019 — In hoá đơn và phiếu pha theo mẫu; quản trị sửa nội dung mẫu

| Trường | Nội dung |
|---|---|
| Đổi gì | Đợt 1 in hoá đơn cho đơn đã trả và phiếu pha cho món ở hàng chờ, theo mẫu có sẵn khi cài; quản trị sửa được nội dung mặc định trên mẫu |
| Lý do | Chủ quán trả lời DOC-06 mục 7 câu 7 (chat 2026-12-05): "có in, tạo phiếu để in, nên tạo mẫu in phiếu, mẫu sẵn, chủ quán có quyền đổi nội dung mặc định trên phiếu" |
| ID phải đổi | DOC-03: mục 3.1 (thêm in phiếu vào đợt 1), C-007 (thiết bị gồm máy in), C-001 (thêm tiền máy in), DON-BRD-001, DON-BRD-002 (soát). DOC-04: CA-BR-007 (sửa mẫu là việc chỉ quản trị, nếu chủ quán muốn không cấp được). DOC-05: DON-UC-001 (bước in hoá đơn sau bước 8), DON-UC-002 (in phiếu pha). DOC-19: DON-SCR-002, DON-SCR-003 (nút In). DOC-06 0.2 đã viết theo: DON-FR-051 đến DON-FR-055 (nguồn tạm là CR này) |
| Thêm mới (ID cấp khi áp) | DOC-03: 1 BRD module DON (in phiếu theo mẫu), ưu tiên đề xuất Must, đợt 1. DOC-04: 1 BR mẫu phiếu (nội dung mặc định, ai sửa, áp cho phiếu sau giờ lưu). DOC-05: 1 UC "Sửa mẫu phiếu". DOC-19: 1 màn "Mẫu phiếu" có xem trước |
| Công, chi phí | Sửa tài liệu khoảng 0,5 ngày (ước lượng); tiền máy in chưa báo giá (thêm vào C-001) |
| Rủi ro | Vốn quán đang vượt trần (C-001); máy in phải hợp với máy quầy chưa chọn (C-007) |
| ID đã cấp khi áp | DOC-03: DON-BRD-006 (Must, đợt 1). DOC-04: DON-BR-009 (mẫu phiếu, khổ 80 mm, chỉ in khi bấm, in lại); CA-BR-007 (f) sửa mẫu là việc chỉ quản trị. DOC-05: DON-UC-006 "Sửa mẫu phiếu in" (Must, đầy đủ); DON-UC-001 AF-9, DON-UC-002 AF-6. DOC-19: chưa vẽ |
| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt tất cả"); đã áp: DOC-03 1.6, DOC-04 0.7, DOC-05 0.7, DOC-06 0.4; DOC-19 chưa vẽ lại; chưa Implemented |

### CR-020 — Bỏ nhắc bàn có khách quá lâu

| Trường | Nội dung |
|---|---|
| Đổi gì | Bỏ ý "bàn có khách mà không có đơn quá lâu thì hệ thống nhắc kiểm" |
| Lý do | Chủ quán trả lời DOC-06 mục 7 câu 9 (chat 2026-12-05): "không nhắc" |
| ID phải đổi | DOC-05: DON-UC-003 (bỏ câu cuối của tóm tắt). DOC-03: DON-BRD-003 không đổi. DOC-06 0.2: FR nhắc bàn đã đánh dấu huỷ |
| Công, chi phí | Sửa tài liệu khoảng 0,05 ngày (ước lượng) |
| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt tất cả"); đã áp: DOC-03 1.6, DOC-04 0.7, DOC-05 0.7, DOC-06 0.4; DOC-19 chưa vẽ lại; chưa Implemented |

### CR-021 — Gợi ý mua: món sắp hết nguyên liệu, số cần mua theo số ly dự kiến

| Trường | Nội dung |
|---|---|
| Đổi gì | (1) Liệt kê các món có nguyên liệu đang ở mức tối thiểu hoặc thấp hơn. (2) Quản trị nhập số ly dự kiến của từng món; hệ thống nhân lượng công thức, trừ tồn tính, ra số cần mua (đổi ra đơn vị mua và làm tròn lên: đề xuất, DOC-06 câu 17) |
| Lý do | Chủ quán trả lời DOC-06 mục 7 câu 10 (chat 2026-12-05): "có thể gợi ý những món sắp hết nguyên liệu, hoặc tổng hợp vd mỗi món cần bn nguyên liệu cho bn ly setup thì nhân số nguyên liệu lên và tính toán ra số cần mua" |
| ID phải đổi | DOC-03: KHO-BRD-006 (thêm tiêu chí gợi ý số cần mua). DOC-04: KHO-BR-013 (thêm cách tính lượng gợi ý). DOC-05: KHO-UC-005 (thêm bước nhập số ly dự kiến). DOC-19: chưa có màn KHO-UC-005 (Should, vẽ khi tới đợt 2). DOC-06 0.2 đã viết theo: KHO-FR-045, KHO-FR-052, KHO-FR-053 |
| Công, chi phí | Sửa tài liệu khoảng 0,2 ngày (ước lượng) |
| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt tất cả"); đã áp: DOC-03 1.6, DOC-04 0.7, DOC-05 0.7, DOC-06 0.4; DOC-19 chưa vẽ lại; chưa Implemented |

### CR-022 — Dấu topping khi khai báo nguyên liệu

| Trường | Nội dung |
|---|---|
| Đổi gì | Khi khai báo nguyên liệu có ô đánh dấu topping; chỉ nguyên liệu có dấu topping mới được thay khi thiếu (DOC-05 câu 24) |
| Lý do | Chủ quán trả lời DOC-06 mục 7 câu 11 (chat 2026-12-05): "đánh dấu khi khai" |
| ID phải đổi | DOC-04: DON-BR-008 (topping là nguyên liệu có dấu), KHO-BR-003 (thêm trường dấu topping). DOC-05: MENU-UC-002 (AF-1 thêm dấu topping), DON-UC-001 (AF-7), DON-UC-002 (AF-4) soát. DOC-19: MENU-SCR-002 (ô dấu topping). DOC-06 0.2 đã viết theo: MENU-FR-012, DON-FR-023 |
| Công, chi phí | Sửa tài liệu khoảng 0,1 ngày (ước lượng) |
| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt tất cả"); đã áp: DOC-03 1.6, DOC-04 0.7, DOC-05 0.7, DOC-06 0.4; DOC-19 chưa vẽ lại; chưa Implemented |

### CR-023 — Hạn điểm 3 tháng từ lần tích gần nhất; phần thưởng là món tự chọn

| Trường | Nội dung |
|---|---|
| Đổi gì | Điểm hết hạn sau 3 tháng (mặc định) tính từ lần tích điểm gần nhất của khách. Phần thưởng là một món được tự chọn; cách hiểu đề xuất: quản trị chọn danh sách món được đổi, khách chọn 1 món trong danh sách lúc đổi |
| Lý do | Chủ quán trả lời DOC-06 mục 7 câu 12 (chat 2026-12-05): "hạn 3 tháng theo lần gần nhất. thưởng tùy món được tự chọn". Phần "ai chọn món" còn mơ hồ, cần chủ quán xác nhận trước khi duyệt |
| ID phải đổi | DOC-03: KH-BRD-002 (soát). DOC-04: KH-BR-003 (mốc hạn điểm, phần thưởng là món tự chọn). DOC-05: KH-UC-002 (bước đổi thưởng chọn món), KH-UC-003 (cấu hình danh sách món được đổi, hạn điểm). DOC-19: chưa có màn KH (đợt 3). DOC-06 0.2 đã viết theo: KH-FR-005, KH-FR-007, KH-FR-008 |
| Công, chi phí | Sửa tài liệu khoảng 0,1 ngày (ước lượng) |
| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt tất cả"); đã áp: DOC-03 1.6, DOC-04 0.7, DOC-05 0.7, DOC-06 0.4; DOC-19 chưa vẽ lại; chưa Implemented |

### CR-024 — Nhiều nhóm ngồi chung bàn; nhóm đông ghép bàn

| Trường | Nội dung |
|---|---|
| Đổi gì | (1) Bàn đang có khách vẫn ghi thêm đơn được: gọi thêm của nhóm đang ngồi, hoặc nhóm mới vào ngồi chung (có giờ vào riêng). (2) Nhóm đông ghép nhiều bàn: một nhóm gắn nhiều số bàn. (3) Nhóm về thì đánh dấu riêng nhóm đó; bàn chỉ trống khi không còn nhóm nào |
| Lý do | Chủ quán nhắn trong chat 2026-12-05 |
| ID phải đổi | DOC-03: DON-BRD-003 (soát tiêu chí). DOC-05: DON-UC-001 (chọn bàn, chọn nhóm), DON-UC-003 (nhiều nhóm một bàn, ghép bàn). DOC-19: DON-SCR-001 (chọn nhiều bàn, chọn nhóm), màn trạng thái bàn chưa vẽ. DOC-06 0.3: thêm DON-FR-056 … 059; DON-FR-001, 041, 042 đổi sang hỏi lại |
| Công, chi phí | Sửa tài liệu khoảng 0,3 ngày (ước lượng); công lập trình chưa ước lượng |
| Rủi ro | Thêm bước chọn nhóm làm ghi đơn chậm hơn; quên đánh dấu nhóm về thì trạng thái bàn sai |
| ID đã cấp khi áp | Dùng chung DON-BR-010 với CR-025 (DOC-04, đăng ký ở DOC-03 mục 7). DOC-05: DON-UC-001 AF-10 (chọn nhóm khi bàn có khách); DON-UC-003 AF-1 … AF-4, EF-2. DOC-06: DON-FR-069 (nhóm về còn đơn chưa thu), DON-FR-070 (mở lại nhóm về nhầm); DON-FR-056 … DON-FR-059 đổi nguồn sang DON-UC-001, DON-UC-003 và lên Must. DOC-19 0.9: vẽ DON-SCR-001 (chọn nhiều bàn, chọn nhóm, nhóm về, nút Tổng quan) và DON-SCR-006 (Must, màn chỉ xem) |
| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "duyệt cr24 và cr25"); đã áp: DOC-03 1.7, DOC-04 0.8, DOC-05 0.8, DOC-06 0.5; DOC-19 0.9 đã vẽ (DON-SCR-001, DON-SCR-006); chưa Implemented |

Câu 8 (con số yêu cầu phi chức năng) và câu 13 (hiện riêng tiền nguyên liệu tự kiểm soát) chỉ đổi DOC-06, không cần CR.

### CR-025 — Xem bàn nào có khách và tổng quan tình hình quán trên một màn

| Trường | Nội dung |
|---|---|
| Đổi gì | (1) Nâng DON-BRD-003 và DON-UC-003 (theo dõi trạng thái bàn) từ Should lên Must, đợt 1; DON-FR-040, 041, 042 theo đó lên Must. (2) Thêm yêu cầu "Tổng quan quán": một màn chỉ xem, hiện cùng lúc 12 bàn (trống hay có khách, giờ vào, thời gian ngồi, tiền các đơn của bàn), đơn chờ pha, đơn chưa thu, ca đang mở và tiền mặt dự kiến, món đang hết, nguyên liệu sắp hết. (3) Màn Bán hàng tô màu bàn đang có khách và ghi số phút. Ghi đơn tại quán cho bàn trống thì bàn tự chuyển Có khách |
| Lý do | Chủ quán nhắn trong chat 2026-12-07: chưa thấy bàn nào đang có khách, cần nắm mọi tình hình trong quán qua hệ thống |
| ID phải đổi | DOC-03: DON-BRD-003 (Should → Must) và một BRD mới cho tổng quan (ID cấp khi áp). DOC-05: DON-UC-003 (rút gọn → đầy đủ, Must) và một UC mới "Xem tổng quan quán" (ID cấp khi áp). DOC-04: có thể thêm BR cho dữ liệu tổng quan. DOC-06: DON-FR-040, 041, 042 → Must (có chi tiết ở mục 3.3); thêm FR cho màn tổng quan. DOC-19: DON-SCR-006 (đã vẽ ở 0.8, ghi "đề xuất nâng Must"), DON-SCR-001 (bàn tô màu, nút Tổng quan) |
| Liên quan | CR-024 (nhiều nhóm ngồi chung bàn) cùng sửa DON-UC-003; nên duyệt cùng nhau. Nguyên liệu sắp hết dùng KHO-UC-005 (Should, đợt 2); chưa có thì ô đó để trống |
| Công, chi phí | Sửa tài liệu khoảng 0,3 ngày (ước lượng); công lập trình chưa ước lượng |
| Rủi ro | Quên đánh dấu khách về thì trạng thái bàn sai; màn tổng quan cần dữ liệu từ nhiều module, dễ làm chậm nếu đợt 1 chưa có kho |
| ID đã cấp khi áp | DOC-03: DON-BRD-007 "Tổng quan quán" (Must, đợt 1); DON-BRD-003 Should → Must. DOC-04: DON-BR-010 (trạng thái bàn theo nhóm khách; dùng chung với CR-024), đăng ký ở DOC-03 mục 7. DOC-05: DON-UC-007 "Xem tổng quan quán" (Must, đầy đủ); DON-UC-003 rút gọn → đầy đủ, Must. DOC-06: DON-FR-060 … DON-FR-068 (Must); DON-FR-040, 041, 042 → Must. Nguyên liệu sắp hết: DON-FR-065, ô để trống khi chưa có KHO-UC-005. DOC-19 0.9: vẽ DON-SCR-001 (chọn nhiều bàn, chọn nhóm, nhóm về, nút Tổng quan) và DON-SCR-006 (Must, màn chỉ xem) |
| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "duyệt cr24 và cr25"); đã áp: DOC-03 1.7, DOC-04 0.8, DOC-05 0.8, DOC-06 0.5; DOC-19 0.9 đã vẽ (DON-SCR-001, DON-SCR-006); chưa Implemented |

### CR-026 — Tiền vốn chỉ quản trị xem; nhân viên đối soát theo số lượng

| Trường | Nội dung |
|---|---|
| Đổi gì | (1) Số tiền vốn chỉ vai trò Quản trị và người được quản trị cấp quyền "xem tiền vốn" (việc 14 của CA-BR-003, mở rộng) xem: giá nhập đã lưu (đơn giá, giá lô, phiếu nhập cũ), giá vốn món, lãi gộp, tiền nguyên liệu (của ly tặng, ly làm lại, hao hụt, dùng ngoài công thức, chênh đối soát nếu quy ra tiền), tiền nguyên liệu tự kiểm soát theo kỳ, báo cáo tiền vốn. Mặc định không ai có quyền này. Ẩn ở mọi màn, báo cáo, danh sách với người không có quyền, kể cả nhân viên được cấp quyền nhập hàng, đối soát, xem danh sách KHO-BR-008. (2) Nhân viên đối soát khi chốt ca bằng SỐ LƯỢNG: xem số bán ra (theo món), đã sử dụng (nguyên liệu), còn lại theo hệ thống; đếm thực, nhập số còn; hệ thống hiện lượng chênh. Không có số tiền vốn. (3) Nhân viên vẫn thấy: giá bán, tiền đơn, tiền bàn, tiền mặt dự kiến, doanh thu ca, khoản chi (kể cả chi mua hàng từ quỹ ca), lệch quỹ (để chốt ca; DOC-05 câu 34 "tất cả"); không thấy lời lỗ. (4) Nhân viên được cấp quyền nhập hàng nhập đủ phiếu: số lượng và số tiền (tổng tiền dòng, giá lô). (5) Đưa trừ kho theo công thức, nhập hàng, hao hụt, đối soát số lượng, báo cuối ngày nguyên liệu tự kiểm soát vào đợt 1 (trước là đợt 2), để có "đã dùng" và "còn lại" ngay từ đợt 1 |
| Lý do | Chủ quán nhắn trong chat 2026-12-07: "tiền vốn này kia chỉ có quản trị xem thôi; nhân viên là đối soát chốt ca theo ngày số lượng bán ra với đã sử dụng, còn bao nhiêu"; chốt thêm: tiền mặt dự kiến và doanh thu ca nhân viên vẫn thấy. Trả lời 9 câu hỏi trong chat 2026-12-07 (cột "Đã chốt" dưới đây) |
| Đã chốt (chủ quán, chat 2026-12-07) | (1) "Chỉ quản trị" vẫn cấp được cho người tin cậy, mặc định không ai có → giữ việc 14 trong CA-BR-003 (vẫn 17 việc cấp được), đổi tên thành "xem tiền vốn" (giá nhập đã lưu, giá lô, giá vốn, lãi gộp, tiền nguyên liệu, báo cáo tiền vốn); không chuyển sang CA-BR-007; CA-BR-006 "tài khoản mới chưa có quyền nào" áp cho việc 14. (2) Nhân viên được cấp quyền nhập hàng (việc 8) nhập đủ, cả số tiền và giá lô; chỉ XEM giá vốn, lãi, báo cáo tiền vốn mới cần việc 14 (mâu thuẫn còn lại: câu A, B dưới). (3) Nhân viên thấy doanh thu, không biết lời lỗ. (4) Lãi chỉ quản trị xem (theo câu 1: quản trị và người được cấp việc 14). (5) Nhân viên xem số bán ra, đã dùng, còn lại; đếm và nhập số còn để hệ thống so chênh. (6) Nhân viên thấy lượng chênh (ví dụ thiếu 200 g). (7) Không để đợt 2: "đã dùng" và "còn lại" phải có ngay đợt 1 (tác động: dòng "Tác động đợt 1"). (8) Chấp nhận: khoản chi mua hàng từ quỹ ca vẫn hiện số tiền khi chốt quỹ. (9) Đồng ý: tiền nguyên liệu tự kiểm soát (MENU-FR-021), tiền nguyên liệu của ly tặng, ly làm lại chỉ quản trị (và người có việc 14) xem; danh sách KHO-BR-008 với nhân viên được cấp quyền chỉ hiện lượng. **Trả lời 7 câu A–G (chat 2026-12-07):** (A) "nhập thì nhập ghi số lượng, bn tiền trả thôi": người có việc 8 chỉ ghi số lượng và tổng tiền đã trả; không cần và không thấy đơn giá hệ thống tính ra (KHO-FR-006). (B) "có": người có việc 8 xem lại phiếu cũ có tiền và sửa tiền dòng nhập (KHO-FR-010); còn một câu xác nhận ngoại lệ, xem mục "Câu hỏi còn mơ hồ" (H). (C) "có": trà ủ vào đợt 1; cách xử lý theo đề xuất cũ: coi là nguyên liệu tự kiểm soát (báo cuối ngày), KHO-UC-002 vẫn Should, đợt 2. (D) "đủ nguyên liệu, chưa đếm thì nhắc, có ghi lý do": đếm mọi nguyên liệu; chưa đếm chỉ nhắc, không chặn chốt ca; chênh thì nhân viên ghi lý do (KHO-BR-002); 2 điểm chưa trả lời (D1, D2) ghi ở mục "Câu hỏi còn mơ hồ". (E) "có xem được nhưng theo hướng đã bán bn....., chứ k xem lãi": nhân viên xem được báo cáo ngày (TT-UC-004) theo số lượng đã bán và doanh thu, không xem lãi; không cần việc 16 cho phần này. (F) "có, cân điện tử có thể bổ sung": quản trị (việc 14) xem chênh quy ra tiền; cân điện tử là chi phí có thể bổ sung sau. (G) "có chấp nhận": đợt 1 nặng hơn 26%, chấp nhận lùi ngày dùng phần mềm, không giảm phạm vi |
| Tác động đợt 1 (câu 7) | Hiện mọi phần kho Must ở đợt 2 (DOC-03 mục 3.1; DOC-06 cột Đợt). Để có "đã dùng" (trừ theo công thức khi pha xong, hao hụt, làm lại, báo cuối ngày) và "còn lại" (tồn đầu + nhập − dùng, đếm thực so chênh) ở đợt 1 phải chuyển sang đợt 1: DOC-03: KHO-BRD-001 (nhập hàng), KHO-BRD-002 (dùng theo đơn), KHO-BRD-004 (hao hụt, làm lại), KHO-BRD-005 (đối soát), KHO-BRD-008 (nguyên liệu tự kiểm soát); sửa mục 3.1 (đợt 2 chỉ còn bán thành phẩm, đồ dùng lại, cảnh báo sắp hết, danh sách riêng, giá vốn). DOC-04: hiệu lực đợt 2 → đợt 1 cho KHO-BR-001, 002, 004 … 008, 011, 012, 015 … 018. DOC-05: KHO-UC-001, 003, 004, 008, 009 (Must) đợt 2 → 1; DON-UC-002 bước 6 và điều kiện sau ("trừ kho từ đợt 2"), TT-UC-001 AF-2 (gợi ý ghi phiếu nhập); TT-UC-002 thêm bước bảng số lượng. DOC-06: 34 FR Must đổi cột Đợt 2 → 1 (KHO-FR-001 … 008, 010 … 024, 027 … 036, 039) và KHO-FR-026 (Should, nhắc đối soát khi chốt ca); mục 4 tiêu đề nhóm "(đợt 2)"; thêm FR bảng số lượng khi chốt ca. Số FR Must đợt 1: 130 → 164 (+26%), chưa kể FR mới. Giữ đợt 2: KHO-UC-002 (bán thành phẩm, Should; câu C: trà ủ vào đợt 1 như nguyên liệu tự kiểm soát, không cần KHO-UC-002), KHO-UC-005 (cảnh báo; DON-FR-065 vẫn để trống), KHO-UC-006, KHO-UC-007, MENU-UC-003 (giá vốn). DOC-19: KHO-SCR-001 … 005 đã vẽ (UC Must), không thêm màn; TT-SCR-002 thêm khung số lượng. Danh sách đầy đủ ID tầng 1: `bang-chung/BA-06/11-anh-huong-cau7.txt` |
| ID phải đổi | DOC-03: CA-BRD-003 (tiêu chí: tiền vốn chỉ quản trị và người được cấp việc 14 xem), MENU-BRD-003 (ghi rõ), KHO-BRD-004 (tiền nguyên liệu ly tặng, làm lại chỉ quản trị); mục 3.1 và các KHO-BRD ở dòng "Tác động đợt 1"; thêm một BRD "nhân viên đối soát cuối ca theo số lượng" (ID cấp khi áp); mục 7 đăng ký BR mới; TT-BRD-004 xem lại nếu đối soát số lượng gộp vào chốt ca. DOC-04: CA-BR-003 (đổi tên việc 14 thành "xem tiền vốn", phạm vi rộng hơn; giữ 17 việc), CA-BR-006 (bỏ chữ "đề xuất" ở "tài khoản mới chưa có quyền nào"), MENU-BR-004, DON-BR-006 (ai xem tiền nguyên liệu), KHO-BR-008 (nhân viên được cấp quyền chỉ thấy lượng); hiệu lực các KHO-BR ở dòng "Tác động đợt 1"; thêm BR "dữ liệu tiền vốn chỉ quản trị và người có việc 14 xem" và BR "đối soát số lượng khi chốt ca" (ID cấp khi áp). DOC-05: ACT-001, ACT-002 (mô tả), MENU-UC-003 (xem khi có việc 14), KHO-UC-001 (người có việc 8 chỉ ghi số lượng và tổng tiền đã trả; không hiện đơn giá; câu A), KHO-UC-003 (không hiện giá trị hao hụt cho người không có việc 14), KHO-UC-004 (nhân viên đếm mọi nguyên liệu khi chốt ca, chưa đếm chỉ nhắc, chênh thì ghi lý do; câu D; trà ủ tính là nguyên liệu tự kiểm soát; câu C), KHO-UC-008, KHO-UC-009 (đợt), CA-UC-006 (tên việc 14), TT-UC-002 (thêm bước đối soát số lượng trước khi xác nhận chốt), TT-UC-004 (báo cáo ngày: nhân viên xem số lượng đã bán và doanh thu, không xem lãi, không cần việc 16 cho phần này; câu E), DON-UC-002 (bước 6). DOC-06: MENU-FR-019, 020, 021 (kiểm việc 14), KHO-FR-006 (nhập số lượng và tổng tiền đã trả; không hiện đơn giá tính ra, câu A), KHO-FR-007, KHO-FR-010 (người có việc 8 xem lại phiếu cũ có tiền và sửa tiền dòng nhập, câu B, chờ câu H), KHO-FR-015 (giá trị chỉ người có việc 14), KHO-FR-050 (chỉ lượng với nhân viên), CA-FR-031, 033 (tên việc 14, vẫn 17 việc), TT-FR-016, 018 (báo cáo ca thêm phần số lượng), TT-FR-025 (báo cáo ngày: nhân viên xem số lượng đã bán và doanh thu, không lãi; câu E), các KHO-FR đổi đợt; FR xem chênh quy ra tiền cho người có việc 14 (câu F); thêm FR ẩn trường tiền vốn với người không có việc 14 và FR bảng số lượng khi chốt ca (nhập số đếm, hiện chênh) (ID cấp khi áp). DOC-19: CA-SCR-003 (đổi tên quyền 14), KHO-SCR-001 (người nhập thấy ô tiền khi nhập; câu A), KHO-SCR-003 (người đếm), TT-SCR-002 (khung số lượng: bán ra, đã dùng, còn lại, số đếm, chênh), TT-SCR-003 (nếu thêm); ý chính #4. Không đổi (theo câu 1): CA-BR-007, CA-FR-034, CA-FR-035 |
| Không phải đổi (đã kiểm) | DON-SCR-006, DON-UC-007, DON-FR-060 … 067: chỉ có giá bán, tiền đơn, tiền bàn, tiền mặt dự kiến, lượng; không có tiền vốn. KHO-UC-005, KHO-FR-045, 052, 053, DON-FR-065 (danh sách cần mua): chỉ lượng, giữ đợt 2. KHO-SCR-002, KHO-SCR-005: chỉ lượng (chỉ đổi đợt). TT-FR-011, 013, TT-SCR-002 phần quỹ: giữ (câu 8). Biên tập nhỏ có thể làm cùng: DON-FR-063 và DON-UC-007 EF-2 "ẩn tiền mặt dự kiến khi không được xem" thừa sau DOC-05 câu 34 ("tất cả"); chữ "giá gốc" đang dùng hai nghĩa (giá bán gốc của món tặng ở TT-FR-018, DON-BR-006 và đơn giá theo đơn vị gốc ở KHO-FR-006, 015) — khi áp nên đổi chữ để nhân viên không nhầm là tiền vốn |
| Mục `ok` bị ảnh hưởng (đổi `hỏi lại` khi áp) | DOC-03: CA-BRD-003, MENU-BRD-003, KHO-BRD-004, KHO-BRD-001, 002, 005, 008 (đợt), câu 2 mục 12 ("chia 3 đợt như 3.1", đã `ok`) (TT-BRD-004 nếu đổi). DOC-04: CA-BR-003, CA-BR-006, MENU-BR-004, DON-BR-006, KHO-BR-008, các KHO-BR đổi hiệu lực. DOC-05: ACT-001, ACT-002, MENU-UC-003, KHO-UC-001, KHO-UC-003, KHO-UC-004, KHO-UC-008, KHO-UC-009, CA-UC-006, TT-UC-002, DON-UC-002, TT-UC-001, TT-UC-004. DOC-06: MENU-FR-019, 020, 021, KHO-FR-006, 007, 010, 015, 050, CA-FR-031, 033, TT-FR-016, 018, TT-FR-025, các KHO-FR đổi đợt. DOC-19: ý chính #4. Ảnh hưởng gián tiếp: `bang-chung/BA-06/10-anh-huong-cr026.txt`, `bang-chung/BA-06/11-anh-huong-cau7.txt` |
| Công, chi phí | Sửa tài liệu khoảng 0,8 ngày (ước lượng; trước 0,5 ngày, thêm đổi đợt ở DOC-03/04/05/06 và bảng số lượng khi chốt ca). Công lập trình chưa ước lượng: đợt 1 thêm 34 FR Must kho (+26% số FR Must đợt 1) và FR mới (kiểm việc 14 ở mọi chỗ hiện tiền vốn; bảng số lượng khi chốt ca). Tiền ngoài 0đ cho phần mềm; cân điện tử để đếm theo g là chi phí có thể bổ sung sau (chủ quán đồng ý, câu F; chưa báo giá; ghi vào C-001 như mục chưa báo giá khi áp). Đợt 1 nặng hơn 26%: chủ quán chấp nhận lùi ngày (câu G) |
| Rủi ro | (a) Nhân viên cần số tiền (giá vốn khi chủ quán vắng) thì quản trị phải tự xem hoặc cấp việc 14, chậm việc. (b) Không giấu được hoàn toàn giá nhập: người nhập hàng gõ tổng tiền, xem lại và sửa tiền phiếu cũ (câu 2, câu B) và khoản chi mua hàng hiện khi chốt quỹ (câu 8); đơn giá tính ra thì không hiện (câu A). (c) Ai được cấp việc 14 thấy toàn bộ tiền vốn (một quyền chung, không chia nhỏ). (d) Chủ quán đứng ca bằng tài khoản nhân viên sẽ không thấy tiền vốn, phải đăng nhập vai trò Quản trị. (e) Tiến độ: một mình chủ quán lập trình (C-006); đợt 1 tăng khoảng 26% FR Must, kèm phần khó nhất (trừ kho theo công thức thực, quy đổi đơn vị, trái theo lô, đối soát) → dễ lùi ngày dùng phần mềm khi khai trương. (f) Vốn: quán đang vượt trần 100 triệu (C-001); phần mềm không tốn thêm tiền ngoài, nhưng đếm theo khối lượng có thể cần cân; công lập trình lâu hơn là chi phí cơ hội. (g) Đợt 1 nặng hơn 26%: chủ quán đã chấp nhận lùi ngày dùng phần mềm (câu G); rủi ro vẫn còn, chỉ là đã được chấp nhận. Dữ liệu trước khai trương: phải khai đủ nguyên liệu, hệ số quy đổi, công thức có định lượng và tồn đầu; thiếu thì "đã dùng", "còn lại" sai ngay từ ngày đầu. (h) Đếm mỗi ca làm chốt ca lâu hơn khi một người vừa pha vừa phục vụ (C-003). (i) Trà ủ vào đợt 1 như nguyên liệu tự kiểm soát (báo cuối ngày), không trừ theo mẻ nên lượng trà dùng chỉ biết theo đếm cuối ngày (câu C) |
| Câu hỏi còn mơ hồ | Câu A–G đã trả lời (xem dòng "Đã chốt"). ĐÃ CHỐT (chủ quán, chat 2026-12-07): D1 = mỗi ca chốt; D2 = theo đề xuất (chờ người có việc 9 xác nhận mới điều chỉnh tồn); H = theo cách hiểu (ngoại lệ hẹp: xem và sửa tổng tiền đã trả, không thấy đơn giá, giá vốn, lãi). Nội dung gốc các câu: (D1) Đếm mỗi ca hay chỉ ca cuối ngày? Đề xuất mặc định: mỗi ca chốt (nhân viên giao ca nào đếm ca đó). (D2) Số đếm tự ghi điều chỉnh tồn, hay chờ người có việc 9 xác nhận? Đề xuất mặc định: chờ người có việc 9 xác nhận mới điều chỉnh tồn; trước đó chỉ ghi chênh. (H) Câu B ("có") cho người có việc 8 xem lại phiếu cũ có tiền và sửa tiền dòng nhập, trong khi câu A cho họ chỉ ghi số lượng và tổng tiền, không thấy đơn giá. Hiểu là ngoại lệ hẹp: họ xem và sửa tổng tiền đã trả của dòng nhập, vẫn không thấy đơn giá, giá vốn, lãi. Có đúng vậy không, hay chỉ quản trị và người có việc 14 mới sửa được tiền? CÂU CÒN MỞ SAU KHI ÁP (chủ quán trả lời trong chat 2026-12-07): DOC-04 câu 46 (a) chênh trong mức vẫn bắt lý do: có; (b) chỉ lấy số đếm mới nhất: đúng; (c) còn món Chờ pha vẫn cho đếm: không, chặn đếm và chốt ca; câu 47 phần khoản chi, lệch quỹ, chuyển khoản cần kiểm vẫn cần việc 16: có; câu 48 KHO-UC-007 ở lại đợt 2: có; DOC-06 câu 19: chỉ sửa tổng tiền khi lô chưa được dùng, sửa thì tính lại giá lô; câu 20 lô đang dùng tại giờ đếm: đúng. Đã áp ở DOC-04 0.10, DOC-05 0.11, DOC-06 0.8, DOC-19 0.12. |
| ID đã cấp khi áp | DOC-03: KHO-BRD-009. DOC-04: CA-BR-010, KHO-BR-019 (đăng ký ở DOC-03 mục 7); câu 46–48. DOC-05: TT-UC-002 bước 5a–5e, AF-5, AF-6, EF-4; TT-UC-004 AF-3; KHO-UC-001 AF-4; KHO-UC-004 AF-4. DOC-06: TT-FR-026 … TT-FR-029 (Must), TT-FR-030 (Should; Must từ DOC-06 0.8, câu 46c), CA-FR-036, KHO-FR-054 … KHO-FR-057 (Must); câu 19, 20 mục 7. Thêm `hỏi lại` ngoài danh sách trên vì cùng nội dung: MENU-BR-006, DON-BR-007, DON-BR-008 (trừ kho đợt 1), CA-BR-005 (loại lý do mới), TT-BR-006 (câu E), TT-FR-007 (đợt 1), KHO-FR-010 (sửa tổng tiền), KHO-FR-050. Biên tập giữ `ok`: DON-FR-063, DON-UC-007 EF-2 (bỏ), DON-FR-019, DON-UC-001 AF-6, MENU-BR-001 ("giá gốc" → "giá niêm yết") |
| Trạng thái | Approved (Chủ quán, 2026-12-07, trong chat: "Duyệt, áp luôn"); đã áp DOC-03 1.8, DOC-04 0.9, DOC-05 0.10, DOC-06 0.7; DOC-19 0.11 đã vẽ; chưa Implemented; câu còn mở sau áp đã trả lời (chat 2026-12-07), áp DOC-04 0.10, DOC-05 0.11, DOC-06 0.8, DOC-19 0.12 (2026-12-08); 2026-12-08: chủ quán "Duyệt tất cả" trong chat, đã duyệt từng mục `ok` (DOC-04 KHO-BR-001, CA-BR-003, TT-BR-006; DOC-05 TT-UC-002, KHO-UC-001, KHO-UC-004, TT-UC-004; DOC-06 KHO-FR-010, TT-FR-025; DOC-19 ý chính #4); bằng chứng `bang-chung/BA-06/15-ok-tat-ca.md`; 2026-12-08: chủ quán "Duyệt tất cả" mọi mục còn `hỏi lại` do CR-026 → `ok` (DOC-03/04/05/06, chi tiết `bang-chung/BA-06/16-ok-cr026.md`) |

## 4. Lịch sử baseline

| ID           | Tài liệu | Phiên bản | Ngày       | Lý do (CR)        | Người ký (SH) | Duyệt |
| ------------ | -------- | --------- | ---------- | ----------------- | ------------- | ----- |
| BL-DOC03-1.0 | DOC-03   | 1.0       | 2026-12-03 | Baseline đầu tiên | Chủ quán      |       |

## 5. Biên bản họp duyệt thay đổi ▸ full

> Nợ tài liệu: chế độ mvp, một người quyết, không họp.

## 6. Chỉ số ▸ full

> Nợ tài liệu: chế độ mvp; số CR theo trạng thái, loại do script đếm.

