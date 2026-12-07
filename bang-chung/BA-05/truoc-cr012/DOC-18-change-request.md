# DOC-18 — Sổ yêu cầu thay đổi: Phần mềm quản lý bán hàng quán HIÊN

| Phiên bản | Ngày       | Trạng thái | Việc  | Chế độ |
| --------- | ---------- | ---------- | ----- | ------ |
| 0.2       | 2026-12-04 | Draft      | BA-03 | mvp    |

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

## 2. Nhật ký CR

Trạng thái: Proposed · Approved · Rejected · Deferred · Implemented.
Loại: Thêm · Sửa · Bỏ · Biên tập · Lớn.

| ID     | Ngày       | Tiêu đề                                                              | Loại | Người yêu cầu (SH) | Trạng thái | Người quyết | Ngày quyết | Trace (ID bị ảnh hưởng)                                                                                                                                                                                                                                                                                                                                                                                                                  | Duyệt |
| ------ | ---------- | -------------------------------------------------------------------- | ---- | ------------------ | ---------- | ----------- | ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----- |
| CR-001 | 2026-12-03 | Đăng ký các BR mới của DOC-04 vào DOC-03 mục 7                       | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-03 | KHO-BR-003, KHO-BR-004, KHO-BR-005, KHO-BR-006, KHO-BR-007, KHO-BR-008, KHO-BR-009, KHO-BR-010, KHO-BR-011, KHO-BR-012, KHO-BR-013, KHO-BR-014, KHO-BR-015, MENU-BR-001, MENU-BR-002, MENU-BR-003, MENU-BR-004, MENU-BR-005, MENU-BR-006, DON-BR-003, DON-BR-005, DON-BR-006, DON-BR-007, DON-BR-008, TT-BR-001, TT-BR-002, TT-BR-003, TT-BR-004, CA-BR-001, CA-BR-002, CA-BR-003, CA-BR-004, CA-BR-005, KH-BR-002, KH-BR-003, KH-BR-004 | ok    |
| CR-002 | 2026-12-03 | Thêm BRD tuỳ chọn gia giảm món                                       | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | MENU-BR-006, MENU-BRD-001, MENU-BRD-002, KHO-BRD-002                                                                                                                                                                                                                                                                                                                                                                                     | ok    |
| CR-003 | 2026-12-03 | Thêm BRD bán khi thiếu nguyên liệu                                   | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | DON-BR-008, DON-BRD-001, KHO-BRD-002                                                                                                                                                                                                                                                                                                                                                                                                     | ok    |
| CR-004 | 2026-12-03 | Thêm BRD cấu hình danh sách lý do                                    | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | CA-BR-005, CA-BRD-003, KHO-BRD-004                                                                                                                                                                                                                                                                                                                                                                                                       | ok    |
| CR-005 | 2026-12-03 | Sửa KHO-BRD-005: đối soát theo khoảng thời gian bất kỳ               | Sửa  | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | KHO-BRD-005                                                                                                                                                                                                                                                                                                                                                                                                                              | ok    |
| CR-006 | 2026-12-03 | Sửa KHO-BRD-004: món tặng trên bill, ly làm lại ghi riêng            | Sửa  | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | KHO-BRD-004                                                                                                                                                                                                                                                                                                                                                                                                                              | ok    |
| CR-007 | 2026-12-04 | Thêm BRD cấp quyền cho nhân viên và báo hết món; sửa CA-BRD-003      | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | CA-BRD-003, CA-BR-003, CA-BR-006, CA-BR-007, MENU-BR-007, MENU-BRD-001, DON-BRD-001, CA-BRD-001                                                                                                                                                                                                                                                                                                                                          | ok    |
| CR-008 | 2026-12-04 | Thêm BRD nguyên liệu nhân viên tự kiểm soát                          | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | KHO-BRD-002, KHO-BRD-005, MENU-BRD-003, KHO-BR-016, KHO-BR-017, KHO-BR-018                                                                                                                                                                                                                                                                                                                                                               | ok    |
| CR-009 | 2026-12-04 | Thêm ràng buộc: giao diện co giãn theo mọi cỡ màn hình               | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | C-007                                                                                                                                                                                                                                                                                                                                                                                                                                    | ok    |
| CR-010 | 2026-12-04 | Thêm yêu cầu ảnh món, lưu dưới 1 MB                                  | Thêm | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | MENU-BRD-001                                                                                                                                                                                                                                                                                                                                                                                                                             | ok    |
| CR-011 | 2026-12-04 | Đăng nhập bằng tài khoản và mật khẩu thay mã PIN                     | Sửa  | Chủ quán           | Approved   | Chủ quán    | 2026-12-04 | CA-BR-002, CA-BR-007, CA-UC-001, CA-UC-002, CA-UC-003, TT-UC-001                                                                                                                                                                                                                                                                                                                                                                         | ok    |
| CR-012 | 2026-12-04 | Bổ sung theo trả lời DOC-19 câu 5–8 (tài khoản, ngưỡng chi, ảnh món) | Thêm | Chủ quán           | Proposed   |             |            | CA-BR-008, MENU-BR-008, MENU-BRD-007, CA-UC-001, CA-UC-003, TT-UC-001, MENU-UC-001                                                                                                                                                                                                                                                                                                                                                       | ok    |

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
| Còn thiếu | Khoá do sai 5 lần được mở thế nào (đề xuất: tự mở sau 15 phút, quản trị mở sớm được; để tài khoản chủ quán không bị khoá hẳn). Ngưỡng 10.000.000đ tính theo mỗi khoản (đề xuất) hay cộng dồn mỗi ca |
| Công, chi phí | Chưa ước lượng; 0đ tiền ngoài |
| Trạng thái | Proposed |

## 4. Lịch sử baseline

| ID           | Tài liệu | Phiên bản | Ngày       | Lý do (CR)        | Người ký (SH) | Duyệt |
| ------------ | -------- | --------- | ---------- | ----------------- | ------------- | ----- |
| BL-DOC03-1.0 | DOC-03   | 1.0       | 2026-12-03 | Baseline đầu tiên | Chủ quán      |       |

## 5. Biên bản họp duyệt thay đổi ▸ full

> Nợ tài liệu: chế độ mvp, một người quyết, không họp.

## 6. Chỉ số ▸ full

> Nợ tài liệu: chế độ mvp; số CR theo trạng thái, loại do script đếm.

