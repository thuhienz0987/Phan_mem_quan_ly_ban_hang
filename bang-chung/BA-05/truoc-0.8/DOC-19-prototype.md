# DOC-19 — Bản phác giao diện (Prototype): Phần mềm quản lý bán hàng quán HIÊN — mọi module

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.7 | 2026-12-04 | Approved | BA-05 | mvp |

> Nguyên tắc: `quy-tac/BA/DOC-19-prototype.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.

## Duyệt ý chính

| # | Ý chính | Phạm vi (mục / ID) | Duyệt |
|---|---|---|---|
| 1 | 20 màn hình cho mọi use case mức Must | Mục 2 | ok |
| 2 | Mọi cỡ màn hình; bố cục dày thông tin; lựa chọn là ô tô nổi; thao tác phụ là hộp nổi trên cùng màn hình; xem cách pha chia hai khung | Mục 3 | ok |
| 3 | Đường đi chính: mở ca → bán hàng → thu tiền → hàng chờ pha | Mục 4 | ok |
| 4 | Trường, nút, câu thông báo của từng màn hình | Mục 5 | ok |

## 1. Phạm vi prototype

- Dựa trên: DOC-05 phiên bản 0.6, DOC-04 phiên bản 0.6.
- Use case được vẽ: mọi UC mức Must (đợt 1 và đợt 2). UC mức Should / Could chưa vẽ (câu 4).
- Mức chi tiết: bản phác đơn giản, bấm thử được, dữ liệu giả.
- Yêu cầu của chủ quán (chat 2026-12-04, DOC-03 C-008): giao diện co giãn theo mọi cỡ màn hình, thử từ rộng 320 px đến 1920 px. Rộng hơn 820 px: menu bên trái; từ 820 px trở xuống (gồm mốc): nút Menu; từ 600 px trở xuống (gồm mốc): bảng xếp thành thẻ.
- Yêu cầu của chủ quán (chat 2026-12-04): hạn chế chuyển màn, dùng hộp nổi trên cùng màn hình (đóng bằng nút Đóng, phím Esc hoặc bấm ra ngoài); giao diện gọn, nhiều thông tin; lựa chọn là ô bấm có tô nổi; mỗi dòng món chọn riêng đường, đá, topping theo cấu hình của quản trị; xem cách pha hai khung trái phải (từ 600 px trở xuống thì xếp trên dưới); ảnh món tối đa 4, mỗi ảnh lưu dưới 1 MB (MENU-BR-008).
- Đăng nhập (chat 2026-12-04, CA-BR-008): tài khoản và mật khẩu thay mã PIN; quản trị tạo tài khoản; tên tài khoản tự viết hoa, 4–20 ký tự; mật khẩu 6–50 ký tự, sai 5 lần khoá 15 phút, có nút con mắt, tự đổi được (CA-BR-009); ngưỡng tự chi quản trị cấu hình (TT-BR-005). Người duyệt khoản chi nhập tài khoản và mật khẩu (đề xuất).
- Lý do (chat 2026-12-04, theo CA-BR-005): chọn bằng ô từ danh sách quản trị cấu hình, ô Khác thì nhập. Ô lý do và nút chỉ hiện hoặc mở khi cần (lệch tiền, trả sau, tặng, thiếu nguyên liệu).
- Nơi lưu: [tai-lieu/prototype/index.html](prototype/index.html), mở bằng trình duyệt; một file, mỗi màn hình có địa chỉ `#ID`.

## 2. Danh sách màn hình

| ID | Tên màn hình | Mục đích | Tác nhân | Ưu tiên (MoSCoW) | File / Link bản vẽ | Trace | Duyệt |
|---|---|---|---|---|---|---|---|
| CA-SCR-001 | Mở ca | Đăng nhập bằng tài khoản, mật khẩu và mở ca | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#CA-SCR-001) | CA-UC-001 |  |
| DON-SCR-001 | Bán hàng | Ghi đơn tại quán hoặc mang đi | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#DON-SCR-001) | DON-UC-001 |  |
| DON-SCR-002 | Thu tiền (hộp nổi) | Thu tiền mặt, chuyển khoản, kết hợp hoặc trả sau (hộp nổi trên DON-SCR-001) | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#DON-SCR-002) | DON-UC-001 |  |
| DON-SCR-003 | Hàng chờ pha | Xem công thức, đánh dấu món xong, ghi làm lại, lỗi tạm thời (hộp nổi trên DON-SCR-001) | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#DON-SCR-003) | DON-UC-002 |  |
| DON-SCR-004 | Chọn cho món | Chọn đường, đá, topping, ghi chú riêng cho từng món (hộp nổi trên DON-SCR-001) | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#DON-SCR-004) | DON-UC-001 |  |
| CA-SCR-002 | Tài khoản | Quản trị tạo, khoá tài khoản, đặt lại mật khẩu | ACT-001 | Must | [bản vẽ](prototype/index.html#CA-SCR-002) | CA-UC-003 |  |
| CA-SCR-003 | Quyền của nhân viên | Cấp, thu hồi từng quyền (hộp nổi trên CA-SCR-002) | ACT-001 | Must | [bản vẽ](prototype/index.html#CA-SCR-003) | CA-UC-006 |  |
| CA-SCR-004 | Lịch sử thao tác | Tra ai làm gì, lúc nào | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Must | [bản vẽ](prototype/index.html#CA-SCR-004) | CA-UC-004 |  |
| CA-SCR-005 | Danh sách lý do | Cấu hình lý do theo loại thao tác | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Must | [bản vẽ](prototype/index.html#CA-SCR-005) | CA-UC-005 |  |
| CA-SCR-006 | Đổi mật khẩu | Người dùng tự đổi mật khẩu của mình (hộp nổi trên DON-SCR-001) | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#CA-SCR-006) | CA-UC-001 |  |
| KHO-SCR-001 | Nhập hàng | Ghi phiếu nhập | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Must | [bản vẽ](prototype/index.html#KHO-SCR-001) | KHO-UC-001 |  |
| KHO-SCR-002 | Hao hụt, dùng thêm | Ghi lượng mất hoặc dùng ngoài công thức (hộp nổi trên DON-SCR-001) | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#KHO-SCR-002) | KHO-UC-003 |  |
| KHO-SCR-003 | Đối soát | Đếm thực và điều chỉnh tồn | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Must | [bản vẽ](prototype/index.html#KHO-SCR-003) | KHO-UC-004 |  |
| KHO-SCR-004 | Mức cho phép | Đặt cách kiểm soát và mức theo nhóm hoặc nguyên liệu | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Must | [bản vẽ](prototype/index.html#KHO-SCR-004) | KHO-UC-008 |  |
| KHO-SCR-005 | Báo cuối ngày | Báo nguyên liệu tự kiểm soát (hộp nổi trên DON-SCR-001) | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#KHO-SCR-005) | KHO-UC-009 |  |
| MENU-SCR-001 | Món và giá | Thêm, sửa, tạm ngừng món | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Must | [bản vẽ](prototype/index.html#MENU-SCR-001) | MENU-UC-001 |  |
| MENU-SCR-002 | Công thức món | Định lượng, các bước, tuỳ chọn gia giảm (hộp nổi trên MENU-SCR-001) | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Must | [bản vẽ](prototype/index.html#MENU-SCR-002) | MENU-UC-002 |  |
| MENU-SCR-003 | Báo hết | Báo hết món, nguyên liệu và mở bán lại (hộp nổi trên DON-SCR-001) | Người có quyền (CA-BR-006) | Must | [bản vẽ](prototype/index.html#MENU-SCR-003) | MENU-UC-005 |  |
| TT-SCR-001 | Ghi khoản chi | Ghi tiền chi từ quỹ ca (hộp nổi trên DON-SCR-001) | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#TT-SCR-001) | TT-UC-001 |  |
| TT-SCR-002 | Chốt ca | Đếm tiền, đối soát quỹ, đóng ca (hộp nổi trên DON-SCR-001) | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#TT-SCR-002) | TT-UC-002 |  |

### Bảng phủ use case

| UC | Bước của tác nhân (luồng chính) | Màn hình |
|---|---|---|
| CA-UC-001 | 1 | CA-SCR-001 |
| CA-UC-001 | 3 | CA-SCR-001 |
| CA-UC-001 | 4 | CA-SCR-001 |
| CA-UC-003 | 1 | CA-SCR-002 |
| CA-UC-003 | 3 | CA-SCR-002 |
| CA-UC-004 | 1 | CA-SCR-004 |
| CA-UC-004 | 4 | CA-SCR-004 |
| CA-UC-005 | 1 | CA-SCR-005 |
| CA-UC-005 | 3 | CA-SCR-005 |
| CA-UC-005 | 5 | CA-SCR-005 |
| CA-UC-006 | 1 | CA-SCR-003 |
| CA-UC-006 | 3 | CA-SCR-003 |
| CA-UC-006 | 4 | CA-SCR-003 |
| DON-UC-001 | 1 | DON-SCR-001 |
| DON-UC-001 | 2 | DON-SCR-001 |
| DON-UC-001 | 4 | DON-SCR-002 |
| DON-UC-001 | 5 | DON-SCR-002 |
| DON-UC-001 | 7 | DON-SCR-002 |
| DON-UC-002 | 2 | DON-SCR-003 |
| DON-UC-002 | 5 | DON-SCR-003 |
| KHO-UC-001 | 1 | KHO-SCR-001 |
| KHO-UC-001 | 2 | KHO-SCR-001 |
| KHO-UC-001 | 5 | KHO-SCR-001 |
| KHO-UC-003 | 1 | KHO-SCR-002 |
| KHO-UC-003 | 2 | KHO-SCR-002 |
| KHO-UC-003 | 3 | KHO-SCR-002 |
| KHO-UC-004 | 1 | KHO-SCR-003 |
| KHO-UC-004 | 3 | KHO-SCR-003 |
| KHO-UC-004 | 6 | KHO-SCR-003 |
| KHO-UC-004 | 7 | KHO-SCR-003 |
| KHO-UC-008 | 1 | KHO-SCR-004 |
| KHO-UC-008 | 3 | KHO-SCR-004 |
| KHO-UC-008 | 5 | KHO-SCR-004 |
| KHO-UC-009 | 2 | KHO-SCR-005 |
| KHO-UC-009 | 5 | KHO-SCR-005 |
| MENU-UC-001 | 1 | MENU-SCR-001 |
| MENU-UC-001 | 3 | MENU-SCR-001 |
| MENU-UC-001 | 5 | MENU-SCR-001 |
| MENU-UC-002 | 1 | MENU-SCR-002 |
| MENU-UC-002 | 3 | MENU-SCR-002 |
| MENU-UC-002 | 5 | MENU-SCR-002 |
| MENU-UC-005 | 1 | MENU-SCR-003 |
| MENU-UC-005 | 2 | MENU-SCR-003 |
| TT-UC-001 | 1 | TT-SCR-001 |
| TT-UC-001 | 2 | TT-SCR-001 |
| TT-UC-001 | 4 | TT-SCR-001 |
| TT-UC-002 | 1 | TT-SCR-002 |
| TT-UC-002 | 4 | TT-SCR-002 |
| TT-UC-002 | 6 | TT-SCR-002 |

## 3. Wireframe

Tất cả nằm trong một file bấm thử được; mỗi dòng dưới là một khung màn hình.

### CA-SCR-001 — Mở ca

[Mở bản vẽ](prototype/index.html#CA-SCR-001)

### DON-SCR-001 — Bán hàng

[Mở bản vẽ](prototype/index.html#DON-SCR-001)

### DON-SCR-002 — Thu tiền (hộp nổi)

[Mở bản vẽ](prototype/index.html#DON-SCR-002)

### DON-SCR-003 — Hàng chờ pha

[Mở bản vẽ](prototype/index.html#DON-SCR-003)

### DON-SCR-004 — Chọn cho món

[Mở bản vẽ](prototype/index.html#DON-SCR-004)

### CA-SCR-002 — Tài khoản

[Mở bản vẽ](prototype/index.html#CA-SCR-002)

### CA-SCR-003 — Quyền của nhân viên

[Mở bản vẽ](prototype/index.html#CA-SCR-003)

### CA-SCR-004 — Lịch sử thao tác

[Mở bản vẽ](prototype/index.html#CA-SCR-004)

### CA-SCR-005 — Danh sách lý do

[Mở bản vẽ](prototype/index.html#CA-SCR-005)

### CA-SCR-006 — Đổi mật khẩu

[Mở bản vẽ](prototype/index.html#CA-SCR-006)

### KHO-SCR-001 — Nhập hàng

[Mở bản vẽ](prototype/index.html#KHO-SCR-001)

### KHO-SCR-002 — Hao hụt, dùng thêm

[Mở bản vẽ](prototype/index.html#KHO-SCR-002)

### KHO-SCR-003 — Đối soát

[Mở bản vẽ](prototype/index.html#KHO-SCR-003)

### KHO-SCR-004 — Mức cho phép

[Mở bản vẽ](prototype/index.html#KHO-SCR-004)

### KHO-SCR-005 — Báo cuối ngày

[Mở bản vẽ](prototype/index.html#KHO-SCR-005)

### MENU-SCR-001 — Món và giá

[Mở bản vẽ](prototype/index.html#MENU-SCR-001)

### MENU-SCR-002 — Công thức món

[Mở bản vẽ](prototype/index.html#MENU-SCR-002)

### MENU-SCR-003 — Báo hết

[Mở bản vẽ](prototype/index.html#MENU-SCR-003)

### TT-SCR-001 — Ghi khoản chi

[Mở bản vẽ](prototype/index.html#TT-SCR-001)

### TT-SCR-002 — Chốt ca

[Mở bản vẽ](prototype/index.html#TT-SCR-002)

## 4. Luồng điều hướng

Màn hình bắt đầu: CA-SCR-001. Sau khi mở ca, menu bên trái đi tới các màn hình theo quyền (CA-BR-003).

```mermaid
flowchart LR
  CASCR001["CA-SCR-001 Mở ca"] -- "Mở ca" --> DONSCR001["DON-SCR-001 Bán hàng"]
  DONSCR001["DON-SCR-001 Bán hàng"] -- "Bấm món / bấm dòng đơn" --> DONSCR004["DON-SCR-004 Chọn cho món"]
  DONSCR001["DON-SCR-001 Bán hàng"] -- "Thu tiền" --> DONSCR002["DON-SCR-002 Thu tiền (hộp nổi)"]
  DONSCR001["DON-SCR-001 Bán hàng"] -- "Chờ pha" --> DONSCR003["DON-SCR-003 Hàng chờ pha"]
  DONSCR001["DON-SCR-001 Bán hàng"] -- "Báo hết" --> MENUSCR003["MENU-SCR-003 Báo hết"]
  DONSCR001["DON-SCR-001 Bán hàng"] -- "Ghi chi" --> TTSCR001["TT-SCR-001 Ghi khoản chi"]
  DONSCR001["DON-SCR-001 Bán hàng"] -- "Hao hụt" --> KHOSCR002["KHO-SCR-002 Hao hụt, dùng thêm"]
  DONSCR001["DON-SCR-001 Bán hàng"] -- "Báo cuối ngày" --> KHOSCR005["KHO-SCR-005 Báo cuối ngày"]
  DONSCR001["DON-SCR-001 Bán hàng"] -- "Chốt ca" --> TTSCR002["TT-SCR-002 Chốt ca"]
  DONSCR001["DON-SCR-001 Bán hàng"] -- "Đổi mật khẩu" --> CASCR006["CA-SCR-006 Đổi mật khẩu"]
  DONSCR002["DON-SCR-002 Thu tiền (hộp nổi)"] -- "Xác nhận đã thu" --> DONSCR003["DON-SCR-003 Hàng chờ pha"]
  DONSCR002["DON-SCR-002 Thu tiền (hộp nổi)"] -- "Quay lại" --> DONSCR001["DON-SCR-001 Bán hàng"]
  DONSCR004["DON-SCR-004 Chọn cho món"] -- "Xoá dòng" --> DONSCR001["DON-SCR-001 Bán hàng"]
  CASCR002["CA-SCR-002 Tài khoản"] -- "Phân quyền" --> CASCR003["CA-SCR-003 Quyền của nhân viên"]
  CASCR003["CA-SCR-003 Quyền của nhân viên"] -- "Lưu quyền" --> CASCR002["CA-SCR-002 Tài khoản"]
  CASCR006["CA-SCR-006 Đổi mật khẩu"] -- "Đổi mật khẩu" --> DONSCR001["DON-SCR-001 Bán hàng"]
  MENUSCR001["MENU-SCR-001 Món và giá"] -- "Công thức" --> MENUSCR002["MENU-SCR-002 Công thức món"]
  MENUSCR002["MENU-SCR-002 Công thức món"] -- "Quay lại" --> MENUSCR001["MENU-SCR-001 Món và giá"]
  TTSCR002["TT-SCR-002 Chốt ca"] -- "Chốt ca" --> CASCR001["CA-SCR-001 Mở ca"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Bán hàng" --> DONSCR003["DON-SCR-003 Hàng chờ pha"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Bán hàng" --> MENUSCR003["MENU-SCR-003 Báo hết"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Ca và tiền" --> TTSCR001["TT-SCR-001 Ghi khoản chi"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Ca và tiền" --> TTSCR002["TT-SCR-002 Chốt ca"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Kho" --> KHOSCR001["KHO-SCR-001 Nhập hàng"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Kho" --> KHOSCR002["KHO-SCR-002 Hao hụt, dùng thêm"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Kho" --> KHOSCR003["KHO-SCR-003 Đối soát"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Kho" --> KHOSCR005["KHO-SCR-005 Báo cuối ngày"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Quản trị" --> MENUSCR001["MENU-SCR-001 Món và giá"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Quản trị" --> KHOSCR004["KHO-SCR-004 Mức cho phép"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Quản trị" --> CASCR002["CA-SCR-002 Tài khoản"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Quản trị" --> CASCR004["CA-SCR-004 Lịch sử thao tác"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Quản trị" --> CASCR005["CA-SCR-005 Danh sách lý do"]
```

## 5. Chi tiết màn hình

### CA-SCR-001 — Mở ca

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Tên tài khoản | Chữ không dấu và số, tự viết hoa | Có | 4–20 ký tự (gồm mốc), không khoảng trắng | CA-BR-008 |
| Mật khẩu | Ẩn ký tự, nút con mắt để xem / ẩn | Có | 6–50 ký tự (gồm mốc) | CA-BR-008 |
| Người chịu trách nhiệm ca | Chọn nhiều | Có | Ít nhất 1 người | CA-BR-002 |
| Tiền mặt đầu ca | Số tiền (đ) | Có | Số nguyên không âm | TT-BR-004 |
| Lý do lệch tiền đầu ca | Chọn danh sách | Khi khác ca trước | Theo cài đặt bắt buộc | CA-BR-005 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Mở ca | ACT-001, ACT-002 | Ghi ca Đang mở | DON-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Sai tài khoản hoặc mật khẩu | Sai tên tài khoản hoặc mật khẩu. | lỗi | CA-BR-008 |
| Tài khoản đã khoá | Tài khoản đã khoá, không đăng nhập được. | lỗi | CA-UC-001 EF-2 |
| Còn ca chưa chốt | Còn ca trước chưa chốt. Hãy chốt ca đó trước. | lỗi | CA-UC-001 EF-3 |
| Tiền đầu ca khác ca trước | Tiền đầu ca khác tiền đếm của ca trước. Chọn lý do. | cảnh báo | CA-BR-005 |
| Sai lần thứ 5 | Sai 5 lần. Tài khoản bị khoá 15 phút. | lỗi | CA-BR-008 |

### DON-SCR-001 — Bán hàng

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Hình thức | Tại quán / Mang đi | Có | Chỉ bán hình thức có giá | MENU-BR-001 |
| Số bàn | Chọn 1–12 | Khi tại quán |  | DON-BR-003 |
| Món, số lượng | Bấm chọn | Có | Món phải có công thức, chưa báo hết | MENU-BR-002, MENU-BR-007 |
| Tuỳ chọn gia giảm | Chọn theo món | Không | Không chọn thì dùng mặc định | MENU-BR-006 |
| Tặng | Đánh dấu dòng + loại tặng | Không | Giá 0đ, bắt buộc loại tặng | DON-BR-006 |
| Thiếu nguyên liệu | Ghi trên dòng món | Không | Khách đồng ý mới bán | DON-BR-008 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Bấm món / bấm dòng đơn | ACT-001, ACT-002 | Mở hộp chọn cho riêng món đó | DON-SCR-004 |
| Thu tiền | ACT-001, ACT-002 | Mở hộp thu tiền | DON-SCR-002 |
| Chờ pha | ACT-001, ACT-002 | Mở hộp hàng chờ | DON-SCR-003 |
| Báo hết | Người có quyền | Mở hộp | MENU-SCR-003 |
| Ghi chi | ACT-001, ACT-002 | Mở hộp | TT-SCR-001 |
| Hao hụt | ACT-001, ACT-002 | Mở hộp | KHO-SCR-002 |
| Báo cuối ngày | ACT-001, ACT-002 | Mở hộp | KHO-SCR-005 |
| Chốt ca | ACT-001, ACT-002 | Mở hộp | TT-SCR-002 |
| Huỷ đơn | ACT-001, ACT-002 | Chọn lý do, ghi Đã huỷ | DON-SCR-001 |
| Đổi mật khẩu | ACT-001, ACT-002 | Mở hộp | CA-SCR-006 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Chưa có ca mở | Chưa mở ca. Hãy mở ca trước khi bán. | lỗi | CA-BR-004 |
| Món chưa có công thức | Món chưa có công thức, chưa bán được. | lỗi | MENU-BR-002 |
| Món đã báo hết | Món đang báo hết. | lỗi | MENU-BR-007 |
| Nguyên liệu đã báo hết | Thiếu nguyên liệu. Hỏi khách trước khi bán. | cảnh báo | DON-BR-008 |
| Mất internet | Mất mạng: đơn lưu trên máy quầy, chờ đồng bộ. | cảnh báo | DON-UC-001 AF-2 |

### DON-SCR-002 — Thu tiền (hộp nổi)

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Cách trả | Tiền mặt / Chuyển khoản / Kết hợp / Trả sau | Có |  | TT-BR-003 |
| Tiền khách đưa | Số tiền (đ) | Khi có tiền mặt | Không nhỏ hơn phần tiền mặt phải trả | TT-BR-001 |
| Tài khoản nhận | Chọn | Khi chuyển khoản | Người thu xác nhận | TT-BR-002 |
| Lý do trả sau | Chọn danh sách | Khi trả sau | Theo cài đặt | DON-BR-002, CA-BR-005 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Xác nhận đã thu | ACT-001, ACT-002 | Cấp mã đơn, vào hàng chờ pha | DON-SCR-003 |
| Quay lại | ACT-001, ACT-002 | Về đơn đang ghi | DON-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Đưa thiếu tiền | Còn thiếu (số tiền). | lỗi | TT-BR-001 |
| Chuyển khoản chưa về | Chưa thấy tiền về thì chưa xác nhận. | cảnh báo | TT-BR-002 |
| Thu xong | Đã thu. Mã đơn (mã). Thối (số tiền). | thành công | DON-BR-003, TT-BR-001 |

### DON-SCR-003 — Hàng chờ pha

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Món chờ pha | Danh sách theo giờ | — | Chỉ đơn được phép pha | DON-BR-001, DON-BR-002 |
| Cách pha | Khung phải, hiện cùng lúc với danh sách bên trái | — | Công thức thực gồm tuỳ chọn của dòng món | MENU-BR-002, MENU-BR-006 |
| Lý do làm lại | Chọn danh sách | Khi làm lại | Gắn đơn gốc, không ra bill | DON-BR-007 |
| Lỗi tạm thời | Chọn trường hợp + ghi chú | Khi ghi lỗi | Phải đóng trước khi chốt ca | DON-BR-005 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Xong | ACT-001, ACT-002 | Ghi giờ, người pha | DON-SCR-003 |
| Làm lại | ACT-001, ACT-002 | Ghi bản ghi làm lại | DON-SCR-003 |
| Huỷ món | ACT-001, ACT-002 | Chọn lý do, hoàn tiền | DON-SCR-003 |
| Ghi lỗi tạm thời | ACT-001, ACT-002 | Ghi lỗi | DON-SCR-003 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Đơn chưa thu | Đơn chưa thu tiền, chưa pha được. | lỗi | DON-BR-002 |
| Đánh dấu xong | Đã xong. | thành công | DON-UC-002 |

### DON-SCR-004 — Chọn cho món

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Đường, đá và nhóm khác | Ô chọn một, ô đã chọn tô nổi | Theo cấu hình món | Chỉ hiện nhóm quản trị đã bật cho món | MENU-BR-006 |
| Topping | Ô chọn nhiều | Không | Cộng giá và lượng nguyên liệu | MENU-BR-006 |
| Số lượng | Nút − / + | Có | Từ 1 | MENU-BR-006 |
| Ghi chú món | Chữ | Không |  | MENU-BR-006 |
| Tặng | Ô loại tặng | Không | Giá 0đ, bắt buộc loại tặng | DON-BR-006 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Thêm vào đơn / Cập nhật | ACT-001, ACT-002 | Ghi dòng món với lựa chọn riêng | DON-SCR-001 |
| Xoá dòng | ACT-001, ACT-002 | Bỏ dòng đang sửa | DON-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Đã thêm | Đã thêm vào đơn. | thành công | MENU-BR-006 |

### CA-SCR-002 — Tài khoản

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Tên tài khoản | Chữ không dấu và số, tự viết hoa | Có | 4–20 ký tự (gồm mốc), không khoảng trắng, không trùng | CA-BR-008 |
| Tên hiển thị | Chữ | Không |  | CA-BR-001 |
| Vai trò | Quản trị / Nhân viên | Có | Luôn còn ít nhất 1 Quản trị | CA-BR-003 |
| Mật khẩu, nhập lại | Ẩn ký tự, nút con mắt (quản trị nhập) | Có | 6–50 ký tự (gồm mốc), hai lần khớp | CA-BR-008 |
| Ngưỡng tự chi | Số tiền (đ) | Có | Mặc định 10.000.000đ, tính theo từng khoản | TT-BR-005 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Tạo tài khoản | ACT-001 | Tài khoản Hoạt động | CA-SCR-002 |
| Khoá | ACT-001 | Đã khoá | CA-SCR-002 |
| Phân quyền | ACT-001 | Mở quyền của người đó | CA-SCR-003 |
| Đặt lại mật khẩu | ACT-001 | Đặt mật khẩu mới | CA-SCR-002 |
| Mở khoá | ACT-001 | Cho đăng nhập lại trước 15 phút | CA-SCR-002 |
| Lưu ngưỡng | ACT-001 | Ghi người, giờ | CA-SCR-002 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Sai quy tắc | Tên 4–20 chữ không dấu hoặc số; mật khẩu 6–50 ký tự và hai lần phải khớp. | lỗi | CA-BR-008 |
| Khoá quản trị cuối | Phải còn ít nhất một Quản trị. | lỗi | CA-UC-003 EF-3 |

### CA-SCR-003 — Quyền của nhân viên

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Từng quyền | Bật / tắt | Không | Không có các việc cấm cấp | CA-BR-006, CA-BR-007 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Lưu quyền | ACT-001 | Ghi người, giờ | CA-SCR-002 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Không phải quản trị | Chỉ Quản trị được cấp quyền. | lỗi | CA-BR-007 |
| Lưu xong | Đã lưu quyền. | thành công | CA-BR-006 |

### CA-SCR-004 — Lịch sử thao tác

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Mã đơn, mã dòng kho hoặc ca | Chữ / chọn | Một trong ba |  | CA-BR-001 |
| Người, khoảng ngày | Chọn | Không |  | CA-BR-001 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Tìm | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Hiện thao tác theo thời gian | CA-SCR-004 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Không thấy | Không có bản ghi. | cảnh báo | CA-UC-004 EF-1 |

### CA-SCR-005 — Danh sách lý do

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Loại thao tác | Chọn | Có |  | CA-BR-005 |
| Tên lý do | Chữ | Có | Không trống, không trùng | CA-BR-005 |
| Bắt buộc lý do | Bật / tắt | — | Một số loại không tắt được | CA-BR-005 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Lưu | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Ghi giá trị trước và sau | CA-SCR-005 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Tắt loại luôn bắt buộc | Loại này luôn bắt buộc lý do. | lỗi | CA-BR-005 |
| Tên sai | Tên lý do trống hoặc đã có. | lỗi | CA-UC-005 EF-2 |

### CA-SCR-006 — Đổi mật khẩu

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Mật khẩu cũ | Ẩn ký tự, có nút con mắt | Có | Phải đúng (đề xuất) | CA-BR-009 |
| Mật khẩu mới, nhập lại | Ẩn ký tự, có nút con mắt | Có | 6–50 ký tự (gồm mốc), hai lần khớp | CA-BR-008, CA-BR-009 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Đổi mật khẩu | ACT-001, ACT-002 | Lưu mật khẩu mới | DON-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Mật khẩu cũ sai | Mật khẩu cũ không đúng. | lỗi | CA-BR-009 |
| Đổi xong | Đã đổi mật khẩu. | thành công | CA-BR-009 |

### KHO-SCR-001 — Nhập hàng

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Ngày, nơi mua | Ngày, chữ | Có |  | CA-BR-001 |
| Số lượng theo đơn vị mua | Số | Có | Số dương; có quy đổi | KHO-BR-004 |
| Số trái, tổng kg (trái cây) | Số | Khi là trái cây |  | KHO-BR-005 |
| Tổng tiền | Số tiền (đ) | Có | Số dương | MENU-BR-004 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Xác nhận phiếu | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Ghi lô, chỉ ghi thêm | KHO-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Số sai | Số lượng và tiền phải lớn hơn 0. | lỗi | KHO-UC-001 EF-1 |
| Chưa có quy đổi | Chưa khai quy đổi cho đơn vị này. | cảnh báo | KHO-BR-004 |
| Lưu xong | Đã ghi phiếu nhập. | thành công | KHO-BR-001 |

### KHO-SCR-002 — Hao hụt, dùng thêm

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Nguyên liệu hoặc món | Chọn | Có | Trừ loại nhân viên tự kiểm soát | KHO-BR-016 |
| Số lượng | Số | Có | Lớn hơn 0 | KHO-BR-007 |
| Đơn liên quan | Chọn | Không |  | KHO-BR-007 |
| Lý do | Chọn danh sách | Theo cài đặt |  | KHO-BR-007, CA-BR-005 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Ghi | ACT-001, ACT-002 | Trừ kho, vào danh sách cho quản trị | KHO-SCR-002 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Thiếu lý do | Chọn lý do. | lỗi | CA-BR-005 |
| Ghi xong | Đã ghi. | thành công | KHO-BR-008 |

### KHO-SCR-003 — Đối soát

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Số đếm thực | Số, 1 chữ số thập phân | Có | Đơn vị gốc hoặc đơn vị mua | KHO-BR-011, KHO-BR-012 |
| Lý do chênh | Chọn danh sách | Khi vượt mức | Không tắt được | KHO-BR-002, KHO-BR-015 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Xác nhận đối soát | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Ghi dòng điều chỉnh, lưu biên bản | KHO-SCR-003 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Còn món chờ pha | Còn món chờ pha, tồn tính chưa đủ. | lỗi | KHO-UC-004 EF-2 |
| Thiếu lý do | Còn mặt hàng vượt mức chưa có lý do. | lỗi | KHO-BR-002 |
| Lưu xong | Đã lưu đối soát. | thành công | KHO-BR-011 |

### KHO-SCR-004 — Mức cho phép

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Nhóm hoặc nguyên liệu | Chọn | Có | Mức riêng ưu tiên hơn nhóm | KHO-BR-015 |
| Kiểu mức | Lượng / % tồn tính / % đã dùng / Nhân viên tự kiểm soát | Có |  | KHO-BR-015, KHO-BR-016 |
| Giá trị | Số | Trừ loại tự kiểm soát | Không âm, 1 chữ số thập phân | KHO-BR-015 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Lưu | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Ghi người, giờ | KHO-SCR-004 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Giá trị sai | Giá trị phải là số không âm. | lỗi | KHO-UC-008 EF-1 |
| Lưu xong | Đã lưu. | thành công | KHO-BR-015 |

### KHO-SCR-005 — Báo cuối ngày

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Còn lại, đã dùng | Số, đơn vị mua, 1 chữ số thập phân | Có | Không âm | KHO-BR-017 |
| Đã hết | Đánh dấu | Không | Chỉ khi còn = 0 | KHO-BR-017 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Gửi báo cáo | ACT-001, ACT-002 | Lưu, ghi chênh nếu có | KHO-SCR-005 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Số sai | Số không hợp lệ. | lỗi | KHO-UC-009 EF-1 |
| Không khớp | Chênh (số) so với đầu kỳ + nhập − còn. | cảnh báo | KHO-BR-018 |
| Lưu xong | Đã gửi báo cáo. | thành công | KHO-BR-017 |

### MENU-SCR-001 — Món và giá

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Tên món | Chữ | Có | Không trùng món đang bán | MENU-BR-001 |
| Nhóm món | Chọn | Có |  | MENU-BR-001 |
| Giá tại quán, giá mang đi | Số tiền (đ) | Ít nhất 1 | Không âm; để trống thì không bán hình thức đó | MENU-BR-001 |
| Ảnh món | Tải file ảnh, chọn nhiều | Không | Tối đa 4 ảnh; mỗi ảnh dưới 1 MB, ảnh lớn tự thu nhỏ | MENU-BR-008 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Lưu món | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Giá mới áp cho đơn sau | MENU-SCR-001 |
| Công thức | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Mở công thức món | MENU-SCR-002 |
| Tạm ngừng | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Ngừng bán | MENU-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Tên trùng hoặc giá sai | Tên đã có hoặc giá không hợp lệ. | lỗi | MENU-UC-001 EF-1 |
| Không có quyền | Bạn không có quyền làm việc này. | lỗi | CA-BR-003 |
| File không phải ảnh | Không đọc được ảnh. | lỗi | MENU-BR-008 |
| Quá 4 ảnh | Mỗi món tối đa 4 ảnh. | lỗi | MENU-BR-008 |

### MENU-SCR-002 — Công thức món

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Nguyên liệu, lượng | Bảng theo hình thức bán | Có | Lượng lớn hơn 0 (g, ml, cái, số trái) | KHO-BR-003, MENU-BR-002 |
| Các bước làm | Chữ nhiều dòng | Có |  | MENU-BR-002 |
| Tuỳ chọn gia giảm | Quản trị bật / tắt từng nhóm theo món, thêm nhóm và lựa chọn | Không | Chọn một / chọn nhiều; đổi lượng + giá cộng thêm | MENU-BR-006 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Lưu phiên bản mới | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Tạo phiên bản công thức | MENU-SCR-001 |
| Quay lại | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Không lưu | MENU-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Dòng sai | Lượng phải lớn hơn 0 và đủ cho từng hình thức bán. | lỗi | MENU-UC-002 EF-1 |
| Còn món thiếu công thức | Món đang bán chưa có công thức: (danh sách). | cảnh báo | MENU-BR-002 |

### MENU-SCR-003 — Báo hết

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Món hoặc nguyên liệu | Chọn | Có |  | MENU-BR-007 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Báo hết | Người có quyền | Ghi người, giờ | MENU-SCR-003 |
| Mở bán lại | Người có quyền | Bỏ trạng thái hết | MENU-SCR-003 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Đã báo | Đã báo hết. | thành công | MENU-BR-007 |

### TT-SCR-001 — Ghi khoản chi

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Số tiền | Số tiền (đ) | Có | Lớn hơn 0, không quá tiền mặt phải có; lớn hơn ngưỡng tự chi thì cần duyệt | TT-BR-004, TT-BR-005 |
| Người nhận | Chữ | Có |  | CA-BR-001 |
| Mục đích | Chọn danh sách | Có | Theo cài đặt | CA-BR-005 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Lưu khoản chi | ACT-001, ACT-002 | Ghi vào ca đang mở | TT-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Số tiền sai | Số tiền không hợp lệ hoặc lớn hơn tiền trong quỹ. | lỗi | TT-UC-001 EF-1 |
| Vượt ngưỡng | Cần người có quyền nhập tài khoản và mật khẩu để duyệt. | cảnh báo | TT-BR-005 |
| Lưu xong | Đã ghi khoản chi. | thành công | CA-BR-004 |

### TT-SCR-002 — Chốt ca

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Tiền mặt phải có | Chỉ xem | — | Đầu ca + thu − chi | TT-BR-004 |
| Tiền đếm thực | Số tiền (đ) | Có | Số không âm | TT-BR-004 |
| Lý do lệch | Chọn danh sách | Khi lệch khác 0 | Không tắt được | TT-BR-004, CA-BR-005 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Chốt ca | Người chịu trách nhiệm ca hoặc người có quyền | Đóng ca, lập báo cáo ca | CA-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Còn đơn chưa thu | Còn đơn chưa thu, chưa chốt được. | lỗi | TT-UC-002 AF-2 |
| Còn lỗi tạm thời | Còn lỗi tạm thời chưa đóng. | lỗi | DON-BR-005 |
| Lệch quỹ | Lệch (số tiền). Chọn lý do. | cảnh báo | TT-BR-004 |

## 6. Trạng thái màn hình ▸ full

> Nợ tài liệu: chế độ mvp.

## 7. Câu hỏi mở

| #   | Câu hỏi                                                                                                                 | Liên quan tới (SCR / UC) | Có làm đổi danh sách màn hình / luồng? | Hỏi ai (SH) | Hạn            | Trả lời                                                                                    | Duyệt |
| --- | ----------------------------------------------------------------------------------------------------------------------- | ------------------------ | -------------------------------------- | ----------- | -------------- | ------------------------------------------------------------------------------------------ | ----- |
| 1   | Máy quầy là laptop, máy cảm ứng hay máy tính bảng?                                                                      | Mọi SCR                  | Không                                  | Chủ quán    | DEV-01         | Loại máy chưa chọn; giao diện phải co giãn mọi cỡ (chat 2026-12-04)                        | ok    |
| 2   | Thu tiền là một màn riêng (như bản phác) hay hộp nổi trên màn Bán hàng?                                                 | DON-SCR-002              | Có                                     | Chủ quán    | Trước khi chốt | Hộp nổi (chat 2026-12-04)                                                                  | ok    |
| 3   | Có cần hiện hàng chờ pha ngay trên màn Bán hàng không?                                                                  | DON-SCR-001, DON-SCR-003 | Có                                     | Chủ quán    | Trước khi chốt | Bản 0.3 để nút Chờ pha mở hộp nổi, theo yêu cầu hạn chế đổi tab, bấm vào thấy danh sách    | ok    |
| 4   | Use case Should / Could (bàn, giá vốn, cảnh báo sắp hết, QR, tích điểm…) vẽ ngay hay khi tới đợt? Đề xuất: khi tới đợt  | Mục 1                    | Có                                     | Chủ quán    | Trước khi chốt | đúng                                                                                       | ok    |
| 5   | Ngưỡng nhân viên được tự chi (đang TBD ở DOC-05 câu 1)                                                                  | TT-SCR-001               | Không                                  | Chủ quán    | BA-06          | chủ quán setup, mặc định theo 10 triệu                                                     | ok    |
| 6   | Ảnh món lớn hơn 1 MB: tự thu nhỏ (đề xuất) hay từ chối? Mỗi món mấy ảnh (đề xuất 1)?                                    | MENU-SCR-001             | Không                                  | Chủ quán    | BA-06          | tự thu nhỏ, tối đa 4 ảnh                                                                   | ok    |
| 7   | Mật khẩu do quản trị đặt: nhân viên có phải đổi ở lần đăng nhập đầu, hay tự đổi được không? Đề xuất: tự đổi được        | CA-SCR-001, CA-SCR-002   | Có                                     | Chủ quán    | BA-06          | không cần, tự đổi được                                                                     | ok    |
| 8   | Tên tài khoản chỉ gồm chữ không dấu và số, không khoảng trắng? Mật khẩu có giới hạn tối đa không? Sai mấy lần thì khoá? | CA-SCR-001, CA-SCR-002   | Không                                  | Chủ quán    | BA-06          | đồng ý, mật khẩu tối đa 50 ký tự , sai 5 lần khóa, có mở xem mật khẩu hoặc tắt nút con mắt | ok    |

## 8. Cổng chốt Prototype

| Người chốt (SH) | Ngày | Phiên bản bản vẽ được chốt | Ghi chú |
|---|---|---|---|
| Chủ quán | 2026-12-04 | 0.7 | Chốt trong chat: "Chốt DOC-19" |

- [x] Đã chốt → mở viết SRS (DOC-06).
