# DOC-05 — Kịch bản sử dụng (Use Cases): Phần mềm quản lý bán hàng quán HIÊN — mọi module

| Phiên bản | Ngày       | Trạng thái | Việc  | Chế độ |
| --------- | ---------- | ---------- | ----- | ------ |
| 0.12 | 2026-12-08 | Draft | BA-06 | mvp |

> Nguyên tắc: `quy-tac/BA/DOC-05-use-cases.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.

Dựa trên: DOC-03 phiên bản 1.8, DOC-04 phiên bản 0.10. Cột "Quy tắc (BR)" chỉ ghi BR đã đăng ký ở DOC-03 mục 7; BR mới chờ CR
được nhắc trong lời văn ("xem DOC-04 …"). Điều chưa chốt ghi `TBD` hoặc "đề xuất" kèm câu hỏi ở mục 5.

Bản 0.8 (2026-12-07): áp CR-024, CR-025 (DOC-18, Approved 2026-12-07). Thêm DON-UC-007 "Xem tổng quan quán" (Must, đầy đủ); DON-UC-003 viết lại đầy đủ (Should → Must; nhiều nhóm một bàn, ghép bàn); sửa DON-UC-001 (bước 1, bước 8, thêm AF-10 chọn nhóm); thêm câu hỏi 34–37.

Duyệt (chủ quán duyệt trong chat 2026-12-08, "Duyệt tất cả", ghi vào bảng không đổi số phiên bản): TT-UC-002, KHO-UC-001, KHO-UC-004, TT-UC-004 → `ok`. Bằng chứng `bang-chung/BA-06/15-ok-tat-ca.md`.
Duyệt (chủ quán duyệt trong chat 2026-12-08, "Duyệt tất cả", ghi vào bảng không đổi số phiên bản): ACT-001, ACT-002, MENU-UC-003, DON-UC-002, TT-UC-001, CA-UC-006, KHO-UC-003, 008, 009 → `ok` (hết `hỏi lại` do CR-026). Bằng chứng `bang-chung/BA-06/16-ok-cr026.md`.
Bản 0.12 (2026-12-08, chủ quán quyết trong chat 2026-12-08 qua hộp hỏi): TT-UC-004 AF-3 người không có việc 16 bị ẩn cả số đơn và tổng giá niêm yết món tặng (cùng khoản chi, lệch quỹ, chuyển khoản cần kiểm), chỉ còn số lượng đã bán và doanh thu; khớp DOC-06 TT-FR-025, DOC-19 TT-SCR-003, DOC-07 TT-AC-081. TT-UC-004 giữ `ok` (nguồn: chủ quán quyết trong chat 2026-12-08). Bằng chứng `bang-chung/BA-06/19-quyet-2-diem.md`.

Bản 0.11 (2026-12-08): ghi hệ quả trả lời của chủ quán (chat 2026-12-07) cho DOC-04 câu 46–48, DOC-06 câu 19, 20. TT-UC-002: bước 2 kiểm thêm món Chờ pha; AF-6 đổi từ nhắc sang chặn (còn món Chờ pha thì không cho đếm và chốt ca, câu 46c); bước 5d chênh trong mức vẫn bắt lý do (46a). KHO-UC-001: AF-4 chỉ sửa tổng tiền khi lô chưa được dùng, sửa thì giá lô tính lại; EF-2 sửa chữ; thêm EF-3 (lô đã dùng thì khoá sửa tổng tiền) (DOC-06 câu 19). KHO-UC-004: bước 4 chênh quy ra tiền theo lô đang dùng tại giờ đếm (DOC-06 câu 20); AF-4 bỏ chữ "đề xuất" (46b). TT-UC-004 bỏ chữ "đề xuất" (câu 47). KHO-UC-007 giữ đợt 2 (câu 48). Bằng chứng `bang-chung/BA-06/13-tra-loi-cau-mo.md`.

Bản 0.10 (2026-12-07): áp CR-026 (DOC-18, Approved 2026-12-07; chủ quán duyệt trong chat: "Duyệt, áp luôn"). Tiền vốn chỉ quản trị và người có việc 14 "xem tiền vốn" thấy (DOC-04 CA-BR-010); nhân viên đối soát theo số lượng mỗi lần chốt ca (TT-UC-002 bước 5a–5e, DOC-04 KHO-BR-019); KHO-UC-001, 003, 004, 008, 009 và trừ kho ở DON-UC-002 chuyển đợt 2 → đợt 1. Sửa ACT-001, ACT-002, MENU-UC-003, DON-UC-002, TT-UC-001, TT-UC-002, TT-UC-004, CA-UC-006, KHO-UC-001, 003, 004, 008, 009. Biên tập, giữ `ok`: DON-UC-007 bỏ EF-2 (thừa sau câu 34 "tất cả"), DON-UC-001 AF-6 đổi chữ "giá gốc" thành "giá niêm yết". Mục `ok` có nội dung đổi → `hỏi lại` kèm lý do (`bang-chung/BA-06/12-ap-cr026.md`).

Bản 0.9 (2026-12-07): chủ quán chốt lại câu 37 trong chat 2026-12-07 ("mọi nhân viên" được mở lại nhóm đánh dấu về nhầm, không cần cấp quyền). Sửa DON-UC-003 EF-2 (bỏ "người có quyền", giữ lý do theo danh sách) và ghi rõ trả lời câu 37. DON-UC-003 giữ `ok`: nội dung mới đúng quyết định của chủ quán (nguồn: chat 2026-12-07, `bang-chung/BA-06/11-cau37-va-cr026.md`).

Duyệt (chủ quán duyệt trong chat 2026-12-07): DON-UC-001, DON-UC-003, DON-UC-007 → `ok`; câu 34–37 đã có trả lời và `ok`. Câu 34 ("tất cả"): mọi người đăng nhập thấy tiền mặt dự kiến để chốt ca; tiền vốn, giá vốn, giá nhập chỉ quản trị xem theo yêu cầu mới, lập CR-026 (DOC-18, Proposed).

Bản 0.7 (2026-12-07): áp CR-013 … CR-023 (DOC-18, Approved 2026-12-07). Thêm DON-UC-006, TT-UC-004, TT-UC-005; sửa MENU-UC-002, MENU-UC-005, DON-UC-001, DON-UC-002, DON-UC-003, TT-UC-002, CA-UC-005, KHO-UC-004, KHO-UC-005, KHO-UC-009, KH-UC-002, KH-UC-003.

Bối cảnh giữ gọn: 12 bàn, khoảng 30 đơn mỗi ngày (A-001), một máy quầy dùng chung, chủ quán vừa pha vừa phục vụ (C-003),
bán được khi mất internet (C-002). Cột "Đợt" theo DOC-03 mục 3.1: đợt 1 trước khai trương (từ CR-026 gồm nhập hàng, trừ kho, hao hụt, đối soát, nguyên liệu tự kiểm soát), đợt 2 giá vốn, bán thành phẩm, cảnh báo sắp hết, đồ dùng lại, màn xem danh sách riêng, đợt 3 QR, tự xác nhận chuyển khoản, tích điểm.

## 1. Danh mục tác nhân

| ID      | Tác nhân (vai trò)          | Loại (người / hệ thống ngoài) | Mô tả                                                                                                                                                                                                            | SH tương ứng                                                     | Duyệt |
| ------- | --------------------------- | ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- | ----- |
| ACT-001 | Quản trị | người | Toàn quyền: menu, giá, công thức, tài khoản, kho, đối soát, duyệt khoản chi vượt ngưỡng, xem lịch sử, cấp và thu hồi quyền nhân viên; xem tiền vốn (giá nhập, giá vốn, lãi gộp, tiền nguyên liệu), xem DOC-04 CA-BR-010 | Chủ quán (DOC-03 mục 3.3); mvp không có DOC-02 nên chưa có mã SH | ok |
| ACT-002 | Nhân viên | người | Người đứng quầy trong ca: ghi đơn, thu tiền, pha, ghi hao hụt, báo nguyên liệu tự kiểm soát, chốt ca và đếm nguyên liệu khi chốt ca (bảng số lượng: bán ra, đã dùng, còn lại, chênh); thấy giá bán, doanh thu, tiền mặt dự kiến, không thấy tiền vốn trừ khi được cấp việc 14 "xem tiền vốn"; làm thêm việc của quản trị khi được cấp quyền (CA-UC-006). Chủ quán khi làm ca cũng đóng vai này (đăng nhập vai trò Quản trị mới thấy tiền vốn) | Chủ quán và nhân viên phụ (DOC-03 mục 3.3); chưa có mã SH | ok |
| ACT-003 | Khách tại bàn               | người                         | Khách quét QR ở bàn để tự gửi món (đợt 3); với tích điểm thì khách chỉ đồng ý, nhân viên nhập                                                                                                                    | Khách của quán; chưa có mã SH                                    | ok    |
| ACT-004 | Dịch vụ báo biến động số dư | hệ thống ngoài                | Dịch vụ báo tiền chuyển khoản đã về (ví dụ SePay, payOS, Casso; chưa chọn). Cần internet                                                                                                                         | Không áp dụng (hệ thống ngoài)                                   | ok    |

## 2. Danh sách use case

| ID          | Tên use case (động từ + danh từ)             | Tác nhân chính | Ưu tiên (MoSCoW) | Cách viết (đầy đủ / rút gọn) | Trace                                                                                   | Đợt                  | Duyệt |
| ----------- | -------------------------------------------- | -------------- | ---------------- | ---------------------------- | --------------------------------------------------------------------------------------- | -------------------- | ----- |
| MENU-UC-001 | Cập nhật món và giá                          | ACT-001        | Must             | đầy đủ                       | MENU-BRD-001, MENU-BRD-007 | 1                    | ok |
| MENU-UC-002 | Khai báo công thức món                       | ACT-001        | Must             | đầy đủ                       | MENU-BRD-002, MENU-BRD-005                                                              | 1                    | ok |
| MENU-UC-003 | Xem giá vốn và lãi gộp món | ACT-001 | Should | rút gọn | MENU-BRD-003 | 2 | ok |
| MENU-UC-004 | Tạo mã khuyến mãi                            | ACT-001        | Could            | rút gọn                      | MENU-BRD-004                                                                            | 3                    | ok    |
| MENU-UC-005 | Báo hết món hoặc nguyên liệu | ACT-002 | Must | đầy đủ | MENU-BRD-001, DON-BRD-001, MENU-BRD-006 | 1 | ok |
| DON-UC-001 | Bán và thu tiền đơn tại quầy | ACT-002 | Must | đầy đủ | DON-BRD-001, TT-BRD-001, TT-BRD-002, MENU-BRD-001, CA-BRD-001, KHO-BRD-004, DON-BRD-005, DON-BRD-006, DON-BRD-003 | 1 | ok |
| DON-UC-002 | Pha món và đánh dấu xong | ACT-002 | Must | đầy đủ | DON-BRD-002, MENU-BRD-002, KHO-BRD-002, KHO-BRD-004, DON-BRD-005, DON-BRD-006 | 1 | ok |
| DON-UC-003 | Theo dõi trạng thái bàn | ACT-002 | Must | đầy đủ | DON-BRD-003 | 1 | ok |
| DON-UC-004  | Gọi món qua QR bàn                           | ACT-003        | Could            | rút gọn                      | DON-BRD-004                                                                             | 3                    | ok    |
| DON-UC-005  | Lưu trữ đơn cũ                               | ACT-001        | Should           | rút gọn                      | DON-BRD-001, CA-BRD-001                                                                 | 1 (đề xuất, câu 21)  | ok    |
| DON-UC-006 | Sửa mẫu phiếu in | ACT-001 | Must | đầy đủ | DON-BRD-006 | 1 | ok |
| DON-UC-007 | Xem tổng quan quán | ACT-002 | Must | đầy đủ | DON-BRD-007, DON-BRD-003 | 1 | ok |
| TT-UC-001 | Ghi khoản chi từ quỹ ca | ACT-002 | Must | đầy đủ | TT-BRD-004 | 1 | ok |
| TT-UC-002 | Chốt ca và đối soát quỹ | ACT-002 | Must | đầy đủ | TT-BRD-004, TT-BRD-002, KHO-BRD-008, KHO-BRD-009 | 1 | ok |
| TT-UC-003   | Tự xác nhận chuyển khoản                     | ACT-004        | Could            | rút gọn                      | TT-BRD-003                                                                              | 3                    | ok    |
| TT-UC-004 | Xem báo cáo ngày | ACT-001 | Must | đầy đủ | TT-BRD-005 | 1 | ok |
| TT-UC-005 | Khai báo tài khoản nhận chuyển khoản | ACT-001 | Must | đầy đủ | TT-BRD-002 | 1 | ok |
| CA-UC-001   | Mở ca làm việc                               | ACT-002        | Must             | đầy đủ                       | CA-BRD-001, TT-BRD-004, CA-BRD-002                                                      | 1                    | ok |
| CA-UC-002   | Đổi người chịu trách nhiệm                   | ACT-002        | Should           | rút gọn                      | CA-BRD-002                                                                              | 1                    | ok |
| CA-UC-003   | Quản lý tài khoản nhân viên                  | ACT-001        | Must             | đầy đủ                       | CA-BRD-003, CA-BRD-001                                                                  | 1                    | ok |
| CA-UC-004   | Tra lịch sử thao tác                         | ACT-001        | Must             | đầy đủ                       | CA-BRD-001, CA-BRD-003                                                                  | 1                    | ok    |
| CA-UC-005   | Cấu hình danh sách lý do                     | ACT-001        | Must             | đầy đủ                       | CA-BRD-003, KHO-BRD-004, CA-BRD-004                                                     | 1                    | ok    |
| CA-UC-006 | Cấp và thu hồi quyền nhân viên | ACT-001 | Must | đầy đủ | CA-BRD-003, CA-BRD-001, CA-BRD-005 | 1 | ok |
| KHO-UC-001 | Nhập hàng | ACT-001 | Must | đầy đủ | KHO-BRD-001 | 1 | ok |
| KHO-UC-002  | Ghi mẻ bán thành phẩm                        | ACT-002        | Should           | rút gọn                      | KHO-BRD-003                                                                             | 2                    | ok    |
| KHO-UC-003 | Ghi hao hụt và dùng ngoài công thức | ACT-002 | Must | đầy đủ | KHO-BRD-004 | 1 | ok |
| KHO-UC-004 | Đối soát tồn kho | ACT-001 | Must | đầy đủ | KHO-BRD-005, KHO-BRD-008, KHO-BRD-009 | 1 | ok |
| KHO-UC-005  | Xem cảnh báo sắp hết                         | ACT-001        | Should           | rút gọn                      | KHO-BRD-006                                                                             | 2                    | ok    |
| KHO-UC-006  | Theo dõi đồ dùng lại                         | ACT-002        | Could            | rút gọn                      | KHO-BRD-007                                                                             | 2                    | ok    |
| KHO-UC-007  | Xem danh sách dùng ngoài công thức và món 0đ | ACT-001        | Should           | rút gọn                      | KHO-BRD-004, CA-BRD-003                                                                 | 2                    | ok    |
| KHO-UC-008 | Đặt cách kiểm soát và mức cho phép đối soát | ACT-001 | Must | đầy đủ | KHO-BRD-005, KHO-BRD-008 | 1 | ok |
| KHO-UC-009 | Báo cuối ngày nguyên liệu tự kiểm soát | ACT-002 | Must | đầy đủ | KHO-BRD-005, KHO-BRD-008 | 1 | ok |
| KH-UC-001   | Đăng ký khách tích điểm                      | ACT-002        | Could            | rút gọn                      | KH-BRD-001                                                                              | 3                    | ok    |
| KH-UC-002   | Tích và đổi điểm                             | ACT-002        | Could            | rút gọn                      | KH-BRD-001, KH-BRD-002                                                                  | 3                    | ok    |
| KH-UC-003   | Cấu hình tích điểm và đổi thưởng             | ACT-001        | Could            | rút gọn                      | KH-BRD-002                                                                              | 3                    | ok    |
| KH-UC-004   | Xoá dữ liệu khách                            | ACT-001        | Could            | rút gọn                      | KH-BRD-001                                                                              | 3                    | ok    |

### Bảng phủ yêu cầu nghiệp vụ

| BRD          | Ưu tiên | Được phủ bởi UC                                                    | Lý do nếu không cần UC |
| ------------ | ------- | ------------------------------------------------------------------ | ---------------------- |
| MENU-BRD-001 | Must    | MENU-UC-001, DON-UC-001, MENU-UC-005                               |                        |
| MENU-BRD-002 | Must    | MENU-UC-002, DON-UC-002                                            |                        |
| MENU-BRD-003 | Should  | MENU-UC-003                                                        |                        |
| MENU-BRD-004 | Could   | MENU-UC-004, DON-UC-001                                            |                        |
| MENU-BRD-005 | Must    | MENU-UC-002, DON-UC-001                                            |                        |
| MENU-BRD-006 | Must    | MENU-UC-005 | |
| MENU-BRD-007 | Should  | MENU-UC-001 | |
| DON-BRD-001  | Must    | DON-UC-001, DON-UC-005, MENU-UC-005                                |                        |
| DON-BRD-002  | Must    | DON-UC-002                                                         |                        |
| DON-BRD-003  | Must    | DON-UC-003, DON-UC-001, DON-UC-007 |                        |
| DON-BRD-004  | Could   | DON-UC-004                                                         |                        |
| DON-BRD-005  | Must    | DON-UC-001, DON-UC-002                                             |                        |
| DON-BRD-006 | Must | DON-UC-006, DON-UC-001, DON-UC-002 | |
| DON-BRD-007 | Must | DON-UC-007 | |
| TT-BRD-001   | Must    | DON-UC-001                                                         |                        |
| TT-BRD-002 | Must | DON-UC-001, TT-UC-002, TT-UC-005 |  |
| TT-BRD-003   | Could   | TT-UC-003                                                          |                        |
| TT-BRD-004   | Must    | CA-UC-001, TT-UC-001, TT-UC-002                                    |                        |
| TT-BRD-005 | Must | TT-UC-004 | |
| CA-BRD-001   | Must    | DON-UC-001, DON-UC-005, CA-UC-001, CA-UC-003, CA-UC-004, CA-UC-006 |                        |
| CA-BRD-002   | Should  | CA-UC-001, CA-UC-002                                               |                        |
| CA-BRD-003   | Must    | CA-UC-003, CA-UC-004, CA-UC-005, KHO-UC-007, CA-UC-006             |                        |
| CA-BRD-004   | Must    | CA-UC-005                                                          |                        |
| CA-BRD-005 | Must    | CA-UC-006 | |
| KHO-BRD-001  | Must    | KHO-UC-001                                                         |                        |
| KHO-BRD-002  | Must    | DON-UC-002                                                         |                        |
| KHO-BRD-003  | Should  | KHO-UC-002                                                         |                        |
| KHO-BRD-004  | Must    | KHO-UC-003, DON-UC-001, DON-UC-002, CA-UC-005, KHO-UC-007          |                        |
| KHO-BRD-005  | Must    | KHO-UC-004, KHO-UC-008, KHO-UC-009                                 |                        |
| KHO-BRD-006  | Should  | KHO-UC-005                                                         |                        |
| KHO-BRD-007  | Could   | KHO-UC-006                                                         |                        |
| KHO-BRD-008 | Must | KHO-UC-004, KHO-UC-008, KHO-UC-009, TT-UC-002 |  |
| KHO-BRD-009 | Must | TT-UC-002, KHO-UC-004 | |
| KH-BRD-001   | Could   | KH-UC-001, KH-UC-002, KH-UC-004                                    |                        |
| KH-BRD-002   | Could   | KH-UC-002, KH-UC-003                                               |                        |

## 3. Sơ đồ use case ▸ full

> Nợ tài liệu: chế độ mvp; danh sách ở mục 2 đủ cho 36 UC.

## 4. Đặc tả use case

Quy ước chung cho mọi UC: mỗi thao tác ghi người đang đăng nhập, người chịu trách nhiệm của thao tác (một người hoặc cả nhóm, CA-UC-002) và thời điểm (CA-BRD-001).
"Lý do theo danh sách" nghĩa là chọn từ danh sách của loại thao tác, bắt buộc hay không theo cấu hình ở CA-UC-005 (xem DOC-04 CA-BR-005).
"Có quyền X" nghĩa là: người đang đăng nhập là quản trị, hoặc là nhân viên đang được cấp quyền X (CA-UC-006, xem DOC-04 CA-BR-006). Ở mọi UC có tác nhân chính ACT-001, nhân viên được cấp quyền tương ứng cũng thực hiện được, trừ các việc đề xuất không cấp (xem DOC-04 CA-BR-007).
Khi mất internet, máy quầy vẫn ghi đơn, thu tiền, pha, ghi kho; phần cần internet (ACT-004, QR bàn) tạm ngừng (C-002).

### MENU-UC-001 — Cập nhật món và giá (đầy đủ)

| Trường                         | Nội dung                                                                                                          |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính                 | ACT-001                                                                                                           |
| Tác nhân phụ                   | Không có; ACT-002 khi được cấp quyền                                                                              |
| Mục tiêu                       | Menu có đúng món, giá uống tại quán và giá mang đi để bán                                                         |
| Kích hoạt (Trigger)            | Quản trị thêm món mới, đổi giá hoặc tạm ngừng một món                                                             |
| Điều kiện trước (Precondition) | Người thao tác có quyền khai báo món; đổi giá cần thêm quyền sửa giá                                              |
| Điều kiện sau khi thành công   | Món ở trạng thái Đang bán hoặc Tạm ngừng với giá mới; đơn tạo trước thời điểm lưu vẫn giữ giá cũ; có dòng nhật ký |
| Điều kiện sau khi thất bại     | Menu giữ nguyên như trước khi bắt đầu                                                                             |
| Ưu tiên · Tần suất             | Must · vài lần mỗi tháng                                                                                          |
| Đợt                            | 1                                                                                                                 |
| Trace                          | MENU-BRD-001, MENU-BRD-007                                                                                                      |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                                         | Quy tắc (BR) |
| ---- | -------- | ----------------------------------------------------------------------------------------------------------------- | ------------ |
| 1    | ACT-001  | Quản trị chọn thêm món mới hoặc chọn một món có sẵn                                                               |              |
| 2    | Hệ thống | Hệ thống hiện thông tin hiện tại của món (nếu có)                                                                 |              |
| 3    | ACT-001  | Quản trị nhập tên, nhóm món, giá uống tại quán, giá mang đi; có thể tải tối đa 4 ảnh món (xem DOC-04 MENU-BR-008)                                                       |              |
| 4    | Hệ thống | Hệ thống kiểm tên không trùng món đang bán, giá là số không âm                                                    |              |
| 5    | ACT-001  | Quản trị xác nhận lưu                                                                                             |              |
| 6    | Hệ thống | Hệ thống lưu món ở trạng thái Đang bán; giá mới chỉ áp cho đơn tạo sau thời điểm lưu; ghi nhật ký giá cũ, giá mới |              |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                                                 | Các bước                                                                                             | Quay về  |
| ---- | ------- | --------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- | -------- |
| AF-1 | 1       | Quản trị muốn tạm ngừng bán một món                       | Quản trị chọn tạm ngừng; hệ thống chuyển món sang Tạm ngừng, không cho chọn khi ghi đơn, giữ lịch sử | Kết thúc |
| AF-2 | 3       | Món chỉ bán một hình thức (chỉ tại quán hoặc chỉ mang đi) | Quản trị để trống giá hình thức còn lại; hệ thống chỉ cho bán hình thức có giá                       | Bước 4   |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                            | Hệ thống xử lý               | Kết thúc ở                 |
| ---- | ------- | ---------------------------------------- | ---------------------------- | -------------------------- |
| EF-1 | 4       | Tên trùng hoặc giá không hợp lệ          | Báo trường sai, không lưu    | Quay lại bước 3            |
| EF-2 | 1       | Người đăng nhập không có quyền tương ứng | Từ chối, ghi nhật ký lần thử | Điều kiện sau khi thất bại |

### MENU-UC-002 — Khai báo công thức món (đầy đủ)

| Trường                         | Nội dung                                                                      |
| ------------------------------ | ----------------------------------------------------------------------------- |
| Tác nhân chính                 | ACT-001                                                                       |
| Tác nhân phụ                   | ACT-002 khi được cấp quyền (mọi nhân viên xem công thức ở DON-UC-002)         |
| Mục tiêu                       | Mỗi món có pha chế đều có định lượng và các bước làm, để người mới pha đúng   |
| Kích hoạt (Trigger)            | Có món mới, hoặc quản trị đổi cách pha                                        |
| Điều kiện trước (Precondition) | Có quyền sửa công thức; món đã có trong menu (MENU-UC-001)                    |
| Điều kiện sau khi thành công   | Món có một phiên bản công thức mới đang dùng; đơn đã bán vẫn gắn phiên bản cũ |
| Điều kiện sau khi thất bại     | Công thức đang dùng giữ nguyên                                                |
| Ưu tiên · Tần suất             | Must · khoảng 15–18 món lúc đầu (A-002), sau đó vài lần mỗi tháng             |
| Đợt                            | 1                                                                             |
| Trace                          | MENU-BRD-002                                                                  |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                                                                                                                                                          | Quy tắc (BR) |
| ---- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| 1    | ACT-001  | Quản trị chọn một món                                                                                                                                                                                                              |              |
| 2    | Hệ thống | Hệ thống hiện công thức đang dùng của món (nếu có)                                                                                                                                                                                 |              |
| 3    | ACT-001  | Quản trị nhập cho từng hình thức bán: từng nguyên liệu với lượng theo đơn vị gốc (g, ml, cái; được dùng số thập phân), dòng trái cây ghi theo số trái (mặc định) hoặc theo g, và các bước làm (xem DOC-04 KHO-BR-005, MENU-BR-002) |              |
| 4    | Hệ thống | Hệ thống kiểm nguyên liệu có trong danh mục, mỗi lượng hoặc số trái lớn hơn 0 (được là số thập phân), món có pha chế có ít nhất một dòng cho mỗi hình thức bán (xem DOC-04 MENU-BR-002)                                            |              |
| 5    | ACT-001  | Quản trị xác nhận lưu                                                                                                                                                                                                              |              |
| 6    | Hệ thống | Hệ thống lưu công thức cùng tuỳ chọn gia giảm thành phiên bản mới, ghi người và thời điểm (xem DOC-04 MENU-BR-003)                                                                                                                 |              |
| 7    | Hệ thống | Hệ thống báo danh sách món đang bán mà chưa có công thức                                                                                                                                                                           |              |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                                      | Các bước                                                                                                                                                                                                                                                | Quay về |
| ---- | ------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| AF-1 | 3       | Nguyên liệu chưa có trong danh mục             | Người có quyền khai báo nguyên liệu thêm nguyên liệu với tên, đơn vị gốc và dấu topping (có / không) (xem DOC-04 KHO-BR-003; CR-022); hệ thống lưu vào danh mục                                                                                                                                                   | Bước 3  |
| AF-2 | 3       | Món không cần pha chế (ví dụ nước đóng chai)   | Quản trị đánh dấu "không cần công thức" và chọn mặt hàng kho tương ứng; hệ thống không tính món này là thiếu công thức                                                                                                                                  | Bước 5  |
| AF-3 | 3       | Món có tuỳ chọn gia giảm (đường, đá, topping…) | Quản trị khai báo nhóm tuỳ chọn kiểu chọn một hoặc chọn nhiều; mỗi lựa chọn có tên, thay đổi lượng nguyên liệu (cộng hoặc trừ) và giá cộng thêm từ 0đ (xem DOC-04 MENU-BR-006; topping thêm thì cộng tiền; cấu trúc là đề xuất; danh sách nhóm: câu 17) | Bước 5  |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                                                               | Hệ thống xử lý          | Kết thúc ở                 |
| ---- | ------- | --------------------------------------------------------------------------- | ----------------------- | -------------------------- |
| EF-1 | 4       | Lượng không lớn hơn 0, thiếu dòng cho một hình thức bán hoặc thiếu bước làm | Báo dòng sai, không lưu | Quay lại bước 3            |
| EF-2 | 1       | Người đăng nhập không có quyền sửa công thức                                | Từ chối, ghi nhật ký    | Điều kiện sau khi thất bại |

### MENU-UC-003 — Xem giá vốn và lãi gộp món (rút gọn)

| Trường         | Nội dung                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính | ACT-001                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Tóm tắt        | Quản trị chọn xem giá vốn. Hệ thống tính giá vốn từng món theo công thức đang dùng và giá nhập của lô đang dùng của từng nguyên liệu (lô nhập sớm nhất còn tồn, từ KHO-UC-001); hết lô cũ mới tính sang lô mới (xem DOC-04 MENU-BR-004). Hiện cùng giá bán và lãi gộp từng hình thức. Ly tặng (giá bán 0đ) và ly làm lại vẫn tính lượng dùng và tiền nguyên liệu. Nguyên liệu chưa có giá nhập thì hệ thống ghi rõ món đó "thiếu giá" thay vì tính bằng 0. Nguyên liệu loại "nhân viên tự kiểm soát" không vào giá vốn món; món ghi "chưa gồm nguyên liệu tự kiểm soát" (đề xuất, câu 33) (xem DOC-04 MENU-BR-004, KHO-BR-016). Chỉ quản trị và nhân viên được cấp việc 14 "xem tiền vốn" xem được; người khác không mở được màn này và không thấy giá vốn, lãi gộp ở màn khác (xem DOC-04 CA-BR-010; CR-026) |
| Đợt            | 2                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Trace          | MENU-BRD-003                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

### MENU-UC-004 — Tạo mã khuyến mãi (rút gọn)

| Trường         | Nội dung                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính | ACT-001                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Tóm tắt        | Quản trị tạo mã loại giảm %, giảm số tiền hoặc tặng món, với ngày bắt đầu, ngày hết hạn, số lần dùng tối đa. Nhân viên nhập mã khi bán (DON-UC-001/AF-3); một đơn dùng được nhiều mã, không dùng cùng đổi thưởng, tổng giảm không vượt tổng đơn (xem DOC-04 MENU-BR-005). Món tặng theo mã ghi thành dòng tặng 0đ, loại tặng là mã khuyến mãi (xem DOC-04 DON-BR-006). Hệ thống lưu từng mã và số tiền giảm vào đơn. Mã hết hạn hoặc hết lượt thì báo và không áp mã đó. Áp ly tặng trước rồi mới giảm (giảm %, rồi giảm số tiền). Giới hạn số mã: TBD (câu 22) |
| Đợt            | 3                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Trace          | MENU-BRD-004                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

### MENU-UC-005 — Báo hết món hoặc nguyên liệu (đầy đủ)

| Trường                         | Nội dung                                                               |
| ------------------------------ | ---------------------------------------------------------------------- |
| Tác nhân chính                 | ACT-002                                                                |
| Tác nhân phụ                   | ACT-001 (cũng làm được)                                                |
| Mục tiêu                       | Người bán không nhận món đã hết và biết món nào đang thiếu nguyên liệu |
| Kích hoạt (Trigger)            | Phát hiện một món hoặc nguyên liệu đã hết, hoặc đã có lại              |
| Điều kiện trước (Precondition) | Đã đăng nhập. Báo hết: mọi người, không cần cấp quyền; mở bán lại: quản trị hoặc nhân viên được cấp quyền mở bán lại (CR-013) |
| Điều kiện sau khi thành công   | Món hoặc nguyên liệu mang trạng thái mới; ghi người, giờ               |
| Điều kiện sau khi thất bại     | Trạng thái giữ nguyên                                                  |
| Ưu tiên · Tần suất             | Must · 0–5 lần mỗi ngày (ước lượng)                                    |
| Đợt | 1 |
| Trace                          | MENU-BRD-001, DON-BRD-001, MENU-BRD-006 |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                                                                                                           | Quy tắc (BR) |
| ---- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| 1    | ACT-002  | Nhân viên chọn món hoặc nguyên liệu                                                                                                                                                 |              |
| 2    | ACT-002  | Nhân viên báo hết                                                                                                                                                                   |              |
| 3    | Hệ thống | Hệ thống ghi trạng thái "hết", người, giờ (xem DOC-04 MENU-BR-007)                                                                                                                  |              |
| 4    | Hệ thống | Món hết thì không cho thêm vào đơn mới; nguyên liệu hết thì báo "thiếu nguyên liệu" ở các món dùng nó, vẫn bán được nếu khách đồng ý (đề xuất) (xem DOC-04 MENU-BR-007, DON-BR-008) |              |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện      | Các bước                                                                  | Quay về  |
| ---- | ------- | -------------- | ------------------------------------------------------------------------- | -------- |
| AF-1 | 2       | Đã có hàng lại | Người có quyền mở bán lại mở bán lại; hệ thống ghi người, giờ và bỏ trạng thái "hết" | Kết thúc |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                  | Hệ thống xử lý       | Kết thúc ở                 |
| ---- | ------- | ------------------------------ | -------------------- | -------------------------- |
| EF-1 | AF-1 | Người đăng nhập không có quyền mở bán lại (báo hết thì không cần quyền, CR-013) | Từ chối, ghi nhật ký | Điều kiện sau khi thất bại |

### DON-UC-001 — Bán và thu tiền đơn tại quầy (đầy đủ)

| Trường                         | Nội dung                                                                                                                                                                                                                                                                                                           |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Tác nhân chính                 | ACT-002                                                                                                                                                                                                                                                                                                            |
| Tác nhân phụ                   | Không có (đợt 3: ACT-004 qua TT-UC-003)                                                                                                                                                                                                                                                                            |
| Mục tiêu                       | Ghi đúng món khách gọi, thu đủ tiền và đưa món vào hàng chờ pha                                                                                                                                                                                                                                                    |
| Kích hoạt (Trigger)            | Khách gọi món tại quầy (uống tại quán hoặc mang đi)                                                                                                                                                                                                                                                                |
| Điều kiện trước (Precondition) | Có ca ở trạng thái Đang mở trên máy quầy (CA-UC-001); món được chọn ở trạng thái Đang bán; món không bị báo hết (MENU-UC-005)                                                                                                                                                                                      |
| Điều kiện sau khi thành công   | Đơn có mã không trùng, trạng thái Đã thu – Chờ pha; ghi hình thức, số bàn và nhóm khách (nếu tại quán; xem DOC-04 DON-BR-010), giá từng món tại thời điểm bán, tuỳ chọn đã chọn, dòng tặng và thay, bỏ nguyên liệu (nếu có), số tiền mặt, số chuyển khoản, tiền nhận, tiền thối hoặc nội dung chuyển khoản, giờ, người thao tác, người chịu trách nhiệm |
| Điều kiện sau khi thất bại     | Không có đơn Đã thu mới; không món nào vào hàng chờ pha                                                                                                                                                                                                                                                            |
| Ưu tiên · Tần suất             | Must · khoảng 30 lần mỗi ngày (A-001)                                                                                                                                                                                                                                                                              |
| Đợt                            | 1                                                                                                                                                                                                                                                                                                                  |
| Trace | DON-BRD-001, TT-BRD-001, TT-BRD-002, MENU-BRD-001, CA-BRD-001, KHO-BRD-004, DON-BRD-006, DON-BRD-003 |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                                                                                                            | Quy tắc (BR) |
| ---- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------ |
| 1    | ACT-002  | Nhân viên chọn hình thức: uống tại quán (kèm một bàn, hoặc nhiều bàn khi nhóm đông ghép bàn; bàn đang có khách được tô màu và ghi số phút đã ngồi, CR-025) hoặc mang đi | DON-BR-010 |
| 2    | ACT-002  | Nhân viên chọn món, số lượng, tuỳ chọn gia giảm, ghi chú cho từng món; không chọn tuỳ chọn thì dùng mặc định (xem DOC-04 MENU-BR-006)                                                |              |
| 3    | Hệ thống | Hệ thống tính tiền theo giá hiện hành của hình thức đã chọn cộng giá cộng thêm của tuỳ chọn, dòng tặng tính 0đ, và hiện số phải trả (xem DOC-04 MENU-BR-001, MENU-BR-006, TT-BR-003) |              |
| 4    | ACT-002  | Nhân viên chọn cách trả tiền mặt                                                                                                                                                     |              |
| 5    | ACT-002  | Nhân viên nhập số tiền khách đưa                                                                                                                                                     |              |
| 6    | Hệ thống | Hệ thống kiểm tiền đưa không nhỏ hơn phần còn phải trả và tính tiền thối cần trả khách (xem DOC-04 TT-BR-001)                                                                        |              |
| 7    | ACT-002  | Nhân viên xác nhận đã thu                                                                                                                                                            |              |
| 8    | Hệ thống | Hệ thống cấp mã đơn gồm ngày tạo và số thứ tự tăng dần, đặt lại mỗi ngày (xem DOC-04 DON-BR-003), và ghi đơn ở trạng thái Đã thu – Chờ pha cùng các thông tin ở điều kiện sau; đơn tại quán gắn nhóm khách và bàn, bàn đang trống tự chuyển Có khách (DON-UC-003 bước 1) | DON-BR-002, DON-BR-010 |
| 9    | Hệ thống | Hệ thống đưa các món của đơn vào hàng chờ pha (DON-UC-002)                                                                                                                           | DON-BR-002   |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                                           | Các bước                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | Quay về                                |
| ---- | ------- | --------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| AF-1 | 4       | Khách trả chuyển khoản                              | Hệ thống hiện mã VietQR có sẵn số tiền và mã đơn, ghi đơn Chờ thanh toán; nhân viên xem tiền về trên ứng dụng ngân hàng rồi xác nhận và chọn tài khoản nhận (trong danh sách khai ở TT-UC-005); hệ thống ghi số tiền thực nhận, giờ, người xác nhận, nội dung chuyển khoản. Tiền về dư: trả lại phần dư bằng tiền mặt, ghi khoản trả lại kèm ghi chú, tính là chi tiền mặt của ca. Tiền về thiếu: thu thêm phần thiếu bằng tiền mặt hoặc chuyển khoản (đề xuất, câu 23) (xem DOC-04 TT-BR-002). Đợt 3: bước xác nhận do TT-UC-003 làm | Bước 8                                 |
| AF-2 | 1       | Mất internet                                        | Hệ thống vẫn ghi đơn và cấp mã trên máy quầy, đánh dấu chờ đồng bộ (C-002); chuyển khoản vẫn xác nhận tay như AF-1. Mã đơn có phần phân biệt máy nên nhiều máy cùng bán không trùng mã (xem DOC-04 DON-BR-003)                                                                                                                                                                                                                                                                                     | Bước đang làm                          |
| AF-3 | 3       | Khách có một hoặc nhiều mã khuyến mãi (đợt 3)       | Nhân viên nhập từng mã; hệ thống kiểm theo MENU-UC-004, không nhận mã nếu đơn có đổi thưởng, áp ly tặng trước rồi mới giảm, tính số tiền giảm, ghi từng mã và số tiền giảm vào đơn (xem DOC-04 MENU-BR-005)                                                                                                                                                                                                                                                                                        | Bước 4                                 |
| AF-4 | 7       | Khách được trả sau (ngoại lệ của quy tắc thu trước) | Nhân viên hoặc quản trị chọn trả sau, chọn lý do theo danh sách; hệ thống ghi người, giờ, ghi đơn ở trạng thái Chưa thu – Chờ pha, đưa vào danh sách chờ thu của ca (xem DOC-04 DON-BR-002, CA-BR-005). Khi khách trả, nhân viên mở đơn và làm tiếp từ bước 4; phải thu xong trước khi chốt ca                                                                                                                                                                                                     | Bước 9                                 |
| AF-5 | 2       | Khách là thành viên tích điểm (đợt 3)               | Nhân viên nhập số điện thoại; hệ thống gắn đơn với khách để tích điểm (KH-UC-002)                                                                                                                                                                                                                                                                                                                                                                                                                  | Bước 3                                 |
| AF-6 | 2       | Quán tặng món                                       | Nhân viên thêm dòng tặng vào chính bill của khách, chọn loại tặng theo danh sách; hệ thống ghi giá niêm yết, giảm đúng bằng giá niêm yết, thành tiền 0đ; vẫn tính lượng dùng và tiền nguyên liệu (xem DOC-04 DON-BR-006). Khách không có bill thì tạo bill mới chỉ có dòng tặng (đề xuất, câu 20); số phải trả 0đ thì đơn là Đã thu ngay, bỏ bước 4–7. Bill đã thu thì mở lại bill để thêm dòng, trạng thái đã thu không đổi                                                                                 | Bước 3, hoặc bước 8 nếu số phải trả 0đ |
| AF-7 | 2       | Một nguyên liệu của món hết hoặc thiếu              | Hệ thống báo nguyên liệu đã được báo hết (nếu có, MENU-UC-005). Nhân viên hỏi khách; khách đồng ý thì mặc định làm thiếu, nhân viên ghi trên dòng món nguyên liệu bị bỏ, "khách đồng ý", lý do theo danh sách. Hệ thống không tự thay; đổi (ví dụ topping này lấy topping khác) chỉ khi nhân viên chấp nhận và chọn thủ công, ghi nguyên liệu và lượng thay; chỉ nguyên liệu có dấu topping được thay (CR-022). Giá dòng giữ nguyên. Khách không đồng ý thì không bán món đó (xem DOC-04 DON-BR-008)                                                  | Bước 3                                 |
| AF-8 | 4       | Khách trả kết hợp tiền mặt và chuyển khoản          | Nhân viên ghi số tiền mặt nhận (được nhỏ hơn số phải trả), phần còn lại làm như AF-1; đơn ghi rõ số tiền mặt và số chuyển khoản; chỉ thành Đã thu khi tổng đã nhận bằng số phải trả (xem DOC-04 TT-BR-001, TT-BR-003)                                                                                                                                                                                                                                                                              | Bước 8                                 |
| AF-9 | 8 | In hoá đơn (CR-019) | Nhân viên bấm In; hệ thống tạo hoá đơn theo mẫu đang dùng (DON-UC-006) và gửi máy in, kể cả khi mất internet. In lại hoá đơn của đơn đã trả thì phiếu có chữ "In lại". Máy in không trả lời: báo không in được, đơn vẫn lưu (xem DOC-04 DON-BR-009) | Bước 9 |
| AF-10 | 1 | Bàn đã chọn đang có khách (CR-024) | Hệ thống hiện các nhóm đang ngồi ở bàn (giờ vào, số đơn). Nhân viên chọn gọi thêm cho một nhóm đang ngồi (đơn gắn nhóm đó, giờ vào không đổi) hoặc nhóm mới ngồi chung (giờ vào riêng); bàn chỉ có một nhóm thì chọn sẵn "gọi thêm" cho nhóm đó, nhân viên đổi được (đề xuất, câu 36) (xem DOC-04 DON-BR-010) | Bước 2 |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                                                                               | Hệ thống xử lý                                                                                                                                                                            | Kết thúc ở                             |
| ---- | ------- | ------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| EF-1 | 1       | Không có ca Đang mở                                                                         | Không cho ghi đơn, yêu cầu mở ca (CA-UC-001)                                                                                                                                              | Điều kiện sau khi thất bại             |
| EF-2 | 6       | Tiền đưa nhỏ hơn phần còn phải trả và khách không trả phần còn lại bằng chuyển khoản (AF-8) | Báo số còn thiếu, không cho xác nhận                                                                                                                                                      | Quay lại bước 5                        |
| EF-3 | AF-1    | Tiền chưa về                                                                                | Nhân viên không xác nhận; đơn giữ Chờ thanh toán, không vào hàng chờ pha; nhân viên đổi sang tiền mặt (bước 4) hoặc huỷ đơn (như EF-4). Tiền về dư hoặc thiếu xử lý ở AF-1                | Bước 4 hoặc điều kiện sau khi thất bại |
| EF-4 | 7       | Khách bỏ không mua trước khi thu                                                            | Nhân viên huỷ đơn, bắt buộc chọn lý do (xem DOC-04 DON-BR-003; quản trị không tắt được lý do này); hệ thống ghi đơn Đã huỷ kèm lý do, người và giờ, không xoá đơn, không vào hàng chờ pha | Điều kiện sau khi thất bại             |
| EF-5 | 2       | Món có pha chế chưa có công thức hợp lệ cho hình thức đã chọn                               | Không cho thêm món với hình thức đó vào đơn (xem DOC-04 MENU-BR-002); quản trị khai báo ở MENU-UC-002                                                                                     | Quay lại bước 2                        |
| EF-6 | 2       | Món đang được báo hết                                                                       | Không cho thêm món vào đơn (xem DOC-04 MENU-BR-007)                                                                                                                                       | Quay lại bước 2                        |

### DON-UC-002 — Pha món và đánh dấu xong (đầy đủ)

| Trường                         | Nội dung                                                                                                                                                                                                        |
| ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính                 | ACT-002                                                                                                                                                                                                         |
| Tác nhân phụ                   | Không có                                                                                                                                                                                                        |
| Mục tiêu                       | Pha đúng công thức và biết món nào còn chờ, món nào xong                                                                                                                                                        |
| Kích hoạt (Trigger)            | Hàng chờ pha có món mới                                                                                                                                                                                         |
| Điều kiện trước (Precondition) | Món thuộc đơn ở trạng thái Đã thu – Chờ pha, hoặc Chưa thu – Chờ pha (AF-4 của DON-UC-001), hoặc đơn QR đã được xác nhận (DON-UC-004), hoặc là dòng tặng vừa thêm vào bill, hoặc ly làm lại vừa ghi (AF-2)      |
| Điều kiện sau khi thành công   | Món ở trạng thái Đã xong với giờ xong, người pha; đơn chuyển Hoàn tất khi mọi món đã xong; có dòng dùng nguyên liệu theo công thức thực của dòng món, gắn mã đơn (không gồm nguyên liệu tự kiểm soát) |
| Điều kiện sau khi thất bại     | Món vẫn ở trạng thái Chờ pha; kho không bị trừ                                                                                                                                                                  |
| Ưu tiên · Tần suất             | Must · khoảng 30 đơn, 40–60 món mỗi ngày (suy từ A-001)                                                                                                                                                         |
| Đợt | 1 |
| Trace | DON-BRD-002, MENU-BRD-002, KHO-BRD-002, KHO-BRD-004, DON-BRD-006 |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                                                                                                                                                  | Quy tắc (BR)           |
| ---- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------- |
| 1    | Hệ thống | Hệ thống hiện các món chờ pha theo thứ tự thời gian, kèm số bàn hoặc mang đi, ghi chú, thời gian đã chờ                                                                                                                    |                        |
| 2    | ACT-002  | Nhân viên chọn món để pha                                                                                                                                                                                                  |                        |
| 3    | Hệ thống | Hệ thống kiểm đơn của món được phép pha                                                                                                                                                                                    | DON-BR-002, DON-BR-001 |
| 4    | Hệ thống | Hệ thống hiện công thức thực của dòng món (công thức lúc bán, cộng tuỳ chọn gia giảm và thay, bỏ nguyên liệu): nguyên liệu, định lượng, các bước (xem DOC-04 KHO-BR-006)                                                   |                        |
| 5    | ACT-002  | Nhân viên pha xong và đánh dấu món đã xong                                                                                                                                                                                 |                        |
| 6    | Hệ thống | Hệ thống ghi giờ xong, người pha; ghi thêm dòng dùng nguyên liệu theo công thức thực, gắn mã đơn, chỉ ghi thêm; nguyên liệu loại "nhân viên tự kiểm soát" không ghi dòng dùng (xem DOC-04 KHO-BR-006, KHO-BR-016) | KHO-BR-001             |
| 7    | Hệ thống | Hệ thống chuyển đơn sang Hoàn tất khi mọi món đã xong. Đơn Hoàn tất được thêm dòng tặng thì mở lại để pha (đề xuất, câu 13); ly làm lại vào hàng chờ pha theo bản ghi riêng, không mở lại bill                             |                        |

**Luồng thay thế**

| ID   | Từ bước                          | Điều kiện                                                                        | Các bước                                                                                                                                                                                                                                                                                                                                                                                                                       | Quay về                       |
| ---- | -------------------------------- | -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------- |
| AF-1 | 5                                | Đơn còn món khác chưa pha                                                        | Hệ thống giữ đơn ở Chờ pha với các món còn lại                                                                                                                                                                                                                                                                                                                                                                                 | Bước 2                        |
| AF-2 | 5                                | Pha hỏng, khách làm đổ hoặc làm bù, phải làm lại                                 | Nhân viên ghi bản ghi làm lại riêng gắn đơn gốc và dòng món gốc: lý do theo danh sách (luôn bắt buộc, CR-015), người làm, giờ. Không thêm dòng vào bill, không ra bill cho khách; đơn gốc thuộc ca đã chốt vẫn ghi được ở ca đang mở (xem DOC-04 DON-BR-007). Ly làm lại vào hàng chờ pha, trừ kho khi đánh dấu xong. Ly pha sai bị bỏ trước khi đánh dấu xong thì ghi thêm lượng đã dùng ở KHO-UC-003; ly đã xong không trừ lại | Bước 2                        |
| AF-3 | 2                                | Khách huỷ món chưa pha                                                           | Nhân viên huỷ món và chọn lý do theo danh sách (bắt buộc, quản trị không tắt được); hệ thống ghi dòng huỷ và khoản hoàn tiền vào quỹ ca. Ai được duyệt hoàn tiền: TBD (câu 3)                                                                                                                                                                                                                                                  | Kết thúc                      |
| AF-4 | 4                                | Phát hiện hết hoặc thiếu nguyên liệu lúc pha                                     | Nhân viên hỏi khách; khách đồng ý thì làm thiếu (hoặc đổi thủ công), ghi trên dòng món như DON-UC-001/AF-7, chỉ thay nguyên liệu có dấu topping (xem DOC-04 DON-BR-008). Khách không đồng ý thì huỷ dòng món như AF-3                                                                                                                                                                                                                                               | Bước 4, hoặc kết thúc nếu huỷ |
| AF-5 | 1 (hoặc bất kỳ lúc nào trong ca) | Lỗi tạm thời: đã thu tiền nhưng quên làm món, hoặc đã làm món nhưng quên ghi đơn | Nhân viên chọn ghi lỗi tạm thời, chọn trường hợp, đơn liên quan (nếu có), lý do theo danh sách; hệ thống ghi người, giờ, trạng thái Chưa đóng. Khi xử lý xong, nhân viên đóng lỗi kèm cách xử lý (làm bù, hoàn tiền, ghi bổ sung đơn, ghi nhầm); lỗi phải đóng trước khi chốt ca (TT-UC-002/EF-3) (xem DOC-04 DON-BR-005)                                                                                                      | Bước 1                        |
| AF-6 | 1 | In phiếu pha (CR-019) | Nhân viên bấm In ở món chờ pha; hệ thống in phiếu pha theo mẫu đang dùng (DON-UC-006): mã đơn, bàn hoặc mang đi, món, lựa chọn gia giảm, ghi chú. Máy in không trả lời: báo không in được, món vẫn ở hàng chờ (xem DOC-04 DON-BR-009) | Bước 2 |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                                                                                                    | Hệ thống xử lý                                                                                                                                                                            | Kết thúc ở                 |
| ---- | ------- | ---------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- |
| EF-1 | 3       | Đơn ở Chờ thanh toán (chưa thu, không phải trả sau được cho phép)                                                | Không cho pha, báo đơn chưa thu                                                                                                                                                           | Điều kiện sau khi thất bại |
| EF-2 | 3       | Đơn QR chưa được nhân viên xác nhận                                                                              | Không cho pha, chuyển tới bước xác nhận của DON-UC-004                                                                                                                                    | Điều kiện sau khi thất bại |
| EF-3 | 4 | Món có pha chế trong hàng chờ không có công thức (không xảy ra ở luồng bình thường vì đã chặn ở DON-UC-001/EF-5; ví dụ đơn QR) | Hệ thống báo thiếu công thức cho quản trị (MENU-UC-002). Nhân viên ghi công thức tạm (chọn nguyên liệu, lượng) cho riêng dòng món đó rồi pha; công thức tạm không thành công thức của món; dòng vào danh sách riêng cho quản trị (xem DOC-04 MENU-BR-002, KHO-BR-008; CR-016) | Bước 5 |

### DON-UC-003 — Theo dõi trạng thái bàn (đầy đủ)

Viết lại đầy đủ ở 0.8 (CR-024, CR-025). Không nhắc bàn có khách ngồi lâu (CR-020).

| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-002 |
| Tác nhân phụ | Không có |
| Mục tiêu | Biết đúng bàn nào đang có khách, nhóm khách nào ngồi ở bàn nào, từ lúc nào |
| Kích hoạt (Trigger) | Một đơn tại quán được ghi cho bàn (DON-UC-001 bước 8), hoặc một nhóm khách về |
| Điều kiện trước (Precondition) | Đã đăng nhập; có ca Đang mở trên máy quầy (CA-UC-001) |
| Điều kiện sau khi thành công | Mỗi bàn đúng trạng thái Trống hoặc Có khách; mỗi nhóm có các bàn của nhóm, giờ vào, giờ ra (khi đã về), các đơn của nhóm, người và giờ thao tác. Giờ vào, giờ ra chỉ hiện trong phần mềm của quán, không hiện cho khách |
| Điều kiện sau khi thất bại | Trạng thái bàn và nhóm không đổi |
| Ưu tiên · Tần suất | Must · khoảng 30 lần mỗi ngày (A-001) |
| Đợt | 1 |
| Trace | DON-BRD-003 |

**Luồng chính**

| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | Hệ thống | Khi một đơn tại quán được ghi cho bàn đang Trống, hệ thống tạo nhóm khách mới gắn bàn đó, ghi giờ vào của nhóm bằng giờ ghi đơn và chuyển bàn sang Có khách | DON-BR-010 |
| 2 | Hệ thống | Hệ thống hiện trạng thái của 12 bàn: Trống hoặc Có khách; bàn Có khách kèm giờ vào, thời gian ngồi (tính từ giờ vào sớm nhất của nhóm còn ngồi) và số nhóm; cùng dữ liệu ở màn Bán hàng (bàn tô màu, số phút) và màn tổng quan (DON-UC-007) | DON-BR-010 |
| 3 | ACT-002 | Khi khách về, nhân viên chọn bàn, chọn nhóm đã về (bàn chỉ có một nhóm thì chọn sẵn nhóm đó) và xác nhận | |
| 4 | Hệ thống | Hệ thống ghi giờ ra cho nhóm, người, giờ thao tác; bàn không còn nhóm nào chưa về thì chuyển Trống | DON-BR-010, CA-BR-001 |

**Luồng thay thế**

| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 1 | Bàn đã chọn đang Có khách (CR-024) | Nhân viên chọn gọi thêm cho một nhóm đang ngồi hoặc nhóm mới ngồi chung (DON-UC-001/AF-10). Gọi thêm: đơn gắn nhóm đó, giờ vào không đổi. Nhóm mới: tạo nhóm mới gắn bàn đó với giờ vào riêng; bàn vẫn Có khách | Bước 2 |
| AF-2 | 1 | Nhóm đông ghép bàn (CR-024) | Nhân viên chọn nhiều số bàn khi ghi đơn (DON-UC-001 bước 1); hệ thống tạo một nhóm gắn mọi bàn đó, mọi bàn chuyển Có khách; đơn và phiếu pha ghi đủ các số bàn | Bước 2 |
| AF-3 | 3 | Nhóm ghép nhiều bàn về | Hệ thống ghi giờ ra cho nhóm; mỗi bàn của nhóm chuyển Trống nếu không còn nhóm nào khác chưa về | Kết thúc |
| AF-4 | 3 | Nhóm đã về còn đơn chưa thu (Chờ thanh toán hoặc trả sau) | Hệ thống báo "Bàn còn đơn chưa thu tiền. Thu tiền trước khi đánh dấu trống." (DOC-19); nhân viên thu tiền (DON-UC-001 từ bước 4) rồi đánh dấu nhóm về. Chặn hay chỉ cảnh báo: đề xuất chặn tới khi thu xong (câu 35) (xem DOC-04 DON-BR-002) | Bước 3 |

**Luồng ngoại lệ**

| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 1 | Không có ca Đang mở | Không ghi được đơn (DON-UC-001/EF-1); trạng thái bàn không đổi | Điều kiện sau khi thất bại |
| EF-2 | 4 | Đánh dấu nhầm nhóm đã về | Hệ thống không xoá giờ ra đã ghi; nhân viên (mọi người đang đăng nhập, không cần cấp quyền) mở lại nhóm kèm lý do theo danh sách, hệ thống ghi người, giờ và chuyển bàn về Có khách (câu 37) | Bước 2 |

### DON-UC-004 — Gọi món qua QR bàn (rút gọn)

| Trường         | Nội dung                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính | ACT-003                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Tóm tắt        | Khách quét QR dán ở bàn, xem menu, chọn món và tuỳ chọn gia giảm (đề xuất; xem DOC-04 MENU-BR-006) rồi gửi; hệ thống tạo đơn ở trạng thái Chờ xác nhận gắn đúng số bàn và báo cho máy quầy. Nhân viên (ACT-002) đến bàn hoặc nhìn bàn, xác nhận đơn và thu tiền theo DON-UC-001 bước 4; chỉ khi đó đơn mới vào hàng chờ pha (DON-BR-001, DON-BR-002). Đơn không có khách ở bàn hoặc khách không nhận thì nhân viên từ chối, hệ thống ghi Đã huỷ kèm lý do. Mất internet thì QR chỉ báo "gọi tại quầy". Cách trả tiền cho đơn QR: TBD (câu 11) |
| Đợt            | 3                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Trace          | DON-BRD-004                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |

### DON-UC-005 — Lưu trữ đơn cũ (rút gọn)

| Trường         | Nội dung                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính | ACT-001                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Tóm tắt        | Quản trị hoặc nhân viên được cấp quyền chọn khoảng thời gian cần lưu trữ để giảm dung lượng. Hệ thống chuyển các đơn trong khoảng đó vào kho lưu trữ, giữ nguyên mã và nội dung, ghi người, giờ, khoảng thời gian; lưu trữ không phải xoá (xem DOC-04 DON-BR-003). Đơn thuộc ca chưa chốt không được lưu trữ (đề xuất). Nhân viên chưa được cấp quyền lưu trữ thì không làm được. Đơn đã lưu trữ vẫn tra cứu, vào báo cáo và lấy lại được |
| Đợt            | 1 (đề xuất, câu 21)                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Trace          | DON-BRD-001, CA-BRD-001                                                                                                                                                                                                                                                                                                                                                                                                                   |

### DON-UC-006 — Sửa mẫu phiếu in (đầy đủ)

| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tác nhân phụ | Không có |
| Mục tiêu | Hoá đơn và phiếu pha in ra đúng thông tin của quán |
| Kích hoạt (Trigger) | Quản trị muốn đổi dòng chữ cố định trên hoá đơn hoặc phiếu pha (tên quán, địa chỉ, số điện thoại, lời cảm ơn) |
| Điều kiện trước (Precondition) | Người đăng nhập có vai trò Quản trị (xem DOC-04 CA-BR-007) |
| Điều kiện sau khi thành công | Mẫu mới lưu với người, giờ, nội dung trước và sau; phiếu in sau giờ lưu dùng mẫu mới |
| Điều kiện sau khi thất bại | Mẫu cũ giữ nguyên |
| Ưu tiên · Tần suất | Must · vài lần mỗi năm (ước lượng) |
| Đợt | 1 |
| Trace | DON-BRD-006 |

**Luồng chính**

| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-001 | Quản trị chọn mẫu hoá đơn hoặc mẫu phiếu pha | |
| 2 | Hệ thống | Hệ thống hiện nội dung đang dùng (lần đầu là mẫu mặc định có sẵn khi cài) và bản xem trước | DON-BR-009 |
| 3 | ACT-001 | Quản trị sửa các dòng chữ cố định | |
| 4 | Hệ thống | Hệ thống hiện lại bản xem trước theo nội dung mới | DON-BR-009 |
| 5 | ACT-001 | Quản trị xác nhận lưu | |
| 6 | Hệ thống | Hệ thống lưu mẫu, ghi người, giờ, nội dung trước và sau; mẫu áp cho phiếu in sau giờ lưu | DON-BR-009, CA-BR-001 |

**Luồng thay thế**

| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 5 | Quản trị bỏ không lưu | Hệ thống giữ mẫu cũ | Kết thúc |

**Luồng ngoại lệ**

| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 1 | Người đăng nhập không có vai trò Quản trị | Từ chối, ghi nhật ký (xem DOC-04 CA-BR-007) | Điều kiện sau khi thất bại |
| EF-2 | 5 | Mất điện hoặc tắt máy trước khi lưu xong | Mẫu cũ giữ nguyên, không lưu nửa chừng | Điều kiện sau khi thất bại |

### DON-UC-007 — Xem tổng quan quán (đầy đủ)

Mới ở 0.8 (CR-025). Ở 0.10 bỏ EF-2 (ẩn tiền mặt dự kiến) vì câu 34 đã chốt mọi người đăng nhập đều xem (biên tập theo CR-026, giữ `ok`).

| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-002 |
| Tác nhân phụ | Không có (ACT-001 xem được như nhân viên) |
| Mục tiêu | Nắm mọi tình hình trong quán trên một màn mà không phải mở từng màn |
| Kích hoạt (Trigger) | Nhân viên hoặc quản trị mở màn Tổng quan quán |
| Điều kiện trước (Precondition) | Đã đăng nhập (CA-UC-001) |
| Điều kiện sau khi thành công | Hiện tổng quan tại thời điểm xem; dữ liệu không đổi (màn chỉ xem) |
| Điều kiện sau khi thất bại | Không hiện tổng quan; dữ liệu không đổi |
| Ưu tiên · Tần suất | Must · nhiều lần mỗi ca (ước lượng) |
| Đợt | 1 (phần nguyên liệu sắp hết có số liệu từ đợt 2) |
| Trace | DON-BRD-007, DON-BRD-003 |

**Luồng chính**

| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-002 | Nhân viên chọn Tổng quan | |
| 2 | Hệ thống | Hệ thống hiện 12 bàn: Trống hoặc Có khách; bàn Có khách kèm giờ vào, thời gian ngồi, tổng tiền các đơn của các nhóm đang ngồi (DON-UC-003) | DON-BR-010 |
| 3 | Hệ thống | Hệ thống hiện số đơn còn món chờ pha và số món chờ pha | |
| 4 | Hệ thống | Hệ thống hiện đơn chưa thu của ca đang mở (Chờ thanh toán, Chưa thu – trả sau): số đơn và tổng tiền còn phải thu | DON-BR-002 |
| 5 | Hệ thống | Hệ thống hiện ca đang mở (giờ mở, người chịu trách nhiệm) và tiền mặt dự kiến = đầu ca + thu tiền mặt − chi tiền mặt tính tới lúc xem | TT-BR-004 |
| 6 | Hệ thống | Hệ thống hiện món và nguyên liệu đang báo hết (MENU-UC-005) | MENU-BR-007 |
| 7 | Hệ thống | Hệ thống hiện nguyên liệu sắp hết theo cảnh báo của KHO-UC-005 | KHO-BR-013 |
| 8 | Hệ thống | Hệ thống tự cập nhật số liệu khi có thao tác mới (ghi đơn, thu tiền, pha xong, báo hết, đánh dấu nhóm về) mà nhân viên không phải mở lại màn | |

**Luồng thay thế**

| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 2 | Nhân viên bấm một bàn | Hệ thống hiện các nhóm và đơn của bàn; nhân viên chọn ghi đơn cho bàn (DON-UC-001, bàn đã chọn sẵn) hoặc đánh dấu nhóm về (DON-UC-003 bước 3) | Bước 2 |
| AF-2 | 3 | Nhân viên bấm Mở Chờ pha | Hệ thống mở hàng chờ pha (DON-UC-002 bước 1) | Kết thúc |
| AF-3 | 4 | Chưa có ca Đang mở | Hệ thống ghi "Chưa mở ca"; không hiện đơn chưa thu và tiền mặt dự kiến | Bước 6 |
| AF-4 | 7 | Chưa có cảnh báo sắp hết (KHO-UC-005 làm ở đợt 2) hoặc không mặt hàng nào sắp hết | Ô nguyên liệu sắp hết để trống | Bước 8 |

**Luồng ngoại lệ**

| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 1 | Chưa đăng nhập | Không hiện tổng quan, yêu cầu đăng nhập (CA-UC-001) | Điều kiện sau khi thất bại |

### TT-UC-001 — Ghi khoản chi từ quỹ ca (đầy đủ)

| Trường                         | Nội dung                                                                                                |
| ------------------------------ | ------------------------------------------------------------------------------------------------------- |
| Tác nhân chính                 | ACT-002                                                                                                 |
| Tác nhân phụ                   | ACT-001 hoặc nhân viên được cấp quyền duyệt chi (duyệt khi vượt ngưỡng)                                 |
| Mục tiêu                       | Mọi khoản tiền mặt lấy ra khỏi quỹ trong ca đều có số tiền, mục đích, người lấy                         |
| Kích hoạt (Trigger)            | Nhân viên lấy tiền quỹ để mua đá, trái cây, đồ dùng gấp hoặc trả tiền giao hàng                         |
| Điều kiện trước (Precondition) | Có ca Đang mở                                                                                           |
| Điều kiện sau khi thành công   | Ca có thêm một khoản chi với số tiền, mục đích, người làm, giờ; tiền mặt phải có của ca giảm đúng số đó |
| Điều kiện sau khi thất bại     | Quỹ ca không đổi                                                                                        |
| Ưu tiên · Tần suất             | Must · 0–3 lần mỗi ngày                                                                                 |
| Đợt                            | 1                                                                                                       |
| Trace                          | TT-BRD-004                                                                                              |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                                                            | Quy tắc (BR) |
| ---- | -------- | ------------------------------------------------------------------------------------------------------------------------------------ | ------------ |
| 1    | ACT-002  | Nhân viên chọn ghi khoản chi                                                                                                         |              |
| 2    | ACT-002  | Nhân viên nhập số tiền, người nhận tiền; chọn mục đích (lý do khoản chi) theo danh sách, ghi chú thêm nếu cần (xem DOC-04 CA-BR-005) |              |
| 3    | Hệ thống | Hệ thống kiểm số tiền dương, không lớn hơn tiền mặt phải có của ca, không vượt ngưỡng nhân viên được tự chi                          | xem DOC-04 TT-BR-005  |
| 4    | ACT-002  | Nhân viên xác nhận                                                                                                                   |              |
| 5    | Hệ thống | Hệ thống ghi khoản chi vào ca đang mở, chỉ ghi thêm                                                                                  |              |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                                 | Các bước                                                                                                                 | Quay về  |
| ---- | ------- | ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ | -------- |
| AF-1 | 3       | Số tiền vượt ngưỡng nhân viên được tự chi | Người có quyền duyệt chi nhập tài khoản và mật khẩu để duyệt (đề xuất: không tự duyệt khoản của mình, câu 28); hệ thống ghi người duyệt | Bước 4   |
| AF-2 | 5       | Khoản chi là mua nguyên liệu (từ đợt 1, CR-026) | Hệ thống gợi ý ghi phiếu nhập hàng (KHO-UC-001) gắn với khoản chi này                                                    | Kết thúc |
| AF-3 | 1 | Quản trị muốn đổi ngưỡng tự chi | Quản trị nhập số tiền; hệ thống lưu, ghi người và giờ (xem DOC-04 TT-BR-005) | Kết thúc |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                                         | Hệ thống xử lý                                             | Kết thúc ở                 |
| ---- | ------- | ----------------------------------------------------- | ---------------------------------------------------------- | -------------------------- |
| EF-1 | 3       | Số tiền không hợp lệ hoặc lớn hơn tiền mặt phải có    | Báo lỗi, không lưu                                         | Quay lại bước 2            |
| EF-2 | AF-1    | Người duyệt không đồng ý, không có quyền hoặc sai mật khẩu | Không lưu khoản chi                                        | Điều kiện sau khi thất bại |
| EF-3 | 5       | Ghi sai sau khi đã lưu                                | Không sửa dòng cũ; nhân viên ghi dòng điều chỉnh kèm lý do | Kết thúc                   |

### TT-UC-002 — Chốt ca và đối soát quỹ (đầy đủ)

| Trường                         | Nội dung                                                                                                                                                                   |
| ------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính                 | ACT-002                                                                                                                                                                    |
| Tác nhân phụ                   | Không có                                                                                                                                                                   |
| Mục tiêu                       | Biết ca thu bao nhiêu theo từng nguồn, chi bao nhiêu, đếm thực bao nhiêu, lệch bao nhiêu và vì sao; biết nguyên liệu bán ra, đã dùng, còn lại và chênh theo số lượng (CR-026)                                                                         |
| Kích hoạt (Trigger)            | Hết ca hoặc đóng cửa                                                                                                                                                       |
| Điều kiện trước (Precondition) | Có ca Đang mở; người chốt thuộc danh sách người chịu trách nhiệm ca hoặc là người có quyền chốt ca của người khác                                                          |
| Điều kiện sau khi thành công   | Ca ở trạng thái Đã chốt với tiền đầu ca, thu tiền mặt, thu chuyển khoản theo tài khoản nhận, chi, tiền phải có, đếm thực, lệch, lý do lệch, người chốt, giờ; có báo cáo ca; có bảng số lượng (số đếm, chênh, lý do) chờ người có quyền đối soát xác nhận |
| Điều kiện sau khi thất bại     | Ca vẫn Đang mở; số đếm chưa lưu                                                                                                                                            |
| Ưu tiên · Tần suất             | Must · 1–2 lần mỗi ngày                                                                                                                                                    |
| Đợt                            | 1                                                                                                                                                                          |
| Trace | TT-BRD-004, TT-BRD-002, KHO-BRD-008, KHO-BRD-009 |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                                                                                                                                                   | Quy tắc (BR) |
| ---- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| 1    | ACT-002  | Nhân viên chọn chốt ca                                                                                                                                                                                                      |              |
| 2    | Hệ thống | Hệ thống kiểm ca không còn đơn Chờ thanh toán hoặc Chưa thu, không còn món Chờ pha (xem DOC-04 KHO-BR-019)                                                                                                                                                                 |              |
| 3    | Hệ thống | Hệ thống tính tiền mặt phải có (đầu ca + thu tiền mặt − chi tiền mặt; chi tiền mặt gồm khoản chi, tiền trả lại khi chuyển khoản dư, hoàn tiền khi huỷ) và tổng chuyển khoản theo từng tài khoản nhận (xem DOC-04 TT-BR-004) |              |
| 4    | ACT-002  | Nhân viên đếm tiền mặt và nhập số đếm thực                                                                                                                                                                                  |              |
| 5    | Hệ thống | Hệ thống tính lệch = đếm thực − tiền mặt phải có                                                                                                                                                                            |              |
| 5a | Hệ thống | Hệ thống hiện bảng số lượng của ca: số bán ra theo món; với từng nguyên liệu: đã dùng trong ca, còn lại theo hệ thống; không hiện số tiền nào (xem DOC-04 CA-BR-010) | KHO-BR-019, CA-BR-010 |
| 5b | ACT-002 | Nhân viên đếm mọi nguyên liệu và nhập số còn (đơn vị gốc hoặc đơn vị mua, 1 chữ số thập phân); nguyên liệu tự kiểm soát (gồm trà ủ) báo còn, đã hết, đã dùng như KHO-UC-009 | KHO-BR-019 |
| 5c | Hệ thống | Hệ thống tính chênh = số đếm − còn lại theo hệ thống, hiện lượng chênh và đánh dấu chênh vượt mức cho phép (xem DOC-04 KHO-BR-015) | KHO-BR-019, KHO-BR-002 |
| 5d | ACT-002 | Nhân viên chọn lý do theo danh sách cho nguyên liệu có chênh khác 0, kể cả trong mức cho phép (loại "chênh số đếm khi chốt ca", mặc định bật; DOC-04 câu 46a); chênh vượt mức thì lý do luôn bắt buộc | KHO-BR-002 |
| 5e | Hệ thống | Hệ thống lưu số đếm, chênh, lý do, người, giờ đếm cùng ca ở trạng thái chờ xác nhận; chưa điều chỉnh tồn (KHO-UC-004/AF-4) | KHO-BR-019 |
| 6    | ACT-002  | Nhân viên xác nhận chốt                                                                                                                                                                                                     |              |
| 7    | Hệ thống | Hệ thống ghi ca Đã chốt; ca đã chốt không ghi thêm, sai sót ghi vào ca đang mở kèm ghi chú trỏ về ca cũ (xem DOC-04 CA-BR-004)                                                                                              |              |
| 8    | Hệ thống | Hệ thống lập báo cáo ca: số đơn, doanh thu theo món, theo hình thức, theo cách trả, khoản chi, lệch; phần số lượng: bán ra theo món, đã dùng, còn lại, số đếm, chênh, lý do của từng nguyên liệu (không có tiền vốn); báo cáo ngày gộp các báo cáo ca ở TT-UC-004                                                                                                                         |              |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                                                | Các bước                                                                                                                                                             | Quay về |
| ---- | ------- | -------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| AF-1 | 5       | Lệch khác 0                                              | Hệ thống bắt chọn lý do theo danh sách, không có ngưỡng bỏ qua và không tắt được (xem DOC-04 TT-BR-004, CA-BR-005)                                                   | Bước 6  |
| AF-2 | 2       | Còn đơn chưa thu                                         | Hệ thống hiện danh sách. Đơn trả sau phải thu xong trước khi chốt (xem DOC-04 DON-BR-002); đơn Chờ thanh toán thì thu tiền (DON-UC-001 từ bước 4) hoặc huỷ kèm lý do | Bước 2  |
| AF-3 | 3       | Có khoản chuyển khoản không thấy trên ứng dụng ngân hàng | Nhân viên đánh dấu khoản đó cần kiểm và ghi lý do; hệ thống đưa vào báo cáo ca để quản trị xem                                                                       | Bước 4  |
| AF-4 | 1 | Còn nguyên liệu tự kiểm soát chưa báo kể từ lần báo trước, hoặc có mặt hàng đã tới lịch đếm mà chưa đối soát | Hệ thống nhắc (KHO-UC-009, KHO-UC-004); nhân viên báo ngay hoặc bỏ qua; không chặn chốt ca, không dùng mốc ngày cố định (xem DOC-04 KHO-BR-017, KHO-BR-012; CR-014) | Bước 2 |
| AF-5 | 6 | Còn nguyên liệu chưa đếm ở bảng số lượng | Hệ thống nhắc số nguyên liệu chưa đếm; nhân viên đếm tiếp (bước 5b) hoặc vẫn xác nhận chốt; nguyên liệu chưa đếm không có số đếm, tồn không đổi (xem DOC-04 KHO-BR-019; CR-026 câu D) | Bước 6 |
| AF-6 | 2 | Còn món Chờ pha | Hệ thống không cho đếm nguyên liệu và không cho chốt ca, báo số món đang chờ pha (tồn tính chưa trừ hết); nhân viên mở hàng chờ pha, pha xong (DON-UC-002) hoặc huỷ món kèm lý do (DON-UC-002/AF-3) (xem DOC-04 KHO-BR-019; chủ quán, DOC-04 câu 46c) | Bước 2 |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                                                                                  | Hệ thống xử lý                                                                                                                                | Kết thúc ở                 |
| ---- | ------- | ---------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- |
| EF-1 | 1       | Người đăng nhập không thuộc người chịu trách nhiệm ca và không có quyền chốt ca của người khác | Từ chối, ghi nhật ký                                                                                                                          | Điều kiện sau khi thất bại |
| EF-2 | 6       | Mất điện hoặc tắt máy trước khi xác nhận                                                       | Ca vẫn Đang mở, khi mở lại làm từ bước 1                                                                                                      | Điều kiện sau khi thất bại |
| EF-3 | 2       | Còn lỗi tạm thời chưa đóng (đã thu quên làm, hoặc đã làm quên ghi đơn)                         | Không cho chốt; hiện danh sách; nhân viên đóng từng lỗi kèm cách xử lý (làm bù, hoàn tiền, ghi bổ sung đơn, ghi nhầm) (xem DOC-04 DON-BR-005) | Quay lại bước 2            |
| EF-4 | 5d | Nguyên liệu có chênh vượt mức mà chưa có lý do | Không lưu số đếm của nguyên liệu đó; nhân viên chọn lý do, hoặc xoá số đếm (coi như chưa đếm, AF-5) | Quay lại bước 5d |

### TT-UC-003 — Tự xác nhận chuyển khoản (rút gọn)

| Trường         | Nội dung                                                                                                                                                                                                                                                                                                                                                                                                               |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính | ACT-004                                                                                                                                                                                                                                                                                                                                                                                                                |
| Tóm tắt        | Khi tiền về tài khoản quán, dịch vụ báo biến động số dư gửi số tiền, nội dung, giờ. Hệ thống tìm đơn Chờ thanh toán có mã đơn trong nội dung và đúng số tiền, chuyển đơn sang Đã thu – Chờ pha (DON-UC-001 bước 8). Không khớp mã hoặc lệch số tiền thì hệ thống không tự đổi, đưa khoản tiền vào danh sách cần nhân viên kiểm. Mất internet hoặc dịch vụ không trả lời thì nhân viên xác nhận tay như DON-UC-001/AF-1 |
| Đợt            | 3                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Trace          | TT-BRD-003                                                                                                                                                                                                                                                                                                                                                                                                             |

### TT-UC-004 — Xem báo cáo ngày (đầy đủ)

| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tác nhân phụ | ACT-002 (xem số lượng đã bán theo món và doanh thu không cần cấp quyền; phần còn lại khi được cấp quyền xem báo cáo mọi ca) |
| Mục tiêu | Biết số liệu cả ngày mà không phải cộng tay từng ca |
| Kích hoạt (Trigger) | Quản trị muốn xem kết quả bán của một ngày |
| Điều kiện trước (Precondition) | Đã đăng nhập. Phần số lượng đã bán và doanh thu: mọi người (CR-026 câu E); phần còn lại: quản trị hoặc người có quyền xem báo cáo mọi ca (xem DOC-04 CA-BR-003 việc 16, TT-BR-006; chủ quán, DOC-04 câu 47) |
| Điều kiện sau khi thành công | Hiện báo cáo ngày; dữ liệu không đổi |
| Điều kiện sau khi thất bại | Không hiện báo cáo; dữ liệu không đổi |
| Ưu tiên · Tần suất | Must · khoảng 1 lần mỗi ngày |
| Đợt | 1 |
| Trace | TT-BRD-005 |

**Luồng chính**

| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-001 | Quản trị (hoặc nhân viên) chọn ngày | |
| 2 | Hệ thống | Hệ thống lấy các ca đã chốt có giờ mở ca trong ngày đó và cộng số liệu báo cáo ca (TT-UC-002 bước 8) | TT-BR-006 |
| 3 | Hệ thống | Hệ thống hiện báo cáo ngày: số đơn, doanh thu theo món, theo hình thức, theo cách trả, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm; không có giá vốn, lãi (xem DOC-04 CA-BR-010) | TT-BR-006 |

**Luồng thay thế**

| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 2 | Ngày không có ca (quán nghỉ) | Hệ thống ghi "không có ca" | Kết thúc |
| AF-2 | 2 | Có ca mở trong ngày còn Đang mở | Hệ thống ghi ca đó chưa chốt, không cộng vào báo cáo | Bước 3 |
| AF-3 | 3 | Người đăng nhập không có quyền xem báo cáo mọi ca | Hệ thống chỉ hiện số lượng đã bán theo món và doanh thu (theo món, theo hình thức, theo cách trả); ẩn số đơn, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm (chủ quán, DOC-04 câu 47; CR-026 câu E; chủ quán quyết trong chat 2026-12-08) | Kết thúc |

**Luồng ngoại lệ**

| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 1 | Chưa đăng nhập | Không hiện báo cáo, yêu cầu đăng nhập (CA-UC-001) | Điều kiện sau khi thất bại |

### TT-UC-005 — Khai báo tài khoản nhận chuyển khoản (đầy đủ)

| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tác nhân phụ | Không có |
| Mục tiêu | Mã VietQR và việc xác nhận tiền về dùng đúng tài khoản của quán |
| Kích hoạt (Trigger) | Trước khi bán lần đầu, hoặc khi quán đổi tài khoản nhận |
| Điều kiện trước (Precondition) | Người đăng nhập có vai trò Quản trị (xem DOC-04 CA-BR-007) |
| Điều kiện sau khi thành công | Danh sách tài khoản nhận (tối đa 3) lưu với người, giờ, nội dung trước và sau |
| Điều kiện sau khi thất bại | Danh sách cũ giữ nguyên |
| Ưu tiên · Tần suất | Must · vài lần mỗi năm (ước lượng) |
| Đợt | 1 |
| Trace | TT-BRD-002 |

**Luồng chính**

| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-001 | Quản trị mở danh sách tài khoản nhận | |
| 2 | Hệ thống | Hệ thống hiện các tài khoản đang có (tối đa 3) | TT-BR-002 |
| 3 | ACT-001 | Quản trị thêm hoặc sửa một tài khoản: ngân hàng, số tài khoản, tên chủ tài khoản | |
| 4 | Hệ thống | Hệ thống kiểm không để trống, không trùng tài khoản đã có, không quá 3 tài khoản | TT-BR-002 |
| 5 | ACT-001 | Quản trị xác nhận lưu | |
| 6 | Hệ thống | Hệ thống lưu, ghi người, giờ, nội dung trước và sau; tài khoản dùng cho mã VietQR và để chọn khi xác nhận tiền về từ giờ lưu (DON-UC-001/AF-1) | TT-BR-002, CA-BR-001 |

**Luồng thay thế**

| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 3 | Quản trị bỏ một tài khoản không dùng nữa (đề xuất) | Hệ thống bỏ tài khoản khỏi danh sách chọn; khoản chuyển khoản đã ghi giữ tài khoản cũ | Bước 5 |

**Luồng ngoại lệ**

| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 1 | Người đăng nhập không có vai trò Quản trị | Từ chối, ghi nhật ký (xem DOC-04 CA-BR-007) | Điều kiện sau khi thất bại |
| EF-2 | 4 | Ô trống, trùng tài khoản, hoặc đã có 3 tài khoản | Báo lỗi, không lưu | Quay lại bước 3 |

### CA-UC-001 — Mở ca làm việc (đầy đủ)

| Trường                         | Nội dung                                                                                             |
| ------------------------------ | ---------------------------------------------------------------------------------------------------- |
| Tác nhân chính                 | ACT-002                                                                                              |
| Tác nhân phụ                   | Không có                                                                                             |
| Mục tiêu                       | Bắt đầu bán với người chịu trách nhiệm và tiền đầu ca đã được ghi                                    |
| Kích hoạt (Trigger)            | Đầu ngày hoặc đầu ca                                                                                 |
| Điều kiện trước (Precondition) | Máy quầy không có ca nào Đang mở; người mở có tài khoản ở trạng thái Hoạt động                       |
| Điều kiện sau khi thành công   | Ca ở trạng thái Đang mở với giờ mở, người mở, một hoặc nhiều người chịu trách nhiệm, tiền mặt đầu ca |
| Điều kiện sau khi thất bại     | Không có ca mở; không ghi được đơn                                                                   |
| Ưu tiên · Tần suất             | Must · 1–2 lần mỗi ngày                                                                              |
| Đợt                            | 1                                                                                                    |
| Trace                          | CA-BRD-001, TT-BRD-004, CA-BRD-002                                                                   |

**Luồng chính**

| Bước | Ai       | Hành động                                                            | Quy tắc (BR) |
| ---- | -------- | -------------------------------------------------------------------- | ------------ |
| 1    | ACT-002  | Nhân viên nhập tên tài khoản và mật khẩu (xem DOC-04 CA-BR-008)                                                |              |
| 2    | Hệ thống | Hệ thống xác định tài khoản và kiểm tài khoản ở trạng thái Hoạt động | xem DOC-04 CA-BR-008  |
| 3    | ACT-002  | Nhân viên chọn một hoặc nhiều người chịu trách nhiệm ca              |              |
| 4    | ACT-002  | Nhân viên đếm và nhập tiền mặt đầu ca                                |              |
| 5    | Hệ thống | Hệ thống so tiền đầu ca với tiền đếm thực của ca chốt trước          |              |
| 6    | Hệ thống | Hệ thống ghi ca Đang mở và cho phép bán                              |              |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                                   | Các bước                                                                                       | Quay về |
| ---- | ------- | ------------------------------------------- | ---------------------------------------------------------------------------------------------- | ------- |
| AF-1 | 5       | Tiền đầu ca khác tiền đếm thực của ca trước | Hệ thống yêu cầu chọn lý do theo danh sách (ví dụ quản trị rút tiền về) (xem DOC-04 CA-BR-005) | Bước 6  |
| AF-2 | 3       | Chỉ một người làm                           | Nhân viên giữ mặc định là chính mình                                                           | Bước 4  |
| AF-3 | 6 | Người dùng muốn đổi mật khẩu của mình | Nhập mật khẩu cũ (đề xuất), mật khẩu mới hai lần; hệ thống kiểm và lưu (xem DOC-04 CA-BR-009, CA-BR-008) | Kết thúc |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                    | Hệ thống xử lý                                                                                       | Kết thúc ở                 |
| ---- | ------- | -------------------------------- | ---------------------------------------------------------------------------------------------------- | -------------------------- |
| EF-1 | 2       | Sai tên tài khoản hoặc mật khẩu                          | Báo sai, không mở ca; sai 5 lần liên tiếp thì khoá đăng nhập 15 phút, quản trị mở sớm được (xem DOC-04 CA-BR-008) | Điều kiện sau khi thất bại |
| EF-2 | 2       | Tài khoản Đã khoá                | Từ chối, ghi nhật ký                                                                                 | Điều kiện sau khi thất bại |
| EF-3 | 1       | Còn ca trước Đang mở (quên chốt) | Báo ca chưa chốt; nhân viên chốt ca đó trước (TT-UC-002)                                             | Điều kiện sau khi thất bại |

### CA-UC-002 — Đổi người chịu trách nhiệm (rút gọn)

| Trường         | Nội dung                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Tác nhân chính | ACT-002                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Tóm tắt        | Trong ca, khi có người vào hoặc ra, nhân viên đăng nhập rồi thêm hoặc bớt người trong danh sách đang trong ca; danh sách không được để trống. Mặc định một người chịu trách nhiệm (người đang chọn); được chọn người theo từng thao tác, hoặc chọn "chịu trách nhiệm cùng" cho cả nhóm đang trong ca (xem DOC-04 CA-BR-002). Muốn thao tác dưới tên mình, người kia đăng nhập bằng tài khoản của mình (đổi người đăng nhập mà không đóng ca). Cách quy trách nhiệm khi lệch: TBD (câu 10) |
| Đợt            | 1                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Trace          | CA-BRD-002                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

### CA-UC-003 — Quản lý tài khoản nhân viên (đầy đủ)

| Trường                         | Nội dung                                                                                                                                                                                                                     |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính                 | ACT-001                                                                                                                                                                                                                      |
| Tác nhân phụ                   | Không có                                                                                                                                                                                                         |
| Mục tiêu                       | Mỗi người dùng máy quầy có tài khoản riêng với vai trò đúng, người nghỉ không dùng được nữa                                                                                                                                  |
| Kích hoạt (Trigger)            | Có nhân viên mới, nhân viên nghỉ, quên mật khẩu                                                                                                                                                                                   |
| Điều kiện trước (Precondition) | Đăng nhập vai trò Quản trị                                                                                                                                                                                                   |
| Điều kiện sau khi thành công   | Tài khoản ở trạng thái Hoạt động hoặc Đã khoá với vai trò Quản trị hoặc Nhân viên; có dòng nhật ký; tài khoản mới chưa có quyền được cấp nào; quản lý tài khoản không cấp được cho nhân viên (đề xuất, xem DOC-04 CA-BR-007) |
| Điều kiện sau khi thất bại     | Danh sách tài khoản giữ nguyên                                                                                                                                                                                               |
| Ưu tiên · Tần suất             | Must · vài lần mỗi năm                                                                                                                                                                                                       |
| Đợt                            | 1                                                                                                                                                                                                                            |
| Trace                          | CA-BRD-003, CA-BRD-001                                                                                                                                                                                                       |

**Luồng chính**

| Bước | Ai       | Hành động                                                                   | Quy tắc (BR) |
| ---- | -------- | --------------------------------------------------------------------------- | ------------ |
| 1    | ACT-001  | Quản trị chọn thêm tài khoản, nhập tên tài khoản, tên hiển thị và vai trò                           |              |
| 2    | Hệ thống | Hệ thống viết hoa và kiểm tên tài khoản 4 đến 20 ký tự, chỉ chữ không dấu và số, không trùng (xem DOC-04 CA-BR-008)                      |              |
| 3    | ACT-001 | Quản trị nhập mật khẩu hai lần                                            |              |
| 4    | Hệ thống | Hệ thống kiểm mật khẩu 6 đến 50 ký tự, hai lần khớp (xem DOC-04 CA-BR-008) |   |
| 5    | Hệ thống | Hệ thống lưu tài khoản Hoạt động, ghi người tạo và giờ                      |              |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                             | Các bước                                                                                | Quay về  |
| ---- | ------- | ------------------------------------- | --------------------------------------------------------------------------------------- | -------- |
| AF-1 | 1       | Quản trị khoá tài khoản người đã nghỉ | Hệ thống chuyển sang Đã khoá; quyền đã cấp mất hiệu lực; lịch sử thao tác cũ giữ nguyên | Kết thúc |
| AF-2 | 1       | Nhân viên quên mật khẩu                    | Quản trị chọn đặt lại mật khẩu cho tài khoản đó                                              | Bước 3   |
| AF-3 | 1 | Tài khoản đang bị khoá do sai 5 lần | Quản trị mở khoá sớm (xem DOC-04 CA-BR-008) | Kết thúc |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                             | Hệ thống xử lý                                   | Kết thúc ở                 |
| ---- | ------- | ----------------------------------------- | ------------------------------------------------ | -------------------------- |
| EF-1 | 1       | Người đăng nhập không có vai trò Quản trị | Từ chối, ghi nhật ký                             | Điều kiện sau khi thất bại |
| EF-2 | 4       | Tên tài khoản hoặc mật khẩu không hợp lệ, hoặc hai lần không khớp  | Báo lỗi                                          | Quay lại bước 3            |
| EF-3 | AF-1    | Khoá tài khoản Quản trị cuối cùng         | Từ chối, phải còn ít nhất một Quản trị Hoạt động | Điều kiện sau khi thất bại |

### CA-UC-004 — Tra lịch sử thao tác (đầy đủ)

| Trường                         | Nội dung                                                        |
| ------------------------------ | --------------------------------------------------------------- |
| Tác nhân chính                 | ACT-001                                                         |
| Tác nhân phụ                   | Không có                                                        |
| Mục tiêu                       | Biết ai làm gì, lúc nào trên một đơn, một dòng kho, một ca      |
| Kích hoạt (Trigger)            | Quản trị thấy lệch tiền, lệch kho hoặc có khiếu nại             |
| Điều kiện trước (Precondition) | Có quyền xem lịch sử thao tác                                   |
| Điều kiện sau khi thành công   | Quản trị thấy đủ các thao tác liên quan; dữ liệu không thay đổi |
| Điều kiện sau khi thất bại     | Không hiện dữ liệu                                              |
| Ưu tiên · Tần suất             | Must · vài lần mỗi tuần                                         |
| Đợt                            | 1                                                               |
| Trace                          | CA-BRD-001, CA-BRD-003                                          |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                                                    | Quy tắc (BR) |
| ---- | -------- | ---------------------------------------------------------------------------------------------------------------------------- | ------------ |
| 1    | ACT-001  | Quản trị nhập mã đơn, mã dòng kho hoặc chọn một ca                                                                           |              |
| 2    | Hệ thống | Hệ thống tìm bản ghi tương ứng                                                                                               |              |
| 3    | Hệ thống | Hệ thống hiện các thao tác theo thời gian: người đăng nhập, người chịu trách nhiệm, giờ, quyền đã dùng, giá trị trước và sau |              |
| 4    | ACT-001  | Quản trị xem chi tiết từng thao tác                                                                                          |              |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                                   | Các bước                                         | Quay về |
| ---- | ------- | ------------------------------------------- | ------------------------------------------------ | ------- |
| AF-1 | 1       | Quản trị muốn xem theo người hoặc theo ngày | Quản trị chọn người và khoảng ngày; hệ thống lọc | Bước 3  |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                              | Hệ thống xử lý       | Kết thúc ở                 |
| ---- | ------- | ------------------------------------------ | -------------------- | -------------------------- |
| EF-1 | 2       | Không tìm thấy mã                          | Báo không có bản ghi | Quay lại bước 1            |
| EF-2 | 1       | Người đăng nhập không có quyền xem lịch sử | Từ chối, ghi nhật ký | Điều kiện sau khi thất bại |

### CA-UC-005 — Cấu hình danh sách lý do (đầy đủ)

| Trường                         | Nội dung                                                                                                  |
| ------------------------------ | --------------------------------------------------------------------------------------------------------- |
| Tác nhân chính                 | ACT-001                                                                                                   |
| Tác nhân phụ                   | Không có                                                                                                  |
| Mục tiêu                       | Mỗi loại thao tác cần lý do có danh sách lý do đúng với quán và cài đặt bắt buộc hay không                |
| Kích hoạt (Trigger)            | Quản trị cần thêm, đổi, ngừng một lý do hoặc bật, tắt bắt buộc lý do                                      |
| Điều kiện trước (Precondition) | Có quyền cấu hình danh sách lý do                                                                         |
| Điều kiện sau khi thành công   | Danh sách và cài đặt mới áp cho thao tác sau thời điểm lưu; dòng đã ghi giữ tên lý do cũ; có dòng nhật ký |
| Điều kiện sau khi thất bại     | Danh sách và cài đặt giữ nguyên                                                                           |
| Ưu tiên · Tần suất             | Must · vài lần mỗi năm                                                                                    |
| Đợt                            | 1                                                                                                         |
| Trace                          | CA-BRD-003, KHO-BRD-004                                                                                   |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                                            | Quy tắc (BR) |
| ---- | -------- | -------------------------------------------------------------------------------------------------------------------- | ------------ |
| 1    | ACT-001  | Quản trị chọn một loại thao tác (huỷ đơn hoặc món, tặng, làm lại, trả sau, khoản chi…; đủ loại xem DOC-04 CA-BR-005) |              |
| 2    | Hệ thống | Hệ thống hiện danh sách lý do và cài đặt bắt buộc của loại đó (mặc định khi mới cài là bật, đề xuất)                 |              |
| 3    | ACT-001  | Quản trị thêm, sửa tên hoặc ngừng dùng lý do; bật hoặc tắt bắt buộc                                                  |              |
| 4    | Hệ thống | Hệ thống kiểm tên lý do không trống, không trùng trong cùng loại (đề xuất), loại luôn bắt buộc không bị tắt          |              |
| 5    | ACT-001  | Quản trị xác nhận                                                                                                    |              |
| 6    | Hệ thống | Hệ thống lưu, ghi người, giờ, giá trị trước và sau                                                                   |              |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                         | Các bước                                   | Quay về |
| ---- | ------- | --------------------------------- | ------------------------------------------ | ------- |
| AF-1 | 3       | Quản trị chỉ đổi cài đặt bắt buộc | Quản trị bật hoặc tắt, không đổi danh sách | Bước 4  |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                                                                                                       | Hệ thống xử lý       | Kết thúc ở                 |
| ---- | ------- | ------------------------------------------------------------------------------------------------------------------- | -------------------- | -------------------------- |
| EF-1 | 4       | Tắt bắt buộc cho loại luôn bắt buộc (lệch quỹ, huỷ đơn hoặc món, dòng điều chỉnh kho, chênh lệch đối soát vượt mức, làm lại (CR-015)) | Không cho tắt        | Quay lại bước 3            |
| EF-2 | 4       | Tên lý do trống hoặc trùng                                                                                          | Báo lỗi, không lưu   | Quay lại bước 3            |
| EF-3 | 1       | Người đăng nhập không có quyền cấu hình danh sách lý do                                                             | Từ chối, ghi nhật ký | Điều kiện sau khi thất bại |

### CA-UC-006 — Cấp và thu hồi quyền nhân viên (đầy đủ)

| Trường                         | Nội dung                                                                |
| ------------------------------ | ----------------------------------------------------------------------- |
| Tác nhân chính                 | ACT-001                                                                 |
| Tác nhân phụ                   | Không có                                                                |
| Mục tiêu                       | Mỗi nhân viên làm được đúng những việc của quản trị mà quán giao        |
| Kích hoạt (Trigger)            | Quản trị giao thêm hoặc rút bớt việc                                    |
| Điều kiện trước (Precondition) | Đăng nhập vai trò Quản trị; nhân viên có tài khoản Hoạt động            |
| Điều kiện sau khi thành công   | Quyền mới áp cho thao tác sau thời điểm lưu; có dòng nhật ký người, giờ |
| Điều kiện sau khi thất bại     | Quyền giữ nguyên                                                        |
| Ưu tiên · Tần suất             | Must · vài lần mỗi tháng (ước lượng)                                    |
| Đợt                            | 1                                                                       |
| Trace                          | CA-BRD-003, CA-BRD-001, CA-BRD-005 |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                            | Quy tắc (BR) |
| ---- | -------- | ---------------------------------------------------------------------------------------------------- | ------------ |
| 1    | ACT-001  | Quản trị chọn một nhân viên                                                                          |              |
| 2    | Hệ thống | Hệ thống hiện từng quyền cấp được (17 việc; việc 14 là "xem tiền vốn", mặc định không ai có) và trạng thái đang cấp hay không (xem DOC-04 CA-BR-003, CA-BR-006, CA-BR-007, CA-BR-010) |              |
| 3    | ACT-001  | Quản trị cấp hoặc thu hồi từng quyền                                                                 |              |
| 4    | ACT-001  | Quản trị xác nhận                                                                                    |              |
| 5    | Hệ thống | Hệ thống lưu, ghi nhân viên, quyền, cấp hay thu hồi, người làm, giờ (xem DOC-04 CA-BR-006)           |              |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                              | Các bước                                                           | Quay về |
| ---- | ------- | -------------------------------------- | ------------------------------------------------------------------ | ------- |
| AF-1 | 3       | Thu hồi quyền của người đang đăng nhập | Thao tác tiếp theo cần quyền đó bị từ chối; việc đã làm giữ nguyên | Bước 4  |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                       | Hệ thống xử lý                              | Kết thúc ở                 |
| ---- | ------- | ----------------------------------- | ------------------------------------------- | -------------------------- |
| EF-1 | 1       | Người đăng nhập không phải Quản trị | Từ chối, ghi nhật ký (xem DOC-04 CA-BR-007) | Điều kiện sau khi thất bại |

### KHO-UC-001 — Nhập hàng (đầy đủ)

| Trường                         | Nội dung                                                                                                                                                                                                                                                                           |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính                 | ACT-001                                                                                                                                                                                                                                                                            |
| Tác nhân phụ                   | ACT-002 (khi được giao đi mua, hoặc được cấp quyền nhập hàng thì tự ghi phiếu; người có quyền nhập hàng mà không có việc 14 chỉ ghi số lượng và tổng tiền đã trả, không thấy đơn giá tính ra, giá vốn, lãi; xem DOC-04 CA-BR-010; CR-026 câu A)                                                                                                                                                                                                     |
| Mục tiêu                       | Ghi hàng mua về theo đơn vị mua và có ngay tồn theo đơn vị gốc                                                                                                                                                                                                                     |
| Kích hoạt (Trigger)            | Hàng mua về quán                                                                                                                                                                                                                                                                   |
| Điều kiện trước (Precondition) | Mặt hàng có trong danh mục với đơn vị gốc                                                                                                                                                                                                                                          |
| Điều kiện sau khi thành công   | Có phiếu nhập với từng dòng: mặt hàng, số lượng và đơn vị mua, hệ số đã dùng, lượng quy đổi, giá nhập, người, giờ; mỗi lần nhập là một lô có giá riêng; tồn tính tăng đúng lượng quy đổi; nguyên liệu tự kiểm soát cũng ghi phiếu nhập, dùng để kiểm số báo cuối ngày (KHO-UC-009) |
| Điều kiện sau khi thất bại     | Tồn tính không đổi                                                                                                                                                                                                                                                                 |
| Ưu tiên · Tần suất             | Must · 1–2 lần mỗi ngày                                                                                                                                                                                                                                                            |
| Đợt | 1 (CR-026) |
| Trace                          | KHO-BRD-001                                                                                                                                                                                                                                                                        |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                                                                                                                                            | Quy tắc (BR) |
| ---- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| 1    | ACT-001  | Quản trị chọn nhập hàng, ghi ngày và nơi mua                                                                                                                                                                         |              |
| 2    | ACT-001  | Quản trị nhập từng mặt hàng: số lượng theo đơn vị mua (trái, kg, túi, lít, cái, ly, ống), tổng tiền; trái cây ghi số trái và tổng khối lượng cân, mua theo kg không đếm thì để trống số trái (xem DOC-04 KHO-BR-005) |              |
| 3    | Hệ thống | Hệ thống quy đổi về đơn vị gốc theo bảng quy đổi của mặt hàng                                                                                                                                                        |              |
| 4    | Hệ thống | Hệ thống hiện lượng quy đổi để người nhập xem lại; đơn giá theo đơn vị gốc chỉ hiện cho người có việc 14 (xem DOC-04 CA-BR-010)                                                                                                                                                           |              |
| 5    | ACT-001  | Quản trị xác nhận                                                                                                                                                                                                    |              |
| 6    | Hệ thống | Hệ thống ghi phiếu nhập, chỉ ghi thêm; lưu mỗi dòng nhập thành một lô có giá nhập để tính giá vốn ở MENU-UC-003 (xem DOC-04 KHO-BR-004, MENU-BR-004)                                                                 | KHO-BR-001   |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                                   | Các bước                                                               | Quay về |
| ---- | ------- | ------------------------------------------- | ---------------------------------------------------------------------- | ------- |
| AF-1 | 3       | Mặt hàng chưa có quy đổi cho đơn vị mua này | Quản trị khai báo (ví dụ 1 túi = 500 g); hệ thống lưu vào bảng quy đổi | Bước 3  |
| AF-2 | 1       | Tiền mua lấy từ quỹ ca                      | Hệ thống gắn phiếu nhập với khoản chi (TT-UC-001)                      | Bước 2  |
| AF-3 | 2       | Nhập thêm ly thuỷ tinh hoặc đồ dùng lại     | Hệ thống tăng số đồ sạch ở KHO-UC-006 thay vì tồn nguyên liệu          | Bước 4  |
| AF-4 | 1 | Người có quyền nhập hàng xem lại phiếu nhập cũ | Hệ thống hiện phiếu: mặt hàng, số lượng, đơn vị mua, tổng tiền đã trả từng dòng, hàng của dòng đã được dùng hay chưa; không hiện đơn giá, giá vốn, lãi với người không có việc 14. Sửa tổng tiền đã trả của dòng nhập chỉ khi lô của dòng chưa được dùng: ghi dòng điều chỉnh tiền kèm lý do, không sửa dòng cũ; hệ thống tính lại giá lô theo tổng tiền mới (xem DOC-04 KHO-BR-001, CA-BR-010; CR-026 câu B, H; DOC-06 câu 19). Lô đã dùng: EF-3 | Kết thúc |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                          | Hệ thống xử lý                                            | Kết thúc ở            |
| ---- | ------- | -------------------------------------- | --------------------------------------------------------- | --------------------- |
| EF-1 | 2       | Số lượng hoặc tiền không phải số dương | Báo dòng sai                                              | Quay lại bước 2       |
| EF-2 | 6       | Phát hiện nhập sai sau khi lưu         | Không sửa dòng cũ; người có quyền nhập hàng ghi dòng điều chỉnh (lượng; tổng tiền chỉ khi lô của dòng chưa được dùng) kèm lý do | Kết thúc (KHO-BR-001) |
| EF-3 | AF-4 | Sửa tổng tiền của dòng nhập mà lô đã được dùng | Khoá nút sửa tổng tiền, báo "Hàng của dòng này đã được dùng, không sửa được tổng tiền."; không ghi dòng điều chỉnh tiền (xem DOC-04 KHO-BR-001; DOC-06 câu 19) | Kết thúc |

### KHO-UC-002 — Ghi mẻ bán thành phẩm (rút gọn)

| Trường         | Nội dung                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính | ACT-002                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Tóm tắt        | Nhân viên ghi một mẻ trà ủ, cold brew hoặc syrup: công thức mẻ, thể tích ra thực tế (ml, được dùng số thập phân), giờ làm. Hệ thống trừ nguyên liệu đã dùng, tăng tồn bán thành phẩm theo ml và đặt hạn dùng = giờ làm + thời hạn của loại đó, thời hạn do quản trị đặt theo giờ hoặc theo ngày (xem DOC-04 KHO-BR-010). Món bán dùng bán thành phẩm thì trừ theo ml. Hết hạn mà còn thì hệ thống nhắc, nhân viên ghi huỷ kèm lý do (KHO-UC-003). Ghi sai thì sửa bằng dòng điều chỉnh (KHO-BR-001). Nguyên liệu đầu vào loại "nhân viên tự kiểm soát" không bị trừ (xem DOC-04 KHO-BR-016) |
| Đợt            | 2                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Trace          | KHO-BRD-003                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |

### KHO-UC-003 — Ghi hao hụt và dùng ngoài công thức (đầy đủ)

| Trường                         | Nội dung                                                                                                           |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------ |
| Tác nhân chính                 | ACT-002                                                                                                            |
| Tác nhân phụ                   | Không có (quản trị xem sau ở KHO-UC-007)                                                                           |
| Mục tiêu                       | Mọi lượng nguyên liệu dùng thêm hoặc mất đi ngoài công thức thực đều có lý do và người chịu trách nhiệm            |
| Kích hoạt (Trigger)            | Đổ vỡ, hư hỏng, hết hạn, dư sau khi pha, phải thêm nguyên liệu (ví dụ trái ít nước), bỏ ly đã pha, nhân viên dùng  |
| Điều kiện trước (Precondition) | Có ca Đang mở                                                                                                      |
| Điều kiện sau khi thành công   | Có dòng trừ kho chỉ ghi thêm với loại, lý do, lượng, người, người chịu trách nhiệm, giờ, mã đơn liên quan (nếu có) |
| Điều kiện sau khi thất bại     | Tồn tính không đổi                                                                                                 |
| Ưu tiên · Tần suất             | Must · 1–5 lần mỗi ngày                                                                                            |
| Đợt | 1 (CR-026) |
| Trace                          | KHO-BRD-004                                                                                                        |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                                                                                                                                                                                                  | Quy tắc (BR) |
| ---- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| 1    | ACT-002  | Nhân viên chọn ghi hao hụt hoặc dùng ngoài công thức. Món tặng ghi trên bill (DON-UC-001/AF-6), ly làm lại ghi bản ghi riêng (DON-UC-002/AF-2); cả hai không ghi ở đây. Nguyên liệu loại "nhân viên tự kiểm soát" cũng không ghi ở đây (KHO-UC-009; xem DOC-04 KHO-BR-016) |              |
| 2    | ACT-002  | Nhân viên chọn nguyên liệu (hoặc món bị bỏ trước khi đánh dấu xong), số lượng, đơn liên quan (nếu có)                                                                                                                                                                      |              |
| 3    | ACT-002  | Nhân viên chọn lý do theo danh sách, ghi thêm nếu cần (xem DOC-04 KHO-BR-007, CA-BR-005)                                                                                                                                                                                   |              |
| 4    | Hệ thống | Hệ thống kiểm lý do theo cài đặt bắt buộc, tính lượng nguyên liệu bị trừ (theo công thức nếu là món) và giá trị; giá trị chỉ hiện cho người có việc 14 (xem DOC-04 CA-BR-010)                                                                                                                                                            |              |
| 5    | Hệ thống | Hệ thống ghi dòng trừ kho, chỉ ghi thêm                                                                                                                                                                                                                                    | KHO-BR-001   |
| 6    | Hệ thống | Hệ thống đưa dòng vào danh sách riêng cho quản trị xem, không chặn việc ghi (xem DOC-04 KHO-BR-008)                                                                                                                                                                        |              |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                        | Các bước                                                                                   | Quay về  |
| ---- | ------- | -------------------------------- | ------------------------------------------------------------------------------------------ | -------- |
| AF-1 | 6       | Quản trị muốn xem lại            | Mở danh sách theo ngày, có tổng (KHO-UC-007); không có ngưỡng, không cần duyệt, không chặn | Kết thúc |
| AF-2 | 1       | Vỡ ly thuỷ tinh hoặc đồ dùng lại | Ghi ở KHO-UC-006                                                                           | Kết thúc |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                              | Hệ thống xử lý | Kết thúc ở      |
| ---- | ------- | ------------------------------------------ | -------------- | --------------- |
| EF-1 | 4       | Thiếu lý do khi loại này đang bật bắt buộc | Không cho lưu  | Quay lại bước 3 |

### KHO-UC-004 — Đối soát tồn kho (đầy đủ)

| Trường                         | Nội dung                                                                                                                                                                                                                                    |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính                 | ACT-001                                                                                                                                                                                                                                     |
| Tác nhân phụ                   | ACT-002 (đếm mọi nguyên liệu khi chốt ca ở TT-UC-002, không cần quyền; làm, chốt đối soát và xác nhận số đếm của ca khi được cấp quyền đối soát)                                                                                                                                                                        |
| Mục tiêu                       | Tồn tính khớp tồn thực; mọi chênh lệch vượt mức có lý do và dòng điều chỉnh                                                                                                                                                                 |
| Kích hoạt (Trigger)            | Quản trị làm đối soát vào thời điểm bất kỳ theo lịch đã cấu hình, không bắt buộc theo ngày hay tuần; khi chốt ca, có mặt hàng đã tới lịch đếm mà chưa đếm thì hệ thống nhắc, không chặn, không theo mốc ngày cố định (TT-UC-002/AF-4; xem DOC-04 KHO-BR-012; CR-014); có số đếm khi chốt ca chờ xác nhận (TT-UC-002 bước 5e; KHO-BR-019)                                                                  |
| Điều kiện trước (Precondition) | Không còn món Chờ pha. Mặt hàng chưa đặt mức cho phép riêng thì lấy mức của nhóm (xem DOC-04 KHO-BR-015). Nguyên liệu loại "nhân viên tự kiểm soát" (gồm trà ủ, CR-026 câu C) không nằm trong đối soát này, không áp mức cho phép (KHO-UC-009; xem DOC-04 KHO-BR-016) |
| Điều kiện sau khi thành công   | Có biên bản đối soát ghi khoảng thời gian; mỗi mặt hàng lệch có dòng điều chỉnh; mặt hàng lệch vượt mức có lý do; lưu kiểu và giá trị mức đã dùng                                                                                           |
| Điều kiện sau khi thất bại     | Tồn tính không đổi; chưa có biên bản                                                                                                                                                                                                        |
| Ưu tiên · Tần suất             | Must · theo cấu hình của quản trị, thường tối đa 1 lần mỗi ngày                                                                                                                                                                             |
| Đợt | 1 (CR-026) |
| Trace                          | KHO-BRD-005, KHO-BRD-008 |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                                                                                             | Quy tắc (BR) |
| ---- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| 1    | ACT-001  | Quản trị chọn đối soát                                                                                                                                                |              |
| 2    | Hệ thống | Hệ thống lập danh sách mặt hàng cần đếm theo mặt hàng và tần suất quản trị đã cấu hình (xem DOC-04 KHO-BR-012)                                                        |              |
| 3    | ACT-001  | Quản trị nhập số đếm thực theo đơn vị gốc hoặc đơn vị mua, được dùng số thập phân (1 chữ số sau dấu phẩy)                                                             |              |
| 4    | Hệ thống | Hệ thống quy đổi và tính chênh lệch từng mặt hàng so với tồn tính; chênh quy ra tiền theo đơn giá của lô đang dùng tại giờ đếm (DOC-06 câu 20) chỉ hiện cho người có việc 14 (xem DOC-04 CA-BR-010; CR-026 câu F)                                                                                                     |              |
| 5    | Hệ thống | Hệ thống đánh dấu mặt hàng có chênh lệch lớn hơn mức cho phép (lượng cố định, % tồn tính hoặc % lượng đã dùng trong kỳ) (xem DOC-04 KHO-BR-015)                       | KHO-BR-002   |
| 6    | ACT-001  | Quản trị chọn lý do theo danh sách cho từng mặt hàng được đánh dấu (bắt buộc)                                                                                         | KHO-BR-002   |
| 7    | ACT-001  | Quản trị xác nhận                                                                                                                                                     |              |
| 8    | Hệ thống | Hệ thống ghi dòng điều chỉnh cho mọi mặt hàng lệch, không sửa dòng cũ, và lưu biên bản kèm khoảng thời gian từ lần đối soát trước tới giờ đếm (xem DOC-04 KHO-BR-011) | KHO-BR-001   |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                                                        | Các bước                                     | Quay về  |
| ---- | ------- | ---------------------------------------------------------------- | -------------------------------------------- | -------- |
| AF-1 | 2       | Quản trị muốn đếm thêm mặt hàng ngoài danh sách hoặc đếm toàn bộ | Quản trị thêm mặt hàng                       | Bước 3   |
| AF-2 | 5       | Không mặt hàng nào lệch                                          | Hệ thống lưu biên bản không lệch             | Kết thúc |
| AF-3 | 3       | Bán thành phẩm hết hạn khi đếm                                   | Ghi huỷ theo KHO-UC-003 rồi đếm phần còn lại | Bước 3   |
| AF-4 | 2 | Có số đếm khi chốt ca đang chờ xác nhận | Hệ thống đưa số đếm mới nhất của từng nguyên liệu (ca, giờ đếm, người đếm, chênh, lý do nhân viên đã chọn) vào danh sách; người có quyền đối soát xem, giữ hoặc đổi lý do, hoặc đếm lại; khi xác nhận, chênh tính theo tồn tính tại giờ đếm của ca; số đếm cũ hơn của cùng nguyên liệu chỉ lưu (chủ quán, DOC-04 câu 46b) (xem DOC-04 KHO-BR-019, KHO-BR-011) | Bước 5 |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                       | Hệ thống xử lý                                   | Kết thúc ở                 |
| ---- | ------- | ----------------------------------- | ------------------------------------------------ | -------------------------- |
| EF-1 | 7       | Còn mặt hàng vượt mức chưa có lý do | Không cho xác nhận                               | Quay lại bước 6            |
| EF-2 | 1       | Còn món Chờ pha                     | Báo tồn tính chưa trừ hết; quản trị chờ pha xong | Điều kiện sau khi thất bại |

### KHO-UC-005 — Xem cảnh báo sắp hết (rút gọn)

| Trường         | Nội dung                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính | ACT-001                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Tóm tắt        | Quản trị đặt mức tối thiểu cho từng mặt hàng và thời gian cảnh báo trước hạn của bán thành phẩm (mặc định 2 giờ). Khi tồn tính xuống tới mức đó hoặc bán thành phẩm còn ít hơn thời gian cảnh báo tới hạn (xem DOC-04 KHO-BR-013), hệ thống hiện cảnh báo trên máy quầy và đưa vào danh sách cần mua (mặt hàng, tồn, mức tối thiểu, lượng gợi ý). Mặt hàng chưa đặt mức thì không cảnh báo và được liệt kê là "chưa đặt mức". Nguyên liệu tự kiểm soát cảnh báo theo số còn và "đã hết" của lần báo gần nhất (đề xuất) (xem DOC-04 KHO-BR-013, KHO-BR-017). Hệ thống liệt kê các món có nguyên liệu đang ở mức tối thiểu hoặc thấp hơn. Quản trị nhập số ly dự kiến của từng món; hệ thống tính số cần mua mỗi nguyên liệu = tổng (lượng trong công thức đang dùng × số ly dự kiến) − tồn tính, nhỏ nhất 0, đổi ra đơn vị mua và làm tròn lên; đây là lượng gợi ý trong danh sách cần mua (CR-021) |
| Đợt            | 2                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| Trace          | KHO-BRD-006                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

### KHO-UC-006 — Theo dõi đồ dùng lại (rút gọn)

| Trường         | Nội dung                                                                                                                                                                                                                                                                                                                                                                                        |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính | ACT-002                                                                                                                                                                                                                                                                                                                                                                                         |
| Tóm tắt        | Ly thuỷ tinh, thìa không trừ theo đơn. Nhân viên ghi số đồ chuyển từ chờ rửa sang sạch sau khi rửa, ghi vỡ kèm lý do; quản trị ghi nhập thêm (KHO-UC-001/AF-3). Hệ thống giữ số sạch, đang dùng hoặc chờ rửa, đã vỡ, đã nhập thêm cho từng loại. Ly, ống mang đi là hàng dùng một lần: trừ theo đơn như nguyên liệu, không thuộc UC này. Số đếm cuối ngày khác số tính thì xử lý như KHO-UC-004 |
| Đợt            | 2                                                                                                                                                                                                                                                                                                                                                                                               |
| Trace          | KHO-BRD-007                                                                                                                                                                                                                                                                                                                                                                                     |

### KHO-UC-007 — Xem danh sách dùng ngoài công thức và món 0đ (rút gọn)

| Trường         | Nội dung                                                                                                                                                                                                                                                                                                                                                                                                                        |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính | ACT-001                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Tóm tắt        | Quản trị xem danh sách riêng gồm dòng dùng ngoài công thức, dòng tặng 0đ và bản ghi làm lại, theo từng ngày và có tổng, rồi đánh dấu "đã xem" (nhân viên được cấp quyền chỉ xem; đánh dấu đề xuất chỉ quản trị, xem DOC-04 CA-BR-007). Dòng chưa xem được dồn sang các ngày sau tới khi được xem. Không có ngưỡng; danh sách không chặn bán, pha hay ghi; dòng do quản trị ghi tính là đã xem (đề xuất) (xem DOC-04 KHO-BR-008) |
| Đợt            | 2                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Trace          | KHO-BRD-004, CA-BRD-003                                                                                                                                                                                                                                                                                                                                                                                                         |

### KHO-UC-008 — Đặt cách kiểm soát và mức cho phép đối soát (đầy đủ)

| Trường                         | Nội dung                                                                                                                      |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính                 | ACT-001                                                                                                                       |
| Tác nhân phụ                   | ACT-002 khi được cấp quyền                                                                                                    |
| Mục tiêu                       | Mỗi nguyên liệu có cách kiểm soát đúng; nguyên liệu theo định lượng có mức cho phép để đối soát biết chênh lệch nào cần lý do |
| Kích hoạt (Trigger)            | Có nhóm hoặc nguyên liệu mới, hoặc quản trị chỉnh mức sau khi xem chênh lệch thực tế                                          |
| Điều kiện trước (Precondition) | Có quyền đặt cách kiểm soát và mức cho phép; nhóm, nguyên liệu đã có trong danh mục                                           |
| Điều kiện sau khi thành công   | Mức mới (kiểu, giá trị) áp cho lần đối soát sau; lần đối soát cũ giữ mức đã dùng; có dòng nhật ký                             |
| Điều kiện sau khi thất bại     | Mức giữ nguyên                                                                                                                |
| Ưu tiên · Tần suất             | Must · vài lần mỗi tháng lúc đầu                                                                                              |
| Đợt | 1 (CR-026) |
| Trace                          | KHO-BRD-005, KHO-BRD-008 |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                  | Quy tắc (BR) |
| ---- | -------- | ------------------------------------------------------------------------------------------ | ------------ |
| 1    | ACT-001  | Quản trị chọn một nhóm nguyên liệu                                                         |              |
| 2    | Hệ thống | Hệ thống hiện mức đang dùng của nhóm (mức khởi điểm là đề xuất, xem DOC-04 KHO-BR-015)     |              |
| 3    | ACT-001  | Quản trị chọn kiểu lượng cố định, % tồn tính hoặc % lượng đã dùng trong kỳ và nhập giá trị |              |
| 4    | Hệ thống | Hệ thống kiểm giá trị là số không âm, 1 chữ số sau dấu phẩy                                |              |
| 5    | ACT-001  | Quản trị xác nhận                                                                          |              |
| 6    | Hệ thống | Hệ thống lưu mức, ghi người, giờ (xem DOC-04 KHO-BR-015)                                   |              |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                                    | Các bước                                                                                                                                                    | Quay về  |
| ---- | ------- | -------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| AF-1 | 1       | Một nguyên liệu cần mức khác nhóm            | Quản trị chọn nguyên liệu; mức riêng được ưu tiên hơn mức nhóm                                                                                              | Bước 3   |
| AF-2 | 1       | Nguyên liệu không đo được theo ly (ví dụ đá) | Quản trị chọn nguyên liệu và đặt loại "nhân viên tự kiểm soát", chọn đơn vị mua để báo, ghi số còn hiện tại; không đặt mức cho phép (xem DOC-04 KHO-BR-016) | Kết thúc |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                  | Hệ thống xử lý       | Kết thúc ở                 |
| ---- | ------- | ------------------------------ | -------------------- | -------------------------- |
| EF-1 | 4       | Giá trị âm hoặc không phải số  | Báo lỗi, không lưu   | Quay lại bước 3            |
| EF-2 | 1       | Người đăng nhập không có quyền | Từ chối, ghi nhật ký | Điều kiện sau khi thất bại |

### KHO-UC-009 — Báo cuối ngày nguyên liệu tự kiểm soát (đầy đủ)

| Trường                         | Nội dung                                                                                 |
| ------------------------------ | ---------------------------------------------------------------------------------------- |
| Tác nhân chính                 | ACT-002                                                                                  |
| Tác nhân phụ                   | Không có (quản trị xem sau)                                                              |
| Mục tiêu                       | Biết mỗi ngày còn bao nhiêu, đã hết chưa, đã dùng bao nhiêu và số báo có khớp không      |
| Kích hoạt (Trigger) | Thường khi kết thúc ngày bán; mỗi lần chốt ca hệ thống nhắc nếu còn nguyên liệu chưa báo kể từ lần báo trước, không chặn (TT-UC-002/AF-4; CR-014); báo được ngay trong bảng số lượng khi chốt ca (TT-UC-002 bước 5b). Trà ủ tính là nguyên liệu tự kiểm soát (CR-026 câu C) |
| Điều kiện trước (Precondition) | Có nguyên liệu loại "nhân viên tự kiểm soát" đang dùng và có số đầu kỳ (KHO-UC-008/AF-2) |
| Điều kiện sau khi thành công   | Có lần báo với còn, đã hết, đã dùng, chênh (nếu có), người, giờ; tồn bằng số còn         |
| Điều kiện sau khi thất bại     | Chưa có lần báo; tồn không đổi                                                           |
| Ưu tiên · Tần suất | Must · 1 lần mỗi ngày bán; ngày quán nghỉ không báo, lần sau tính từ lần báo trước |
| Đợt | 1 (CR-026) |
| Trace                          | KHO-BRD-005, KHO-BRD-008 |

**Luồng chính**

| Bước | Ai       | Hành động                                                                                                             | Quy tắc (BR) |
| ---- | -------- | --------------------------------------------------------------------------------------------------------------------- | ------------ |
| 1    | Hệ thống | Hệ thống liệt kê nguyên liệu tự kiểm soát chưa báo kể từ lần báo trước, kèm đơn vị mua, đầu kỳ và lượng nhập trong kỳ          |              |
| 2    | ACT-002  | Nhân viên nhập còn bao nhiêu, đã hết chưa, đã dùng bao nhiêu (đơn vị mua, 1 chữ số thập phân) (xem DOC-04 KHO-BR-017) |              |
| 3    | Hệ thống | Hệ thống kiểm số không âm và "đã hết" khớp với số còn bằng 0 (đề xuất)                                                |              |
| 4    | Hệ thống | Hệ thống tính đầu kỳ + nhập − còn và so với số đã dùng được báo (đề xuất) (xem DOC-04 KHO-BR-018)                     |              |
| 5    | ACT-002  | Nhân viên xác nhận                                                                                                    |              |
| 6    | Hệ thống | Hệ thống lưu lần báo, ghi dòng dùng và, nếu có chênh, ghi chênh và dòng điều chỉnh (đề xuất) (xem DOC-04 KHO-BR-018)  | KHO-BR-001   |

**Luồng thay thế**

| ID   | Từ bước | Điều kiện                 | Các bước                                                                                   | Quay về |
| ---- | ------- | ------------------------- | ------------------------------------------------------------------------------------------ | ------- |
| AF-1 | 4       | Số báo không khớp số tính | Hệ thống hiện chênh để nhân viên xem lại; giữ nguyên số thì vẫn lưu, không áp mức cho phép | Bước 5  |
| AF-2 | 3       | Nguyên liệu đã hết        | Đề xuất: hệ thống hỏi có báo hết nguyên liệu không (MENU-UC-005, ai đang đăng nhập cũng báo được)          | Bước 4  |

**Luồng ngoại lệ**

| ID   | Từ bước | Điều kiện lỗi                            | Hệ thống xử lý                                                         | Kết thúc ở      |
| ---- | ------- | ---------------------------------------- | ---------------------------------------------------------------------- | --------------- |
| EF-1 | 3       | Số âm, hoặc "đã hết" mà số còn lớn hơn 0 | Báo lỗi, không lưu                                                     | Quay lại bước 2 |
| EF-2 | 4       | Còn nhiều hơn đầu kỳ + nhập              | Cảnh báo kiểm phiếu nhập và số còn; vẫn lưu được kèm ghi chú (đề xuất) | Bước 5          |

### KH-UC-001 — Đăng ký khách tích điểm (rút gọn)

| Trường         | Nội dung                                                                                                                                                                                                                                                                                                                                                                |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính | ACT-002                                                                                                                                                                                                                                                                                                                                                                 |
| Tóm tắt        | Nhân viên nói mục đích lưu tên, số điện thoại (chỉ để tích điểm) và hỏi khách (ACT-003) có đồng ý không. Khách đồng ý thì nhân viên nhập tên, số điện thoại; hệ thống ghi thời điểm, người ghi nhận đồng ý (KH-BR-001). Khách không đồng ý thì không lưu gì; không có trường hợp miễn trừ (xem DOC-04 KH-BR-001). Số điện thoại đã có thì hệ thống báo và dùng khách cũ |
| Đợt            | 3                                                                                                                                                                                                                                                                                                                                                                       |
| Trace          | KH-BRD-001                                                                                                                                                                                                                                                                                                                                                              |

### KH-UC-002 — Tích và đổi điểm (rút gọn)

| Trường         | Nội dung                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính | ACT-002                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Tóm tắt        | Khi đơn gắn với khách đã đồng ý (DON-UC-001/AF-5) được thu tiền, hệ thống cộng điểm theo cách quản trị chọn: 1 điểm mỗi đơn (mặc định) hoặc 1 điểm mỗi ly tính điểm; mang đi mặc định không tính; dòng 0đ (tặng, đổi thưởng) và ly làm lại không tính (xem DOC-04 KH-BR-002). Khi đủ điểm đổi thưởng, hệ thống báo; khách muốn đổi thì khách chọn một món trong danh sách món đổi điểm do quản trị lập, nhân viên ghi, hệ thống ghi dòng tặng loại "đổi thưởng" và trừ đúng số điểm (xem DOC-04 KH-BR-003, DON-BR-006). Đơn có đổi thưởng không dùng mã khuyến mãi (xem DOC-04 MENU-BR-005). Đơn bị huỷ thì điểm đã cộng bị trừ lại. Phần thưởng và hạn điểm do quản trị cấu hình (KH-UC-003); mặc định khi mới cài: đủ 10 điểm, hạn 3 tháng; điểm hết hạn khi quá hạn điểm tính từ lần tích gần nhất của khách; phần thưởng là một món khách chọn trong danh sách món đổi điểm do quản trị lập (CR-023) |
| Đợt            | 3                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Trace          | KH-BRD-001, KH-BRD-002                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

### KH-UC-003 — Cấu hình tích điểm và đổi thưởng (rút gọn)

| Trường         | Nội dung                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính | ACT-001                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Tóm tắt        | Quản trị đặt cách tính điểm (mỗi ly hoặc mỗi đơn), nhóm món tính điểm, có tính đơn mang đi không, số điểm đổi một phần thưởng, danh sách món đổi điểm và hạn điểm (xem DOC-04 KH-BR-002, KH-BR-003). Hệ thống kiểm số điểm là số nguyên dương, lưu cấu hình mới có ngày hiệu lực, giữ lịch sử cấu hình cũ; điểm đã tích không bị mất hay tính lại. Đổi cấu hình không cần sửa phần mềm. Mặc định khi mới cài: tính theo đơn, 10 điểm, hạn 3 tháng; điểm hết hạn khi quá hạn điểm tính từ lần tích gần nhất của khách; phần thưởng là một món khách chọn trong danh sách món đổi điểm do quản trị lập (CR-023) |
| Đợt            | 3                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Trace          | KH-BRD-002                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

### KH-UC-004 — Xoá dữ liệu khách (rút gọn)

| Trường         | Nội dung                                                                                                                                                                                                                                                   |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tác nhân chính | ACT-001                                                                                                                                                                                                                                                    |
| Tóm tắt        | Khách yêu cầu xoá. Quản trị tìm theo số điện thoại và xác nhận xoá; hệ thống xoá tên, số điện thoại và điểm, đơn cũ chỉ giữ dạng "khách đã xoá" để không lệch doanh thu, ghi nhật ký người xoá và giờ (KH-BR-001). Không tìm thấy thì báo không có dữ liệu |
| Đợt            | 3                                                                                                                                                                                                                                                          |
| Trace          | KH-BRD-001                                                                                                                                                                                                                                                 |

## 5. Câu hỏi mở

| #   | Câu hỏi                                                                                                                                                                                                                                          | Liên quan tới (UC / bước)                                        | Hỏi ai (SH)     | Hạn         | Trả lời                                                                                                                                                                                                                                                                                 | Duyệt |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------- | --------------- | ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----- |
| 1   | DOC-04 (BA-03) cần đặt ID BR cho các quy tắc đang ghi TBD: độ dài PIN và số lần sai trước khi khoá; ngưỡng chi nhân viên được tự quyết; mức lệch quỹ cho phép; ngưỡng hao hụt, làm lại, món 0 đồng cần quản trị duyệt. Có ID thì cập nhật DOC-05 | CA-UC-001 bước 2, EF-1; CA-UC-003 bước 4; TT-UC-001 bước 3, AF-1 | Chủ quán; BA-03 | 2027-01-10  | Trả lời một phần (DOC-04 câu 12, câu 18): lệch quỹ không có mức cho phép, mọi lệch ghi lý do; hao hụt, món 0đ không có ngưỡng, chỉ vào danh sách, không chặn. Còn mở: độ dài PIN , số lần sai, ngưỡng chi nhân viên tự quyếtđộ dài pin 6 số , số lần sai 5 lần, ngưỡng hi cho tự quyết | ok    |
| 2   | Ngoại lệ của "thu tiền trước khi pha": ai được cho khách trả sau, trong trường hợp nào (khách quen, nhóm đông)?                                                                                                                                  | DON-UC-001/AF-4                                                  | Chủ quán        | 2027-01-10  | Đã đóng (DOC-04 câu 9): nhân viên và quản trị đều được cho trả sau, ghi lý do                                                                                                                                                                                                           | ok    |
| 3   | Huỷ món đã thu tiền: nhân viên tự hoàn tiền mặt từ quỹ ca hay cần quản trị duyệt?                                                                                                                                                                | DON-UC-002/AF-3                                                  | Chủ quán        | 2027-01-10  | nhân viên hoàn từ quỹ                                                                                                                                                                                                                                                                   | ok    |
| 4   | Ghi làm lại, món 0 đồng có cần ngay đợt 1 (chỉ ghi lý do, chưa trừ kho) không, hay đợi đợt 2?                                                                                                                                                    | DON-UC-001/AF-6; DON-UC-002/AF-2; KHO-UC-003                     | Chủ quán        | 2027-01-10  | Đã đóng (DOC-04 câu 23, DON-BR-006, DON-BR-007): dòng tặng ghi trên bill, ly làm lại ghi riêng, đều từ đợt 1; trừ kho từ đợt 2                                                                                                                                                          | ok    |
| 5   | Mã khuyến mãi làm ở đợt nào? DOC-03 mục 3.1 chưa ghi; đề xuất đợt 3                                                                                                                                                                              | MENU-UC-004                                                      | Chủ quán        | 2027-01-10  | Đã đóng (DOC-04 câu 26): đợt 3                                                                                                                                                                                                                                                          | ok    |
| 6   | Trạng thái bàn (giờ vào, giờ ra) làm ngay đợt 1? Đề xuất đợt 1 vì chỉ gắn số bàn khi ghi đơn                                                                                                                                                     | DON-UC-003                                                       | Chủ quán        | 2027-01-10  | đúng                                                                                                                                                                                                                                                                                    | ok    |
| 7   | Có cần một đơn trả bằng hai cách (một phần tiền mặt, một phần chuyển khoản) không? Hiện chưa có luồng                                                                                                                                            | DON-UC-001/AF-8                                                  | Chủ quán        | 2027-01-10  | Đã đóng (DOC-04 câu 10): được, ghi rõ số tiền mặt và số chuyển khoản                                                                                                                                                                                                                    | ok    |
| 8   | "Báo cáo ngày" (DOC-03 mục 3.1, đợt 1) chưa có BRD riêng; tạm gộp vào báo cáo ca. Có cần thêm BRD qua CR không?                                                                                                                                  | TT-UC-002 bước 8                                                 | Chủ quán        | 2027-01-10  | có                                                                                                                                                                                                                                                                                      | ok    |
| 9   | Đổi thưởng được món nào; số ly đã tích có hết hạn không?                                                                                                                                                                                         | KH-UC-002, KH-UC-003                                             | Chủ quán        | 2027-06-30  | Trả lời một phần (DOC-04 câu 16, câu 27): mặc định theo đơn, 10 điểm, hạn 3 tháng, cấu hình được. Còn mở: món thưởng mặc định, mốc tính hạn (DOC-04 câu 33)                                                                                                                             | ok    |
| 10  | Ca có nhiều người chịu trách nhiệm: lệch quỹ, lệch kho tính cho cả nhóm hay cho người đăng nhập lúc thao tác?                                                                                                                                    | CA-UC-002; TT-UC-002/AF-1                                        | Chủ quán        | 2027-01-10  | Trả lời một phần (DOC-04 câu 14): mặc định 1 người, chọn theo thao tác hoặc cả nhóm. Còn mở: cách quy trách nhiệm khi lệch: tạm thời ghi theo ca nhưng cũng ghi rõ ai thao tác                                                                                                          | ok    |
| 11  | Đơn khách gửi qua QR bàn: khách chuyển khoản trên điện thoại trước, hay nhân viên thu tại bàn khi xác nhận?                                                                                                                                      | DON-UC-004                                                       | Chủ quán        | 2027-06-30  | khách chuyển khoản sẽ làm sau, trước mắt nhân viên thu tại bàn                                                                                                                                                                                                                          | ok    |
| 12  | Món có pha chế chưa có công thức mà đã lỡ vào đơn (ví dụ đơn QR, dữ liệu sai): bản 0.1 cho nhân viên vẫn pha, DOC-04 MENU-BR-002 không cho bán. Giữ đúng quy tắc (đổi món hoặc huỷ) hay cho ngoại lệ?                                            | DON-UC-002/EF-3; DON-UC-001/EF-5                                 | Chủ quán        | 2027-01-10  | cho nhân viên tạo món tạm và chọn nguyên liệu                                                                                                                                                                                                                                           | ok    |
| 13  | Đơn đã Hoàn tất được thêm dòng tặng thì mở lại để pha (đề xuất). Đồng ý?                                                                                                                                                                         | DON-UC-002 bước 7                                                | Chủ quán        | 2027-01-10  | đồng ý                                                                                                                                                                                                                                                                                  | ok    |
| 14  | Danh sách dùng ngoài công thức và món 0đ: ngưỡng ngày bao nhiêu, có cần ngưỡng không, cộng dồn thế nào? (DOC-04 câu 18)                                                                                                                          | KHO-UC-003/AF-1; KHO-UC-007                                      | Chủ quán        | 2027-01-10  | Đã đóng (DOC-04 câu 18): xem theo từng ngày và có tổng, không ngưỡng, không chặn                                                                                                                                                                                                        | ok    |
| 15  | Loại thao tác nào luôn bắt buộc lý do ngoài lệch quỹ? (DOC-04 câu 19)                                                                                                                                                                            | CA-UC-005; DON-UC-001/EF-4; DON-UC-002/AF-3                      | Chủ quán        | 2027-01-10  | Đã đóng (DOC-04 câu 19): huỷ đơn hoặc món, dòng điều chỉnh kho, chênh lệch đối soát vượt mức (cùng lệch quỹ)                                                                                                                                                                            | ok    |
| 16  | Số thập phân lấy mấy chữ số; có thêm kiểu mức cho phép "% lượng đã dùng trong kỳ" không? (DOC-04 câu 20)                                                                                                                                         | KHO-UC-004 bước 3; KHO-UC-008 bước 4                             | Chủ quán        | 2027-01-10  | Đã đóng (DOC-04 câu 20): 1 chữ số; có thêm kiểu % lượng đã dùng                                                                                                                                                                                                                         | ok    |
| 17  | Nhóm tuỳ chọn gia giảm ban đầu, giá cộng thêm hoặc giảm, có theo dõi kho đá không? (DOC-04 câu 21)                                                                                                                                               | MENU-UC-002/AF-3; DON-UC-001 bước 2                              | Chủ quán        | 2027-01-10  | Trả lời một phần (DOC-04 câu 21): topping thêm thì cộng tiền. Còn mở: nhóm tuỳ chọn ban đầu, bớt có giảm tiền không (DOC-04 câu 28). - không . Đá: nguyên liệu tự kiểm soát - có theo dõi nhưng là theo dõi chung (chat 2026-12-04)                                                     | ok    |
| 18  | Thay hoặc bỏ nguyên liệu: giá giữ nguyên hay đổi; có khai báo sẵn nguyên liệu thay thế không? (DOC-04 câu 22)                                                                                                                                    | DON-UC-001/AF-7; DON-UC-002/AF-4                                 | Chủ quán        | 2027-01-10  | Đã đóng (DOC-04 câu 22): giá giữ nguyên, không khai báo sẵn nguyên liệu thay thế                                                                                                                                                                                                        | ok    |
| 19  | Làm lại ghi dòng 0đ trong bill gốc; bill thuộc ca đã chốt thì tạo bill 0đ mới. Đồng ý? (DOC-04 câu 23)                                                                                                                                           | DON-UC-002/AF-2                                                  | Chủ quán        | 2027-01-10  | Đã đóng (DOC-04 câu 23): không; ly làm lại ghi riêng, không ra bill cho khách                                                                                                                                                                                                           | ok    |
| 20  | Tặng khi khách không có bill thì tạo bill mới; báo cáo có hiện riêng tổng giá gốc món tặng không? (DOC-04 câu 24)                                                                                                                                | DON-UC-001/AF-6; TT-UC-002 bước 8                                | Chủ quán        | 2027-01-10  | Trả lời một phần (DOC-04 câu 24): giá bán 0đ, vẫn tính lượng dùng và tiền nguyên liệu. Còn mở: bill mới khi khách không có bill, hiện riêng tổng giá gốc - có (DOC-04 câu 31)                                                                                                           | ok    |
| 21  | Phần phân biệt máy trong mã đơn; ai được lưu trữ; đơn lưu trữ có tra cứu, báo cáo, lấy lại được không; đợt nào? (DOC-04 câu 25; đợt là đề xuất)                                                                                                  | DON-UC-001/AF-2; DON-UC-005                                      | Chủ quán        | 2027-01-10  | Trả lời một phần (DOC-04 câu 25): mã có phần phân biệt máy; lưu trữ do quản trị; đơn lưu trữ tra cứu, báo cáo, lấy lại được. Còn mở: đợt của DON-UC-005                                                                                                                                 | ok    |
| 22  | Thứ tự áp nhiều mã, giới hạn số mã, đợt làm khuyến mãi? (DOC-04 câu 26)                                                                                                                                                                          | MENU-UC-004; DON-UC-001/AF-3                                     | Chủ quán        | 2027-06-30  | Trả lời một phần (DOC-04 câu 26): ly tặng trước rồi mới giảm; khuyến mãi mã đợt 3. Còn mở: giới hạn số mã - có giới hạn theo setup từng mã (DOC-04 câu 32)                                                                                                                              | ok    |
| 23  | Chuyển khoản thiếu thì thu thêm bằng tiền mặt hoặc chuyển khoản (DOC-04 TT-BR-002 ghi là đề xuất). Đồng ý?                                                                                                                                       | DON-UC-001/AF-1                                                  | Chủ quán        | 2027-01-10  | đồng ý                                                                                                                                                                                                                                                                                  | ok    |
| 24  | Hết nguyên liệu không phải topping: còn được đổi thủ công không? (DOC-04 câu 29)                                                                                                                                                                 | DON-UC-001/AF-7; DON-UC-002/AF-4                                 | Chủ quán        | 2027-01-10  | không                                                                                                                                                                                                                                                                                   | ok    |
| 25  | Cách tính lượng đã dùng cho kiểu mức "% lượng đã dùng" và làm tròn? (DOC-04 câu 30)                                                                                                                                                              | KHO-UC-004; KHO-UC-008                                           | Chủ quán        | 2027-01-10  | đồng ý                                                                                                                                                                                                                                                                                  | ok    |
| 26  | Lý do của ly làm lại có luôn bắt buộc không? (DOC-04 câu 34)                                                                                                                                                                                     | DON-UC-002/AF-2; CA-UC-005                                       | Chủ quán        | 2027-01-10  | có                                                                                                                                                                                                                                                                                      | ok    |
| 27  | Đồng ý danh sách việc không cấp cho nhân viên (cấp quyền, tài khoản, xoá dữ liệu khách, đánh dấu đã xem)? (DOC-04 câu 35)                                                                                                                        | CA-UC-003; CA-UC-006; KHO-UC-007                                 | Chủ quán        | 2027-01-10  | đồng ý                                                                                                                                                                                                                                                                                  | ok    |
| 28  | Độ chia quyền; có được tự duyệt việc của mình không; thời hạn của quyền; quyền xét theo người đăng nhập? (DOC-04 câu 36, 42, 44)                                                                                                                 | CA-UC-006; TT-UC-001/AF-1                                        | Chủ quán        | 2027-01-10  | chỉ có chủ quán được , khi nào thu hồi thì mất quyền                                                                                                                                                                                                                                    | ok    |
| 29  | Báo hết món thì chặn, hết nguyên liệu thì cảnh báo? Ai được báo, có cần cấp quyền? Làm ở đợt 1? (DOC-04 câu 37)                                                                                                                                  | MENU-UC-005; DON-UC-001/EF-6                                     | Chủ quán        | 2027-01-10  | đồng ý, ai cũng được cảnh báo không cần cấp quyền, làm đợt 1                                                                                                                                                                                                                            | ok    |
| 30  | Ai báo cuối ngày; chưa báo thì nhắc hay chặn chốt ca? (DOC-04 câu 38, 39)                                                                                                                                                                        | KHO-UC-009; TT-UC-002                                            | Chủ quán        | 2027-01-10  | nhân viên trong ca, hoặc chủ . nhắc thôi , nhân viên thì chặn chốt ca                                                                                                                                                                                                                   | ok    |
| 31  | Cách kiểm và ghi chênh số báo cuối ngày; chênh có vào danh sách cho quản trị? (DOC-04 câu 40)                                                                                                                                                    | KHO-UC-009                                                       | Chủ quán        | 2027-01-10  | có                                                                                                                                                                                                                                                                                      | ok    |
| 32  | Đổi cách kiểm soát giữa chừng; đồ dùng một lần có được chọn; đơn vị mua dùng để báo? (DOC-04 câu 41)                                                                                                                                             | KHO-UC-008/AF-2; KHO-UC-009                                      | Chủ quán        | 2027-01-10  | có                                                                                                                                                                                                                                                                                      | ok    |
| 33  | Giá vốn món có nguyên liệu tự kiểm soát hiện thế nào? (DOC-04 câu 43)                                                                                                                                                                            | MENU-UC-003                                                      | Chủ quán        | 2027-01-10  | hiện giá gốc, đã sd là coi như trừ thẳng toàn bộ, sau sd k tính đến khi nào nhập mới                                                                                                                                                                                                    | ok    |
| 34  | Màn Tổng quan quán: mọi người đang đăng nhập xem được cả tiền mặt dự kiến của ca (đề xuất, vì nhân viên đứng ca cũng chốt ca), hay chỉ quản trị và người được cấp quyền?                                                                         | DON-UC-007 bước 5, EF-2                                          | Chủ quán        | trước đợt 1 | tất cả                                                                                                                                                                                                                                                                                  | ok    |
| 35  | Nhóm khách về mà còn đơn chưa thu: chặn đánh dấu về tới khi thu xong (đề xuất), hay chỉ cảnh báo rồi vẫn cho đánh dấu?                                                                                                                           | DON-UC-003/AF-4                                                  | Chủ quán        | trước đợt 1 | chặn                                                                                                                                                                                                                                                                                    | ok    |
| 36  | Ghi đơn cho bàn chỉ có một nhóm đang ngồi: mặc định là "gọi thêm" của nhóm đó, nhân viên đổi sang "nhóm mới" khi cần (đề xuất). Đồng ý?                                                                                                          | DON-UC-001/AF-10                                                 | Chủ quán        | trước đợt 1 | đồng ý                                                                                                                                                                                                                                                                                  | ok    |
| 37  | Đánh dấu nhầm nhóm đã về: cho người có quyền mở lại nhóm kèm lý do, giữ giờ ra cũ trong nhật ký (đề xuất). Đồng ý? Ai được mở lại (mọi nhân viên hay cần cấp quyền)?                                                                             | DON-UC-003/EF-2                                                  | Chủ quán        | trước đợt 1 | đồng ý, mọi nhân viên: ai đang đăng nhập cũng mở lại được, không cần cấp quyền; vẫn chọn lý do theo danh sách như đề xuất (chủ quán chốt lại trong chat 2026-12-07) | ok    |


