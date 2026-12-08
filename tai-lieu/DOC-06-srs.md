# DOC-06 — Đặc tả yêu cầu phần mềm (SRS): Phần mềm quản lý bán hàng quán HIÊN — mọi module

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.10 | 2026-12-08 | Draft | BA-06 | mvp |

> Nguyên tắc: `quy-tac/BA/DOC-06-srs.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.
> Bản 0.2 (2026-12-05): cập nhật theo trả lời 13 câu ở mục 7 của chủ quán. Phần phải đổi ở DOC-03/04/05/19 lập thành CR-013 … CR-023 (DOC-18, Proposed); FR phụ thuộc CR ghi "chờ CR-0NN" và liệt kê ở mục 3.4.
> Duyệt (chủ quán xác nhận trong chat 2026-12-08, "xác nhận" 4 điểm câu 19, 46a, 46c): TT-FR-028, TT-FR-030, KHO-FR-055, KHO-FR-056, KHO-FR-057 → `ok`. KHO-FR-010, TT-FR-025 giữ `hỏi lại` (còn thay đổi khác của CR-026). Bằng chứng `bang-chung/BA-06/14-ok-xac-nhan.md`.
> Duyệt (chủ quán duyệt trong chat 2026-12-08, "Duyệt tất cả", ghi vào bảng không đổi số phiên bản): KHO-FR-010, TT-FR-025 → `ok`. Bằng chứng `bang-chung/BA-06/15-ok-tat-ca.md`.
> Duyệt (chủ quán duyệt trong chat 2026-12-08, "Duyệt tất cả", ghi vào bảng không đổi số phiên bản): MENU-FR-019, 020, 021; TT-FR-007, 016, 018; CA-FR-031, 033; KHO-FR-001–008, 011–024, 026–036, 039, 050 → `ok` (hết `hỏi lại` do CR-026). Bảng "Duyệt ý chính" (11 dòng) vẫn trống, chưa duyệt. Bằng chứng `bang-chung/BA-06/16-ok-cr026.md`.
> Duyệt (chủ quán duyệt trong chat 2026-12-08, "đã duyệt" DOC-06 0.8, không đổi số phiên bản): cả 11 dòng bảng "Duyệt ý chính" → `ok` (bao các mục con); câu 18 mục 7 trả lời "được" → `ok` (hệ quả chưa sửa FR/UC/DOC-19, chờ chủ quán quyết mở CR). Bằng chứng `bang-chung/BA-06/17-ok-doc06.md`.
> Bản 0.10 (2026-12-08, chủ quán quyết trong chat 2026-12-08 qua hộp hỏi): bỏ trường hợp "Món không còn → báo 'Không có bản ghi.'" của MENU-FR-001 (mục 3.3; mục 3.1 không nhắc): menu không có lệnh xoá món, chỉ báo hết hoặc tắt bán. Cột ngoại lệ ghi "—". MENU-FR-001 và ý chính #2 giữ `ok` (nguồn: chủ quán quyết trong chat 2026-12-08). Dòng "Dựa trên" cập nhật theo DOC-05 0.12, DOC-19 0.14. Bằng chứng `bang-chung/BA-06/19-quyet-2-diem.md`.
> Bản 0.9 (2026-12-08, chủ quán quyết sửa trong chat 2026-12-08: "quyết sửa doc 6 và 19"): sửa mục 3.3 (và TT-FR-025 mục 3.1) cho khớp DOC-07 0.1 đã duyệt (mục 7 câu 1, 2, 5, 6, 52, 61, 68, 71, 77, 91). Chữ thông báo: MENU-FR-009 "Lượng phải lớn hơn 0 và đủ cho từng hình thức bán.", "Thiếu bước làm.", "Nguyên liệu chưa có trong danh mục."; MENU-FR-012 chưa chọn đơn vị gốc thì ô tô đỏ, đơn vị gốc khoá khi đã có dòng kho; MENU-FR-018 "Bạn không có quyền mở bán lại. Nhờ quản trị."; TT-FR-004 "Khoản chi chưa được duyệt, không lưu.", "Không tự duyệt khoản chi của mình."; CA-FR-001, CA-FR-006 trống mật khẩu hoặc không có người chịu trách nhiệm thì nút mờ, không hiện chữ; CA-FR-009 "Mật khẩu 6–50 ký tự và hai lần phải khớp." (được trùng mật khẩu cũ); CA-FR-034 tách chữ: "Chỉ Quản trị được cấp quyền." cho cấp, thu hồi quyền, "Chỉ Quản trị làm được việc này." cho các việc riêng quản trị còn lại (cả DON-FR-054); KHO-FR-010 thiếu lý do thì nút ghi mờ, không hiện chữ; TT-FR-025 ghi rõ người không có việc 16 không thấy số đơn, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, chuyển khoản cần kiểm. Không mở CR (chủ quán đã quyết trong chat). Mục `ok` giữ `ok` (TT-FR-025, ý chính #8): chữ chỉ khớp tài liệu đã duyệt; nguồn: chủ quán quyết sửa trong chat 2026-12-08. Không sửa: MENU-FR-001 "Món không còn" (DOC-07 câu 18 chưa chốt cách), DOC-05 TT-UC-004 AF-3. Bằng chứng `bang-chung/BA-06/18-sua-doc06-doc19.md`.
> Bản 0.8 (2026-12-08): ghi trả lời câu 19, 20 mục 7 và DOC-04 câu 46–48 (chủ quán trả lời trong chat 2026-12-07). TT-FR-030 Should → Must, đổi từ nhắc sang chặn: còn món Chờ pha thì không cho đếm và chốt ca (DOC-04 câu 46c). TT-FR-028 chênh trong mức vẫn bắt lý do (46a). KHO-FR-057, KHO-FR-010: sửa tổng tiền dòng nhập chỉ khi lô chưa được dùng, sửa thì giá lô tính lại (câu 19). KHO-FR-056: lô đang dùng tại giờ đếm (câu 20). KHO-FR-055, TT-FR-025 bỏ chữ "đề xuất" (46b, câu 47). KHO-FR-050 (KHO-UC-007) giữ đợt 2 (câu 48). CA-FR-036 không đổi (đã kiểm). Bằng chứng `bang-chung/BA-06/13-tra-loi-cau-mo.md`.
> Bản 0.7 (2026-12-07): áp CR-026 (DOC-18, Approved 2026-12-07; chủ quán duyệt trong chat: "Duyệt, áp luôn"). 34 FR Must kho (KHO-FR-001 … 008, 010 … 024, 027 … 036, 039), KHO-FR-026 và TT-FR-007 đổi Đợt 2 → 1; tiền vốn chỉ quản trị và người có việc 14 (MENU-FR-019, 020, 021, KHO-FR-006, 007, 010, 015, 050, CA-FR-031, 033; mới CA-FR-036); bảng số lượng khi chốt ca (TT-FR-016, 018 sửa; mới TT-FR-026 … 030); báo cáo ngày cho nhân viên (TT-FR-025); xác nhận số đếm của ca và chênh quy ra tiền (mới KHO-FR-054 … 056); xem lại, sửa tổng tiền phiếu nhập cũ (mới KHO-FR-057). Biên tập, giữ `ok`: DON-FR-063 (bỏ phần ẩn tiền mặt dự kiến, câu 34 DOC-05), DON-FR-019 (chữ "giá gốc" → "giá niêm yết"). Mục `ok` có nội dung đổi → `hỏi lại` kèm lý do (`bang-chung/BA-06/12-ap-cr026.md`). Thêm câu 19, 20 mục 7.
> Bản 0.6 (2026-12-07): chủ quán chốt lại DOC-05 câu 37 trong chat 2026-12-07 ("mọi nhân viên" được mở lại nhóm về nhầm). DON-FR-070 bỏ điều kiện quyền (mục 3 và mục 4), giữ lý do theo danh sách. DON-FR-070 giữ `ok`: nội dung mới đúng quyết định của chủ quán (nguồn: chat 2026-12-07, `bang-chung/BA-06/11-cau37-va-cr026.md`).
> Bản 0.5 (2026-12-07): áp CR-024, CR-025 (DOC-18, Approved 2026-12-07; chat "duyệt cr24 và cr25"). DON-FR-056 … DON-FR-059 đổi nguồn sang DON-UC-001, DON-UC-003 và lên Must (DON-UC-003 thành Must); DON-FR-040, 041, 042 lên Must; sửa DON-FR-001, 040, 041, 042 (theo nhóm khách, ghép bàn); thêm DON-FR-060 … DON-FR-070 (tổng quan quán DON-UC-007, bàn tô màu, nhóm về còn đơn chưa thu, mở lại nhóm). Nguồn mới: DON-BRD-007, DON-UC-007, DON-BR-010. Mục 3.4 không còn FR chờ CR.
> Duyệt (chủ quán duyệt trong chat 2026-12-07): DON-FR-001, 040, 041, 042 (hết `hỏi lại`), DON-FR-056 … 059 (Must), DON-FR-060 … 070 → `ok`. Bảng "Duyệt ý chính" và câu 18 mục 7 chưa duyệt, giữ nguyên.
> Bản 0.4 (2026-12-07): chủ quán duyệt CR-013 … CR-023 và câu 1, 12 mục 7 (chat 2026-12-07: "Duyệt tất cả"). FR đổi nguồn từ CR sang UC, BRD, BR mới (DON-UC-006, TT-UC-004, TT-UC-005, DON-BRD-006, TT-BRD-005, DON-BR-009, TT-BR-006); CA-BR-007 thành 6 việc; khổ phiếu 80 mm. Còn CR-024 chờ duyệt (mục 3.4).

**Cách đọc cho chủ quán.** Mỗi dòng `FR` (yêu cầu chức năng) là một việc phần mềm phải làm, bắt đầu bằng "Hệ thống phải …".
Cột "Nguồn" chỉ ra bước nào trong kịch bản sử dụng (DOC-05) sinh ra yêu cầu đó. Cột "Đợt" theo DOC-03 mục 3.1
(đợt 1 bán hàng, đợt 2 kho và đối soát, đợt 3 QR bàn, tự xác nhận chuyển khoản, tích điểm). Chữ "(đề xuất)" là điều Claude suy ra,
chủ quán chưa chốt, có câu hỏi ở mục 7. Chủ quán duyệt bằng cách ghi `ok` vào cột `Duyệt`.

## Duyệt ý chính

| #   | Ý chính                                                                                                                                   | Phạm vi (mục / ID)        | Duyệt |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------- | ------------------------- | ----- |
| 1   | Phạm vi: 6 module, 3 đợt; mọi use case có FR; UC mức Must có FR cho từng bước của hệ thống                                                | Mục 1, 3.2                | ok    |
| 2   | Menu, công thức, báo hết, giá vốn, khuyến mãi                                                                                             | MENU-FR-001 … MENU-FR-024 | ok    |
| 3   | Bán hàng, thu tiền, hàng chờ pha, tặng, làm lại, bàn (nhóm khách, ghép bàn), tổng quan quán, QR bàn, lưu trữ đơn, in hoá đơn và phiếu pha | DON-FR-001 … DON-FR-070   | ok    |
| 4   | Khoản chi, chốt ca (gồm bảng số lượng), báo cáo ca, báo cáo ngày, tài khoản nhận chuyển khoản, tự xác nhận chuyển khoản                   | TT-FR-001 … TT-FR-030     | ok    |
| 5   | Đăng nhập, mở ca, tài khoản, lịch sử thao tác, danh sách lý do, cấp quyền, ẩn tiền vốn                                                    | CA-FR-001 … CA-FR-036     | ok    |
| 6   | Nhập hàng, trừ kho, hao hụt, đối soát (gồm xác nhận số đếm khi chốt ca), mức cho phép, báo cuối ngày, bán thành phẩm, cảnh báo sắp hết    | KHO-FR-001 … KHO-FR-057   | ok    |
| 7   | Khách hàng, tích điểm, xoá dữ liệu khách                                                                                                  | KH-FR-001 … KH-FR-009     | ok    |
| 8   | Chi tiết đầu vào, xử lý, đầu ra, lỗi của mọi FR mức Must                                                                                  | Mục 3.3                   | ok    |
| 9   | Yêu cầu phi chức năng tối thiểu (tốc độ, mất mạng, sao lưu, bảo mật, cỡ màn hình)                                                         | Mục 5                     | ok    |
| 10  | Câu hỏi mở cần chủ quán trả lời                                                                                                           | Mục 7                     | ok    |
| 11  | FR phụ thuộc CR chưa duyệt: không còn; CR-013 … CR-026 đã duyệt và áp                                                                     | Mục 3.4                   | ok    |

## 1. Giới thiệu & phạm vi

- Module: MENU (menu và công thức), DON (đơn hàng và bàn), TT (thanh toán), CA (ca và tài khoản), KHO (kho và đối soát),
KH (khách hàng). Một DOC-06 chung, chia theo module (bố cục phẳng).
- Dựa trên: DOC-03 phiên bản 1.8, DOC-04 phiên bản 0.10, DOC-05 phiên bản 0.12, DOC-19 phiên bản 0.14 (Draft, 24 màn hình; bản đã chốt là 0.7,
`tai-lieu/prototype/index.html`); CR-001 … CR-026 ở DOC-18 (Approved, đã áp ở DOC-03/04/05; màn hình theo CR-013 … CR-026 đã vẽ ở DOC-19 0.8, 0.9, 0.11, chờ chốt lại).
- Trong phạm vi tài liệu này: mọi use case ở DOC-05 mục 2 (36 UC). UC mức Must (22 UC, đợt 1 và đợt 2) có FR cho từng bước
của hệ thống và có chi tiết ở mục 3.3. UC mức Should / Could chỉ có danh sách FR ở mục 3.1; chi tiết viết khi tới đợt
(giống DOC-19 câu 4).
- Ngoài phạm vi: như DOC-03 mục 3.2 (hoá đơn điện tử, kế toán thuế, bán online, giao hàng, tính lương, chấm công).
- Tài liệu này nói phần mềm **phải làm gì**, không nói làm bằng công nghệ gì; công nghệ chọn ở bước kiến trúc (DEV-01, DOC-08).

### 1.1 Định nghĩa & tài liệu tham chiếu ▸ full

- Thuật ngữ dự án: DOC-03 mục 11. Từ viết tắt chung: `quy-tac/thuat-ngu-viet-tat.md`.
- Tài liệu tham chiếu: DOC-03, DOC-04, DOC-05, DOC-18, DOC-19 (bản phác `tai-lieu/prototype/index.html`).
- Cách ghi nguồn: `DON-UC-001#8` là bước 8 luồng chính của DON-UC-001; `#AF-1` là luồng thay thế, `#EF-1` là luồng ngoại lệ.
- Số liệu: tiền là số nguyên đồng (đ); lượng và % lấy 1 chữ số sau dấu phẩy (DOC-04 mục 1).

## 2. Mô tả tổng quan ▸ full

Viết gọn ở chế độ mvp; số liệu lấy từ DOC-03, không thêm mới.

### 2.1 Bối cảnh sản phẩm

Phần mềm tự làm cho quán cà phê vườn HIÊN (Mang Yang), chưa khai trương. Mục tiêu nghiệp vụ: BO-001 (mọi lần bán, thu tiền truy
lại được), BO-002 (kiểm soát thất thoát), BO-003 (người mới pha đúng công thức), BO-004 (khách gọi món, trả tiền, chờ món tối đa
7 phút). Làm 3 đợt theo DOC-03 mục 3.1.

### 2.2 Nhóm người dùng (trỏ ACT ở DOC-05)

- ACT-001 Quản trị (chủ quán): toàn quyền, gồm xem tiền vốn; 6 việc chỉ quản trị làm (DOC-04 CA-BR-007).
- ACT-002 Nhân viên (cả chủ quán khi đứng ca): bán, thu, pha, ghi hao hụt, chốt ca và đếm nguyên liệu khi chốt ca; không thấy tiền vốn trừ khi được cấp việc 14 "xem tiền vốn" (DOC-04 CA-BR-010); làm việc của quản trị khi được cấp quyền.
- ACT-003 Khách tại bàn: tự gửi món qua QR (đợt 3); đồng ý tích điểm (đợt 3).
- ACT-004 Dịch vụ báo biến động số dư (đợt 3, chưa chọn nhà cung cấp).

### 2.3 Môi trường vận hành

- Máy quầy: laptop, máy cảm ứng hoặc máy tính bảng, **chưa chọn** (C-007; chọn ở DEV-01). Vì vậy giao diện phải dùng được
ở bề rộng 320 px đến 1920 px (C-008, NFR-U01).
- Bán được khi mất internet (C-002, NFR-A01).
- Quy mô: 12 bàn, khoảng 30 bill mỗi ngày (A-001); menu đầu khoảng 15–18 món (A-002).

### 2.4 Ràng buộc thiết kế & triển khai (trỏ C ở DOC-01 / DOC-03)

- C-001 ngân sách: vốn quán đang vượt trần 100 triệu, ưu tiên thiết bị sẵn có; cân điện tử để đếm theo g có thể bổ sung sau (CR-026, chưa báo giá).
- C-005: tự làm toàn bộ, không thuê phần mềm bán hàng (0đ tiền thuê phần mềm).
- C-006: một mình chủ quán lập trình và bảo trì (NFR-M01, NFR-M02).
- C-003: một người vừa pha vừa phục vụ, thao tác phải ít bước (NFR-U02).
- C-004: dữ liệu khách theo luật bảo vệ dữ liệu cá nhân (NFR-C01).
- C-002, C-007, C-008: xem 2.3.

### 2.5 Giả định & phụ thuộc (trỏ A ở DOC-01 / DOC-03)

- A-001, A-002: dùng để đặt con số ở mục 5.
- Phụ thuộc: ngân hàng của quán hỗ trợ chuyển khoản theo mã VietQR (đợt 1); dịch vụ báo biến động số dư (đợt 3, cần internet).

## 3. Yêu cầu chức năng

### 3.1 Danh sách yêu cầu chức năng

Kiểm bằng: Kiểm thử (Test) · Trình diễn (Demonstration) · Xem xét (Inspection) · Phân tích (Analysis).
"Người có quyền X" nghĩa là quản trị, hoặc nhân viên đang được cấp quyền X (DOC-04 CA-BR-003, CA-BR-006).

#### Module MENU — Menu và công thức

| ID          | Yêu cầu (Hệ thống phải …)                                                                                                                                                                                                                             | Ưu tiên (MoSCoW) | Nguồn (UC / BRD)                | Quy tắc (BR)            | Màn hình (SCR) | Kiểm bằng  | Đợt | Trace                                 | Duyệt |
| ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- | ------------------------------- | ----------------------- | -------------- | ---------- | --- | ------------------------------------- | ----- |
| MENU-FR-001 | Hệ thống phải hiện thông tin hiện tại của món được chọn: tên, nhóm món, giá tại quán, giá mang đi, ảnh, trạng thái                                                                                                                                    | Must             | MENU-UC-001#2                   | MENU-BR-001             | MENU-SCR-001   | Trình diễn | 1   | MENU-UC-001, MENU-BRD-001             | ok    |
| MENU-FR-002 | Hệ thống phải từ chối lưu món khi tên trùng một món đang bán, khi một giá đã nhập không phải số nguyên không âm, hoặc khi cả hai giá đều để trống                                                                                                     | Must             | MENU-UC-001#4, MENU-UC-001#EF-1 | MENU-BR-001             | MENU-SCR-001   | Kiểm thử   | 1   | MENU-UC-001, MENU-BRD-001             | ok    |
| MENU-FR-003 | Hệ thống phải lưu món ở trạng thái Đang bán, giá mới chỉ áp cho dòng món thêm vào đơn sau thời điểm lưu                                                                                                                                               | Must             | MENU-UC-001#6                   | MENU-BR-001             | MENU-SCR-001   | Kiểm thử   | 1   | MENU-UC-001, MENU-BRD-001             | ok    |
| MENU-FR-004 | Hệ thống phải ghi nhật ký mỗi lần đổi giá món: món, hình thức, giá cũ, giá mới, người, giờ                                                                                                                                                            | Must             | MENU-UC-001#6                   | CA-BR-001               | CA-SCR-004     | Kiểm thử   | 1   | MENU-UC-001, MENU-BRD-001             | ok    |
| MENU-FR-005 | Hệ thống phải chỉ cho chọn khi ghi đơn hình thức bán (tại quán, mang đi) mà món có giá                                                                                                                                                                | Must             | MENU-UC-001#AF-2                | MENU-BR-001             | DON-SCR-001    | Kiểm thử   | 1   | MENU-UC-001, MENU-BRD-001             | ok    |
| MENU-FR-006 | Hệ thống phải chuyển món sang Tạm ngừng khi người có quyền chọn tạm ngừng; món Tạm ngừng không hiện để chọn khi ghi đơn                                                                                                                               | Must             | MENU-UC-001#AF-1                | CA-BR-003               | MENU-SCR-001   | Kiểm thử   | 1   | MENU-UC-001, MENU-BRD-001             | ok    |
| MENU-FR-007 | Hệ thống phải nhận tối đa 4 ảnh cho mỗi món, mỗi ảnh lưu dưới 1 MB (ảnh lớn hơn được tự thu nhỏ trước khi lưu); file không đọc được thành ảnh thì từ chối                                                                                             | Should           | MENU-UC-001#3                   | MENU-BR-008             | MENU-SCR-001   | Kiểm thử   | 1   | MENU-UC-001, MENU-BRD-007             | ok    |
| MENU-FR-008 | Hệ thống phải hiện công thức đang dùng của món theo từng hình thức bán: nguyên liệu, lượng, bước làm, nhóm tuỳ chọn gia giảm                                                                                                                          | Must             | MENU-UC-002#2                   | MENU-BR-002             | MENU-SCR-002   | Trình diễn | 1   | MENU-UC-002, MENU-BRD-002             | ok    |
| MENU-FR-009 | Hệ thống phải từ chối lưu công thức khi có nguyên liệu không có trong danh mục, có lượng hoặc số trái không lớn hơn 0, thiếu dòng nguyên liệu cho một hình thức bán có giá, hoặc thiếu bước làm                                                       | Must             | MENU-UC-002#4, MENU-UC-002#EF-1 | MENU-BR-002, KHO-BR-005 | MENU-SCR-002   | Kiểm thử   | 1   | MENU-UC-002, MENU-BRD-002             | ok    |
| MENU-FR-010 | Hệ thống phải lưu công thức cùng tuỳ chọn gia giảm thành một phiên bản mới có hiệu lực từ giờ lưu; đơn đã bán giữ phiên bản cũ                                                                                                                        | Must             | MENU-UC-002#6                   | MENU-BR-003             | MENU-SCR-002   | Kiểm thử   | 1   | MENU-UC-002, MENU-BRD-002             | ok    |
| MENU-FR-011 | Hệ thống phải hiện danh sách món đang bán chưa có công thức hợp lệ sau mỗi lần lưu công thức                                                                                                                                                          | Must             | MENU-UC-002#7                   | MENU-BR-002             | MENU-SCR-002   | Kiểm thử   | 1   | MENU-UC-002, MENU-BRD-002             | ok    |
| MENU-FR-012 | Hệ thống phải cho người có quyền khai báo nguyên liệu mới với tên, đơn vị gốc (g, ml hoặc cái), nhóm nguyên liệu và dấu topping (có hoặc không; DOC-06 câu 11, CR-022); không cho đổi đơn vị gốc của nguyên liệu đã có dòng kho                   | Must             | MENU-UC-002#AF-1                | KHO-BR-003, DON-BR-008  | MENU-SCR-002   | Kiểm thử   | 1   | MENU-UC-002, MENU-BRD-002, CR-022     | ok    |
| MENU-FR-013 | Hệ thống phải cho đánh dấu món "không cần công thức" gắn với một mặt hàng kho (1 cái mỗi món) và không tính món đó là thiếu công thức                                                                                                                 | Must             | MENU-UC-002#AF-2                | MENU-BR-002             | MENU-SCR-002   | Kiểm thử   | 1   | MENU-UC-002, MENU-BRD-002             | ok    |
| MENU-FR-014 | Hệ thống phải cho khai báo nhóm tuỳ chọn gia giảm theo món (kiểu chọn một hoặc chọn nhiều, có lựa chọn mặc định); mỗi lựa chọn có tên, thay đổi lượng nguyên liệu (cộng hoặc trừ, đơn vị gốc, 1 chữ số thập phân) và giá cộng thêm là số nguyên từ 0đ | Must             | MENU-UC-002#AF-3                | MENU-BR-006             | MENU-SCR-002   | Kiểm thử   | 1   | MENU-UC-002, MENU-BRD-005             | ok    |
| MENU-FR-015 | Hệ thống phải ghi trạng thái "hết" cho món hoặc nguyên liệu khi bất kỳ người đang đăng nhập báo hết, không kiểm quyền, kèm người, giờ (DOC-06 câu 1, CR-013)                                                                                      | Must             | MENU-UC-005#3                   | MENU-BR-007             | MENU-SCR-003   | Kiểm thử   | 1   | MENU-UC-005, MENU-BRD-006, CR-013     | ok    |
| MENU-FR-016 | Hệ thống phải chặn thêm món đang báo hết vào đơn mới; món đã có trong đơn trước lúc báo hết giữ nguyên                                                                                                                                                | Must             | MENU-UC-005#4, DON-UC-001#EF-6  | MENU-BR-007             | DON-SCR-001    | Kiểm thử   | 1   | MENU-UC-005, DON-UC-001, MENU-BRD-006 | ok    |
| MENU-FR-017 | Hệ thống phải hiện cảnh báo thiếu nguyên liệu khi chọn món có nguyên liệu đang báo hết, vẫn cho thêm món vào đơn                                                                                                                                      | Must             | MENU-UC-005#4, DON-UC-001#AF-7  | MENU-BR-007, DON-BR-008 | DON-SCR-001    | Kiểm thử   | 1   | MENU-UC-005, DON-UC-001, DON-BRD-005  | ok    |
| MENU-FR-018 | Hệ thống phải chỉ cho quản trị hoặc nhân viên được cấp quyền mở bán lại bỏ trạng thái "hết" của món hoặc nguyên liệu, ghi người, giờ (CR-013) | Must             | MENU-UC-005#AF-1                | MENU-BR-007             | MENU-SCR-003   | Kiểm thử   | 1   | MENU-UC-005, MENU-BRD-006, CR-013     | ok |
| MENU-FR-019 | Hệ thống phải tính giá vốn từng món theo hình thức bán bằng lượng trong công thức đang dùng nhân đơn giá theo đơn vị gốc của lô đang dùng (lô nhập sớm nhất còn tồn) của từng nguyên liệu; kết quả chỉ quản trị và người có việc 14 "xem tiền vốn" thấy (CA-BR-010, CR-026) | Should | MENU-UC-003 | MENU-BR-004, CA-BR-010 | — | Kiểm thử | 2 | MENU-UC-003, MENU-BRD-003 | ok |
| MENU-FR-020 | Hệ thống phải hiện cho mỗi món và hình thức: giá bán, giá vốn, lãi gộp; ghi "thiếu giá" khi có nguyên liệu chưa có giá nhập; ghi "chưa gồm nguyên liệu tự kiểm soát" khi công thức có nguyên liệu loại đó; chỉ quản trị và người có việc 14 "xem tiền vốn" thấy (CA-BR-010, CR-026) | Should | MENU-UC-003 | MENU-BR-004, KHO-BR-016, CA-BR-010 | — | Kiểm thử | 2 | MENU-UC-003, MENU-BRD-003 | ok |
| MENU-FR-021 | Hệ thống phải hiện riêng tiền nguyên liệu tự kiểm soát đã dùng theo kỳ, tính theo giá lô, không chia vào giá vốn từng món (DOC-05 câu 33, DOC-06 câu 13); chỉ quản trị và người có việc 14 "xem tiền vốn" thấy (CA-BR-010, CR-026) | Should | MENU-UC-003 | MENU-BR-004, KHO-BR-018, CA-BR-010 | — | Kiểm thử | 2 | MENU-UC-003, MENU-BRD-003 | ok |
| MENU-FR-022 | Hệ thống phải cho tạo mã khuyến mãi loại giảm %, giảm số tiền hoặc tặng món, với ngày bắt đầu, ngày hết hạn, số lần dùng tối đa của mã                                                                                                                | Could            | MENU-UC-004                     | MENU-BR-005             | —              | Kiểm thử   | 3   | MENU-UC-004, MENU-BRD-004             | ok    |
| MENU-FR-023 | Hệ thống phải áp mã khuyến mãi vào đơn theo thứ tự tặng món, giảm %, giảm số tiền; tổng giảm không vượt tổng thành tiền các dòng; lưu từng mã và số tiền giảm vào đơn                                                                                 | Could            | MENU-UC-004, DON-UC-001#AF-3    | MENU-BR-005, DON-BR-006 | —              | Kiểm thử   | 3   | MENU-UC-004, DON-UC-001, MENU-BRD-004 | ok    |
| MENU-FR-024 | Hệ thống phải từ chối mã hết hạn, hết lượt dùng, hoặc mã nhập vào đơn có đổi thưởng, và báo lý do không áp                                                                                                                                            | Could            | MENU-UC-004, DON-UC-001#AF-3    | MENU-BR-005             | —              | Kiểm thử   | 3   | MENU-UC-004, DON-UC-001, MENU-BRD-004 | ok    |

#### Module DON — Đơn hàng và bàn

| ID         | Yêu cầu (Hệ thống phải …)                                                                                                                                                                                                                                                 | Ưu tiên (MoSCoW) | Nguồn (UC / BRD)                               | Quy tắc (BR)                        | Màn hình (SCR)           | Kiểm bằng  | Đợt | Trace                               | Duyệt |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- | ---------------------------------------------- | ----------------------------------- | ------------------------ | ---------- | --- | ----------------------------------- | ----- |
| DON-FR-001 | Hệ thống phải bắt chọn ít nhất một số bàn (1–12) khi đơn có hình thức tại quán, cho chọn nhiều bàn khi nhóm đông ghép bàn; bàn đang có khách thì bắt chọn nhóm (gọi thêm của một nhóm đang ngồi hoặc nhóm mới ngồi chung) | Must | DON-UC-001#1, DON-UC-001#AF-10 | DON-BR-010 | DON-SCR-001 | Kiểm thử | 1 | DON-UC-001, DON-BRD-001, DON-BRD-003, CR-024 | ok |
| DON-FR-002 | Hệ thống phải cho mỗi dòng món ghi món, số lượng (số nguyên từ 1), lựa chọn gia giảm, ghi chú; nhóm không chọn thì dùng lựa chọn mặc định                                                                                                                                 | Must             | DON-UC-001#2                                   | MENU-BR-006                         | DON-SCR-001, DON-SCR-004 | Kiểm thử   | 1   | DON-UC-001, MENU-BRD-005            | ok    |
| DON-FR-003 | Hệ thống phải tính thành tiền mỗi dòng bằng (giá món theo hình thức tại giờ thêm + tổng giá cộng thêm của lựa chọn) × số lượng, rồi hiện số phải trả của đơn                                                                                                              | Must             | DON-UC-001#3                                   | MENU-BR-001, MENU-BR-006, TT-BR-003 | DON-SCR-001              | Kiểm thử   | 1   | DON-UC-001, MENU-BRD-001            | ok    |
| DON-FR-004 | Hệ thống phải tính tiền thối bằng tiền khách đưa trừ phần còn phải trả bằng tiền mặt                                                                                                                                                                                      | Must             | DON-UC-001#6                                   | TT-BR-001                           | DON-SCR-002              | Kiểm thử   | 1   | DON-UC-001, TT-BRD-001              | ok    |
| DON-FR-005 | Hệ thống phải chặn xác nhận thu khi tiền mặt khách đưa nhỏ hơn phần còn phải trả mà đơn không có phần chuyển khoản                                                                                                                                                        | Must             | DON-UC-001#6, DON-UC-001#EF-2                  | TT-BR-001                           | DON-SCR-002              | Kiểm thử   | 1   | DON-UC-001, TT-BRD-001              | ok    |
| DON-FR-006 | Hệ thống phải cấp mã đơn khi đơn được ghi lần đầu, gồm ngày tạo, phần phân biệt máy và số thứ tự tăng dần trong ngày trên máy (đặt lại mỗi ngày); mã không trùng với mọi đơn khác, kể cả đơn đã huỷ                                                                       | Must             | DON-UC-001#8, DON-UC-001#AF-2                  | DON-BR-003                          | DON-SCR-002              | Kiểm thử   | 1   | DON-UC-001, DON-BRD-001             | ok    |
| DON-FR-007 | Hệ thống phải lưu đơn đã thu đủ ở trạng thái Đã thu – Chờ pha cùng các thông tin ở điều kiện sau của DON-UC-001                                                                                                                                                           | Must             | DON-UC-001#8                                   | DON-BR-002, CA-BR-001, CA-BR-004    | DON-SCR-002              | Kiểm thử   | 1   | DON-UC-001, DON-BRD-001, CA-BRD-001 | ok    |
| DON-FR-008 | Hệ thống phải đưa các món của đơn Đã thu – Chờ pha vào hàng chờ pha                                                                                                                                                                                                       | Must             | DON-UC-001#9                                   | DON-BR-002                          | DON-SCR-003              | Kiểm thử   | 1   | DON-UC-001, DON-BRD-002             | ok    |
| DON-FR-009 | Hệ thống phải hiện mã VietQR có sẵn số tiền còn phải trả và mã đơn trong nội dung khi nhân viên chọn chuyển khoản                                                                                                                                                         | Must             | DON-UC-001#AF-1                                | TT-BR-002                           | DON-SCR-002              | Kiểm thử   | 1   | DON-UC-001, TT-BRD-002              | ok    |
| DON-FR-010 | Hệ thống phải giữ đơn chờ chuyển khoản ở trạng thái Chờ thanh toán, ngoài hàng chờ pha, tới khi nhân viên xác nhận tiền về; trong lúc đó cho đổi sang tiền mặt hoặc huỷ đơn                                                                                               | Must             | DON-UC-001#AF-1, DON-UC-001#EF-3               | TT-BR-002, DON-BR-002               | DON-SCR-002              | Kiểm thử   | 1   | DON-UC-001, TT-BRD-002              | ok    |
| DON-FR-011 | Hệ thống phải ghi khoản chuyển khoản khi nhân viên xác nhận đã thấy tiền về: số tiền thực nhận, tài khoản nhận, giờ xác nhận, người xác nhận                                                                                                                              | Must             | DON-UC-001#AF-1                                | TT-BR-002                           | DON-SCR-002              | Kiểm thử   | 1   | DON-UC-001, TT-BRD-002              | ok    |
| DON-FR-012 | Hệ thống phải ghi khoản trả lại tiền mặt bằng phần chuyển dư (thực nhận trừ còn phải trả) kèm ghi chú, tính là chi tiền mặt của ca                                                                                                                                        | Must             | DON-UC-001#AF-1                                | TT-BR-002, TT-BR-004                | DON-SCR-002              | Kiểm thử   | 1   | DON-UC-001, TT-BRD-002              | ok    |
| DON-FR-013 | Hệ thống phải giữ đơn chưa "đã trả" khi tiền chuyển khoản về thiếu, hiện số còn thiếu và cho thu thêm bằng tiền mặt hoặc chuyển khoản                                                                                                                                     | Must             | DON-UC-001#AF-1                                | TT-BR-002, TT-BR-003                | DON-SCR-002              | Kiểm thử   | 1   | DON-UC-001, TT-BRD-002              | ok    |
| DON-FR-014 | Hệ thống phải cho trả kết hợp: số tiền mặt nhận được nhỏ hơn số phải trả, phần còn lại trả chuyển khoản; đơn chỉ thành "đã trả" khi tổng đã nhận bằng số phải trả                                                                                                         | Must             | DON-UC-001#AF-8                                | TT-BR-001, TT-BR-003                | DON-SCR-002              | Kiểm thử   | 1   | DON-UC-001, TT-BRD-001, TT-BRD-002  | ok    |
| DON-FR-015 | Hệ thống phải ghi đơn, cấp mã, thu tiền và đưa món vào hàng chờ pha khi máy quầy mất internet, đánh dấu các bản ghi đó là chờ đồng bộ                                                                                                                                     | Must             | DON-UC-001#AF-2                                | CA-BR-001, DON-BR-003               | DON-SCR-001              | Kiểm thử   | 1   | DON-UC-001, DON-BRD-001             | ok    |
| DON-FR-016 | Hệ thống phải đồng bộ các bản ghi chờ đồng bộ khi có internet lại, không mất và không nhân đôi bản ghi nào                                                                                                                                                                | Must             | DON-UC-001#AF-2                                | DON-BR-003                          | —                        | Kiểm thử   | 1   | DON-UC-001, DON-BRD-001             | ok    |
| DON-FR-017 | Hệ thống phải cho nhân viên hoặc quản trị đánh dấu đơn trả sau với lý do theo danh sách loại "trả sau", ghi đơn ở trạng thái Chưa thu – Chờ pha và đưa món vào hàng chờ pha                                                                                               | Must             | DON-UC-001#AF-4                                | DON-BR-002, CA-BR-005               | DON-SCR-002              | Kiểm thử   | 1   | DON-UC-001, DON-BRD-002             | ok    |
| DON-FR-018 | Hệ thống phải giữ danh sách đơn chờ thu của ca và cho thu tiếp một đơn trả sau từ bước chọn cách trả                                                                                                                                                                      | Must             | DON-UC-001#AF-4                                | DON-BR-002                          | DON-SCR-002              | Kiểm thử   | 1   | DON-UC-001, TT-BRD-004              | ok    |
| DON-FR-019 | Hệ thống phải ghi dòng tặng trên bill với giá niêm yết (gồm giá cộng thêm), khoản giảm bằng giá niêm yết, thành tiền 0đ, loại tặng bắt buộc chọn từ danh sách loại "tặng" | Must | DON-UC-001#AF-6 | DON-BR-006 | DON-SCR-004 | Kiểm thử | 1 | DON-UC-001, KHO-BRD-004 | ok |
| DON-FR-020 | Hệ thống phải tạo bill mới chỉ có dòng tặng khi khách chưa có bill; bill có số phải trả 0đ thành "đã trả" ngay, không qua bước thu tiền                                                                                                                                   | Must             | DON-UC-001#AF-6                                | DON-BR-006, TT-BR-003               | DON-SCR-004              | Kiểm thử   | 1   | DON-UC-001, KHO-BRD-004             | ok    |
| DON-FR-021 | Hệ thống phải cho thêm dòng tặng vào bill đã thu mà không đổi trạng thái đã thu và số phải trả                                                                                                                                                                            | Must             | DON-UC-001#AF-6                                | DON-BR-002, DON-BR-006              | DON-SCR-004              | Kiểm thử   | 1   | DON-UC-001, KHO-BRD-004             | ok    |
| DON-FR-022 | Hệ thống phải ghi trên dòng món khi một nguyên liệu hết hoặc thiếu (lúc ghi đơn hoặc lúc pha): nguyên liệu bị bỏ, "khách đồng ý", lý do theo danh sách loại "thay, bỏ nguyên liệu"; giá dòng giữ nguyên                                                                   | Must             | DON-UC-001#AF-7, DON-UC-002#AF-4               | DON-BR-008                          | DON-SCR-001, DON-SCR-003 | Kiểm thử   | 1   | DON-UC-001, DON-UC-002, DON-BRD-005 | ok    |
| DON-FR-023 | Hệ thống phải chỉ ghi nguyên liệu thay khi nhân viên tự chọn nguyên liệu thay và lượng thay, và chỉ khi nguyên liệu thiếu có dấu topping (MENU-FR-012); không tự gợi ý nguyên liệu thay                                                                                   | Must             | DON-UC-001#AF-7, DON-UC-002#AF-4               | DON-BR-008                          | DON-SCR-001, DON-SCR-003 | Kiểm thử   | 1   | DON-UC-001, DON-UC-002, DON-BRD-005 | ok    |
| DON-FR-024 | Hệ thống phải cho huỷ đơn với lý do bắt buộc, ghi đơn Đã huỷ kèm lý do, người, giờ; đơn không bị xoá và không vào hàng chờ pha                                                                                                                                            | Must             | DON-UC-001#EF-4, DON-UC-001#EF-3               | DON-BR-003, CA-BR-005               | DON-SCR-001              | Kiểm thử   | 1   | DON-UC-001, DON-BRD-001             | ok    |
| DON-FR-025 | Hệ thống phải ghi khoản hoàn tiền mặt từ quỹ ca bằng số đã thu của phần bị huỷ khi huỷ đơn hoặc huỷ món đã thu tiền; khoản hoàn tính là chi tiền mặt của ca                                                                                                               | Must             | DON-UC-002#AF-3                                | DON-BR-003, TT-BR-004               | DON-SCR-003              | Kiểm thử   | 1   | DON-UC-002, TT-BRD-004              | ok    |
| DON-FR-026 | Hệ thống phải chặn thêm vào đơn món có pha chế chưa có công thức hợp lệ cho hình thức đã chọn                                                                                                                                                                             | Must             | DON-UC-001#EF-5                                | MENU-BR-002                         | DON-SCR-001              | Kiểm thử   | 1   | DON-UC-001, MENU-BRD-002            | ok    |
| DON-FR-027 | Hệ thống phải hiện hàng chờ pha theo thứ tự giờ vào hàng chờ, mỗi món kèm số bàn hoặc "mang đi", ghi chú, số phút đã chờ                                                                                                                                                  | Must             | DON-UC-002#1                                   | —                                   | DON-SCR-003              | Kiểm thử   | 1   | DON-UC-002, DON-BRD-002             | ok    |
| DON-FR-028 | Hệ thống phải chỉ cho pha món thuộc đơn đã trả, đơn trả sau, dòng tặng, ly làm lại hoặc đơn QR đã xác nhận                                                                                                                                                                | Must             | DON-UC-002#3, DON-UC-002#EF-1, DON-UC-002#EF-2 | DON-BR-002, DON-BR-001              | DON-SCR-003              | Kiểm thử   | 1   | DON-UC-002, DON-BRD-002             | ok    |
| DON-FR-029 | Hệ thống phải hiện công thức thực của dòng món đang chọn (phiên bản lúc bán, cộng lựa chọn gia giảm, thay hoặc bỏ nguyên liệu): nguyên liệu, lượng, bước làm                                                                                                              | Must             | DON-UC-002#4                                   | KHO-BR-006, MENU-BR-006             | DON-SCR-003              | Kiểm thử   | 1   | DON-UC-002, MENU-BRD-002            | ok    |
| DON-FR-030 | Hệ thống phải ghi món Đã xong với giờ xong và người pha khi nhân viên đánh dấu xong                                                                                                                                                                                       | Must             | DON-UC-002#6                                   | CA-BR-001                           | DON-SCR-003              | Kiểm thử   | 1   | DON-UC-002, DON-BRD-002             | ok    |
| DON-FR-031 | Hệ thống phải chuyển đơn sang Hoàn tất khi mọi món chưa huỷ của đơn đã xong; còn món chưa xong thì đơn giữ Chờ pha                                                                                                                                                        | Must             | DON-UC-002#7, DON-UC-002#AF-1                  | —                                   | DON-SCR-003              | Kiểm thử   | 1   | DON-UC-002, DON-BRD-002             | ok    |
| DON-FR-032 | Hệ thống phải mở lại đơn Hoàn tất khi được thêm dòng tặng, đưa dòng tặng vào hàng chờ pha                                                                                                                                                                                 | Must             | DON-UC-002#7                                   | DON-BR-006                          | DON-SCR-003              | Kiểm thử   | 1   | DON-UC-002, KHO-BRD-004             | ok    |
| DON-FR-033 | Hệ thống phải ghi bản ghi làm lại gắn đơn gốc và dòng món gốc (món, số lượng, lý do theo danh sách loại "làm lại", người làm, giờ, ca đang mở) mà không đổi bill và số phải trả của đơn gốc                                                                               | Must             | DON-UC-002#AF-2                                | DON-BR-007                          | DON-SCR-003              | Kiểm thử   | 1   | DON-UC-002, KHO-BRD-004             | ok    |
| DON-FR-034 | Hệ thống phải đưa ly làm lại vào hàng chờ pha, kể cả khi đơn gốc thuộc ca đã chốt                                                                                                                                                                                         | Must             | DON-UC-002#AF-2                                | DON-BR-007, CA-BR-004               | DON-SCR-003              | Kiểm thử   | 1   | DON-UC-002, KHO-BRD-004             | ok    |
| DON-FR-035 | Hệ thống phải cho huỷ một món chưa pha với lý do bắt buộc, ghi dòng huỷ, người, giờ                                                                                                                                                                                       | Must             | DON-UC-002#AF-3, DON-UC-002#AF-4               | DON-BR-003, CA-BR-005               | DON-SCR-003              | Kiểm thử   | 1   | DON-UC-002, DON-BRD-002             | ok    |
| DON-FR-036 | Hệ thống phải ghi lỗi tạm thời gồm trường hợp (đã thu quên làm, hoặc đã làm quên ghi đơn), đơn liên quan nếu có, lý do theo danh sách, người, giờ, trạng thái Chưa đóng                                                                                                   | Must             | DON-UC-002#AF-5                                | DON-BR-005                          | DON-SCR-003              | Kiểm thử   | 1   | DON-UC-002, DON-BRD-002             | ok    |
| DON-FR-037 | Hệ thống phải cho đóng lỗi tạm thời kèm cách xử lý (làm bù, hoàn tiền, ghi bổ sung đơn, ghi nhầm), người, giờ                                                                                                                                                             | Must             | DON-UC-002#AF-5, TT-UC-002#EF-3                | DON-BR-005                          | DON-SCR-003, TT-SCR-002  | Kiểm thử   | 1   | DON-UC-002, TT-UC-002, TT-BRD-004   | ok    |
| DON-FR-038 | Hệ thống phải báo cho quản trị khi hàng chờ pha có món có pha chế mà không có công thức                                                                                                                                                                                   | Must             | DON-UC-002#EF-3                                | MENU-BR-002                         | DON-SCR-003              | Kiểm thử   | 1   | DON-UC-002, MENU-BRD-002            | ok    |
| DON-FR-039 | Hệ thống phải cho nhân viên ghi công thức tạm cho riêng dòng món thiếu công thức đã lỡ vào đơn, bằng cách chọn nguyên liệu và lượng; công thức tạm không thành công thức của món và đưa vào danh sách riêng cho quản trị (DOC-05 câu 12, DOC-06 câu 4, CR-016)        | Must             | DON-UC-002#EF-3                                | MENU-BR-002, KHO-BR-008             | DON-SCR-003              | Kiểm thử   | 1   | DON-UC-002, MENU-BRD-002, CR-016    | ok    |
| DON-FR-040 | Hệ thống phải tạo nhóm khách mới, ghi giờ vào của nhóm và chuyển bàn sang Có khách khi một đơn tại quán được ghi cho bàn đang trống (với nhóm ghép bàn: mọi bàn đã chọn) | Must | DON-UC-003#1, DON-UC-001#8 | DON-BR-010 | DON-SCR-001, DON-SCR-006 | Kiểm thử | 1 | DON-UC-003, DON-BRD-003, CR-025 | ok |
| DON-FR-041 | Hệ thống phải cho đánh dấu một nhóm khách đã về và ghi giờ ra của nhóm, người, giờ thao tác | Must | DON-UC-003#3, DON-UC-003#4 | DON-BR-010, CA-BR-001 | DON-SCR-006 | Kiểm thử | 1 | DON-UC-003, DON-BRD-003, CR-024 | ok |
| DON-FR-042 | Hệ thống phải hiện trạng thái Trống hoặc Có khách của 12 bàn, kèm giờ vào, thời gian ngồi (tính từ giờ vào sớm nhất của nhóm còn ngồi) và số nhóm, chỉ trong phần mềm của quán, không hiện cho khách | Must | DON-UC-003#2 | DON-BR-010 | DON-SCR-006 | Trình diễn | 1 | DON-UC-003, DON-BRD-003, CR-024 | ok |
| DON-FR-043 | [HUỶ] Chủ quán trả lời DOC-06 câu 9 (2026-12-05): không nhắc bàn ngồi lâu                                                                                                                                                                                                 | Should           | DON-UC-003                                     | —                                   | —                        | —          | 1   | DON-UC-003, CR-020                  | ok    |
| DON-FR-044 | Hệ thống phải cho khách quét mã QR ở bàn để xem menu, chọn món, chọn tuỳ chọn gia giảm và gửi đơn                                                                                                                                                                         | Could            | DON-UC-004                                     | MENU-BR-006                         | —                        | Trình diễn | 3   | DON-UC-004, DON-BRD-004             | ok    |
| DON-FR-045 | Hệ thống phải tạo đơn khách gửi ở trạng thái Chờ xác nhận, gắn số bàn của mã QR, và báo trên máy quầy                                                                                                                                                                     | Could            | DON-UC-004                                     | DON-BR-001                          | —                        | Kiểm thử   | 3   | DON-UC-004, DON-BRD-004             | ok    |
| DON-FR-046 | Hệ thống phải chỉ đưa đơn QR vào hàng chờ pha sau khi nhân viên xác nhận đơn và thu tiền tại bàn                                                                                                                                                                          | Could            | DON-UC-004                                     | DON-BR-001, DON-BR-002              | —                        | Kiểm thử   | 3   | DON-UC-004, DON-BRD-004             | ok    |
| DON-FR-047 | Hệ thống phải cho nhân viên từ chối đơn QR, ghi đơn Đã huỷ kèm lý do                                                                                                                                                                                                      | Could            | DON-UC-004                                     | DON-BR-003                          | —                        | Kiểm thử   | 3   | DON-UC-004, DON-BRD-004             | ok    |
| DON-FR-048 | Hệ thống phải hiện "gọi tại quầy" trên trang QR khi đơn không gửi được tới máy quầy qua internet                                                                                                                                                                          | Could            | DON-UC-004                                     | —                                   | —                        | Kiểm thử   | 3   | DON-UC-004, DON-BRD-004             | ok    |
| DON-FR-049 | Hệ thống phải cho người có quyền chuyển các đơn trong một khoảng thời gian vào lưu trữ, giữ nguyên mã và nội dung, ghi người, giờ, khoảng thời gian; không lưu trữ đơn thuộc ca chưa chốt                                                                                 | Should           | DON-UC-005                                     | DON-BR-003                          | —                        | Kiểm thử   | 1   | DON-UC-005, DON-BRD-001             | ok    |
| DON-FR-050 | Hệ thống phải cho tra cứu, đưa vào báo cáo và lấy lại đơn đã lưu trữ                                                                                                                                                                                                      | Should           | DON-UC-005                                     | DON-BR-003                          | —                        | Kiểm thử   | 1   | DON-UC-005, DON-BRD-001             | ok    |
| DON-FR-051 | Hệ thống phải tạo phiếu hoá đơn theo mẫu hoá đơn đang dùng cho đơn đã trả và in khi nhân viên bấm In, kể cả khi mất internet (DOC-06 câu 7, CR-019) | Must | DON-UC-001#AF-9 | DON-BR-009 | DON-SCR-002 | Kiểm thử | 1 | DON-UC-001, DON-BRD-006, CR-019 | ok |
| DON-FR-052 | Hệ thống phải tạo phiếu pha theo mẫu phiếu pha đang dùng cho món ở hàng chờ pha (mã đơn, số bàn hoặc "mang đi", món, lựa chọn gia giảm, ghi chú) và in khi nhân viên bấm In (DOC-06 câu 7, CR-019) | Must | DON-UC-002#AF-6 | MENU-BR-006, DON-BR-009 | DON-SCR-003 | Kiểm thử | 1 | DON-UC-002, DON-BRD-006, CR-019 | ok |
| DON-FR-053 | Hệ thống phải có sẵn khi mới cài một mẫu hoá đơn và một mẫu phiếu pha với nội dung mặc định (nội dung: câu 15 mục 7; CR-019) | Must | DON-UC-006#2 | DON-BR-009 | — | Xem xét | 1 | DON-UC-006, DON-BRD-006, CR-019 | ok |
| DON-FR-054 | Hệ thống phải cho quản trị sửa nội dung mặc định trên từng mẫu phiếu (các dòng chữ cố định như tên quán, địa chỉ, số điện thoại, lời cảm ơn) và xem trước phiếu; lưu với người, giờ, giá trị trước và sau; mẫu mới áp cho phiếu in sau giờ lưu (DOC-06 câu 7, CR-019) | Must | DON-UC-006#4, DON-UC-006#6, DON-UC-006#AF-1, DON-UC-006#EF-2 | DON-BR-009, CA-BR-001, CA-BR-007 | — | Kiểm thử | 1 | DON-UC-006, DON-BRD-006, CR-019 | ok |
| DON-FR-055 | Hệ thống phải cho in lại phiếu hoá đơn của đơn đã trả, phiếu in lại có chữ "In lại" (câu 15 mục 7; CR-019) | Should | DON-UC-001#AF-9 | DON-BR-009 | DON-SCR-002 | Kiểm thử | 1 | DON-UC-001, DON-BRD-006, CR-019 | ok |
| DON-FR-056 | Hệ thống phải cho ghi đơn vào bàn đang có khách, nhân viên chọn: gọi thêm của một nhóm đang ngồi (giờ vào không đổi), hoặc nhóm mới ngồi chung (giờ vào riêng) | Must | DON-UC-003#AF-1, DON-UC-001#AF-10 | DON-BR-010 | DON-SCR-001 | Kiểm thử | 1 | DON-UC-003, DON-UC-001, DON-BRD-003, CR-024 | ok |
| DON-FR-057 | Hệ thống phải giữ riêng đơn và giờ vào, giờ ra của từng nhóm trên cùng một bàn | Must | DON-UC-003#AF-1, DON-UC-003#4 | DON-BR-010 | DON-SCR-006 | Kiểm thử | 1 | DON-UC-003, DON-BRD-003, CR-024 | ok |
| DON-FR-058 | Hệ thống phải cho gắn một nhóm với nhiều bàn (ghép bàn), mọi bàn đó chuyển sang Có khách, đơn và phiếu pha ghi đủ các số bàn | Must | DON-UC-003#AF-2, DON-UC-001#1 | DON-BR-010, DON-BR-009 | DON-SCR-001, DON-SCR-003 | Kiểm thử | 1 | DON-UC-003, DON-UC-001, DON-BRD-003, CR-024 | ok |
| DON-FR-059 | Hệ thống phải chỉ chuyển bàn sang Trống khi không còn nhóm nào chưa về ở bàn đó; nhóm ghép bàn về thì áp cho mọi bàn của nhóm | Must | DON-UC-003#4, DON-UC-003#AF-3 | DON-BR-010 | DON-SCR-006 | Kiểm thử | 1 | DON-UC-003, DON-BRD-003, CR-024 | ok |
| DON-FR-060 | Hệ thống phải hiện màn Tổng quan quán chỉ để xem, gồm 12 bàn với trạng thái Trống hoặc Có khách, giờ vào, thời gian ngồi và tổng tiền các đơn chưa huỷ của các nhóm còn ngồi ở bàn (ghi riêng phần chưa thu; cách tính: câu 45 DOC-04) | Must | DON-UC-007#1, DON-UC-007#2 | DON-BR-010 | DON-SCR-006 | Kiểm thử | 1 | DON-UC-007, DON-BRD-007, DON-BRD-003, CR-025 | ok |
| DON-FR-061 | Hệ thống phải hiện trên màn Tổng quan quán số đơn còn món chờ pha và số món chờ pha | Must | DON-UC-007#3 | — | DON-SCR-006 | Kiểm thử | 1 | DON-UC-007, DON-BRD-007, CR-025 | ok |
| DON-FR-062 | Hệ thống phải hiện trên màn Tổng quan quán các đơn chưa thu của ca đang mở (Chờ thanh toán, Chưa thu – trả sau): số đơn và tổng tiền còn phải thu | Must | DON-UC-007#4 | DON-BR-002 | DON-SCR-006 | Kiểm thử | 1 | DON-UC-007, DON-BRD-007, CR-025 | ok |
| DON-FR-063 | Hệ thống phải hiện trên màn Tổng quan quán ca đang mở (giờ mở, người chịu trách nhiệm) và tiền mặt dự kiến tính như TT-FR-011 tới lúc xem; chưa có ca Đang mở thì ghi "Chưa mở ca", không hiện đơn chưa thu và tiền mặt dự kiến; mọi người đang đăng nhập đều xem được tiền mặt dự kiến (DOC-05 câu 34) | Must | DON-UC-007#5, DON-UC-007#AF-3 | TT-BR-004 | DON-SCR-006 | Kiểm thử | 1 | DON-UC-007, DON-BRD-007, TT-BRD-004, CR-025 | ok |
| DON-FR-064 | Hệ thống phải hiện trên màn Tổng quan quán các món và nguyên liệu đang báo hết | Must | DON-UC-007#6 | MENU-BR-007 | DON-SCR-006 | Kiểm thử | 1 | DON-UC-007, DON-BRD-007, MENU-BRD-006, CR-025 | ok |
| DON-FR-065 | Hệ thống phải hiện trên màn Tổng quan quán các nguyên liệu sắp hết lấy từ danh sách cảnh báo của KHO-UC-005 (KHO-FR-045); chưa có cảnh báo (KHO-UC-005 làm ở đợt 2) hoặc không mặt hàng nào sắp hết thì ô để trống | Must | DON-UC-007#7, DON-UC-007#AF-4 | KHO-BR-013 | DON-SCR-006 | Kiểm thử | 1 | DON-UC-007, DON-BRD-007, KHO-BRD-006, CR-025 | ok |
| DON-FR-066 | Hệ thống phải tự cập nhật số liệu của màn Tổng quan quán khi có thao tác mới (ghi đơn, thu tiền, pha xong, báo hết, đánh dấu nhóm về) mà người xem không phải mở lại màn; không cho sửa dữ liệu trên màn này | Must | DON-UC-007#8 | — | DON-SCR-006 | Kiểm thử | 1 | DON-UC-007, DON-BRD-007, CR-025 | ok |
| DON-FR-067 | Hệ thống phải hiện các nhóm và đơn của bàn khi bấm một bàn trên màn Tổng quan quán, cho mở màn Bán hàng với bàn đó chọn sẵn hoặc đánh dấu nhóm về; nút Mở Chờ pha mở hàng chờ pha | Must | DON-UC-007#AF-1, DON-UC-007#AF-2 | DON-BR-010 | DON-SCR-006, DON-SCR-001, DON-SCR-003 | Kiểm thử | 1 | DON-UC-007, DON-BRD-007, CR-025 | ok |
| DON-FR-068 | Hệ thống phải tô màu ô bàn đang Có khách và ghi số phút đã ngồi ở ô chọn bàn của màn Bán hàng | Must | DON-UC-001#1, DON-UC-003#2 | DON-BR-010 | DON-SCR-001 | Trình diễn | 1 | DON-UC-001, DON-UC-003, DON-BRD-003, CR-025 | ok |
| DON-FR-069 | Hệ thống phải báo "Bàn còn đơn chưa thu tiền. Thu tiền trước khi đánh dấu trống." khi đánh dấu về một nhóm còn đơn Chờ thanh toán hoặc Chưa thu, và không ghi giờ ra tới khi các đơn đó đã thu (chặn: đề xuất, câu 35 DOC-05) | Must | DON-UC-003#AF-4 | DON-BR-002, DON-BR-010 | DON-SCR-006 | Kiểm thử | 1 | DON-UC-003, DON-BRD-003, CR-024 | ok |
| DON-FR-070 | Hệ thống phải cho mọi nhân viên đang đăng nhập (không cần cấp quyền) mở lại một nhóm đã đánh dấu về nhầm, kèm lý do theo danh sách; giữ giờ ra cũ trong nhật ký, ghi người, giờ và chuyển các bàn của nhóm về Có khách (DOC-05 câu 37) | Must | DON-UC-003#EF-2 | DON-BR-010, CA-BR-005 | DON-SCR-006 | Kiểm thử | 1 | DON-UC-003, DON-BRD-003, CR-024 | ok |

#### Module TT — Thanh toán

| ID        | Yêu cầu (Hệ thống phải …)                                                                                                                                                                                                                                                                                                                                | Ưu tiên (MoSCoW) | Nguồn (UC / BRD)               | Quy tắc (BR)          | Màn hình (SCR)          | Kiểm bằng  | Đợt | Trace                          | Duyệt |
| --------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- | ------------------------------ | --------------------- | ----------------------- | ---------- | --- | ------------------------------ | ----- |
| TT-FR-001 | Hệ thống phải cho ghi khoản chi gồm số tiền, người nhận, mục đích theo danh sách loại "khoản chi", ghi chú                                                                                                                                                                                                                                               | Must             | TT-UC-001#2                    | CA-BR-005             | TT-SCR-001              | Kiểm thử   | 1   | TT-UC-001, TT-BRD-004          | ok    |
| TT-FR-002 | Hệ thống phải từ chối khoản chi có số tiền không phải số nguyên dương hoặc lớn hơn tiền mặt phải có của ca                                                                                                                                                                                                                                               | Must             | TT-UC-001#3, TT-UC-001#EF-1    | TT-BR-004             | TT-SCR-001              | Kiểm thử   | 1   | TT-UC-001, TT-BRD-004          | ok    |
| TT-FR-003 | Hệ thống phải đòi người có quyền duyệt chi nhập tài khoản và mật khẩu khi khoản chi lớn hơn ngưỡng tự chi; bằng hoặc nhỏ hơn ngưỡng thì không cần duyệt                                                                                                                                                                                                  | Must             | TT-UC-001#3, TT-UC-001#AF-1    | TT-BR-005             | TT-SCR-001              | Kiểm thử   | 1   | TT-UC-001, TT-BRD-004          | ok    |
| TT-FR-004 | Hệ thống phải từ chối duyệt khi người duyệt sai mật khẩu, không có quyền duyệt chi, chọn không đồng ý, hoặc là nhân viên tự duyệt khoản của chính mình (quản trị được tự duyệt, DOC-05 câu 28)                                                                                                                                                           | Must             | TT-UC-001#AF-1, TT-UC-001#EF-2 | TT-BR-005, CA-BR-003  | TT-SCR-001              | Kiểm thử   | 1   | TT-UC-001, TT-BRD-004          | ok    |
| TT-FR-005 | Hệ thống phải ghi khoản chi vào ca đang mở, chỉ ghi thêm, kèm người duyệt nếu có                                                                                                                                                                                                                                                                         | Must             | TT-UC-001#5                    | CA-BR-004             | TT-SCR-001              | Kiểm thử   | 1   | TT-UC-001, TT-BRD-004          | ok    |
| TT-FR-006 | Hệ thống phải sửa sai khoản chi đã lưu bằng dòng điều chỉnh kèm lý do trỏ về khoản cũ; không cho sửa hay xoá khoản đã lưu                                                                                                                                                                                                                                | Must             | TT-UC-001#EF-3                 | CA-BR-004             | TT-SCR-001              | Kiểm thử   | 1   | TT-UC-001, TT-BRD-004          | ok    |
| TT-FR-007 | Hệ thống phải gợi ý ghi phiếu nhập hàng gắn với khoản chi có mục đích mua nguyên liệu | Should | TT-UC-001#AF-2 | — | TT-SCR-001, KHO-SCR-001 | Trình diễn | 1 | TT-UC-001, KHO-BRD-001 | ok |
| TT-FR-008 | Hệ thống phải cho quản trị đặt ngưỡng tự chi là số nguyên không âm, tính theo từng khoản (mặc định khi mới cài 10.000.000đ), ghi người, giờ, giá trị trước và sau                                                                                                                                                                                        | Must             | TT-UC-001#AF-3                 | TT-BR-005             | CA-SCR-002              | Kiểm thử   | 1   | TT-UC-001, TT-BRD-004          | ok    |
| TT-FR-009 | Hệ thống phải từ chối chốt ca khi ca còn đơn Chờ thanh toán hoặc Chưa thu, và hiện danh sách các đơn đó                                                                                                                                                                                                                                                  | Must             | TT-UC-002#2, TT-UC-002#AF-2    | DON-BR-002            | TT-SCR-002              | Kiểm thử   | 1   | TT-UC-002, TT-BRD-004          | ok    |
| TT-FR-010 | Hệ thống phải từ chối chốt ca khi còn lỗi tạm thời Chưa đóng, và hiện danh sách các lỗi đó                                                                                                                                                                                                                                                               | Must             | TT-UC-002#EF-3                 | DON-BR-005            | TT-SCR-002              | Kiểm thử   | 1   | TT-UC-002, TT-BRD-004          | ok    |
| TT-FR-011 | Hệ thống phải tính tiền mặt phải có bằng tiền đầu ca cộng thu tiền mặt (sau tiền thối) trừ chi tiền mặt (khoản chi, trả lại chuyển dư, hoàn tiền)                                                                                                                                                                                                        | Must             | TT-UC-002#3                    | TT-BR-004             | TT-SCR-002              | Kiểm thử   | 1   | TT-UC-002, TT-BRD-004          | ok    |
| TT-FR-012 | Hệ thống phải tính tổng tiền chuyển khoản đã xác nhận của ca theo từng tài khoản nhận                                                                                                                                                                                                                                                                    | Must             | TT-UC-002#3                    | TT-BR-002             | TT-SCR-002              | Kiểm thử   | 1   | TT-UC-002, TT-BRD-002          | ok    |
| TT-FR-013 | Hệ thống phải tính lệch quỹ bằng tiền đếm thực trừ tiền mặt phải có                                                                                                                                                                                                                                                                                      | Must             | TT-UC-002#5                    | TT-BR-004             | TT-SCR-002              | Kiểm thử   | 1   | TT-UC-002, TT-BRD-004          | ok    |
| TT-FR-014 | Hệ thống phải bắt chọn lý do lệch khi lệch quỹ khác 0đ, không có ngưỡng bỏ qua                                                                                                                                                                                                                                                                           | Must             | TT-UC-002#AF-1                 | TT-BR-004, CA-BR-005  | TT-SCR-002              | Kiểm thử   | 1   | TT-UC-002, TT-BRD-004          | ok    |
| TT-FR-015 | Hệ thống phải cho đánh dấu một khoản chuyển khoản là "cần kiểm" kèm lý do và đưa khoản đó vào báo cáo ca                                                                                                                                                                                                                                                 | Must             | TT-UC-002#AF-3                 | TT-BR-002             | TT-SCR-002              | Kiểm thử   | 1   | TT-UC-002, TT-BRD-002          | ok    |
| TT-FR-016 | Hệ thống phải ghi ca Đã chốt với tiền đầu ca, thu tiền mặt, thu chuyển khoản theo tài khoản, chi, tiền phải có, tiền đếm, lệch, lý do lệch, người chốt, giờ; kèm bảng số lượng của ca (số đếm, chênh, lý do của từng nguyên liệu đã đếm, KHO-BR-019) | Must | TT-UC-002#7 | TT-BR-004, KHO-BR-019 | TT-SCR-002 | Kiểm thử | 1 | TT-UC-002, TT-BRD-004 | ok |
| TT-FR-017 | Hệ thống phải từ chối mọi bản ghi mới vào ca đã chốt; sai sót của ca cũ được ghi ở ca đang mở kèm ghi chú trỏ về ca cũ                                                                                                                                                                                                                                   | Must             | TT-UC-002#7                    | CA-BR-004             | TT-SCR-002              | Kiểm thử   | 1   | TT-UC-002, TT-BRD-004          | ok    |
| TT-FR-018 | Hệ thống phải lập báo cáo ca gồm số đơn, doanh thu theo món, theo hình thức, theo cách trả, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm; phần số lượng: bán ra theo món, đã dùng, còn lại, số đếm, chênh, lý do của từng nguyên liệu; không có giá vốn, lãi (CA-BR-010) | Must | TT-UC-002#8 | TT-BR-004, DON-BR-006, KHO-BR-019, CA-BR-010 | TT-SCR-002 | Kiểm thử | 1 | TT-UC-002, TT-BRD-004, KHO-BRD-009 | ok |
| TT-FR-019 | Hệ thống phải chỉ cho chốt ca khi người đăng nhập thuộc người chịu trách nhiệm ca hoặc có quyền chốt ca của người khác                                                                                                                                                                                                                                   | Must             | TT-UC-002#EF-1                 | CA-BR-003             | TT-SCR-002              | Kiểm thử   | 1   | TT-UC-002, CA-BRD-005          | ok    |
| TT-FR-020 | Hệ thống phải giữ ca ở trạng thái Đang mở và không lưu số đếm khi việc chốt ca bị ngắt trước lúc xác nhận                                                                                                                                                                                                                                                | Must             | TT-UC-002#EF-2                 | —                     | TT-SCR-002              | Kiểm thử   | 1   | TT-UC-002, TT-BRD-004          | ok    |
| TT-FR-021 | Hệ thống phải cho quản trị khai báo (thêm, sửa; bỏ tài khoản: đề xuất của DOC-05) tối đa 3 tài khoản ngân hàng nhận chuyển khoản (ngân hàng, số tài khoản, tên chủ tài khoản) để tạo mã VietQR và để chọn khi xác nhận tiền về (DOC-06 câu 6, CR-018) | Must | TT-UC-005#2, TT-UC-005#4, TT-UC-005#6, TT-UC-005#AF-1, TT-UC-005#EF-2, DON-UC-001#AF-1 | TT-BR-002, CA-BR-007 | — | Kiểm thử | 1 | TT-UC-005, DON-UC-001, TT-BRD-002, CR-018 | ok |
| TT-FR-022 | Hệ thống phải chuyển đơn Chờ thanh toán sang Đã thu – Chờ pha khi dịch vụ báo số dư gửi một khoản có mã đơn trong nội dung và đúng số tiền                                                                                                                                                                                                               | Could            | TT-UC-003                      | TT-BR-002             | —                       | Kiểm thử   | 3   | TT-UC-003, TT-BRD-003          | ok    |
| TT-FR-023 | Hệ thống phải đưa khoản báo về không khớp mã đơn hoặc lệch số tiền vào danh sách cần nhân viên kiểm, không tự đổi trạng thái đơn                                                                                                                                                                                                                         | Could            | TT-UC-003                      | TT-BR-002             | —                       | Kiểm thử   | 3   | TT-UC-003, TT-BRD-003          | ok    |
| TT-FR-024 | Hệ thống phải cho nhân viên xác nhận tay chuyển khoản khi mất internet hoặc dịch vụ báo số dư không trả lời                                                                                                                                                                                                                                              | Could            | TT-UC-003                      | TT-BR-002             | DON-SCR-002             | Kiểm thử   | 3   | TT-UC-003, TT-BRD-003          | ok    |
| TT-FR-025 | Hệ thống phải lập báo cáo ngày cho ngày được chọn bằng cách gộp các báo cáo ca đã chốt của ngày đó (ca tính vào ngày mở ca, TT-BR-006): số đơn, doanh thu theo món, theo hình thức, theo cách trả, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm; ngày không có ca thì ghi "không có ca" (DOC-06 câu 5, CR-017); người không có việc 16 chỉ thấy số lượng đã bán theo món và doanh thu, không thấy số đơn, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm (CR-026 câu E; chủ quán, DOC-04 câu 47; DOC-07 TT-AC-081); không có giá vốn, lãi (CA-BR-010) | Must | TT-UC-004#2, TT-UC-004#3, TT-UC-004#AF-1, TT-UC-004#AF-2, TT-UC-004#AF-3 | TT-BR-006, TT-BR-004, DON-BR-006, CA-BR-010 | TT-SCR-002 | Kiểm thử | 1 | TT-UC-004, TT-BRD-005, CR-017 | ok |
| TT-FR-026 | Hệ thống phải hiện khi chốt ca bảng số lượng của ca: số bán ra theo món (gồm dòng tặng) và, với từng nguyên liệu, số đã dùng trong ca (theo công thức, ngoài công thức, làm lại) và số còn lại theo hệ thống tại lúc đếm; không hiện số tiền nào | Must | TT-UC-002#5a | KHO-BR-019, CA-BR-010 | TT-SCR-002 | Kiểm thử | 1 | TT-UC-002, KHO-BRD-009, CR-026 | |
| TT-FR-027 | Hệ thống phải nhận số đếm của từng nguyên liệu (đơn vị gốc hoặc đơn vị mua, 1 chữ số thập phân, không âm), quy đổi về đơn vị gốc, tính chênh bằng số đếm trừ số còn lại theo hệ thống, hiện lượng chênh và đánh dấu chênh vượt mức cho phép theo KHO-BR-015 | Must | TT-UC-002#5b, TT-UC-002#5c | KHO-BR-019, KHO-BR-015 | TT-SCR-002 | Kiểm thử | 1 | TT-UC-002, KHO-BRD-009, CR-026 | |
| TT-FR-028 | Hệ thống phải bắt chọn lý do cho nguyên liệu có chênh vượt mức (không lưu số đếm của nguyên liệu đó khi chưa có lý do); chênh khác 0 trong mức thì bắt lý do theo cài đặt của loại "chênh số đếm khi chốt ca" (mặc định bật; chủ quán, DOC-04 câu 46a: chênh trong mức vẫn bắt lý do) | Must | TT-UC-002#5d, TT-UC-002#EF-4 | KHO-BR-019, KHO-BR-002, CA-BR-005 | TT-SCR-002 | Kiểm thử | 1 | TT-UC-002, KHO-BRD-009, CR-026 | ok |
| TT-FR-029 | Hệ thống phải lưu số đếm, chênh, lý do, người, giờ đếm cùng ca ở trạng thái "chờ xác nhận" mà không ghi dòng điều chỉnh kho; còn nguyên liệu chưa đếm thì nhắc số nguyên liệu chưa đếm và vẫn cho chốt ca | Must | TT-UC-002#5e, TT-UC-002#AF-5 | KHO-BR-019 | TT-SCR-002 | Kiểm thử | 1 | TT-UC-002, KHO-BRD-009, CR-026 | |
| TT-FR-030 | Hệ thống phải không cho đếm nguyên liệu ở bảng số lượng và không cho chốt ca khi ca còn món Chờ pha; báo số món đang chờ pha và cho mở hàng chờ pha để pha xong hoặc huỷ món (chủ quán, DOC-04 câu 46c) | Must | TT-UC-002#AF-6 | KHO-BR-019 | TT-SCR-002 | Kiểm thử | 1 | TT-UC-002, KHO-BRD-009, CR-026 | ok |

#### Module CA — Ca và tài khoản

| ID        | Yêu cầu (Hệ thống phải …)                                                                                                                                                                                                                   | Ưu tiên (MoSCoW) | Nguồn (UC / BRD)                                                                                      | Quy tắc (BR)                     | Màn hình (SCR)                                     | Kiểm bằng  | Đợt | Trace                             | Duyệt |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- | ----------------------------------------------------------------------------------------------------- | -------------------------------- | -------------------------------------------------- | ---------- | --- | --------------------------------- | ----- |
| CA-FR-001 | Hệ thống phải cho đăng nhập bằng tên tài khoản (tự viết hoa khi nhập) và mật khẩu, ô mật khẩu có nút xem hoặc ẩn ký tự                                                                                                                      | Must             | CA-UC-001#1, CA-UC-001#2                                                                              | CA-BR-008                        | CA-SCR-001                                         | Kiểm thử   | 1   | CA-UC-001, CA-BRD-001             | ok    |
| CA-FR-002 | Hệ thống phải từ chối đăng nhập khi sai tên tài khoản hoặc mật khẩu, không cho biết sai phần nào                                                                                                                                            | Must             | CA-UC-001#EF-1                                                                                        | CA-BR-008                        | CA-SCR-001                                         | Kiểm thử   | 1   | CA-UC-001, CA-BRD-001             | ok    |
| CA-FR-003 | Hệ thống phải khoá đăng nhập của một tài khoản trong 15 phút sau 5 lần sai mật khẩu liên tiếp, và tự mở khi hết 15 phút                                                                                                                     | Must             | CA-UC-001#EF-1                                                                                        | CA-BR-008                        | CA-SCR-001                                         | Kiểm thử   | 1   | CA-UC-001, CA-BRD-001             | ok    |
| CA-FR-004 | Hệ thống phải từ chối đăng nhập của tài khoản Đã khoá và ghi nhật ký lần thử                                                                                                                                                                | Must             | CA-UC-001#EF-2                                                                                        | CA-BR-001                        | CA-SCR-001                                         | Kiểm thử   | 1   | CA-UC-001, CA-BRD-001             | ok    |
| CA-FR-005 | Hệ thống phải từ chối mở ca mới khi máy quầy còn ca Đang mở                                                                                                                                                                                 | Must             | CA-UC-001#EF-3                                                                                        | CA-BR-004                        | CA-SCR-001                                         | Kiểm thử   | 1   | CA-UC-001, TT-BRD-004             | ok    |
| CA-FR-006 | Hệ thống phải bắt chọn ít nhất một người chịu trách nhiệm ca (mặc định là người đang đăng nhập) và nhập tiền mặt đầu ca là số nguyên không âm                                                                                               | Must             | CA-UC-001#3, CA-UC-001#4, CA-UC-001#AF-2                                                              | CA-BR-002                        | CA-SCR-001                                         | Kiểm thử   | 1   | CA-UC-001, CA-BRD-002             | ok    |
| CA-FR-007 | Hệ thống phải so tiền đầu ca với tiền đếm thực của ca chốt trước, và bắt chọn lý do theo danh sách khi hai số khác nhau                                                                                                                     | Must             | CA-UC-001#5, CA-UC-001#AF-1                                                                           | CA-BR-005                        | CA-SCR-001                                         | Kiểm thử   | 1   | CA-UC-001, TT-BRD-004             | ok    |
| CA-FR-008 | Hệ thống phải ghi ca Đang mở với giờ mở, người mở, người chịu trách nhiệm, tiền đầu ca, máy, rồi mở màn hình bán hàng                                                                                                                       | Must             | CA-UC-001#6                                                                                           | CA-BR-001                        | CA-SCR-001, DON-SCR-001                            | Kiểm thử   | 1   | CA-UC-001, CA-BRD-001             | ok    |
| CA-FR-009 | Hệ thống phải cho người đã đăng nhập tự đổi mật khẩu của mình khi nhập đúng mật khẩu cũ (đề xuất của DOC-04) và mật khẩu mới 6–50 ký tự nhập hai lần khớp; không bắt đổi ở lần đăng nhập đầu                                                | Must             | CA-UC-001#AF-3                                                                                        | CA-BR-009, CA-BR-008             | CA-SCR-006                                         | Kiểm thử   | 1   | CA-UC-001, CA-BRD-001             | ok    |
| CA-FR-010 | Hệ thống phải chặn ghi đơn, thu tiền, ghi khoản chi khi máy quầy không có ca Đang mở                                                                                                                                                        | Must             | DON-UC-001#EF-1, TT-UC-001                                                                            | CA-BR-004                        | DON-SCR-001                                        | Kiểm thử   | 1   | DON-UC-001, TT-UC-001, TT-BRD-004 | ok    |
| CA-FR-011 | Hệ thống phải cho thêm hoặc bớt người trong danh sách đang trong ca, không cho để trống danh sách                                                                                                                                           | Should           | CA-UC-002                                                                                             | CA-BR-002                        | —                                                  | Kiểm thử   | 1   | CA-UC-002, CA-BRD-002             | ok    |
| CA-FR-012 | Hệ thống phải cho chọn người chịu trách nhiệm theo từng thao tác: một người (mặc định người đang chọn) hoặc "chịu trách nhiệm cùng" cả nhóm đang trong ca                                                                                   | Should           | CA-UC-002                                                                                             | CA-BR-002                        | —                                                  | Kiểm thử   | 1   | CA-UC-002, CA-BRD-002             | ok    |
| CA-FR-013 | Hệ thống phải cho đổi người đăng nhập mà không đóng ca                                                                                                                                                                                      | Should           | CA-UC-002                                                                                             | CA-BR-002                        | —                                                  | Kiểm thử   | 1   | CA-UC-002, CA-BRD-002             | ok    |
| CA-FR-014 | Hệ thống phải cho quản trị tạo tài khoản với tên tài khoản 4–20 ký tự chỉ gồm chữ không dấu và số, tự viết hoa, không trùng; kèm tên hiển thị và vai trò Quản trị hoặc Nhân viên                                                            | Must             | CA-UC-003#1, CA-UC-003#2                                                                              | CA-BR-008                        | CA-SCR-002                                         | Kiểm thử   | 1   | CA-UC-003, CA-BRD-003             | ok    |
| CA-FR-015 | Hệ thống phải bắt mật khẩu 6–50 ký tự nhập hai lần khớp khi tạo tài khoản hoặc đặt lại mật khẩu                                                                                                                                             | Must             | CA-UC-003#3, CA-UC-003#4, CA-UC-003#EF-2                                                              | CA-BR-008                        | CA-SCR-002                                         | Kiểm thử   | 1   | CA-UC-003, CA-BRD-001             | ok    |
| CA-FR-016 | Hệ thống phải lưu tài khoản mới ở trạng thái Hoạt động, chưa có quyền được cấp nào, ghi người tạo và giờ                                                                                                                                    | Must             | CA-UC-003#5                                                                                           | CA-BR-006                        | CA-SCR-002                                         | Kiểm thử   | 1   | CA-UC-003, CA-BRD-003             | ok    |
| CA-FR-017 | Hệ thống phải chuyển tài khoản sang Đã khoá khi quản trị khoá; quyền đã cấp hết hiệu lực, lịch sử thao tác giữ nguyên                                                                                                                       | Must             | CA-UC-003#AF-1                                                                                        | CA-BR-006                        | CA-SCR-002                                         | Kiểm thử   | 1   | CA-UC-003, CA-BRD-003             | ok    |
| CA-FR-018 | Hệ thống phải từ chối khoá tài khoản Quản trị Hoạt động cuối cùng                                                                                                                                                                           | Must             | CA-UC-003#EF-3                                                                                        | CA-BR-003                        | CA-SCR-002                                         | Kiểm thử   | 1   | CA-UC-003, CA-BRD-003             | ok    |
| CA-FR-019 | Hệ thống phải cho quản trị đặt lại mật khẩu của một tài khoản                                                                                                                                                                               | Must             | CA-UC-003#AF-2                                                                                        | CA-BR-008, CA-BR-007             | CA-SCR-002                                         | Kiểm thử   | 1   | CA-UC-003, CA-BRD-003             | ok    |
| CA-FR-020 | Hệ thống phải cho quản trị mở khoá sớm tài khoản đang bị khoá do sai mật khẩu 5 lần                                                                                                                                                         | Must             | CA-UC-003#AF-3                                                                                        | CA-BR-008                        | CA-SCR-002                                         | Kiểm thử   | 1   | CA-UC-003, CA-BRD-003             | ok    |
| CA-FR-021 | Hệ thống phải tìm bản ghi theo mã đơn, mã dòng kho hoặc ca được chọn                                                                                                                                                                        | Must             | CA-UC-004#1, CA-UC-004#2, CA-UC-004#EF-1                                                              | CA-BR-001                        | CA-SCR-004                                         | Kiểm thử   | 1   | CA-UC-004, CA-BRD-001             | ok    |
| CA-FR-022 | Hệ thống phải hiện các thao tác của bản ghi theo thời gian: người đăng nhập, người chịu trách nhiệm, giờ, máy, quyền đã dùng, giá trị trước và sau                                                                                          | Must             | CA-UC-004#3                                                                                           | CA-BR-001                        | CA-SCR-004                                         | Kiểm thử   | 1   | CA-UC-004, CA-BRD-001             | ok    |
| CA-FR-023 | Hệ thống phải lọc lịch sử thao tác theo người và khoảng ngày                                                                                                                                                                                | Must             | CA-UC-004#AF-1                                                                                        | CA-BR-001                        | CA-SCR-004                                         | Kiểm thử   | 1   | CA-UC-004, CA-BRD-001             | ok    |
| CA-FR-024 | Hệ thống phải ghi nhật ký cho mọi thao tác làm thay đổi dữ liệu: người đăng nhập, người chịu trách nhiệm, thời điểm tới giây lấy từ đồng hồ máy, máy, quyền đã dùng, giá trị trước và sau                                                   | Must             | CA-UC-004#3, CA-BRD-001                                                                               | CA-BR-001, CA-BR-006             | CA-SCR-004                                         | Kiểm thử   | 1   | CA-UC-004, CA-BRD-001             | ok    |
| CA-FR-025 | Hệ thống phải hiện danh sách lý do và cài đặt bắt buộc của loại thao tác được chọn trong 13 loại ở DOC-04 CA-BR-005; mặc định khi mới cài là bật bắt buộc cho mọi loại                                                                      | Must             | CA-UC-005#2                                                                                           | CA-BR-005                        | CA-SCR-005                                         | Kiểm thử   | 1   | CA-UC-005, CA-BRD-004             | ok    |
| CA-FR-026 | Hệ thống phải cho thêm, sửa tên, ngừng dùng lý do và bật hoặc tắt bắt buộc lý do của từng loại thao tác                                                                                                                                     | Must             | CA-UC-005#3, CA-UC-005#AF-1                                                                           | CA-BR-005                        | CA-SCR-005                                         | Kiểm thử   | 1   | CA-UC-005, CA-BRD-004             | ok    |
| CA-FR-027 | Hệ thống phải từ chối tên lý do trống hoặc trùng tên lý do khác trong cùng loại                                                                                                                                                             | Must             | CA-UC-005#4, CA-UC-005#EF-2                                                                           | CA-BR-005                        | CA-SCR-005                                         | Kiểm thử   | 1   | CA-UC-005, CA-BRD-004             | ok    |
| CA-FR-028 | Hệ thống phải từ chối tắt bắt buộc lý do của các loại luôn bắt buộc: lệch quỹ, huỷ đơn hoặc món, dòng điều chỉnh kho, chênh lệch đối soát vượt mức, và làm lại (DOC-06 câu 3, CR-015)                                                   | Must             | CA-UC-005#4, CA-UC-005#EF-1                                                                           | CA-BR-005, TT-BR-004, KHO-BR-002 | CA-SCR-005                                         | Kiểm thử   | 1   | CA-UC-005, CA-BRD-004, CR-015     | ok    |
| CA-FR-029 | Hệ thống phải lưu thay đổi danh sách lý do với người, giờ, giá trị trước và sau; thay đổi chỉ áp cho thao tác sau thời điểm lưu, dòng đã ghi giữ tên lý do cũ                                                                               | Must             | CA-UC-005#6                                                                                           | CA-BR-005                        | CA-SCR-005                                         | Kiểm thử   | 1   | CA-UC-005, CA-BRD-004             | ok    |
| CA-FR-030 | Hệ thống phải bắt chọn lý do từ danh sách đang dùng ở mọi thao tác thuộc loại đang bật bắt buộc; chọn "Khác" thì bắt nhập ghi chú                                                                                                           | Must             | CA-BRD-004, KHO-UC-003#4, KHO-UC-003#EF-1                                                             | CA-BR-005                        | DON-SCR-001, DON-SCR-002, DON-SCR-003, KHO-SCR-002 | Kiểm thử   | 1   | KHO-UC-003, CA-UC-005, CA-BRD-004 | ok    |
| CA-FR-031 | Hệ thống phải hiện cho nhân viên được chọn từng quyền cấp được (17 việc ở DOC-04 CA-BR-003; việc 4 "mở bán lại", báo hết thì ai cũng làm được; việc 14 "xem tiền vốn", tài khoản mới chưa có, CR-026) và trạng thái đang cấp hay không; không có các việc ở CA-BR-007 | Must | CA-UC-006#2 | CA-BR-003, CA-BR-007 | CA-SCR-003 | Kiểm thử | 1 | CA-UC-006, CA-BRD-005 | ok |
| CA-FR-032 | Hệ thống phải lưu từng lần cấp hoặc thu hồi quyền (nhân viên, quyền, cấp hay thu hồi, người làm, giờ); quyền có hoặc mất hiệu lực từ thao tác sau thời điểm lưu và không tự hết hạn                                                         | Must             | CA-UC-006#5, CA-UC-006#AF-1                                                                           | CA-BR-006                        | CA-SCR-003                                         | Kiểm thử   | 1   | CA-UC-006, CA-BRD-005             | ok    |
| CA-FR-033 | Hệ thống phải kiểm quyền theo người đang đăng nhập trước mỗi thao tác thuộc 17 việc của quản trị (việc 14 là "xem tiền vốn", CR-026), từ chối người không có vai trò Quản trị và không có quyền tương ứng, ghi nhật ký lần thử | Must | MENU-UC-001#EF-2, MENU-UC-002#EF-2, MENU-UC-005#EF-1, CA-UC-004#EF-2, CA-UC-005#EF-3, KHO-UC-008#EF-2 | CA-BR-003, CA-BR-006 | MENU-SCR-001 | Kiểm thử | 1 | CA-UC-006, CA-BRD-003, CA-BRD-005 | ok |
| CA-FR-034 | Hệ thống phải chỉ cho vai trò Quản trị làm 6 việc ở DOC-04 CA-BR-007 (cấp, thu hồi quyền; tạo, khoá tài khoản, đặt lại mật khẩu, đổi vai trò; xoá dữ liệu khách; đánh dấu "đã xem"; khai tài khoản nhận chuyển khoản; sửa mẫu phiếu in), người khác bị từ chối và ghi nhật ký | Must | CA-UC-006#EF-1, CA-UC-003#EF-1, TT-UC-005#EF-1, DON-UC-006#EF-1 | CA-BR-007 | CA-SCR-002, CA-SCR-003 | Kiểm thử | 1 | CA-UC-006, CA-UC-003, CA-BRD-003, TT-UC-005, DON-UC-006 | ok |
| CA-FR-035 | Hệ thống phải chỉ hiện trên menu các màn hình mà người đang đăng nhập có quyền dùng                                                                                                                                                         | Should           | CA-UC-006, CA-BRD-005                                                                                 | CA-BR-003                        | —                                                  | Trình diễn | 1   | CA-UC-006, CA-BRD-005             | ok    |
| CA-FR-036 | Hệ thống phải ẩn mọi số tiền vốn (giá nhập đã lưu: đơn giá theo đơn vị gốc, giá lô, tiền phiếu nhập cũ; giá vốn món; lãi gộp; tiền nguyên liệu của ly tặng, ly làm lại, hao hụt, dùng ngoài công thức; chênh đối soát quy ra tiền; tiền nguyên liệu tự kiểm soát; báo cáo tiền vốn) trên mọi màn hình, báo cáo, danh sách với người không có vai trò Quản trị và không có việc 14 "xem tiền vốn"; vẫn hiện lượng và số ly; tổng tiền đã trả của dòng nhập vẫn hiện cho người có việc 8 (KHO-FR-057) | Must | CA-UC-006#2, MENU-UC-003, KHO-UC-001#4, KHO-UC-003#4, KHO-UC-004#4 | CA-BR-010, CA-BR-003 | KHO-SCR-001, KHO-SCR-002, KHO-SCR-003, TT-SCR-002 | Kiểm thử | 1 | CA-UC-006, CA-BRD-003, CR-026 | |

#### Module KHO — Kho và đối soát

| ID         | Yêu cầu (Hệ thống phải …)                                                                                                                                                                                                                                                                        | Ưu tiên (MoSCoW) | Nguồn (UC / BRD)                            | Quy tắc (BR)                        | Màn hình (SCR) | Kiểm bằng  | Đợt | Trace                                      | Duyệt |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------- | ------------------------------------------- | ----------------------------------- | -------------- | ---------- | --- | ------------------------------------------ | ----- |
| KHO-FR-001 | Hệ thống phải cho ghi phiếu nhập gồm ngày, nơi mua và từng dòng: mặt hàng, số lượng theo đơn vị mua, tổng tiền; dòng trái cây có thêm số trái (được để trống khi mua theo kg không đếm) và tổng khối lượng cân | Must | KHO-UC-001#2 | KHO-BR-005 | KHO-SCR-001 | Kiểm thử | 1 | KHO-UC-001, KHO-BRD-001 | ok |
| KHO-FR-002 | Hệ thống phải từ chối dòng nhập có số lượng hoặc tiền không phải số dương | Must | KHO-UC-001#EF-1 | KHO-BR-004 | KHO-SCR-001 | Kiểm thử | 1 | KHO-UC-001, KHO-BRD-001 | ok |
| KHO-FR-003 | Hệ thống phải quy đổi lượng nhập về đơn vị gốc: lượng gốc bằng số lượng mua × hệ số quy đổi; với trái cây lượng gốc bằng tổng khối lượng cân | Must | KHO-UC-001#3 | KHO-BR-004, KHO-BR-005 | KHO-SCR-001 | Kiểm thử | 1 | KHO-UC-001, KHO-BRD-001 | ok |
| KHO-FR-004 | Hệ thống phải từ chối dòng nhập khi đơn vị mua chưa có hệ số quy đổi với mặt hàng đó | Must | KHO-UC-001#3 | KHO-BR-004 | KHO-SCR-001 | Kiểm thử | 1 | KHO-UC-001, KHO-BRD-001 | ok |
| KHO-FR-005 | Hệ thống phải cho người có quyền khai báo hệ số quy đổi mới cho một mặt hàng và một đơn vị mua | Must | KHO-UC-001#AF-1 | KHO-BR-004 | KHO-SCR-001 | Kiểm thử | 1 | KHO-UC-001, KHO-BRD-001 | ok |
| KHO-FR-006 | Hệ thống phải hiện lượng quy đổi của từng dòng trước khi xác nhận phiếu nhập; đơn giá theo đơn vị gốc chỉ hiện cho quản trị và người có việc 14 (người có việc 8 chỉ nhập số lượng và tổng tiền đã trả; DOC-05 KHO-UC-001; CR-026 câu A) | Must | KHO-UC-001#4 | KHO-BR-004, CA-BR-010 | KHO-SCR-001 | Trình diễn | 1 | KHO-UC-001, KHO-BRD-001 | ok |
| KHO-FR-007 | Hệ thống phải lưu phiếu nhập chỉ ghi thêm, mỗi dòng là một lô (số lượng mua, đơn vị mua, hệ số đã dùng, lượng gốc, giá nhập là tổng tiền đã trả của dòng, người, giờ), tồn tính tăng đúng lượng gốc | Must | KHO-UC-001#6 | KHO-BR-001, KHO-BR-004, MENU-BR-004 | KHO-SCR-001 | Kiểm thử | 1 | KHO-UC-001, KHO-BRD-001 | ok |
| KHO-FR-008 | Hệ thống phải gắn phiếu nhập với khoản chi của quỹ ca khi tiền mua lấy từ quỹ ca | Must | KHO-UC-001#AF-2 | — | KHO-SCR-001 | Kiểm thử | 1 | KHO-UC-001, TT-UC-001, KHO-BRD-001 | ok |
| KHO-FR-009 | Hệ thống phải cộng số đồ sạch của đồ dùng lại khi phiếu nhập có dòng ly thuỷ tinh hoặc đồ dùng lại, thay vì cộng tồn nguyên liệu                                                                                                                                                                 | Could            | KHO-UC-001#AF-3                             | KHO-BR-014                          | KHO-SCR-001    | Kiểm thử   | 2   | KHO-UC-001, KHO-BRD-007                    | ok    |
| KHO-FR-010 | Hệ thống phải sửa sai dòng kho bằng dòng điều chỉnh mới (dòng gốc, lượng chênh tăng hoặc giảm theo đơn vị gốc, hoặc tiền chênh của dòng nhập khi lô của dòng chưa được dùng (KHO-FR-057), lý do, người, giờ) và không cho ai sửa hay xoá dòng kho đã ghi | Must | KHO-UC-001#EF-2 | KHO-BR-001 | — | Kiểm thử | 1 | KHO-UC-001, KHO-BRD-005 | ok |
| KHO-FR-011 | Hệ thống phải ghi dòng dùng nguyên liệu khi một món được đánh dấu xong: mỗi nguyên liệu của công thức thực, lượng sau gia giảm, thay, bỏ (nhỏ nhất 0) × số lượng, gắn mã đơn, người, giờ; áp cả cho dòng tặng và ly làm lại | Must | DON-UC-002#6 | KHO-BR-006, KHO-BR-001 | DON-SCR-003 | Kiểm thử | 1 | DON-UC-002, KHO-BRD-002 | ok |
| KHO-FR-012 | Hệ thống phải bỏ qua khi trừ kho theo công thức các nguyên liệu loại "nhân viên tự kiểm soát" và các nguyên liệu có lượng 0 sau gia giảm hoặc bị bỏ | Must | DON-UC-002#6 | KHO-BR-016, KHO-BR-006 | DON-SCR-003 | Kiểm thử | 1 | DON-UC-002, KHO-BRD-002, KHO-BRD-008 | ok |
| KHO-FR-013 | Hệ thống phải đổi dòng công thức ghi theo số trái ra g bằng khối lượng bình quân 1 trái của lô đang dùng; lô không đếm trái thì dùng bình quân của lô gần nhất có đếm trái, không có thì báo quản trị (đề xuất của DOC-04, ghi chú dưới KHO-BR-005) | Must | DON-UC-002#6 | KHO-BR-005, KHO-BR-006 | — | Kiểm thử | 1 | DON-UC-002, KHO-BRD-002 | ok |
| KHO-FR-014 | Hệ thống phải cho ghi hao hụt hoặc dùng ngoài công thức: nguyên liệu (hoặc món bị bỏ trước khi xong), số lượng lớn hơn 0, đơn liên quan nếu có, lý do theo danh sách loại "dùng ngoài công thức"; không cho chọn nguyên liệu loại "nhân viên tự kiểm soát" | Must | KHO-UC-003#2, KHO-UC-003#3 | KHO-BR-007, KHO-BR-016 | KHO-SCR-002 | Kiểm thử | 1 | KHO-UC-003, KHO-BRD-004 | ok |
| KHO-FR-015 | Hệ thống phải tính lượng nguyên liệu bị trừ (theo công thức thực khi chọn món) và giá trị (lượng × đơn giá theo đơn vị gốc của lô đang dùng); giá trị chỉ hiện cho quản trị và người có việc 14 (CA-BR-010) | Must | KHO-UC-003#4 | KHO-BR-006, MENU-BR-004, CA-BR-010 | KHO-SCR-002 | Kiểm thử | 1 | KHO-UC-003, KHO-BRD-004 | ok |
| KHO-FR-016 | Hệ thống phải ghi dòng trừ kho chỉ ghi thêm với loại, lý do, lượng, người, người chịu trách nhiệm, giờ, mã đơn liên quan | Must | KHO-UC-003#5 | KHO-BR-001 | KHO-SCR-002 | Kiểm thử | 1 | KHO-UC-003, KHO-BRD-004 | ok |
| KHO-FR-017 | Hệ thống phải đưa mỗi dòng dùng ngoài công thức, dòng tặng 0đ và bản ghi làm lại vào danh sách riêng cho quản trị, không chặn việc ghi | Must | KHO-UC-003#6 | KHO-BR-008 | KHO-SCR-002 | Kiểm thử | 1 | KHO-UC-003, KHO-BRD-004 | ok |
| KHO-FR-018 | Hệ thống phải từ chối bắt đầu đối soát khi còn món Chờ pha | Must | KHO-UC-004#EF-2 | KHO-BR-011 | KHO-SCR-003 | Kiểm thử | 1 | KHO-UC-004, KHO-BRD-005 | ok |
| KHO-FR-019 | Hệ thống phải lập danh sách mặt hàng cần đếm theo mặt hàng và tần suất quản trị đã cấu hình, cho thêm mặt hàng ngoài danh sách hoặc chọn đếm toàn bộ; không gồm nguyên liệu tự kiểm soát | Must | KHO-UC-004#2, KHO-UC-004#AF-1 | KHO-BR-012, KHO-BR-016 | KHO-SCR-003 | Kiểm thử | 1 | KHO-UC-004, KHO-BRD-005 | ok |
| KHO-FR-020 | Hệ thống phải nhận số đếm thực theo đơn vị gốc hoặc đơn vị mua (1 chữ số thập phân), quy đổi về đơn vị gốc và tính chênh lệch bằng tồn đếm trừ tồn tính tại giờ đếm | Must | KHO-UC-004#3, KHO-UC-004#4 | KHO-BR-011, KHO-BR-004 | KHO-SCR-003 | Kiểm thử | 1 | KHO-UC-004, KHO-BRD-005 | ok |
| KHO-FR-021 | Hệ thống phải tính mức cho phép của từng mặt hàng theo DOC-04 KHO-BR-015 và đánh dấu mặt hàng có giá trị tuyệt đối của chênh lệch lớn hơn mức đó | Must | KHO-UC-004#5 | KHO-BR-015, KHO-BR-002 | KHO-SCR-003 | Kiểm thử | 1 | KHO-UC-004, KHO-BRD-005 | ok |
| KHO-FR-022 | Hệ thống phải chặn xác nhận đối soát khi còn mặt hàng được đánh dấu vượt mức mà chưa có lý do | Must | KHO-UC-004#6, KHO-UC-004#EF-1 | KHO-BR-002 | KHO-SCR-003 | Kiểm thử | 1 | KHO-UC-004, KHO-BRD-005 | ok |
| KHO-FR-023 | Hệ thống phải ghi dòng điều chỉnh bằng đúng chênh lệch cho mỗi mặt hàng có chênh lệch khác 0 khi đối soát được xác nhận, không sửa dòng cũ | Must | KHO-UC-004#8 | KHO-BR-011, KHO-BR-001 | KHO-SCR-003 | Kiểm thử | 1 | KHO-UC-004, KHO-BRD-005 | ok |
| KHO-FR-024 | Hệ thống phải lưu biên bản đối soát gồm khoảng thời gian (từ lần đối soát trước của mặt hàng tới giờ đếm), từng mặt hàng với tồn tính, tồn đếm, chênh lệch, kiểu và giá trị mức đã dùng, lý do, người, giờ; không mặt hàng nào lệch thì lưu biên bản không lệch | Must | KHO-UC-004#8, KHO-UC-004#AF-2 | KHO-BR-011, KHO-BR-012 | KHO-SCR-003 | Kiểm thử | 1 | KHO-UC-004, KHO-BRD-005 | ok |
| KHO-FR-025 | Hệ thống phải mở việc ghi huỷ mẻ bán thành phẩm hết hạn khi người đếm gặp mẻ hết hạn, rồi cho đếm tiếp phần còn lại                                                                                                                                                                              | Should           | KHO-UC-004#AF-3                             | KHO-BR-010                          | KHO-SCR-003    | Kiểm thử   | 2   | KHO-UC-004, KHO-BRD-003                    | ok    |
| KHO-FR-026 | Hệ thống phải nhắc làm đối soát mỗi lần chốt ca khi có mặt hàng đã tới lịch đếm (KHO-BR-012) mà chưa đếm; chỉ nhắc, vẫn cho chốt ca; không dùng mốc giờ "cuối ngày" cố định, ngày quán nghỉ không tính là thiếu (DOC-06 câu 2, CR-014) | Should | KHO-UC-004 | KHO-BR-012 | TT-SCR-002 | Kiểm thử | 1 | KHO-UC-004, KHO-BRD-005, CR-014 | ok |
| KHO-FR-027 | Hệ thống phải hiện mức cho phép đang dùng của nhóm hoặc nguyên liệu được chọn; khi mới cài dùng mức khởi điểm ở bảng dưới DOC-04 KHO-BR-015 | Must | KHO-UC-008#2 | KHO-BR-015 | KHO-SCR-004 | Trình diễn | 1 | KHO-UC-008, KHO-BRD-005 | ok |
| KHO-FR-028 | Hệ thống phải nhận mức cho phép gồm kiểu (lượng cố định, % tồn tính, % lượng đã dùng) và giá trị là số không âm có 1 chữ số thập phân, từ chối giá trị âm hoặc không phải số | Must | KHO-UC-008#3, KHO-UC-008#4, KHO-UC-008#EF-1 | KHO-BR-015 | KHO-SCR-004 | Kiểm thử | 1 | KHO-UC-008, KHO-BRD-005 | ok |
| KHO-FR-029 | Hệ thống phải lưu mức cho phép với người, giờ, giá trị trước và sau; mức mới áp cho lần đối soát sau, lần đối soát cũ giữ mức đã dùng | Must | KHO-UC-008#6 | KHO-BR-015 | KHO-SCR-004 | Kiểm thử | 1 | KHO-UC-008, KHO-BRD-005 | ok |
| KHO-FR-030 | Hệ thống phải cho đặt mức cho phép riêng cho một nguyên liệu, mức riêng được dùng thay mức nhóm | Must | KHO-UC-008#AF-1 | KHO-BR-015 | KHO-SCR-004 | Kiểm thử | 1 | KHO-UC-008, KHO-BRD-005 | ok |
| KHO-FR-031 | Hệ thống phải cho đặt một nguyên liệu loại "nhân viên tự kiểm soát" kèm đơn vị mua để báo và số còn thực tế lúc đặt làm đầu kỳ; loại này không có mức cho phép, đổi cách kiểm soát chỉ áp từ lúc lưu | Must | KHO-UC-008#AF-2 | KHO-BR-016 | KHO-SCR-004 | Kiểm thử | 1 | KHO-UC-008, KHO-BRD-008 | ok |
| KHO-FR-032 | Hệ thống phải liệt kê nguyên liệu tự kiểm soát chưa báo kể từ lần báo trước, kèm đơn vị mua, đầu kỳ và lượng nhập trong kỳ | Must | KHO-UC-009#1 | KHO-BR-017 | KHO-SCR-005 | Kiểm thử | 1 | KHO-UC-009, KHO-BRD-008 | ok |
| KHO-FR-033 | Hệ thống phải nhận cho từng nguyên liệu tự kiểm soát số còn, đã hết (có hoặc không), số đã dùng theo đơn vị mua với 1 chữ số thập phân; từ chối số âm, "đã hết" mà số còn khác 0, hoặc số còn bằng 0 mà không đánh dấu đã hết | Must | KHO-UC-009#2, KHO-UC-009#3, KHO-UC-009#EF-1 | KHO-BR-017 | KHO-SCR-005 | Kiểm thử | 1 | KHO-UC-009, KHO-BRD-008 | ok |
| KHO-FR-034 | Hệ thống phải tính đã dùng tính bằng đầu kỳ + nhập trong kỳ − số còn, rồi tính chênh bằng đã dùng được báo − đã dùng tính và hiện chênh khác 0 để nhân viên xem lại, vẫn cho lưu | Must | KHO-UC-009#4, KHO-UC-009#AF-1 | KHO-BR-018 | KHO-SCR-005 | Kiểm thử | 1 | KHO-UC-009, KHO-BRD-008 | ok |
| KHO-FR-035 | Hệ thống phải cảnh báo kiểm lại phiếu nhập và số còn khi số còn lớn hơn đầu kỳ + nhập, vẫn cho lưu kèm ghi chú | Must | KHO-UC-009#EF-2 | KHO-BR-018 | KHO-SCR-005 | Kiểm thử | 1 | KHO-UC-009, KHO-BRD-008 | ok |
| KHO-FR-036 | Hệ thống phải lưu lần báo cuối ngày, ghi một dòng dùng bằng số đã dùng được báo và, khi chênh khác 0, một dòng điều chỉnh bằng chênh với lý do tự điền "chênh số báo cuối ngày", để tồn sau lần báo bằng số còn | Must | KHO-UC-009#6 | KHO-BR-018, KHO-BR-001 | KHO-SCR-005 | Kiểm thử | 1 | KHO-UC-009, KHO-BRD-008 | ok |
| KHO-FR-037 | Hệ thống phải đưa lần báo cuối ngày có chênh khác 0 vào danh sách riêng cho quản trị (DOC-04 câu 40, DOC-05 câu 31)                                                                                                                                                                              | Should           | KHO-UC-009#6                                | KHO-BR-008                          | KHO-SCR-005    | Kiểm thử   | 2   | KHO-UC-009, KHO-BRD-008                    | ok    |
| KHO-FR-038 | Hệ thống phải hỏi người báo có báo hết nguyên liệu đó không khi lần báo cuối ngày ghi "đã hết" (đề xuất của DOC-05)                                                                                                                                                                              | Should           | KHO-UC-009#AF-2                             | MENU-BR-007                         | KHO-SCR-005    | Kiểm thử   | 2   | KHO-UC-009, MENU-BRD-006                   | ok    |
| KHO-FR-039 | Hệ thống phải nhắc báo cuối ngày mỗi lần chốt ca khi còn nguyên liệu tự kiểm soát chưa báo kể từ lần báo trước; chỉ nhắc, không chặn chốt ca với mọi vai trò; không dùng mốc giờ cố định, ngày quán nghỉ không tính là thiếu, lần báo sau tính từ lần báo trước (DOC-06 câu 2, CR-014) | Must | KHO-UC-009, KHO-BRD-008 | KHO-BR-017 | TT-SCR-002 | Kiểm thử | 1 | KHO-UC-009, TT-UC-002, KHO-BRD-008, CR-014 | ok |
| KHO-FR-040 | Hệ thống phải cho ghi mẻ bán thành phẩm gồm loại, công thức mẻ (nguyên liệu, lượng), thể tích ra thực tế (ml, 1 chữ số thập phân), giờ làm                                                                                                                                                       | Should           | KHO-UC-002                                  | KHO-BR-009                          | —              | Kiểm thử   | 2   | KHO-UC-002, KHO-BRD-003                    | ok    |
| KHO-FR-041 | Hệ thống phải trừ nguyên liệu đầu vào của mẻ (trừ nguyên liệu tự kiểm soát) và cộng tồn bán thành phẩm bằng thể tích ra thực tế                                                                                                                                                                  | Should           | KHO-UC-002                                  | KHO-BR-009, KHO-BR-016              | —              | Kiểm thử   | 2   | KHO-UC-002, KHO-BRD-003                    | ok    |
| KHO-FR-042 | Hệ thống phải đặt hạn dùng của mẻ bằng giờ làm cộng thời hạn của loại đó, thời hạn do quản trị đặt theo giờ hoặc theo ngày cho từng loại                                                                                                                                                         | Should           | KHO-UC-002                                  | KHO-BR-010                          | —              | Kiểm thử   | 2   | KHO-UC-002, KHO-BRD-003                    | ok    |
| KHO-FR-043 | Hệ thống phải không trừ mẻ đã quá hạn cho đơn và nhắc nhân viên ghi huỷ phần còn lại với lý do "hết hạn"                                                                                                                                                                                         | Should           | KHO-UC-002                                  | KHO-BR-010                          | —              | Kiểm thử   | 2   | KHO-UC-002, KHO-BRD-003                    | ok    |
| KHO-FR-044 | Hệ thống phải cho quản trị đặt mức tối thiểu cho từng mặt hàng và thời gian cảnh báo trước hạn của bán thành phẩm (mặc định 2 giờ)                                                                                                                                                               | Should           | KHO-UC-005                                  | KHO-BR-013                          | —              | Kiểm thử   | 2   | KHO-UC-005, KHO-BRD-006                    | ok    |
| KHO-FR-045 | Hệ thống phải hiện cảnh báo trên máy quầy và đưa mặt hàng vào danh sách cần mua khi tồn tính nhỏ hơn hoặc bằng mức tối thiểu, hoặc khi mẻ bán thành phẩm còn ít hơn thời gian cảnh báo tới hạn; danh sách gồm mặt hàng, tồn, mức tối thiểu, lượng gợi ý theo KHO-FR-053                          | Should           | KHO-UC-005                                  | KHO-BR-013                          | —              | Kiểm thử   | 2   | KHO-UC-005, KHO-BRD-006                    | ok    |
| KHO-FR-046 | Hệ thống phải liệt kê mặt hàng chưa đặt mức tối thiểu là "chưa đặt mức" và không cảnh báo các mặt hàng đó                                                                                                                                                                                        | Should           | KHO-UC-005                                  | KHO-BR-013                          | —              | Kiểm thử   | 2   | KHO-UC-005, KHO-BRD-006                    | ok    |
| KHO-FR-047 | Hệ thống phải cảnh báo nguyên liệu tự kiểm soát theo số còn và "đã hết" của lần báo cuối ngày gần nhất (đề xuất của DOC-05)                                                                                                                                                                      | Should           | KHO-UC-005                                  | KHO-BR-013, KHO-BR-017              | —              | Kiểm thử   | 2   | KHO-UC-005, KHO-BRD-006                    | ok    |
| KHO-FR-048 | Hệ thống phải giữ cho từng loại đồ dùng lại số sạch, số đang dùng hoặc chờ rửa, số đã vỡ, số đã nhập thêm, không trừ theo đơn                                                                                                                                                                    | Could            | KHO-UC-006                                  | KHO-BR-014                          | —              | Kiểm thử   | 2   | KHO-UC-006, KHO-BRD-007                    | ok    |
| KHO-FR-049 | Hệ thống phải cho nhân viên ghi số đồ dùng lại chuyển từ chờ rửa sang sạch, và ghi số vỡ kèm lý do                                                                                                                                                                                               | Could            | KHO-UC-006, KHO-UC-003#AF-2                 | KHO-BR-014, KHO-BR-007              | —              | Kiểm thử   | 2   | KHO-UC-006, KHO-BRD-007                    | ok    |
| KHO-FR-050 | Hệ thống phải hiện danh sách riêng (dùng ngoài công thức, dòng tặng 0đ, ly làm lại, chênh báo cuối ngày) theo từng ngày, có tổng lượng theo nguyên liệu và tổng số ly; người không có việc 14 chỉ thấy lượng và số ly, không thấy tiền nguyên liệu (CA-BR-010, CR-026) | Should | KHO-UC-007, KHO-UC-003#AF-1 | KHO-BR-008, CA-BR-010 | — | Kiểm thử | 2 | KHO-UC-007, KHO-BRD-004 | ok |
| KHO-FR-051 | Hệ thống phải cho quản trị đánh dấu "đã xem" từng dòng của danh sách riêng; dòng chưa xem dồn sang các ngày sau tới khi được xem; dòng do quản trị ghi tính là đã xem (đề xuất của DOC-05)                                                                                                       | Should           | KHO-UC-007                                  | KHO-BR-008, CA-BR-007               | —              | Kiểm thử   | 2   | KHO-UC-007, KHO-BRD-004                    | ok    |
| KHO-FR-052 | Hệ thống phải liệt kê các món có nguyên liệu đang ở mức tối thiểu hoặc thấp hơn, kèm tên nguyên liệu đó (DOC-06 câu 10, CR-021)                                                                                                                                                                  | Should           | KHO-UC-005                                  | KHO-BR-013                          | —              | Kiểm thử   | 2   | KHO-UC-005, KHO-BRD-006, CR-021            | ok    |
| KHO-FR-053 | Hệ thống phải tính số cần mua từ số ly dự kiến của từng món do quản trị nhập: mỗi nguyên liệu bằng tổng (lượng trong công thức đang dùng × số ly dự kiến) trừ tồn tính, nhỏ nhất 0; đổi ra đơn vị mua bằng hệ số quy đổi và làm tròn lên (đổi và làm tròn: câu 17 mục 7) (DOC-06 câu 10, CR-021) | Should           | KHO-UC-005                                  | KHO-BR-013, KHO-BR-004              | —              | Kiểm thử   | 2   | KHO-UC-005, KHO-BRD-006, CR-021            | ok    |
| KHO-FR-054 | Hệ thống phải liệt kê cho người có quyền đối soát (việc 9) số đếm khi chốt ca đang chờ xác nhận: số đếm mới nhất của từng nguyên liệu kèm ca, giờ đếm, người đếm, chênh, lý do | Must | KHO-UC-004#AF-4 | KHO-BR-019 | KHO-SCR-003 | Kiểm thử | 1 | KHO-UC-004, KHO-BRD-009, CR-026 | |
| KHO-FR-055 | Hệ thống phải ghi dòng điều chỉnh bằng chênh tính theo tồn tính tại giờ đếm khi người có quyền đối soát xác nhận số đếm của ca, và đánh dấu số đếm cũ hơn của cùng nguyên liệu là "không dùng" (chủ quán, DOC-04 câu 46b); chưa xác nhận thì không đổi tồn | Must | KHO-UC-004#AF-4, KHO-UC-004#8 | KHO-BR-019, KHO-BR-011 | KHO-SCR-003 | Kiểm thử | 1 | KHO-UC-004, KHO-BRD-009, CR-026 | ok |
| KHO-FR-056 | Hệ thống phải hiện chênh đối soát quy ra tiền (lượng chênh × đơn giá theo đơn vị gốc của lô đang dùng tại giờ đếm; chủ quán, câu 20) chỉ cho quản trị và người có việc 14 (CR-026 câu F) | Must | KHO-UC-004#4 | CA-BR-010, KHO-BR-011 | KHO-SCR-003 | Kiểm thử | 1 | KHO-UC-004, KHO-BRD-005, CR-026 | ok |
| KHO-FR-057 | Hệ thống phải cho người có việc 8 xem lại phiếu nhập cũ (mặt hàng, số lượng, đơn vị mua, tổng tiền đã trả từng dòng, hàng của dòng đã được dùng hay chưa) và sửa tổng tiền đã trả của dòng nhập bằng dòng điều chỉnh tiền kèm lý do chỉ khi lô của dòng chưa được dùng (chưa có dòng dùng, hao hụt, huỷ hay điều chỉnh nào trừ vào lô), rồi tính lại giá lô = tổng tiền mới ÷ lượng gốc của lô; lô đã dùng thì khoá sửa tổng tiền và báo lý do (chủ quán, câu 19); không hiện đơn giá theo đơn vị gốc, giá vốn, lãi với người không có việc 14 (CR-026 câu B, H) | Must | KHO-UC-001#AF-4, KHO-UC-001#EF-3 | KHO-BR-001, CA-BR-010 | KHO-SCR-001 | Kiểm thử | 1 | KHO-UC-001, KHO-BRD-001, CR-026 | ok |

#### Module KH — Khách hàng

| ID        | Yêu cầu (Hệ thống phải …)                                                                                                                                                                                                                                                                                                            | Ưu tiên (MoSCoW) | Nguồn (UC / BRD)           | Quy tắc (BR)          | Màn hình (SCR) | Kiểm bằng | Đợt | Trace                                    | Duyệt |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------- | -------------------------- | --------------------- | -------------- | --------- | --- | ---------------------------------------- | ----- |
| KH-FR-001 | Hệ thống phải chỉ lưu tên và số điện thoại của khách khi có ghi nhận đồng ý (có, thời điểm, người ghi nhận, mục đích "tích điểm")                                                                                                                                                                                                    | Could            | KH-UC-001                  | KH-BR-001             | —              | Kiểm thử  | 3   | KH-UC-001, KH-BRD-001                    | ok    |
| KH-FR-002 | Hệ thống phải báo số điện thoại đã có và dùng khách cũ khi đăng ký trùng số                                                                                                                                                                                                                                                          | Could            | KH-UC-001                  | KH-BR-001             | —              | Kiểm thử  | 3   | KH-UC-001, KH-BRD-001                    | ok    |
| KH-FR-003 | Hệ thống phải gắn đơn với khách theo số điện thoại nhân viên nhập khi bán                                                                                                                                                                                                                                                            | Could            | DON-UC-001#AF-5, KH-UC-002 | KH-BR-002             | —              | Kiểm thử  | 3   | DON-UC-001, KH-UC-002, KH-BRD-001        | ok    |
| KH-FR-004 | Hệ thống phải cộng điểm khi đơn gắn khách đã đồng ý thành "đã trả", theo cấu hình 1 điểm mỗi đơn hoặc 1 điểm mỗi ly tính điểm; dòng 0đ và ly làm lại không tính; đơn mang đi tính hay không theo cấu hình                                                                                                                            | Could            | KH-UC-002                  | KH-BR-002             | —              | Kiểm thử  | 3   | KH-UC-002, KH-BRD-002                    | ok    |
| KH-FR-005 | Hệ thống phải báo khi khách đủ điểm đổi thưởng; khi đổi thì ghi dòng tặng loại "đổi thưởng" cho món khách tự chọn trong danh sách món được đổi (KH-FR-007) và trừ đúng số điểm đổi                                                                                                                                                   | Could            | KH-UC-002                  | KH-BR-003, DON-BR-006 | —              | Kiểm thử  | 3   | KH-UC-002, KH-BRD-002                    | ok    |
| KH-FR-006 | Hệ thống phải trừ lại điểm đã cộng khi đơn bị huỷ                                                                                                                                                                                                                                                                                    | Could            | KH-UC-002                  | KH-BR-002             | —              | Kiểm thử  | 3   | KH-UC-002, KH-BRD-002                    | ok    |
| KH-FR-007 | Hệ thống phải cho quản trị cấu hình cách tính điểm, nhóm món tính điểm, có tính đơn mang đi, số điểm đổi một phần thưởng (số nguyên dương), danh sách món được chọn làm phần thưởng (DOC-06 câu 12), hạn điểm; lưu với ngày hiệu lực, giữ lịch sử, không tính lại điểm đã tích; mặc định khi mới cài: theo đơn, 10 điểm, hạn 3 tháng | Could            | KH-UC-003                  | KH-BR-002, KH-BR-003  | —              | Kiểm thử  | 3   | KH-UC-003, KH-BRD-002                    | ok    |
| KH-FR-008 | Hệ thống phải bỏ điểm của khách khi đã quá hạn điểm cấu hình (mặc định 3 tháng) tính từ lần tích điểm gần nhất của khách (DOC-06 câu 12, CR-023)                                                                                                                                                                                     | Could            | KH-UC-002, KH-UC-003       | KH-BR-003             | —              | Kiểm thử  | 3   | KH-UC-002, KH-UC-003, KH-BRD-002, CR-023 | ok    |
| KH-FR-009 | Hệ thống phải cho quản trị tìm khách theo số điện thoại và, sau khi xác nhận, xoá tên, số điện thoại, điểm của khách; đơn cũ giữ dạng "khách đã xoá"; ghi người xoá và giờ, không ghi lại dữ liệu đã xoá                                                                                                                             | Could            | KH-UC-004                  | KH-BR-004, CA-BR-007  | —              | Kiểm thử  | 3   | KH-UC-004, KH-BRD-001                    | ok    |

**Số FR theo module**

| Module | Must | Should | Could | Tổng |
|---|---:|---:|---:|---:|
| MENU | 17 | 4 | 3 | 24 |
| DON | 61 | 3 | 5 | 69 |
| TT | 26 | 1 | 3 | 30 |
| CA | 32 | 4 | 0 | 36 |
| KHO | 38 | 16 | 3 | 57 |
| KH | 0 | 0 | 9 | 9 |
| Cộng | 174 | 28 | 23 | 225 |

Bản 0.5: DON-FR-040, 041, 042, 056 … 059 lên Must (CR-025, DON-UC-003 thành Must); thêm 11 FR Must DON-FR-060 … DON-FR-070 (CR-024, CR-025). FR nhắc bàn ngồi lâu đã huỷ (câu 9), không tính; dòng và ID giữ ở bảng DON, không dùng lại.

Bản 0.7 (CR-026): thêm 9 FR Must (TT-FR-026 … 029, CA-FR-036, KHO-FR-054 … 057) và 1 FR Should (TT-FR-030); 34 FR Must kho, KHO-FR-026 và TT-FR-007 (Should) chuyển đợt 2 → đợt 1.

Bản 0.8: TT-FR-030 Should → Must (chặn đếm và chốt ca khi còn món Chờ pha, DOC-04 câu 46c).

### 3.2 Bảng phủ use case → FR

Mọi bước của hệ thống (luồng chính, thay thế, ngoại lệ) trong 22 UC mức Must. Bước của tác nhân có FR đi kèm cũng ghi để dễ dò.

| UC | Bước / Luồng | Hành động của hệ thống | FR |
|---|---|---|---|
| MENU-UC-001 | 2 | Hiện thông tin hiện tại của món | MENU-FR-001 |
| MENU-UC-001 | 3 (ảnh) | Nhận tối đa 4 ảnh, thu nhỏ ảnh lớn | MENU-FR-007 |
| MENU-UC-001 | 4 | Kiểm tên không trùng, giá không âm | MENU-FR-002 |
| MENU-UC-001 | 6 | Lưu Đang bán, giá mới cho đơn sau, ghi nhật ký giá | MENU-FR-003, MENU-FR-004 |
| MENU-UC-001 | AF-1 | Chuyển Tạm ngừng, không cho chọn khi ghi đơn | MENU-FR-006 |
| MENU-UC-001 | AF-2 | Chỉ cho bán hình thức có giá | MENU-FR-005, MENU-FR-002 |
| MENU-UC-001 | EF-1 | Báo trường sai, không lưu | MENU-FR-002 |
| MENU-UC-001 | EF-2 | Từ chối người không có quyền, ghi nhật ký | CA-FR-033 |
| MENU-UC-002 | 2 | Hiện công thức đang dùng | MENU-FR-008 |
| MENU-UC-002 | 4 | Kiểm nguyên liệu, lượng, dòng cho mỗi hình thức | MENU-FR-009 |
| MENU-UC-002 | 6 | Lưu phiên bản mới, ghi người, giờ | MENU-FR-010 |
| MENU-UC-002 | 7 | Báo món đang bán chưa có công thức | MENU-FR-011 |
| MENU-UC-002 | AF-1 | Lưu nguyên liệu mới vào danh mục | MENU-FR-012 |
| MENU-UC-002 | AF-2 | Món không cần công thức không tính là thiếu | MENU-FR-013 |
| MENU-UC-002 | AF-3 | Lưu nhóm tuỳ chọn gia giảm | MENU-FR-014 |
| MENU-UC-002 | EF-1 | Báo dòng sai, không lưu | MENU-FR-009 |
| MENU-UC-002 | EF-2 | Từ chối người không có quyền | CA-FR-033 |
| MENU-UC-005 | 3 | Ghi trạng thái hết, người, giờ | MENU-FR-015 |
| MENU-UC-005 | 4 | Chặn món hết; cảnh báo thiếu nguyên liệu | MENU-FR-016, MENU-FR-017 |
| MENU-UC-005 | AF-1 | Mở bán lại, ghi người, giờ | MENU-FR-018 |
| MENU-UC-005 | EF-1 | Từ chối mở bán lại khi không có quyền (báo hết không cần quyền, CR-013) | CA-FR-033 |
| DON-UC-001 | 1 | Bắt một hoặc nhiều số bàn khi tại quán; bàn có khách tô màu, ghi số phút | DON-FR-001, DON-FR-058, DON-FR-068 |
| DON-UC-001 | 2 | Nhận dòng món, lựa chọn, ghi chú | DON-FR-002 |
| DON-UC-001 | 3 | Tính tiền, hiện số phải trả | DON-FR-003 |
| DON-UC-001 | 6 | Kiểm tiền đưa, tính tiền thối | DON-FR-004, DON-FR-005 |
| DON-UC-001 | 8 | Cấp mã đơn, ghi đơn Đã thu – Chờ pha; gắn nhóm, bàn trống chuyển Có khách | DON-FR-006, DON-FR-007, DON-FR-040 |
| DON-UC-001 | 9 | Đưa món vào hàng chờ pha | DON-FR-008 |
| DON-UC-001 | AF-1 | Hiện mã VietQR, ghi Chờ thanh toán, ghi khoản chuyển khoản, xử lý dư, thiếu | DON-FR-009, DON-FR-010, DON-FR-011, DON-FR-012, DON-FR-013, TT-FR-021 |
| DON-UC-001 | AF-2 | Bán khi mất internet, đồng bộ sau, mã có phần phân biệt máy | DON-FR-015, DON-FR-016, DON-FR-006 |
| DON-UC-001 | AF-3 | Kiểm và áp mã khuyến mãi (đợt 3) | MENU-FR-023, MENU-FR-024 |
| DON-UC-001 | AF-4 | Ghi trả sau, đưa vào danh sách chờ thu | DON-FR-017, DON-FR-018 |
| DON-UC-001 | AF-5 | Gắn đơn với khách tích điểm (đợt 3) | KH-FR-003 |
| DON-UC-001 | AF-6 | Ghi dòng tặng; bill chỉ có dòng tặng; tặng vào bill đã thu | DON-FR-019, DON-FR-020, DON-FR-021 |
| DON-UC-001 | AF-7 | Báo thiếu nguyên liệu; ghi bỏ hoặc thay trên dòng món | MENU-FR-017, DON-FR-022, DON-FR-023 |
| DON-UC-001 | AF-8 | Trả kết hợp tiền mặt và chuyển khoản | DON-FR-014 |
| DON-UC-001 | AF-9 | In hoá đơn theo mẫu; in lại có chữ "In lại" | DON-FR-051, DON-FR-055 |
| DON-UC-001 | AF-10 | Bàn đang có khách: chọn gọi thêm cho nhóm hoặc nhóm mới | DON-FR-001, DON-FR-056 |
| DON-UC-001 | EF-1 | Không cho ghi đơn khi chưa mở ca | CA-FR-010 |
| DON-UC-001 | EF-2 | Báo còn thiếu, không cho xác nhận | DON-FR-005 |
| DON-UC-001 | EF-3 | Giữ Chờ thanh toán, cho đổi tiền mặt hoặc huỷ | DON-FR-010, DON-FR-024 |
| DON-UC-001 | EF-4 | Huỷ đơn kèm lý do bắt buộc | DON-FR-024 |
| DON-UC-001 | EF-5 | Chặn món chưa có công thức | DON-FR-026 |
| DON-UC-001 | EF-6 | Chặn món đang báo hết | MENU-FR-016 |
| DON-UC-002 | 1 | Hiện hàng chờ pha theo giờ | DON-FR-027 |
| DON-UC-002 | 3 | Kiểm đơn được phép pha | DON-FR-028 |
| DON-UC-002 | 4 | Hiện công thức thực của dòng món | DON-FR-029 |
| DON-UC-002 | 6 | Ghi giờ xong, người pha; trừ kho | DON-FR-030, KHO-FR-011, KHO-FR-012, KHO-FR-013 |
| DON-UC-002 | 7 | Chuyển Hoàn tất; mở lại khi thêm dòng tặng | DON-FR-031, DON-FR-032 |
| DON-UC-002 | AF-1 | Giữ đơn Chờ pha khi còn món | DON-FR-031 |
| DON-UC-002 | AF-2 | Ghi bản ghi làm lại, đưa vào hàng chờ pha | DON-FR-033, DON-FR-034 |
| DON-UC-002 | AF-3 | Huỷ món chưa pha kèm lý do, ghi hoàn tiền | DON-FR-035, DON-FR-025 |
| DON-UC-002 | AF-4 | Ghi thiếu nguyên liệu lúc pha hoặc huỷ dòng | DON-FR-022, DON-FR-023, DON-FR-035 |
| DON-UC-002 | AF-5 | Ghi và đóng lỗi tạm thời | DON-FR-036, DON-FR-037 |
| DON-UC-002 | AF-6 | In phiếu pha theo mẫu | DON-FR-052 |
| DON-UC-002 | EF-1 | Không cho pha đơn chưa thu | DON-FR-028 |
| DON-UC-002 | EF-2 | Không cho pha đơn QR chưa xác nhận | DON-FR-028 |
| DON-UC-002 | EF-3 | Báo thiếu công thức; ghi công thức tạm cho dòng món | DON-FR-038, DON-FR-039 |
| DON-UC-003 | 1 | Tạo nhóm, ghi giờ vào, bàn trống chuyển Có khách | DON-FR-040 |
| DON-UC-003 | 2 | Hiện trạng thái, giờ vào, thời gian ngồi, số nhóm của 12 bàn | DON-FR-042, DON-FR-068 |
| DON-UC-003 | 4 | Ghi giờ ra của nhóm; bàn Trống khi hết nhóm | DON-FR-041, DON-FR-057, DON-FR-059 |
| DON-UC-003 | AF-1 | Gọi thêm cho nhóm đang ngồi hoặc nhóm mới ngồi chung | DON-FR-056, DON-FR-057 |
| DON-UC-003 | AF-2 | Ghép bàn: một nhóm nhiều bàn | DON-FR-058 |
| DON-UC-003 | AF-3 | Nhóm ghép bàn về | DON-FR-059 |
| DON-UC-003 | AF-4 | Báo nhóm còn đơn chưa thu, không ghi giờ ra | DON-FR-069 |
| DON-UC-003 | EF-1 | Không ghi đơn khi chưa mở ca | CA-FR-010 |
| DON-UC-003 | EF-2 | Mở lại nhóm đánh dấu về nhầm | DON-FR-070 |
| DON-UC-006 | 2 | Hiện nội dung mẫu đang dùng (mặc định khi cài) và bản xem trước | DON-FR-053, DON-FR-054 |
| DON-UC-006 | 4 | Hiện lại bản xem trước theo nội dung mới | DON-FR-054 |
| DON-UC-006 | 6 | Lưu mẫu, ghi người, giờ, trước và sau; áp cho phiếu in sau giờ lưu | DON-FR-054 |
| DON-UC-006 | AF-1 | Bỏ không lưu, giữ mẫu cũ | DON-FR-054 |
| DON-UC-006 | EF-1 | Từ chối người không phải Quản trị | CA-FR-034 |
| DON-UC-006 | EF-2 | Không lưu nửa mẫu khi mất điện (NFR-A04) | DON-FR-054 |
| DON-UC-007 | 2 | Hiện 12 bàn: trạng thái, giờ vào, thời gian ngồi, tiền các đơn | DON-FR-060 |
| DON-UC-007 | 3 | Hiện số đơn, số món chờ pha | DON-FR-061 |
| DON-UC-007 | 4 | Hiện đơn chưa thu của ca | DON-FR-062 |
| DON-UC-007 | 5 | Hiện ca đang mở, tiền mặt dự kiến | DON-FR-063 |
| DON-UC-007 | 6 | Hiện món, nguyên liệu đang báo hết | DON-FR-064 |
| DON-UC-007 | 7 | Hiện nguyên liệu sắp hết | DON-FR-065 |
| DON-UC-007 | 8 | Tự cập nhật số liệu, không cho sửa | DON-FR-066 |
| DON-UC-007 | AF-1 | Bấm bàn: hiện nhóm, đơn; ghi đơn hoặc đánh dấu về | DON-FR-067 |
| DON-UC-007 | AF-2 | Mở hàng chờ pha | DON-FR-067 |
| DON-UC-007 | AF-3 | Ghi "Chưa mở ca" | DON-FR-063 |
| DON-UC-007 | AF-4 | Ô nguyên liệu sắp hết để trống | DON-FR-065 |
| DON-UC-007 | EF-1 | Yêu cầu đăng nhập | CA-FR-001 |
| TT-UC-001 | 2 | Nhận số tiền, người nhận, mục đích | TT-FR-001 |
| TT-UC-001 | 3 | Kiểm số tiền, quỹ, ngưỡng tự chi | TT-FR-002, TT-FR-003 |
| TT-UC-001 | 5 | Ghi khoản chi vào ca đang mở | TT-FR-005 |
| TT-UC-001 | AF-1 | Người có quyền duyệt khoản vượt ngưỡng | TT-FR-003, TT-FR-004 |
| TT-UC-001 | AF-2 | Gợi ý ghi phiếu nhập | TT-FR-007, KHO-FR-008 |
| TT-UC-001 | AF-3 | Đổi ngưỡng tự chi | TT-FR-008 |
| TT-UC-001 | EF-1 | Báo lỗi số tiền, không lưu | TT-FR-002 |
| TT-UC-001 | EF-2 | Không lưu khi duyệt không thành | TT-FR-004 |
| TT-UC-001 | EF-3 | Sửa sai bằng dòng điều chỉnh | TT-FR-006 |
| TT-UC-002 | 2 | Kiểm còn đơn chưa thu, lỗi tạm thời | TT-FR-009, TT-FR-010 |
| TT-UC-002 | 3 | Tính tiền mặt phải có, chuyển khoản theo tài khoản | TT-FR-011, TT-FR-012 |
| TT-UC-002 | 5 | Tính lệch | TT-FR-013 |
| TT-UC-002 | 5a | Hiện bảng số lượng: bán ra, đã dùng, còn lại; không có tiền | TT-FR-026 |
| TT-UC-002 | 5b | Nhận số đếm, quy đổi | TT-FR-027 |
| TT-UC-002 | 5c | Tính chênh, đánh dấu vượt mức | TT-FR-027 |
| TT-UC-002 | 5d | Bắt lý do khi chênh | TT-FR-028 |
| TT-UC-002 | 5e | Lưu số đếm chờ xác nhận, chưa điều chỉnh tồn | TT-FR-029 |
| TT-UC-002 | 7 | Ghi ca Đã chốt, không ghi thêm vào ca đã chốt | TT-FR-016, TT-FR-017 |
| TT-UC-002 | 8 | Lập báo cáo ca | TT-FR-018 |
| TT-UC-002 | AF-1 | Bắt lý do khi lệch khác 0 | TT-FR-014 |
| TT-UC-002 | AF-2 | Hiện danh sách đơn chưa thu | TT-FR-009 |
| TT-UC-002 | AF-3 | Đánh dấu khoản chuyển khoản cần kiểm | TT-FR-015 |
| TT-UC-002 | AF-4 | Nhắc báo cuối ngày, đối soát chưa làm; không chặn chốt ca | KHO-FR-039, KHO-FR-026 |
| TT-UC-002 | AF-5 | Nhắc nguyên liệu chưa đếm; vẫn cho chốt | TT-FR-029 |
| TT-UC-002 | AF-6 | Chặn đếm và chốt ca khi còn món Chờ pha | TT-FR-030 |
| TT-UC-002 | EF-1 | Từ chối người không được chốt | TT-FR-019 |
| TT-UC-002 | EF-2 | Ca vẫn Đang mở khi bị ngắt | TT-FR-020 |
| TT-UC-002 | EF-3 | Không cho chốt khi còn lỗi tạm thời; đóng lỗi | TT-FR-010, DON-FR-037 |
| TT-UC-002 | EF-4 | Không lưu số đếm vượt mức chưa có lý do | TT-FR-028 |
| TT-UC-004 | 2 | Lấy ca đã chốt mở trong ngày, cộng số liệu báo cáo ca | TT-FR-025 |
| TT-UC-004 | 3 | Hiện báo cáo ngày | TT-FR-025 |
| TT-UC-004 | AF-1 | Ghi "không có ca" | TT-FR-025 |
| TT-UC-004 | AF-2 | Ghi ca còn Đang mở là chưa chốt, không cộng | TT-FR-025 |
| TT-UC-004 | AF-3 | Người không có việc 16 chỉ thấy số lượng đã bán và doanh thu | TT-FR-025 |
| TT-UC-004 | EF-1 | Yêu cầu đăng nhập | CA-FR-001 |
| TT-UC-005 | 2 | Hiện tài khoản đang có (tối đa 3) | TT-FR-021 |
| TT-UC-005 | 4 | Kiểm không trống, không trùng, không quá 3 | TT-FR-021 |
| TT-UC-005 | 6 | Lưu, ghi người, giờ, trước và sau | TT-FR-021 |
| TT-UC-005 | AF-1 | Bỏ tài khoản khỏi danh sách chọn (đề xuất) | TT-FR-021 |
| TT-UC-005 | EF-1 | Từ chối người không phải Quản trị | CA-FR-034 |
| TT-UC-005 | EF-2 | Báo lỗi, không lưu | TT-FR-021 |
| CA-UC-001 | 2 | Xác định tài khoản, kiểm trạng thái | CA-FR-001 |
| CA-UC-001 | 3, 4 | Nhận người chịu trách nhiệm, tiền đầu ca | CA-FR-006 |
| CA-UC-001 | 5 | So tiền đầu ca với ca trước | CA-FR-007 |
| CA-UC-001 | 6 | Ghi ca Đang mở, cho bán | CA-FR-008 |
| CA-UC-001 | AF-1 | Bắt lý do khi tiền đầu ca khác | CA-FR-007 |
| CA-UC-001 | AF-2 | Mặc định người đăng nhập chịu trách nhiệm | CA-FR-006 |
| CA-UC-001 | AF-3 | Đổi mật khẩu của mình | CA-FR-009 |
| CA-UC-001 | EF-1 | Báo sai; khoá 15 phút sau 5 lần | CA-FR-002, CA-FR-003 |
| CA-UC-001 | EF-2 | Từ chối tài khoản Đã khoá | CA-FR-004 |
| CA-UC-001 | EF-3 | Báo ca trước chưa chốt | CA-FR-005 |
| CA-UC-003 | 2 | Viết hoa, kiểm tên tài khoản | CA-FR-014 |
| CA-UC-003 | 4 | Kiểm mật khẩu | CA-FR-015 |
| CA-UC-003 | 5 | Lưu tài khoản Hoạt động | CA-FR-016 |
| CA-UC-003 | AF-1 | Khoá tài khoản | CA-FR-017 |
| CA-UC-003 | AF-2 | Đặt lại mật khẩu | CA-FR-019, CA-FR-015 |
| CA-UC-003 | AF-3 | Mở khoá sớm | CA-FR-020 |
| CA-UC-003 | EF-1 | Từ chối người không phải Quản trị | CA-FR-034 |
| CA-UC-003 | EF-2 | Báo tên hoặc mật khẩu không hợp lệ | CA-FR-015, CA-FR-014 |
| CA-UC-003 | EF-3 | Không khoá Quản trị cuối cùng | CA-FR-018 |
| CA-UC-004 | 2 | Tìm bản ghi | CA-FR-021 |
| CA-UC-004 | 3 | Hiện thao tác theo thời gian | CA-FR-022, CA-FR-024 |
| CA-UC-004 | AF-1 | Lọc theo người, ngày | CA-FR-023 |
| CA-UC-004 | EF-1 | Báo không có bản ghi | CA-FR-021 |
| CA-UC-004 | EF-2 | Từ chối người không có quyền | CA-FR-033 |
| CA-UC-005 | 2 | Hiện danh sách lý do và cài đặt | CA-FR-025 |
| CA-UC-005 | 3 | Thêm, sửa, ngừng lý do, bật tắt bắt buộc | CA-FR-026 |
| CA-UC-005 | 4 | Kiểm tên, không tắt loại luôn bắt buộc | CA-FR-027, CA-FR-028 |
| CA-UC-005 | 6 | Lưu, ghi giá trị trước và sau | CA-FR-029 |
| CA-UC-005 | AF-1 | Chỉ đổi cài đặt bắt buộc | CA-FR-026 |
| CA-UC-005 | EF-1 | Không cho tắt loại luôn bắt buộc | CA-FR-028 |
| CA-UC-005 | EF-2 | Báo tên trống hoặc trùng | CA-FR-027 |
| CA-UC-005 | EF-3 | Từ chối người không có quyền | CA-FR-033 |
| CA-UC-006 | 2 | Hiện quyền cấp được và trạng thái; việc 14 "xem tiền vốn" ẩn tiền vốn ở mọi màn | CA-FR-031, CA-FR-036 |
| CA-UC-006 | 5 | Lưu cấp, thu hồi | CA-FR-032 |
| CA-UC-006 | AF-1 | Thu hồi có hiệu lực từ thao tác sau | CA-FR-032 |
| CA-UC-006 | EF-1 | Từ chối người không phải Quản trị | CA-FR-034 |
| KHO-UC-001 | 2 | Nhận dòng nhập theo đơn vị mua | KHO-FR-001 |
| KHO-UC-001 | 3 | Quy đổi về đơn vị gốc | KHO-FR-003, KHO-FR-004 |
| KHO-UC-001 | 4 | Hiện lượng quy đổi; đơn giá chỉ cho người có việc 14 | KHO-FR-006, CA-FR-036 |
| KHO-UC-001 | 6 | Ghi phiếu nhập, mỗi dòng một lô | KHO-FR-007 |
| KHO-UC-001 | AF-1 | Khai báo hệ số quy đổi | KHO-FR-005 |
| KHO-UC-001 | AF-2 | Gắn phiếu nhập với khoản chi | KHO-FR-008 |
| KHO-UC-001 | AF-3 | Cộng đồ sạch khi nhập đồ dùng lại | KHO-FR-009 |
| KHO-UC-001 | AF-4 | Xem lại phiếu cũ, sửa tổng tiền (chỉ lô chưa dùng) bằng dòng điều chỉnh, tính lại giá lô | KHO-FR-057, KHO-FR-010 |
| KHO-UC-001 | EF-1 | Báo dòng sai | KHO-FR-002 |
| KHO-UC-001 | EF-2 | Sửa sai bằng dòng điều chỉnh | KHO-FR-010 |
| KHO-UC-001 | EF-3 | Khoá sửa tổng tiền khi lô đã được dùng | KHO-FR-057 |
| KHO-UC-003 | 1–3 | Nhận nguyên liệu hoặc món, lượng, đơn, lý do | KHO-FR-014 |
| KHO-UC-003 | 4 | Kiểm lý do theo cài đặt, tính lượng và giá trị (giá trị chỉ cho người có việc 14) | CA-FR-030, KHO-FR-015, CA-FR-036 |
| KHO-UC-003 | 5 | Ghi dòng trừ kho | KHO-FR-016 |
| KHO-UC-003 | 6 | Đưa vào danh sách riêng | KHO-FR-017 |
| KHO-UC-003 | AF-1 | Quản trị xem danh sách theo ngày | KHO-FR-050 |
| KHO-UC-003 | AF-2 | Ghi vỡ đồ dùng lại | KHO-FR-049 |
| KHO-UC-003 | EF-1 | Không cho lưu khi thiếu lý do bắt buộc | CA-FR-030 |
| KHO-UC-004 | 2 | Lập danh sách cần đếm | KHO-FR-019 |
| KHO-UC-004 | 4 | Quy đổi, tính chênh lệch; chênh quy ra tiền chỉ cho người có việc 14 | KHO-FR-020, KHO-FR-056 |
| KHO-UC-004 | 5 | Tính mức, đánh dấu vượt mức | KHO-FR-021 |
| KHO-UC-004 | 6 | Bắt lý do cho mặt hàng vượt mức | KHO-FR-022 |
| KHO-UC-004 | 8 | Ghi dòng điều chỉnh, lưu biên bản | KHO-FR-023, KHO-FR-024 |
| KHO-UC-004 | AF-1 | Thêm mặt hàng, đếm toàn bộ | KHO-FR-019 |
| KHO-UC-004 | AF-2 | Lưu biên bản không lệch | KHO-FR-024 |
| KHO-UC-004 | AF-3 | Ghi huỷ bán thành phẩm hết hạn | KHO-FR-025 |
| KHO-UC-004 | AF-4 | Liệt kê và xác nhận số đếm khi chốt ca | KHO-FR-054, KHO-FR-055 |
| KHO-UC-004 | EF-1 | Không cho xác nhận khi thiếu lý do | KHO-FR-022 |
| KHO-UC-004 | EF-2 | Không cho đối soát khi còn món chờ pha | KHO-FR-018 |
| KHO-UC-004 | Kích hoạt | Nhắc đối soát khi chốt ca, không chặn | KHO-FR-026 |
| KHO-UC-008 | 2 | Hiện mức đang dùng | KHO-FR-027 |
| KHO-UC-008 | 4 | Kiểm giá trị mức | KHO-FR-028 |
| KHO-UC-008 | 6 | Lưu mức, ghi người, giờ | KHO-FR-029 |
| KHO-UC-008 | AF-1 | Mức riêng cho nguyên liệu | KHO-FR-030 |
| KHO-UC-008 | AF-2 | Đặt loại nhân viên tự kiểm soát | KHO-FR-031 |
| KHO-UC-008 | EF-1 | Báo giá trị sai | KHO-FR-028 |
| KHO-UC-008 | EF-2 | Từ chối người không có quyền | CA-FR-033 |
| KHO-UC-009 | 1 | Liệt kê nguyên liệu chưa báo | KHO-FR-032 |
| KHO-UC-009 | 3 | Kiểm số không âm, khớp "đã hết" | KHO-FR-033 |
| KHO-UC-009 | 4 | Tính đã dùng, so với số báo | KHO-FR-034 |
| KHO-UC-009 | 6 | Lưu lần báo, dòng dùng, dòng điều chỉnh | KHO-FR-036, KHO-FR-037 |
| KHO-UC-009 | AF-1 | Hiện chênh, vẫn cho lưu | KHO-FR-034 |
| KHO-UC-009 | AF-2 | Hỏi báo hết nguyên liệu | KHO-FR-038 |
| KHO-UC-009 | EF-1 | Báo số không hợp lệ | KHO-FR-033 |
| KHO-UC-009 | EF-2 | Cảnh báo còn nhiều hơn đầu kỳ + nhập | KHO-FR-035 |
| KHO-UC-009 | Kích hoạt | Nhắc báo khi chốt ca, không chặn | KHO-FR-039 |

### 3.3 Chi tiết yêu cầu chức năng

Chi tiết của mọi FR mức Must (173 FR), gom theo use case để ngắn: mỗi nhóm ghi điều kiện trước và sau chung (lấy từ UC ở
DOC-05), rồi mỗi FR một dòng gồm đầu vào, xử lý, đầu ra, xử lý lỗi. Thông báo trong ngoặc kép là câu chữ đã chốt ở DOC-19 mục 5.
Cột "Mô tả" chính là câu "Hệ thống phải …" ở mục 3.1, không chép lại.

#### Nhóm MENU-UC-001 — Khai báo, sửa món

- Điều kiện trước: người đăng nhập là quản trị hoặc có quyền khai báo món / sửa giá (DOC-04 CA-BR-003 việc 1, 2).
- Điều kiện sau: món lưu với trạng thái và giá mới; nhật ký có một dòng cho mỗi lần đổi giá.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| MENU-FR-001 | Món được chọn trên MENU-SCR-001 | Đọc bản ghi món hiện tại | Tên, nhóm, 2 giá, ảnh, trạng thái | — |
| MENU-FR-002 | Tên, nhóm, giá tại quán, giá mang đi | Kiểm tên không trùng món Đang bán; giá là số nguyên ≥ 0; ít nhất một giá có (MENU-BR-001) | Cho lưu hoặc đánh dấu ô sai | Sai → không lưu, ô sai tô đỏ, báo "Tên đã có hoặc giá không hợp lệ." |
| MENU-FR-003 | Bản ghi món đã qua kiểm | Lưu; dòng món đã có trong đơn giữ giá cũ | Món Đang bán, giá mới cho dòng thêm sau | Mất điện giữa chừng → không lưu phần nào (NFR-A04) |
| MENU-FR-004 | Giá cũ, giá mới, người, giờ | Ghi một dòng nhật ký cho mỗi giá thay đổi (CA-BR-001) | Dòng nhật ký xem ở CA-SCR-004 | — |
| MENU-FR-005 | Món, hình thức bán đang chọn | Ẩn hình thức không có giá | Chỉ hình thức có giá được chọn | — |
| MENU-FR-006 | Lệnh tạm ngừng | Kiểm quyền (CA-FR-033); đổi trạng thái | Món Tạm ngừng, ẩn ở DON-SCR-001 | Không có quyền → "Bạn không có quyền làm việc này." |

#### Nhóm MENU-UC-002 — Khai báo công thức

- Điều kiện trước: người đăng nhập có quyền sửa công thức (CA-BR-003 việc 3); món đã có.
- Điều kiện sau: có phiên bản công thức mới với giờ hiệu lực; đơn cũ giữ phiên bản cũ (MENU-BR-003).

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| MENU-FR-008 | Món, hình thức | Đọc phiên bản công thức đang dùng | Nguyên liệu, lượng, bước làm, nhóm tuỳ chọn | Chưa có công thức → hiện bảng trống để khai báo |
| MENU-FR-009 | Các dòng công thức | Kiểm theo MENU-BR-002, KHO-BR-005 | Cho lưu hoặc đánh dấu dòng sai | Không lưu, phần sai tô đỏ. Lượng ≤ 0 hoặc thiếu dòng cho hình thức có giá → "Lượng phải lớn hơn 0 và đủ cho từng hình thức bán."; thiếu bước làm → "Thiếu bước làm."; nguyên liệu không có trong danh mục → "Nguyên liệu chưa có trong danh mục." |
| MENU-FR-010 | Công thức đã qua kiểm, tuỳ chọn gia giảm | Tạo phiên bản mới, ghi người, giờ | Phiên bản mới có hiệu lực từ giờ lưu | Mất điện giữa chừng → giữ phiên bản cũ (NFR-A04) |
| MENU-FR-011 | Danh sách món Đang bán | Lọc món có pha chế chưa có công thức hợp lệ, trừ món "không cần công thức" | Danh sách món thiếu | Có món thiếu → "Món đang bán chưa có công thức: (danh sách)." |
| MENU-FR-012 | Tên, đơn vị gốc, nhóm nguyên liệu, dấu topping | Kiểm tên không trùng; khoá đơn vị gốc khi đã có dòng kho (KHO-BR-003) | Nguyên liệu mới trong danh mục | Tên trùng hoặc trống → không lưu, ô Tên tô đỏ, báo "Tên đã có hoặc giá không hợp lệ."; chưa chọn đơn vị gốc → không lưu, ô Đơn vị gốc tô đỏ; nguyên liệu đã có dòng kho → ô Đơn vị gốc khoá |
| MENU-FR-013 | Món, mặt hàng kho gắn kèm | Đánh dấu món không cần công thức, 1 cái mỗi món | Món không còn trong danh sách thiếu | — |
| MENU-FR-014 | Nhóm tuỳ chọn, các lựa chọn | Kiểm kiểu chọn, lượng (1 chữ số thập phân), giá cộng thêm số nguyên ≥ 0 (MENU-BR-006) | Nhóm tuỳ chọn lưu cùng phiên bản công thức | Sai → "Số không hợp lệ." |

#### Nhóm MENU-UC-005 — Báo hết, mở bán lại

- Điều kiện trước: đã đăng nhập; mọi người báo hết được, không cần quyền; mở bán lại cần vai trò Quản trị hoặc quyền mở bán lại (DOC-06 câu 1, CR-013).
- Điều kiện sau: trạng thái "hết" của món / nguyên liệu đúng như lần báo cuối; có người, giờ.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| MENU-FR-015 | Món hoặc nguyên liệu, lệnh báo hết | Ghi trạng thái hết, người, giờ | Hiện "hết" ở MENU-SCR-003 và DON-SCR-001 | — |
| MENU-FR-016 | Món được chọn khi ghi đơn | Kiểm trạng thái hết | Không thêm món | Món hết → "Món đang báo hết." |
| MENU-FR-017 | Món có nguyên liệu đang hết | Tìm nguyên liệu hết trong công thức | Cảnh báo, vẫn cho thêm | Hiện "Thiếu nguyên liệu. Hỏi khách trước khi bán." |
| MENU-FR-018 | Lệnh mở bán lại | Kiểm quyền; bỏ trạng thái hết, ghi người, giờ | Món / nguyên liệu bán lại được | Không có quyền → "Bạn không có quyền mở bán lại. Nhờ quản trị.", ghi nhật ký lần thử |

#### Nhóm DON-UC-001 — Ghi đơn và thu tiền

- Điều kiện trước: đã đăng nhập; máy quầy có ca Đang mở (CA-FR-010).
- Điều kiện sau (thu đủ): đơn có mã, trạng thái Đã thu – Chờ pha, cách trả, số tiền, người, giờ, ca; món ở hàng chờ pha.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| DON-FR-001 | Hình thức tại quán, một hoặc nhiều số bàn, nhóm (khi bàn có khách) | Bắt chọn ít nhất một bàn 1–12; bàn có khách thì bắt chọn nhóm (DON-FR-056) | Đơn có số bàn và nhóm | Chưa chọn bàn hoặc nhóm → không cho sang bước thu tiền, ô bàn tô đỏ |
| DON-FR-002 | Món, số lượng, lựa chọn, ghi chú | Kiểm số lượng nguyên ≥ 1; điền lựa chọn mặc định | Dòng món trong đơn | Số lượng sai → "Số không hợp lệ." |
| DON-FR-003 | Các dòng món | Tính theo MENU-BR-001, MENU-BR-006, TT-BR-003 | Thành tiền từng dòng, số phải trả | — |
| DON-FR-004 | Tiền khách đưa | Trừ phần phải trả bằng tiền mặt | Tiền thối | — |
| DON-FR-005 | Tiền khách đưa | So với phần còn phải trả | Cho hoặc không cho xác nhận | Thiếu → "Còn thiếu (số tiền)." |
| DON-FR-006 | Ngày, mã máy, số thứ tự trong ngày | Tạo mã theo DON-BR-003 lúc ghi lần đầu | Mã đơn | — |
| DON-FR-007 | Đơn đã thu đủ | Lưu đơn, cách trả, người, giờ, ca | Đơn Đã thu – Chờ pha; báo "Đã thu. Mã đơn (mã). Thối (số tiền)." | Mất điện giữa chừng → không lưu nửa đơn (NFR-A04) |
| DON-FR-008 | Đơn Đã thu – Chờ pha | Thêm từng món vào hàng chờ pha | Món hiện ở DON-SCR-003 | — |
| DON-FR-009 | Số còn phải trả, mã đơn, tài khoản nhận (TT-FR-021) | Tạo mã VietQR theo TT-BR-002 | Mã QR trên DON-SCR-002 | Chưa khai tài khoản nhận → không hiện QR, báo cần khai ở cài đặt (đề xuất) |
| DON-FR-010 | Đơn chọn chuyển khoản | Ghi Chờ thanh toán, giữ ngoài hàng chờ | Đơn Chờ thanh toán | Khách không chuyển → cho đổi tiền mặt hoặc huỷ (DON-FR-024) |
| DON-FR-011 | Số thực nhận, tài khoản, người | Ghi khoản chuyển khoản | Khoản chuyển khoản của đơn | Chưa thấy tiền → "Chưa thấy tiền về thì chưa xác nhận." |
| DON-FR-012 | Số thực nhận > còn phải trả | Tính phần dư, ghi khoản trả lại tiền mặt | Khoản chi tiền mặt của ca | — |
| DON-FR-013 | Số thực nhận < còn phải trả | Tính phần thiếu | Đơn chưa đã trả; báo "Còn thiếu (số tiền)." | — |
| DON-FR-014 | Tiền mặt, phần chuyển khoản | Cộng các khoản đã nhận, so với số phải trả | Đơn đã trả khi đủ | Chưa đủ → "Còn thiếu (số tiền)." |
| DON-FR-015 | Đơn ghi khi mất internet | Lưu trên máy quầy, đánh dấu chờ đồng bộ | Đơn dùng được như bình thường | Hiện "Mất mạng: đơn lưu trên máy quầy, chờ đồng bộ." |
| DON-FR-016 | Bản ghi chờ đồng bộ | Gửi lại khi có internet, nhận biết bản ghi đã gửi theo mã | Không mất, không nhân đôi | Gửi lỗi → giữ chờ đồng bộ, thử lại lần sau |
| DON-FR-017 | Đơn, lý do loại "trả sau" | Bắt lý do theo cài đặt (CA-FR-030) | Đơn Chưa thu – Chờ pha, món vào hàng chờ | Chưa chọn lý do → "Chọn lý do." |
| DON-FR-018 | Ca đang mở | Lọc đơn Chưa thu của ca | Danh sách chờ thu; chọn đơn để thu tiếp | — |
| DON-FR-019 | Món tặng, loại tặng | Ghi giá niêm yết, khoản giảm, thành tiền 0đ (DON-BR-006) | Dòng tặng trên bill | Chưa chọn loại → "Chọn lý do." |
| DON-FR-020 | Dòng tặng, khách chưa có bill | Tạo bill mới số phải trả 0đ | Bill đã trả ngay, món vào hàng chờ | — |
| DON-FR-021 | Dòng tặng, bill đã thu | Thêm dòng, giữ trạng thái và số phải trả | Bill có thêm dòng tặng | — |
| DON-FR-022 | Dòng món, nguyên liệu thiếu, lý do | Ghi bỏ nguyên liệu, "khách đồng ý", lý do (DON-BR-008) | Dòng món ghi rõ phần bỏ, giá giữ nguyên | Chưa chọn lý do → "Chọn lý do." |
| DON-FR-023 | Nguyên liệu thay, lượng thay | Kiểm nguyên liệu thiếu có dấu topping (MENU-FR-012) | Dòng món ghi phần thay | Không phải topping → không cho thay, chỉ cho bỏ hoặc huỷ dòng |
| DON-FR-024 | Đơn, lý do huỷ | Bắt lý do (loại luôn bắt buộc); đổi trạng thái | Đơn Đã huỷ, giữ trong dữ liệu | Chưa chọn lý do → "Chọn lý do." |
| DON-FR-026 | Món, hình thức | Kiểm công thức hợp lệ (MENU-BR-002) | Không thêm món | Thiếu công thức → "Món chưa có công thức, chưa bán được." |

#### Nhóm DON-UC-002 — Pha món theo hàng chờ

- Điều kiện trước: đã đăng nhập, ca Đang mở; món ở hàng chờ pha.
- Điều kiện sau: món Đã xong với giờ, người pha; đơn Hoàn tất khi mọi món xong; có dòng dùng nguyên liệu.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| DON-FR-025 | Phần bị huỷ đã thu tiền | Tính số hoàn, ghi khoản chi tiền mặt của ca | Khoản hoàn tiền | Quỹ không đủ → "Số tiền không hợp lệ hoặc lớn hơn tiền trong quỹ." |
| DON-FR-027 | Hàng chờ pha | Sắp theo giờ vào hàng chờ, tính số phút chờ | Danh sách trên DON-SCR-003 | — |
| DON-FR-028 | Món được chọn để pha | Kiểm trạng thái đơn (DON-BR-001, DON-BR-002) | Cho hoặc không cho pha | Đơn chưa thu → "Đơn chưa thu tiền, chưa pha được." |
| DON-FR-029 | Dòng món | Ghép phiên bản lúc bán, gia giảm, thay, bỏ (KHO-BR-006) | Công thức thực | — |
| DON-FR-030 | Lệnh đánh dấu xong | Ghi giờ xong, người pha | Món Đã xong | — |
| DON-FR-031 | Trạng thái các món của đơn | Kiểm mọi món chưa huỷ đã xong | Đơn Hoàn tất hoặc giữ Chờ pha | — |
| DON-FR-032 | Dòng tặng thêm vào đơn Hoàn tất | Mở lại đơn, thêm món vào hàng chờ | Đơn Chờ pha | — |
| DON-FR-033 | Dòng món gốc, số lượng, lý do | Ghi bản ghi làm lại, không đổi bill (DON-BR-007) | Bản ghi làm lại | Chưa chọn lý do → "Chọn lý do." |
| DON-FR-034 | Bản ghi làm lại | Thêm ly vào hàng chờ, dù ca gốc đã chốt | Ly làm lại ở hàng chờ | — |
| DON-FR-035 | Món chưa pha, lý do | Bắt lý do (loại luôn bắt buộc), ghi dòng huỷ | Món Đã huỷ; nếu đã thu thì DON-FR-025 | Chưa chọn lý do → "Chọn lý do." |
| DON-FR-036 | Trường hợp, đơn, lý do | Ghi lỗi tạm thời Chưa đóng (DON-BR-005) | Lỗi tạm thời trong danh sách | Chưa chọn lý do → "Chọn lý do." |
| DON-FR-037 | Lỗi tạm thời, cách xử lý | Ghi cách xử lý, người, giờ | Lỗi Đã đóng | — |
| DON-FR-038 | Món ở hàng chờ không có công thức | Đánh dấu món, báo quản trị | Thông báo cho quản trị | — |
| DON-FR-039 | Dòng món thiếu công thức, nguyên liệu, lượng | Kiểm nguyên liệu có trong danh mục, lượng > 0; gắn công thức tạm vào riêng dòng món | Dòng món có công thức tạm, dòng vào danh sách riêng của quản trị | Sai → "Số không hợp lệ." |

#### Nhóm DON-UC-003 — Trạng thái bàn, nhóm khách, ghép bàn

- Điều kiện trước: đã đăng nhập; máy quầy có ca Đang mở (CA-FR-010).
- Điều kiện sau: mỗi bàn đúng Trống hoặc Có khách; mỗi nhóm có các bàn, giờ vào, giờ ra, đơn của nhóm (DON-BR-010). Giờ vào, giờ ra chỉ hiện trong phần mềm của quán.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| DON-FR-040 | Đơn tại quán vừa ghi, các bàn đã chọn | Bàn đang Trống: tạo nhóm, giờ vào = giờ ghi đơn, đổi bàn sang Có khách (DON-BR-010) | Nhóm mới; bàn Có khách | Mất điện giữa chừng → không lưu nửa (NFR-A04) |
| DON-FR-041 | Bàn, nhóm được chọn, lệnh "khách về" | Ghi giờ ra, người, giờ thao tác; xét trạng thái bàn theo DON-FR-059 | Nhóm đã về; bàn trống thì báo "Bàn (số) đã trống. Đã ghi giờ ra." | Nhóm còn đơn chưa thu → DON-FR-069 |
| DON-FR-042 | 12 bàn, các nhóm còn ngồi | Thời gian ngồi = giờ hiện tại − giờ vào sớm nhất của nhóm còn ngồi (DON-BR-010) | Trạng thái, giờ vào, số phút, số nhóm mỗi bàn | — |
| DON-FR-056 | Bàn Có khách, lựa chọn gọi thêm hoặc nhóm mới | Gọi thêm: gắn đơn vào nhóm đã chọn; nhóm mới: tạo nhóm, giờ vào riêng | Đơn gắn đúng nhóm | Chưa chọn nhóm → không cho sang bước thu tiền (câu chữ: đề xuất) |
| DON-FR-057 | Các nhóm của một bàn | Lưu đơn, giờ vào, giờ ra theo từng nhóm | Mỗi nhóm có dữ liệu riêng | — |
| DON-FR-058 | Nhiều số bàn được chọn | Gắn một nhóm với mọi bàn đó; đổi các bàn sang Có khách; ghi đủ số bàn trên đơn và phiếu pha | Nhóm ghép bàn | — |
| DON-FR-059 | Nhóm vừa đánh dấu về | Với mỗi bàn của nhóm: còn nhóm chưa về thì giữ Có khách, không còn thì đổi Trống | Trạng thái bàn đúng | — |
| DON-FR-068 | Ô chọn bàn trên DON-SCR-001 | Đọc trạng thái bàn (DON-FR-042) | Bàn Có khách tô màu, ghi số phút | — |
| DON-FR-069 | Nhóm được đánh dấu về | Kiểm đơn Chờ thanh toán hoặc Chưa thu của nhóm | Không ghi giờ ra (chặn: đề xuất, câu 35 DOC-05) | Hiện "Bàn còn đơn chưa thu tiền. Thu tiền trước khi đánh dấu trống." |
| DON-FR-070 | Nhóm đã về, lý do | Không kiểm quyền (mọi nhân viên, DOC-05 câu 37); ghi dòng mở lại, người, giờ, lý do; giờ ra cũ giữ trong nhật ký | Nhóm còn ngồi; bàn Có khách | Chưa chọn lý do → "Chọn lý do." |

#### Nhóm DON-UC-007 — Tổng quan quán

- Điều kiện trước: đã đăng nhập.
- Điều kiện sau: màn chỉ xem, dữ liệu không đổi.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| DON-FR-060 | 12 bàn, nhóm và đơn còn ngồi | Cộng thành tiền các đơn chưa huỷ của các nhóm còn ngồi, tách phần chưa thu (DON-BR-010; câu 45 DOC-04) | Ô bàn: trạng thái, giờ vào, số phút, tiền | — |
| DON-FR-061 | Hàng chờ pha | Đếm đơn còn món Chờ pha và số món | Hai con số | — |
| DON-FR-062 | Đơn của ca đang mở | Lọc Chờ thanh toán, Chưa thu; cộng số còn phải thu | Số đơn, tổng tiền | Không có ca → xem DON-FR-063 |
| DON-FR-063 | Ca đang mở | Tính tiền mặt dự kiến như TT-FR-011 tới lúc xem (TT-BR-004) | Giờ mở, người chịu trách nhiệm, tiền mặt dự kiến | Chưa mở ca → "Chưa mở ca" |
| DON-FR-064 | Trạng thái "hết" (MENU-FR-015) | Lọc món, nguyên liệu đang hết | Danh sách | — |
| DON-FR-065 | Danh sách cần mua của KHO-FR-045 | Lấy mặt hàng đang cảnh báo sắp hết | Danh sách nguyên liệu sắp hết | Chưa có dữ liệu (đợt 1) → ô trống |
| DON-FR-066 | Thao tác mới trên máy quầy | Làm mới số liệu của màn; không có nút sửa | Số liệu mới nhất | — |
| DON-FR-067 | Bàn được bấm, hoặc nút Mở Chờ pha | Đọc nhóm, đơn của bàn; mở DON-SCR-001 với bàn chọn sẵn, hoặc DON-SCR-003 | Danh sách nhóm, đơn; màn tương ứng | — |

#### Nhóm TT-UC-001 — Ghi khoản chi

- Điều kiện trước: đã đăng nhập, ca Đang mở.
- Điều kiện sau: khoản chi ghi vào ca, chỉ ghi thêm; khoản vượt ngưỡng có người duyệt.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| TT-FR-001 | Số tiền, người nhận, mục đích, ghi chú | Bắt chọn mục đích theo danh sách | Khoản chi chờ kiểm | Chưa chọn mục đích → "Chọn lý do." |
| TT-FR-002 | Số tiền | So với tiền mặt phải có của ca (TT-FR-011) | Cho hoặc không cho lưu | Sai → "Số tiền không hợp lệ hoặc lớn hơn tiền trong quỹ." |
| TT-FR-003 | Số tiền, ngưỡng tự chi | So với ngưỡng (TT-BR-005) | Hiện ô duyệt khi vượt | Hiện "Cần người có quyền nhập tài khoản và mật khẩu để duyệt." |
| TT-FR-004 | Tài khoản, mật khẩu người duyệt, đồng ý hay không | Kiểm mật khẩu, quyền việc 17, không tự duyệt (trừ quản trị) | Khoản chi có người duyệt | Sai mật khẩu → "Sai tên tài khoản hoặc mật khẩu."; không có quyền → "Bạn không có quyền làm việc này."; chọn không đồng ý → "Khoản chi chưa được duyệt, không lưu."; nhân viên tự duyệt khoản của mình → "Không tự duyệt khoản chi của mình." |
| TT-FR-005 | Khoản chi đã qua kiểm | Ghi vào ca đang mở | Khoản chi trong ca | Mất điện giữa chừng → không lưu nửa khoản (NFR-A04) |
| TT-FR-006 | Khoản cũ, số điều chỉnh, lý do | Ghi dòng điều chỉnh trỏ về khoản cũ | Dòng điều chỉnh | Chưa chọn lý do → "Chọn lý do." |
| TT-FR-008 | Ngưỡng mới | Kiểm số nguyên ≥ 0, chỉ quản trị đổi | Ngưỡng mới, có nhật ký | Sai → "Giá trị phải là số không âm." |

#### Nhóm TT-UC-002 — Chốt ca

- Điều kiện trước: ca Đang mở; người chốt theo TT-FR-019.
- Điều kiện sau: ca Đã chốt, không nhận bản ghi mới; báo cáo ca lưu được xem lại; bảng số lượng (số đếm, chênh, lý do) lưu ở trạng thái chờ xác nhận.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| TT-FR-009 | Đơn của ca | Lọc đơn Chờ thanh toán, Chưa thu | Danh sách đơn chưa thu | Còn đơn → "Còn đơn chưa thu, chưa chốt được." |
| TT-FR-010 | Lỗi tạm thời của ca | Lọc lỗi Chưa đóng | Danh sách lỗi | Còn lỗi → "Còn lỗi tạm thời chưa đóng." |
| TT-FR-011 | Tiền đầu ca, thu, chi của ca | Tính theo TT-BR-004 | Tiền mặt phải có | — |
| TT-FR-012 | Khoản chuyển khoản đã xác nhận | Cộng theo tài khoản nhận | Tổng theo tài khoản | — |
| TT-FR-013 | Tiền đếm thực | Trừ tiền mặt phải có | Số lệch | Số sai → "Số không hợp lệ." |
| TT-FR-014 | Số lệch, lý do | Bắt lý do khi lệch khác 0 | Lý do lệch | Chưa chọn → "Lệch (số tiền). Chọn lý do." |
| TT-FR-015 | Khoản chuyển khoản, lý do | Đánh dấu cần kiểm | Khoản cần kiểm trong báo cáo ca | — |
| TT-FR-016 | Số liệu ca đã qua kiểm, bảng số lượng | Ghi ca Đã chốt kèm bảng số lượng | Ca Đã chốt | Mất điện giữa chừng → xem TT-FR-020 |
| TT-FR-017 | Bản ghi mới gắn ca đã chốt | Từ chối, hướng ghi vào ca đang mở | Không có bản ghi mới ở ca cũ | — |
| TT-FR-018 | Dữ liệu ca đã chốt | Lập báo cáo theo TT-BR-004, tổng giá niêm yết món tặng (DOC-05 câu 20), phần số lượng (KHO-BR-019); không có tiền vốn (CA-BR-010) | Báo cáo ca xem được trên TT-SCR-002 | — |
| TT-FR-019 | Người đăng nhập, ca | Kiểm người chịu trách nhiệm hoặc quyền việc 16 | Cho hoặc không cho chốt | "Bạn không có quyền làm việc này." |
| TT-FR-020 | Việc chốt bị ngắt | Không ghi số đếm; ca giữ Đang mở | Ca Đang mở | — |
| TT-FR-026 | Ca đang chốt, dòng món đã xong, dòng dùng nguyên liệu, tồn tính | Cộng bán ra theo món; cộng đã dùng, lấy còn lại theo hệ thống từng nguyên liệu (KHO-BR-019) | Bảng số lượng trên TT-SCR-002, không có tiền | — |
| TT-FR-027 | Số đếm, đơn vị | Quy đổi về đơn vị gốc; chênh = số đếm − còn lại; so mức theo KHO-BR-015 | Lượng chênh, dấu vượt mức | Sai → "Số không hợp lệ." |
| TT-FR-028 | Nguyên liệu có chênh, lý do | Kiểm lý do: vượt mức luôn bắt buộc; trong mức theo cài đặt loại "chênh số đếm khi chốt ca" | Cho hoặc không cho lưu số đếm của nguyên liệu đó | "Chọn lý do." |
| TT-FR-029 | Số đếm đã qua kiểm | Lưu cùng ca, trạng thái "chờ xác nhận"; không ghi dòng điều chỉnh; đếm số nguyên liệu chưa đếm | Số đếm chờ xác nhận; lời nhắc nguyên liệu chưa đếm | — (không chặn chốt ca; câu chữ lời nhắc: đề xuất) |
| TT-FR-030 | Hàng chờ pha của ca | Đếm món Chờ pha của ca khi mở bảng số lượng và khi bấm Chốt ca (DOC-04 câu 46c) | Còn món: khoá ô số đếm, không chốt ca; nút Mở Chờ pha | Còn món → "Còn (số) món đang chờ pha. Pha xong hoặc huỷ món trước khi đếm và chốt ca." |

#### Nhóm CA-UC-001 — Đăng nhập, mở ca

- Điều kiện trước: máy quầy bật, có tài khoản Hoạt động.
- Điều kiện sau: ca Đang mở với người chịu trách nhiệm, tiền đầu ca; màn hình bán hàng mở.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| CA-FR-001 | Tên tài khoản, mật khẩu | Viết hoa tên, so mật khẩu đã mã hoá (NFR-S01) | Đăng nhập thành công | xem CA-FR-002 … CA-FR-004; mật khẩu trống → nút xác nhận mờ, không hiện chữ, không tính là một lần sai |
| CA-FR-002 | Lần đăng nhập sai | Đếm lần sai liên tiếp | Từ chối | "Sai tên tài khoản hoặc mật khẩu." |
| CA-FR-003 | Lần sai thứ 5 | Khoá 15 phút | Tài khoản khoá tạm | "Sai 5 lần. Tài khoản bị khoá 15 phút." |
| CA-FR-004 | Tài khoản Đã khoá | Ghi nhật ký lần thử | Từ chối | "Tài khoản đã khoá, không đăng nhập được." |
| CA-FR-005 | Máy quầy | Kiểm ca Đang mở | Không mở ca mới | "Còn ca trước chưa chốt. Hãy chốt ca đó trước." |
| CA-FR-006 | Người chịu trách nhiệm, tiền đầu ca | Kiểm ít nhất 1 người, tiền nguyên ≥ 0 | Dữ liệu mở ca | Tiền sai → "Giá trị phải là số không âm."; không có người chịu trách nhiệm → nút Mở ca mờ, không hiện chữ |
| CA-FR-007 | Tiền đầu ca, tiền đếm ca trước | So hai số | Bắt lý do khi khác | Chưa chọn → "Chọn lý do." |
| CA-FR-008 | Dữ liệu mở ca đã qua kiểm | Ghi ca Đang mở | Ca mở, vào DON-SCR-001 | — |
| CA-FR-009 | Mật khẩu cũ, mới, nhập lại | Kiểm mật khẩu cũ, độ dài, khớp | Mật khẩu mới | Sai cũ → "Mật khẩu cũ không đúng."; mật khẩu mới sai độ dài hoặc nhập lại không khớp → "Mật khẩu 6–50 ký tự và hai lần phải khớp." (mật khẩu mới được trùng mật khẩu cũ) |
| CA-FR-010 | Lệnh ghi đơn, thu, chi | Kiểm ca Đang mở | Cho hoặc chặn | "Chưa mở ca. Hãy mở ca trước khi bán." |

#### Nhóm CA-UC-003 — Quản lý tài khoản

- Điều kiện trước: người đăng nhập có vai trò Quản trị (CA-BR-007).
- Điều kiện sau: tài khoản đúng trạng thái mới; luôn còn ít nhất một Quản trị Hoạt động.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| CA-FR-014 | Tên tài khoản, tên hiển thị, vai trò | Viết hoa; kiểm 4–20 ký tự, không dấu, không trùng | Tên hợp lệ | Sai → ô tô đỏ, nêu luật tên (CA-BR-008) |
| CA-FR-015 | Mật khẩu, nhập lại | Kiểm 6–50 ký tự, khớp | Mật khẩu hợp lệ | Sai → ô tô đỏ, nêu luật mật khẩu |
| CA-FR-016 | Tài khoản đã qua kiểm | Lưu Hoạt động, không quyền | Tài khoản mới | — |
| CA-FR-017 | Lệnh khoá | Đổi Đã khoá, quyền hết hiệu lực | Tài khoản Đã khoá | — |
| CA-FR-018 | Lệnh khoá Quản trị | Đếm Quản trị Hoạt động | Từ chối khi còn 1 | "Phải còn ít nhất một Quản trị." |
| CA-FR-019 | Mật khẩu mới | Kiểm theo CA-FR-015, lưu | Mật khẩu đặt lại | — |
| CA-FR-020 | Lệnh mở khoá | Xoá khoá tạm | Đăng nhập lại được | — |

#### Nhóm CA-UC-004 — Xem lịch sử thao tác

- Điều kiện trước: người đăng nhập có quyền xem lịch sử (CA-BR-003 việc 15).
- Điều kiện sau: không đổi dữ liệu.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| CA-FR-021 | Mã đơn, mã dòng kho hoặc ca | Tìm bản ghi | Bản ghi tìm được | Không có → "Không có bản ghi." |
| CA-FR-022 | Bản ghi | Đọc nhật ký theo thời gian | Dòng thời gian trên CA-SCR-004 | — |
| CA-FR-023 | Người, khoảng ngày | Lọc nhật ký | Danh sách đã lọc | Không có → "Không có bản ghi." |
| CA-FR-024 | Mọi thao tác thay đổi dữ liệu | Ghi nhật ký chỉ ghi thêm (NFR-S03) | Dòng nhật ký | Không ghi được nhật ký → không lưu thao tác (NFR-A04) |

#### Nhóm CA-UC-005 — Danh sách lý do

- Điều kiện trước: người đăng nhập có quyền cấu hình danh sách lý do (CA-BR-003 việc 10).
- Điều kiện sau: danh sách mới áp cho thao tác sau giờ lưu; có nhật ký trước và sau.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| CA-FR-025 | Loại thao tác | Đọc danh sách lý do, cài đặt bắt buộc | Danh sách trên CA-SCR-005 | — |
| CA-FR-026 | Lý do thêm, sửa, ngừng; bật tắt bắt buộc | Ghi thay đổi chờ lưu | Danh sách đã đổi | — |
| CA-FR-027 | Tên lý do | Kiểm trống, trùng trong loại | Cho hoặc không cho lưu | "Tên lý do trống hoặc đã có." |
| CA-FR-028 | Lệnh tắt bắt buộc | Kiểm loại luôn bắt buộc | Từ chối | "Loại này luôn bắt buộc lý do." |
| CA-FR-029 | Thay đổi đã qua kiểm | Lưu, ghi trước và sau | Danh sách mới | — |
| CA-FR-030 | Thao tác cần lý do | Kiểm cài đặt bắt buộc; "Khác" bắt ghi chú | Thao tác có lý do | "Chọn lý do." |

#### Nhóm CA-UC-006 — Cấp quyền

- Điều kiện trước: người đăng nhập có vai trò Quản trị.
- Điều kiện sau: quyền của nhân viên đúng như lần lưu; có nhật ký cấp, thu hồi.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| CA-FR-031 | Nhân viên | Đọc 17 quyền (việc 14 "xem tiền vốn") và trạng thái | Danh sách trên CA-SCR-003 | — |
| CA-FR-032 | Quyền cấp, thu hồi | Lưu từng dòng cấp, thu hồi | Quyền mới có hiệu lực | — |
| CA-FR-033 | Thao tác thuộc 17 việc | Kiểm vai trò, quyền đang cấp | Cho hoặc từ chối, ghi nhật ký | "Bạn không có quyền làm việc này." |
| CA-FR-034 | Thao tác thuộc 6 việc riêng quản trị | Kiểm vai trò Quản trị | Cho hoặc từ chối, ghi nhật ký | Cấp, thu hồi quyền → "Chỉ Quản trị được cấp quyền."; các việc riêng quản trị còn lại (tạo, khoá tài khoản, đặt lại mật khẩu, đổi vai trò; xoá dữ liệu khách; đánh dấu "đã xem"; khai tài khoản nhận chuyển khoản; sửa mẫu phiếu in) → "Chỉ Quản trị làm được việc này." |
| CA-FR-036 | Màn hình, báo cáo, danh sách có tiền vốn; người đăng nhập | Kiểm vai trò Quản trị hoặc việc 14 đang hiệu lực (CA-BR-010) | Hiện hoặc ẩn ô, cột, tổng có tiền vốn; lượng vẫn hiện | — (ẩn, không báo lỗi) |

#### Nhóm KHO-UC-001 — Nhập hàng

- Điều kiện trước: người đăng nhập có quyền nhập hàng (CA-BR-003 việc 8); mặt hàng có trong danh mục.
- Điều kiện sau: mỗi dòng nhập là một lô; tồn tính tăng đúng lượng gốc.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| KHO-FR-001 | Ngày, nơi mua, các dòng | Nhận dòng theo đơn vị mua | Phiếu nhập chờ kiểm | — |
| KHO-FR-002 | Số lượng, tiền | Kiểm > 0 | Cho hoặc không cho lưu | "Số lượng và tiền phải lớn hơn 0." |
| KHO-FR-003 | Số lượng mua, hệ số, khối lượng cân | Quy đổi theo KHO-BR-004, KHO-BR-005 | Lượng gốc | — |
| KHO-FR-004 | Đơn vị mua | Tìm hệ số | Từ chối khi chưa có | "Chưa khai quy đổi cho đơn vị này." |
| KHO-FR-005 | Mặt hàng, đơn vị, hệ số | Kiểm hệ số > 0, kiểm quyền | Hệ số mới | Sai → "Số không hợp lệ." |
| KHO-FR-006 | Các dòng đã quy đổi | Tính đơn giá theo đơn vị gốc = tổng tiền / lượng gốc | Bảng xem trước: lượng quy đổi; đơn giá chỉ cho người có việc 14 (CA-FR-036) | — |
| KHO-FR-007 | Phiếu đã xác nhận | Ghi lô, chỉ ghi thêm | Lô mới, tồn tăng | Mất điện giữa chừng → không lưu nửa phiếu (NFR-A04) |
| KHO-FR-008 | Phiếu nhập, khoản chi | Gắn hai bản ghi | Phiếu có khoản chi đi kèm | — |
| KHO-FR-010 | Dòng gốc, lượng chênh hoặc tiền chênh, lý do | Ghi dòng điều chỉnh (loại luôn bắt buộc lý do) | Dòng điều chỉnh | Chưa chọn lý do → nút ghi dòng điều chỉnh mờ, không hiện chữ |
| KHO-FR-057 | Phiếu nhập cũ; tổng tiền mới của dòng, lý do | Hiện mặt hàng, số lượng, đơn vị mua, tổng tiền, hàng đã dùng hay chưa; kiểm lô chưa được dùng; sửa tổng tiền qua KHO-FR-010; tính lại giá lô | Phiếu xem lại; dòng điều chỉnh tiền; giá lô mới | Không có quyền việc 8 → "Bạn không có quyền làm việc này."; lô đã dùng → khoá nút, "Hàng của dòng này đã được dùng, không sửa được tổng tiền." |

#### Nhóm trừ kho khi pha xong (DON-UC-002 bước 6)

- Điều kiện trước: món được đánh dấu xong (DON-FR-030).
- Điều kiện sau: tồn tính giảm đúng lượng công thức thực.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| KHO-FR-011 | Công thức thực, số lượng | Tính lượng từng nguyên liệu (KHO-BR-006) | Dòng dùng nguyên liệu | — |
| KHO-FR-012 | Loại kiểm soát nguyên liệu | Bỏ nguyên liệu tự kiểm soát, lượng 0 | Không có dòng cho các nguyên liệu đó | — |
| KHO-FR-013 | Dòng theo số trái, lô đang dùng | Đổi trái ra g theo khối lượng bình quân | Lượng g để trừ | Không có lô đếm trái → báo quản trị, ghi dòng chờ xem |

#### Nhóm KHO-UC-003 — Ghi hao hụt, dùng ngoài công thức

- Điều kiện trước: đã đăng nhập, ca Đang mở.
- Điều kiện sau: có dòng trừ kho chỉ ghi thêm; dòng ở danh sách riêng của quản trị.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| KHO-FR-014 | Nguyên liệu hoặc món, lượng, đơn, lý do | Kiểm lượng > 0, loại kiểm soát | Dòng chờ lưu | Sai → "Số không hợp lệ." |
| KHO-FR-015 | Dòng chờ lưu | Tính lượng, giá trị theo lô đang dùng | Lượng; giá trị chỉ cho người có việc 14 (CA-FR-036) | — |
| KHO-FR-016 | Dòng đã qua kiểm | Ghi dòng trừ kho | Tồn tính giảm | — |
| KHO-FR-017 | Dòng ngoài công thức, tặng, làm lại | Thêm vào danh sách riêng | Dòng chờ quản trị xem | — |

#### Nhóm KHO-UC-004 — Đối soát kho

- Điều kiện trước: người đăng nhập có quyền đối soát (CA-BR-003 việc 9); không còn món Chờ pha.
- Điều kiện sau: tồn tính bằng tồn đếm; có biên bản đối soát.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| KHO-FR-018 | Hàng chờ pha | Kiểm còn món Chờ pha | Từ chối bắt đầu | "Còn món chờ pha, tồn tính chưa đủ." |
| KHO-FR-019 | Cấu hình mặt hàng, tần suất | Lập danh sách đếm | Danh sách trên KHO-SCR-003 | — |
| KHO-FR-020 | Số đếm | Quy đổi, tính chênh lệch | Chênh lệch từng mặt hàng | Sai → "Số không hợp lệ." |
| KHO-FR-021 | Chênh lệch, mức cho phép | Tính mức theo KHO-BR-015, so | Dấu vượt mức | — |
| KHO-FR-022 | Mặt hàng vượt mức, lý do | Kiểm đủ lý do | Cho hoặc chặn xác nhận | "Còn mặt hàng vượt mức chưa có lý do." |
| KHO-FR-023 | Đối soát đã xác nhận | Ghi dòng điều chỉnh từng mặt hàng | Tồn tính = tồn đếm | Mất điện giữa chừng → không lưu nửa đối soát (NFR-A04) |
| KHO-FR-024 | Đối soát đã xác nhận | Lưu biên bản | Biên bản xem lại được | — |
| KHO-FR-054 | Số đếm khi chốt ca chờ xác nhận | Lấy số đếm mới nhất của từng nguyên liệu | Danh sách trên KHO-SCR-003 (ca, giờ đếm, người, chênh, lý do) | — |
| KHO-FR-055 | Lệnh xác nhận, số đếm của ca | Tính chênh theo tồn tính tại giờ đếm; ghi dòng điều chỉnh (KHO-BR-011); số đếm cũ hơn → "không dùng" | Tồn tính điều chỉnh | Mất điện giữa chừng → không lưu nửa (NFR-A04) |
| KHO-FR-056 | Chênh lệch, lô đang dùng, người đăng nhập | Lượng chênh × đơn giá theo đơn vị gốc của lô đang dùng tại giờ đếm; kiểm việc 14 (CA-FR-036) | Chênh quy ra tiền hoặc ẩn | — |

#### Nhóm KHO-UC-008 — Mức cho phép

- Điều kiện trước: người đăng nhập có quyền đặt kiểu kiểm soát và mức (CA-BR-003 việc 7).
- Điều kiện sau: mức mới áp cho lần đối soát sau; có nhật ký.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| KHO-FR-027 | Nhóm hoặc nguyên liệu | Đọc mức đang dùng | Mức trên KHO-SCR-004 | — |
| KHO-FR-028 | Kiểu, giá trị | Kiểm số ≥ 0, 1 chữ số thập phân | Cho hoặc không cho lưu | "Giá trị phải là số không âm." |
| KHO-FR-029 | Mức đã qua kiểm | Lưu, ghi trước và sau | Mức mới | — |
| KHO-FR-030 | Nguyên liệu, mức riêng | Lưu mức riêng | Mức riêng thay mức nhóm | — |
| KHO-FR-031 | Nguyên liệu, đơn vị báo, số còn đầu kỳ | Đổi loại kiểm soát, ghi đầu kỳ | Nguyên liệu tự kiểm soát | Số sai → "Số không hợp lệ." |

#### Nhóm KHO-UC-009 — Báo cuối ngày nguyên liệu tự kiểm soát

- Điều kiện trước: đã đăng nhập; có nguyên liệu loại tự kiểm soát.
- Điều kiện sau: tồn tính của nguyên liệu bằng số còn được báo; có dòng dùng và dòng điều chỉnh khi chênh.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| KHO-FR-032 | Danh sách nguyên liệu, lần báo trước | Lọc nguyên liệu chưa báo kể từ lần báo trước | Danh sách trên KHO-SCR-005 | — |
| KHO-FR-033 | Số còn, đã hết, đã dùng | Kiểm theo KHO-BR-017 | Cho hoặc không cho lưu | "Số không hợp lệ." |
| KHO-FR-034 | Đầu kỳ, nhập, số còn, số báo | Tính theo KHO-BR-018 | Chênh lệch | Chênh khác 0 → "Chênh (số) so với đầu kỳ + nhập − còn." |
| KHO-FR-035 | Số còn, đầu kỳ + nhập | So hai số | Cảnh báo, vẫn cho lưu kèm ghi chú | Hiện cảnh báo kiểm lại phiếu nhập (câu chữ: đề xuất) |
| KHO-FR-036 | Lần báo đã qua kiểm | Ghi dòng dùng, dòng điều chỉnh | Tồn = số còn | Mất điện giữa chừng → không lưu nửa lần báo (NFR-A04) |
| KHO-FR-039 | Lệnh chốt ca | Kiểm nguyên liệu chưa báo kể từ lần báo trước | Nhắc, vẫn cho chốt ca | Câu chữ nhắc: đề xuất |

#### Nhóm DON-UC-006 — Mẫu phiếu, in hoá đơn và phiếu pha (cùng DON-UC-001 AF-9, DON-UC-002 AF-6)

- Điều kiện trước: đã đăng nhập; máy quầy nối được máy in khổ 80 mm (C-007, DON-BR-009; loại máy chọn ở DEV-01).
- Điều kiện sau: phiếu in đúng mẫu đang dùng; sửa mẫu có nhật ký.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| DON-FR-051 | Đơn đã trả, mẫu hoá đơn | Điền dữ liệu đơn vào mẫu, gửi máy in | Phiếu hoá đơn | Máy in không trả lời → báo không in được, đơn vẫn lưu (câu chữ: đề xuất) |
| DON-FR-052 | Món ở hàng chờ, mẫu phiếu pha | Điền dữ liệu món vào mẫu, gửi máy in | Phiếu pha | Máy in không trả lời → báo không in được, món vẫn ở hàng chờ (câu chữ: đề xuất) |
| DON-FR-053 | Lần cài đầu | Tạo 2 mẫu với nội dung mặc định | Mẫu hoá đơn, mẫu phiếu pha | — |
| DON-FR-054 | Dòng chữ cố định của mẫu | Kiểm quyền Quản trị (CA-FR-034); lưu, ghi trước và sau | Mẫu mới, bản xem trước | Không phải Quản trị → "Chỉ Quản trị làm được việc này." (CA-FR-034); mất điện giữa chừng → không lưu nửa mẫu (NFR-A04) |

#### Nhóm TT-UC-004 — Xem báo cáo ngày

- Điều kiện trước: đã đăng nhập; phần ngoài số lượng đã bán và doanh thu cần quyền xem mọi báo cáo ca (CA-BR-003 việc 16; CR-026 câu E).
- Điều kiện sau: không đổi dữ liệu.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| TT-FR-025 | Ngày được chọn | Lấy các ca đã chốt mở trong ngày, cộng số liệu báo cáo ca (TT-FR-018) | Báo cáo ngày (người không có việc 16: chỉ số lượng đã bán và doanh thu; ẩn số đơn, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, chuyển khoản cần kiểm; hiện "Bạn chỉ xem số lượng đã bán và doanh thu. Khoản chi, lệch quỹ, chuyển khoản cần kiểm cần quyền xem báo cáo mọi ca (việc 16).") | Ngày không có ca → ghi "không có ca"; còn ca Đang mở → báo cáo ghi ca đó chưa chốt, không cộng (TT-BR-006) |

#### Nhóm TT-UC-005 — Khai báo tài khoản nhận chuyển khoản

- Điều kiện trước: đã đăng nhập với vai trò Quản trị (CA-BR-007).
- Điều kiện sau: danh sách tài khoản nhận (tối đa 3) lưu kèm người, giờ, trước và sau; dùng cho mã VietQR từ giờ lưu.

| FR | Đầu vào | Xử lý | Đầu ra | Xử lý lỗi |
|---|---|---|---|---|
| TT-FR-021 | Ngân hàng, số tài khoản, tên chủ | Quản trị khai; kiểm không trùng, tối đa 3 tài khoản | Danh sách tài khoản nhận | Trống, trùng hoặc đã đủ 3 tài khoản → không lưu (câu chữ: đề xuất) |

### 3.4 FR phụ thuộc CR chưa duyệt

CR-013 … CR-025 đã được chủ quán duyệt (CR-013 … CR-023 ngày 2026-12-07 "Duyệt tất cả"; CR-024, CR-025 ngày 2026-12-07 "duyệt cr24 và cr25")
và đã áp vào DOC-03 1.7, DOC-04 0.8, DOC-05 0.8; FR liên quan đã đổi nguồn sang UC, BRD, BR thật (màn hình mới chưa vẽ lại ở DOC-19).
CR-026 được chủ quán duyệt ngày 2026-12-07 ("Duyệt, áp luôn") và đã áp vào DOC-03 1.8, DOC-04 0.9, DOC-05 0.10, DOC-06 0.7; DOC-19 đã vẽ lại ở 0.11.
Hiện không còn FR nào phụ thuộc CR chưa duyệt.

| FR | Phụ thuộc | Phần chờ đổi ở tài liệu đầu vào |
|---|---|---|
| — | — | Không còn |

## 4. Giao diện bên ngoài ▸ full

Viết gọn ở chế độ mvp.

### 4.1 Giao diện người dùng — xem DOC-19

20 màn hình đã chốt ở DOC-19 phiên bản 0.7 (CA-SCR-001 … CA-SCR-006, DON-SCR-001 … DON-SCR-004, KHO-SCR-001 … KHO-SCR-005,
MENU-SCR-001 … MENU-SCR-003, TT-SCR-001 … TT-SCR-002). Cỡ màn hình: NFR-U01.

### 4.2 Giao diện phần cứng

Máy quầy chưa chọn (C-007). Đợt 1 cần máy in để in hoá đơn và phiếu pha (DOC-06 câu 7; DON-FR-051, DON-FR-052); khổ giấy 80 mm (câu 15 mục 7, DON-BR-009, C-007); loại máy in chọn ở DEV-01. Không bắt buộc máy quét hay ngăn kéo tiền. Cân điện tử để đếm theo g khi đối soát có thể bổ sung sau, chưa báo giá (C-001; CR-026 câu F); không nối với phần mềm, nhân viên nhập số cân bằng tay.

### 4.3 Giao diện phần mềm — xem DOC-10, DOC-12

- Mã VietQR: theo chuẩn VietQR của ngân hàng (đợt 1, TT-FR-021, DON-FR-009).
- Dịch vụ báo biến động số dư (ACT-004): đợt 3, chưa chọn nhà cung cấp (TT-FR-022 … TT-FR-024).

### 4.4 Giao diện truyền thông

Internet chỉ cần cho đồng bộ (DON-FR-016), QR bàn (đợt 3) và dịch vụ báo số dư (đợt 3); bán tại quầy không cần internet (NFR-A01).

## 5. Yêu cầu phi chức năng (tóm tắt)

Chế độ mvp: đăng ký ở đây, không có DOC-13. Con số đã được chủ quán đồng ý ở câu 8 mục 7 (2026-12-05), trừ NFR-SC01 viết lại theo trả lời.

| ID       | Nhóm           | Yêu cầu (có con số)                                                                                                                                                                                                                    | Áp dụng cho (FR / module) | Chi tiết | Duyệt |
| -------- | -------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------- | -------- | ----- |
| NFR-P01  | Hiệu năng      | Từ lúc bấm "Xác nhận đã thu" tới lúc hiện mã đơn ≤ 2 giây trên máy quầy, khi dữ liệu có 1 năm đơn (khoảng 11.000 đơn theo A-001)                                                                                                       | DON-FR-006, DON-FR-007    | tại đây  | ok    |
| NFR-P02  | Hiệu năng      | Tìm lịch sử thao tác và lập báo cáo ca ≤ 5 giây với 1 năm dữ liệu                                                                                                                                                                      | CA-FR-021, TT-FR-018      | tại đây  | ok    |
| NFR-A01  | Sẵn sàng       | Mọi FR của đợt 1 và đợt 2 làm được khi máy quầy không có internet, trừ đồng bộ (C-002)                                                                                                                                                 | DON, TT, CA, KHO, MENU    | tại đây  | ok    |
| NFR-A02  | Sẵn sàng (RTO) | Máy quầy hỏng thì bán lại được trên máy khác trong ≤ 4 giờ                                                                                                                                                                             | Mọi module                | tại đây  | ok    |
| NFR-A03  | Sẵn sàng (RPO) | Mất tối đa dữ liệu của 1 ngày; tự sao lưu mỗi ngày 1 lần ra nơi khác máy quầy                                                                                                                                                          | Mọi module                | tại đây  | ok    |
| NFR-A04  | Toàn vẹn       | Mất điện hoặc tắt máy giữa một thao tác lưu thì thao tác đó hoặc lưu đủ, hoặc không lưu gì; 0 bản ghi lưu dở                                                                                                                           | Mọi FR có lưu dữ liệu     | tại đây  | ok    |
| NFR-S01  | Bảo mật        | Mật khẩu không lưu ở dạng đọc được; luật tên và mật khẩu theo CA-BR-008                                                                                                                                                                | CA-FR-001, CA-FR-015      | tại đây  | ok    |
| NFR-S02  | Bảo mật        | 100% thao tác thuộc 17 việc của quản trị và 6 việc riêng quản trị được hệ thống kiểm quyền trước khi làm                                                                                                                               | CA-FR-033, CA-FR-034      | tại đây  | ok    |
| NFR-S03  | Bảo mật        | Đơn, dòng kho, khoản chi, ca đã chốt và nhật ký không sửa, không xoá được kể cả qua công cụ của phần mềm; chỉ ghi thêm dòng điều chỉnh (phạm vi: câu 14 mục 7)                                                                | DON, TT, KHO, CA-FR-024   | tại đây  | ok    |
| NFR-U01  | Khả dụng       | Mọi màn hình dùng được ở bề rộng 320 px đến 1920 px, không phải cuộn ngang; mốc đổi bố cục 820 px và 600 px theo DOC-19 (C-008)                                                                                                        | Mọi màn hình              | DOC-19   | ok    |
| NFR-U02  | Khả dụng       | Đơn 1 món mang đi trả tiền mặt xong trong ≤ 6 lần chạm từ màn hình bán hàng (C-003)                                                                                                                                                    | DON-FR-001 … DON-FR-008   | tại đây  | ok    |
| NFR-U03  | Khả dụng       | Toàn bộ chữ trên màn hình bằng tiếng Việt; tiền là số nguyên đồng; lượng và % lấy 1 chữ số thập phân                                                                                                                                   | Mọi module                | tại đây  | ok    |
| NFR-M01  | Bảo trì        | Đổi danh sách lý do, quyền, ngưỡng, mức cho phép, cấu hình điểm không cần sửa mã nguồn                                                                                                                                                 | CA, TT, KHO, KH           | tại đây  | ok    |
| NFR-M02  | Bảo trì        | Một người (chủ quán) tự cài, cập nhật, sao lưu và khôi phục theo hướng dẫn viết sẵn (C-006)                                                                                                                                            | Mọi module                | tại đây  | ok    |
| NFR-SC01 | Mở rộng        | Đợt 1 chạy trên 1 máy quầy. Thêm máy quầy thứ 2 trở đi chỉ cần cài và khai báo máy, không sửa mã nguồn, không đổi dữ liệu đã có (mã đơn có phần phân biệt máy, DON-BR-003); phần mềm không đặt giới hạn số đơn mỗi ngày (DOC-06 câu 8) | DON, TT, CA               | tại đây  | ok    |
| NFR-C01  | Tuân thủ       | Dữ liệu khách theo KH-BR-001, KH-BR-004 và luật bảo vệ dữ liệu cá nhân (C-004)                                                                                                                                                         | KH                        | tại đây  | ok    |

## 6. Ma trận truy vết ▸ full

Ma trận do script sinh: `tai-lieu/ma-tran-truy-vet.md` (`node thong-ke/truy-vet.js`). Không chép tay vào đây.

## 7. Câu hỏi mở

Chỉ câu mới; câu đã trả lời ở DOC-03, DOC-04, DOC-05 không hỏi lại.

| #   | Câu hỏi                                                                                                                                                                                                                                                                                                                                                        | Liên quan tới (FR / UC)                               | Hỏi ai (SH) | Hạn          | Trả lời                                                                                                                                                                                                                                                                                                                                                             | Duyệt |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- | ----------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----- |
| 1   | Ai được báo hết món? DOC-05 câu 29 và DOC-04 câu 37 nói mọi nhân viên, không cần quyền; nhưng CA-BR-003 việc 4, MENU-BR-007, MENU-UC-005 và DOC-19 MENU-SCR-003 ghi "người có quyền". Đề xuất: theo câu trả lời (mọi nhân viên báo hết, chỉ người có quyền mở bán lại), sửa các tài liệu kia qua CR                                                            | MENU-FR-015, MENU-FR-018, MENU-UC-005                 | SH chủ quán | trước DEV-01 | "mọi người có quyền". Cách hiểu: mọi nhân viên đang đăng nhập đều báo hết và mở bán lại được, không cần cấp quyền (câu trả lời ngắn, cần chủ quán xác nhận cả phần mở bán lại). Sửa sau (chat 2026-12-05): mở bán lại phải được chủ quán cấp quyền (CR-013). Chủ quán duyệt 2026-12-07 ("Duyệt tất cả"): mọi người báo hết, mở bán lại cần cấp quyền (CR-013 đã áp) | ok    |
| 2   | Chưa báo cuối ngày khi chốt ca cuối ngày: chặn hay chỉ nhắc? DOC-05 câu 30 nói nhân viên thì chặn; DOC-04 câu 39 và KHO-BR-017 nói chỉ nhắc. "Cuối ngày" biết bằng cách nào? Đề xuất: nhân viên bị chặn, quản trị chỉ nhắc; ca chốt sau 20 giờ là ca cuối ngày; sửa KHO-BR-017 qua CR                                                                          | KHO-FR-039, KHO-FR-026, KHO-UC-009                    | SH chủ quán | trước đợt 2  | "nhắc", không ép theo ngày cố định vì có ngày quán nghỉ. Chỉ nhắc, không chặn ai; lần báo sau tính từ lần báo trước                                                                                                                                                                                                                                                 | ok    |
| 3   | Lý do làm lại ly có luôn bắt buộc không? DOC-05 câu 26 nói luôn bắt buộc, nhưng CA-BR-005 không có "làm lại" trong 4 loại luôn bắt buộc. Đề xuất: thêm "làm lại" vào loại luôn bắt buộc qua CR                                                                                                                                                                 | CA-FR-028, DON-FR-033                                 | SH chủ quán | trước DEV-01 | "có, chọn từ lý do sẵn": làm lại luôn bắt buộc chọn lý do từ danh sách                                                                                                                                                                                                                                                                                              | ok    |
| 4   | Món lỡ vào đơn mà thiếu công thức: DOC-05 câu 12 cho nhân viên tạo món tạm và chọn nguyên liệu, trái với MENU-BR-002 và DON-UC-002 EF-3 còn TBD. Đề xuất: chỉ cho ghi công thức tạm cho riêng dòng món đó (DON-FR-039), không tạo món mới trong menu; làm CR để sửa MENU-BR-002                                                                                | DON-FR-039, DON-UC-002                                | SH chủ quán | trước DEV-01 | "ghi tạm": ghi công thức tạm cho riêng dòng món (DON-FR-039)                                                                                                                                                                                                                                                                                                        | ok    |
| 5   | Báo cáo ngày: DOC-05 câu 8 đã trả lời "có" (thêm BRD qua CR) nhưng chưa có CR và BRD nên tài liệu này chưa viết FR. Đề xuất: báo cáo ngày gộp các báo cáo ca trong ngày (doanh thu, chi, lệch, món tặng); mở một CR mới                                                                                                                                        | TT-FR-018                                             | SH chủ quán | trước DEV-01 | "gộp các báo cáo ca trong ngày" (TT-FR-025)                                                                                                                                                                                                                                                                                                                         | ok    |
| 6   | Quán nhận chuyển khoản vào mấy tài khoản, ai khai? Chưa tài liệu nào ghi chỗ khai tài khoản nhận. Đề xuất: quản trị khai ở cài đặt (TT-FR-021), tối đa 3 tài khoản                                                                                                                                                                                             | TT-FR-021, DON-FR-009                                 | SH chủ quán | trước DEV-01 | "quản trị khai tối đa 3" (TT-FR-021)                                                                                                                                                                                                                                                                                                                                | ok    |
| 7   | Có cần in hoá đơn hoặc phiếu pha không? Đề xuất: đợt 1 không in, xem trên màn hình; xét lại khi chọn máy ở DEV-01                                                                                                                                                                                                                                              | DON-FR-007, DON-FR-027                                | SH chủ quán | DEV-01       | "có in": in hoá đơn và phiếu pha theo mẫu có sẵn; chủ quán đổi được nội dung mặc định trên phiếu (DON-FR-051 … DON-FR-055)                                                                                                                                                                                                                                          | ok    |
| 8   | Chốt các con số đề xuất ở mục 5: 2 giây, 5 giây, 4 giờ, 1 ngày dữ liệu, 6 lần chạm, 100 đơn mỗi ngày, 3 máy quầy. Đề xuất: giữ như mục 5                                                                                                                                                                                                                       | NFR-P01, NFR-P02, NFR-A02, NFR-A03, NFR-U02, NFR-SC01 | SH chủ quán | trước DEV-01 | Đồng ý các con số, trừ 100 đơn mỗi ngày: yêu cầu mở rộng được; tạm thời 1 máy quầy, mở rộng được (NFR-SC01 viết lại)                                                                                                                                                                                                                                                | ok    |
| 9   | Bàn có khách bao lâu không có đơn mới thì nhắc nhân viên? Đề xuất: 120 phút, quản trị đổi được                                                                                                                                                                                                                                                                 | DON-UC-003                                            | SH chủ quán | trước đợt 1  | "không nhắc": yêu cầu nhắc bàn ngồi lâu đã huỷ (CR-020)                                                                                                                                                                                                                                                                                                             | ok    |
| 10  | Lượng gợi ý mua trong danh sách cần mua tính thế nào? Đề xuất: mức tối thiểu × 2 trừ tồn tính                                                                                                                                                                                                                                                                  | KHO-FR-045                                            | SH chủ quán | trước đợt 2  | Gợi ý các món sắp hết nguyên liệu (KHO-FR-052), hoặc nhập số ly dự kiến của từng món rồi nhân lượng công thức để ra số cần mua (KHO-FR-053)                                                                                                                                                                                                                         | ok    |
| 11  | Topping là gì để biết nguyên liệu nào được thay (DOC-05 câu 24)? Đề xuất: thêm dấu "topping" cho nguyên liệu khi khai báo (MENU-FR-012)                                                                                                                                                                                                                        | DON-FR-023, MENU-FR-012                               | SH chủ quán | trước DEV-01 | "đánh dấu khi khai" (MENU-FR-012)                                                                                                                                                                                                                                                                                                                                   | ok    |
| 12  | Hạn điểm tính từ ngày nào, phần thưởng mặc định là gì (DOC-05 câu 9 còn mở phần này)? Đề xuất: tính từ ngày tích điểm gần nhất; phần thưởng mặc định 1 ly cà phê đen                                                                                                                                                                                           | KH-FR-007, KH-FR-008                                  | SH chủ quán | trước đợt 3  | "hạn 3 tháng theo lần gần nhất; thưởng tùy món được tự chọn". Hạn điểm đã rõ. Phần thưởng: quản trị lập danh sách món được đổi, khách tự chọn 1 món trong danh sách lúc đổi (chủ quán duyệt 2026-12-07, "Duyệt tất cả"; CR-023 đã áp)                                                                                                                               | ok    |
| 13  | Tiền nguyên liệu tự kiểm soát (DOC-05 câu 33): hiểu là cộng giá lô của lượng đã dùng theo báo cuối ngày, hiện riêng, không chia vào giá vốn từng món. Đúng không?                                                                                                                                                                                              | MENU-FR-021                                           | SH chủ quán | trước đợt 2  | "hiện riêng" (MENU-FR-021)                                                                                                                                                                                                                                                                                                                                          | ok    |
| 14  | NFR-S03: đơn, dòng kho, khoản chi, ca đã chốt, nhật ký không ai sửa hay xoá được, kể cả quản trị; sai thì ghi dòng điều chỉnh. Phạm vi này đúng ý chủ quán không? Đề xuất: đúng, áp cho mọi vai trò                                                                                                                                                            | NFR-S03                                               | SH chủ quán | trước DEV-01 | đúng, áp cho mọi vai trò                                                                                                                                                                                                                                                                                                                                            | ok    |
| 15  | Mẫu phiếu: nội dung mặc định, khổ giấy, in tự động hay bấm, có in lại không? Đề xuất: hoá đơn gồm tên quán, địa chỉ, số điện thoại, mã đơn, giờ, bàn, từng món (số lượng, thành tiền), tổng, cách trả, tiền thối, lời cảm ơn; phiếu pha gồm mã đơn, bàn hoặc mang đi, món, lựa chọn, ghi chú; khổ 80 mm; chỉ in khi bấm In; cho in lại hoá đơn có chữ "In lại" | DON-FR-051, DON-FR-052, DON-FR-053, DON-FR-055        | SH chủ quán | trước DEV-01 | hoá đơn gồm tên quán, địa chỉ, số điện thoại, mã đơn, giờ, bàn, từng món (số lượng, thành tiền), tổng, cách trả, tiền thối, lời cảm ơn; phiếu pha gồm mã đơn, bàn hoặc mang đi, món, lựa chọn, ghi chú; khổ 80 mm; chỉ in khi bấm In; cho in lại hoá đơn có chữ "In lại"                                                                                            | ok    |
| 16  | Báo cáo ngày: ca mở hôm trước, chốt sau nửa đêm tính vào ngày nào? Đề xuất: tính vào ngày mở ca; người có quyền xem mọi báo cáo ca thì xem được báo cáo ngày                                                                                                                                                                                                   | TT-FR-025                                             | SH chủ quán | trước DEV-01 | Đề xuất: tính vào ngày mở ca; người có quyền xem mọi báo cáo ca thì xem được báo cáo ngày                                                                                                                                                                                                                                                                           | ok    |
| 17  | Số cần mua: đổi ra đơn vị mua (bao, hộp…) bằng hệ số quy đổi và làm tròn lên có đúng ý không? Đề xuất: có                                                                                                                                                                                                                                                      | KHO-FR-053                                            | SH chủ quán | trước đợt 2  | có                                                                                                                                                                                                                                                                                                                                                                  | ok    |
| 18  | Nhóm đang ngồi có được đổi bàn, thêm hoặc bớt bàn ghép giữa chừng không? Đề xuất: được                                                                                                                                                                                                                                                                         | DON-FR-058                                            | SH chủ quán | trước đợt 1  | Được (chủ quán ghi trong cột Duyệt; xác nhận bằng "đã duyệt" chat 2026-12-08) | ok |
| 19  | Sửa tổng tiền đã trả của dòng nhập cũ (KHO-FR-057): giá lô tính lại từ giờ ghi dòng điều chỉnh, giá vốn của các ly đã bán trước đó giữ nguyên? Đề xuất: đúng                                                                                                                                                                                                   | KHO-FR-057, KHO-FR-010, MENU-FR-019                   | SH chủ quán | trước đợt 1  | "nếu ảnh hưởng thì phải tính lại, nhưng chỉ cho phép sửa khi phiếu đó sản phẩm chưa được sử dụng thôi": chỉ sửa tổng tiền khi hàng của dòng nhập (lô) chưa được dùng; sửa thì giá lô tính lại (KHO-FR-057, KHO-FR-010); lô chưa dùng nên giá vốn ly đã bán không đổi (chủ quán trả lời trong chat 2026-12-07)                                                       | ok    |
| 20  | Chênh đối soát quy ra tiền (KHO-FR-056) tính theo đơn giá của lô đang dùng tại giờ đếm? Đề xuất: đúng                                                                                                                                                                                                                                                          | KHO-FR-056, KHO-BR-011                                | SH chủ quán | trước đợt 1  | "đúng": theo đơn giá của lô đang dùng tại giờ đếm (chủ quán trả lời trong chat 2026-12-07)                                                                                                                                                                                                                                                                          | ok    |

## 8. Phê duyệt / Baseline ▸ full

> Nợ tài liệu: chế độ mvp; duyệt bằng cột `Duyệt` của từng bảng và bảng "Duyệt ý chính". Bảng ký baseline viết khi lên standard.
