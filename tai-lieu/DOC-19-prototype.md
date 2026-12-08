# DOC-19 — Bản phác giao diện (Prototype): Phần mềm quản lý bán hàng quán HIÊN — mọi module

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.14 | 2026-12-08 | Draft | BA-06 | mvp |

> Nguyên tắc: `quy-tac/BA/DOC-19-prototype.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Bản 0.14 (2026-12-08, chủ quán quyết trong chat 2026-12-08): chỉ cập nhật dòng "Dựa trên" (DOC-05 0.12, DOC-06 0.10, DOC-07 0.3) và ghi chú dòng báo cáo ngày; không đổi màn hình, không đổi prototype/index.html. Mục `ok` giữ `ok`. Bằng chứng `bang-chung/BA-06/19-quyet-2-diem.md`.

## Duyệt ý chính

| # | Ý chính | Phạm vi (mục / ID) | Duyệt |
|---|---|---|---|
| 1 | 24 màn hình cho mọi use case mức Must | Mục 2 | ok |
| 2 | Mọi cỡ màn hình; bố cục dày thông tin; lựa chọn là ô tô nổi; thao tác phụ là hộp nổi trên cùng màn hình; xem cách pha chia hai khung | Mục 3 | ok |
| 3 | Đường đi chính: mở ca → bán hàng → thu tiền → hàng chờ pha | Mục 4 | ok |
| 4 | Trường, nút, câu thông báo của từng màn hình | Mục 5 | ok |

## 1. Phạm vi prototype

- Dựa trên: DOC-03 phiên bản 1.8, DOC-04 phiên bản 0.10, DOC-05 phiên bản 0.12, DOC-06 phiên bản 0.10; chữ thông báo khớp DOC-07 phiên bản 0.3 (đã duyệt; 0.2 chỉ đổi chữ từ chối chỉ-Quản-trị cho khớp DOC-06 bản trước đó).
- Use case được vẽ: mọi UC mức Must (sau CR-026 phần kho Must ở đợt 1). UC mức Should / Could chưa vẽ (câu 4).
- Mức chi tiết: bản phác đơn giản, bấm thử được, dữ liệu giả.
- Yêu cầu của chủ quán (chat 2026-12-04, DOC-03 C-008): giao diện co giãn theo mọi cỡ màn hình, thử từ rộng 320 px đến 1920 px. Rộng hơn 820 px: menu bên trái; từ 820 px trở xuống (gồm mốc): nút Menu; từ 600 px trở xuống (gồm mốc): bảng xếp thành thẻ.
- Yêu cầu của chủ quán (chat 2026-12-04): hạn chế chuyển màn, dùng hộp nổi trên cùng màn hình (đóng bằng nút Đóng, phím Esc hoặc bấm ra ngoài); giao diện gọn, nhiều thông tin; lựa chọn là ô bấm có tô nổi; mỗi dòng món chọn riêng đường, đá, topping theo cấu hình của quản trị; xem cách pha hai khung trái phải (từ 600 px trở xuống thì xếp trên dưới); ảnh món tối đa 4, mỗi ảnh lưu dưới 1 MB (MENU-BR-008).
- Đăng nhập (chat 2026-12-04, CA-BR-008): tài khoản và mật khẩu thay mã PIN; quản trị tạo tài khoản; tên tài khoản tự viết hoa, 4–20 ký tự; mật khẩu 6–50 ký tự, sai 5 lần khoá 15 phút, có nút con mắt, tự đổi được (CA-BR-009); ngưỡng tự chi quản trị cấu hình (TT-BR-005). Người duyệt khoản chi nhập tài khoản và mật khẩu (đề xuất).
- Bản 0.8 (chat 2026-12-07, CR-013 … CR-023): mọi người báo hết, mở bán lại cần quyền (MENU-SCR-003); in hoá đơn và phiếu pha, mẫu phiếu quản trị sửa (DON-SCR-002, 003, 005); tài khoản nhận chuyển khoản tối đa 3 (TT-SCR-004); báo cáo ngày (TT-SCR-003); công thức tạm (DON-SCR-003); dấu topping (MENU-SCR-002); nhắc báo cuối ngày khi chốt ca, không chặn (TT-SCR-002, KHO-SCR-005); lý do làm lại luôn bắt buộc (CA-SCR-005).
- Bản 0.9 (chat 2026-12-07, CR-024, CR-025): màn Bán hàng (DON-SCR-001) chọn một hoặc nhiều bàn (ghép bàn), bàn đang có khách tô màu và ghi số phút ngồi, khi bàn đang có khách thì chọn gọi thêm cho nhóm đang ngồi hoặc nhóm mới ngồi chung, đánh dấu từng nhóm về, nút Tổng quan. Màn Tổng quan quán (DON-SCR-006) nâng Must, chỉ xem: 12 bàn (trống hay có khách, giờ vào, thời gian ngồi, tiền các đơn của bàn), đơn chờ pha, đơn chưa thu, ca đang mở và tiền mặt dự kiến, món đang hết, nguyên liệu sắp hết (để trống khi chưa có KHO-UC-005). Số màn vẫn 24. Dữ liệu bàn và nhóm là dữ liệu giả; điểm còn đề xuất giữ nguyên như DOC-05 câu 34–37, DOC-04 câu 45.
- Bản 0.10 (chat 2026-12-07, DOC-05 câu 37): nhóm đánh dấu về nhầm thì mọi nhân viên mở lại được, không cần cấp quyền, vẫn chọn lý do (DON-SCR-006).
- Bản 0.11 (chat 2026-12-07, CR-026: "Duyệt, áp luôn"): tiền vốn chỉ quản trị và người có việc 14 "xem tiền vốn" xem (CA-BR-010); nhân viên đối soát theo số lượng mỗi lần chốt ca (KHO-BR-019). Vẽ lại: CA-SCR-003 (việc 14 đổi tên "xem tiền vốn", mặc định không tích); KHO-SCR-001 (dòng nhập chỉ số lượng và tổng tiền, đơn giá chỉ cho việc 14, xem phiếu cũ, sửa tổng tiền bằng dòng điều chỉnh kèm lý do); KHO-SCR-002 (cột giá trị chỉ cho việc 14); KHO-SCR-003 (danh sách số đếm khi chốt ca chờ xác nhận, nút xác nhận, chênh quy ra tiền chỉ cho việc 14); TT-SCR-002 (bảng số lượng: bán ra, đã dùng, còn lại, số đếm, chênh, lý do; nhắc món Chờ pha; nhắc nguyên liệu chưa đếm, không chặn; phần số lượng trong báo cáo ca); TT-SCR-003 (nhân viên chỉ xem số lượng đã bán và doanh thu); DON-SCR-006 (bỏ trường hợp ẩn tiền mặt dự kiến: mọi người xem); CA-SCR-005 có thêm loại lý do "chênh số đếm khi chốt ca". Chữ "Giá gốc món tặng" ở báo cáo ngày đổi thành "Tổng giá niêm yết món tặng". Số màn vẫn 24.
- Bản 0.12 (chủ quán trả lời trong chat 2026-12-07: DOC-04 câu 46–48, DOC-06 câu 19, 20): KHO-SCR-001 phiếu cũ có cột "Hàng của dòng" (đã dùng hay chưa); dòng đã dùng thì nút Sửa tổng tiền khoá và hiện "Hàng của dòng này đã được dùng, không sửa được tổng tiền."; sửa xong báo giá lô đã tính lại (dữ liệu giả: phiếu 02/12 đã dùng, phiếu 06/12 chưa dùng). TT-SCR-002: còn món Chờ pha thì khung báo chặn thay cho lời nhắc, ô số đếm khoá, bấm Chốt ca báo lỗi; bản phác có nút "Giả lập: đã pha xong hết" để thử tiếp. Số màn vẫn 24.
- Bản 0.13 (chủ quán quyết sửa trong chat 2026-12-08: "quyết sửa doc 6 và 19", khớp DOC-07 đã duyệt, mục 7 câu 1, 2, 4, 5, 6, 52, 61, 68, 71, 77, 88, 91): DON-SCR-001 nút Báo hết mọi người đăng nhập đều thấy (CR-013, MENU-AC-058), nút Mở bán lại trong hộp chỉ người có quyền; thêm chữ thông báo MENU-SCR-002 (thiếu bước làm, nguyên liệu ngoài danh mục, tên nguyên liệu trùng, tuỳ chọn sai số), TT-SCR-001 (không đồng ý, tự duyệt), CA-SCR-006 (mật khẩu mới sai), KHO-SCR-001, 002, 003 ("Số không hợp lệ."); CA-SCR-001 trống mật khẩu hoặc người chịu trách nhiệm thì nút Mở ca mờ; việc riêng quản trị ngoài cấp quyền báo "Chỉ Quản trị làm được việc này." (CA-SCR-002, DON-SCR-005, TT-SCR-004). Số màn vẫn 24.
- Công tắc vai (bản 0.11): menu bên trái (hoặc nút Menu ở màn hẹp) có ô chọn "Vai đang xem": Nhân viên (không có việc 14, không có việc 16) · Nhân viên có việc 14 (thấy tiền vốn, chưa có việc 16) · Quản trị (thấy tất cả). Mở thẳng một vai bằng địa chỉ `index.html?vai=nv`, `?vai=v14`, `?vai=qt` (thêm `#ID` để vào màn). Công tắc chỉ để xem thử hai chế độ; bản thật theo quyền thật ở CA-SCR-003. Bản 0.13: hai vai nhân viên chưa có việc 4 nên hộp Báo hết không hiện nút Mở bán lại; màn chỉ quản trị dùng hiện dòng từ chối khi xem ở vai nhân viên.
- Lý do (chat 2026-12-04, theo CA-BR-005): chọn bằng ô từ danh sách quản trị cấu hình, ô Khác thì nhập. Ô lý do và nút chỉ hiện hoặc mở khi cần (lệch tiền, trả sau, tặng, thiếu nguyên liệu).
- Nơi lưu: [tai-lieu/prototype/index.html](prototype/index.html), mở bằng trình duyệt; một file, mỗi màn hình có địa chỉ `#ID`.

## 2. Danh sách màn hình

| ID | Tên màn hình | Mục đích | Tác nhân | Ưu tiên (MoSCoW) | File / Link bản vẽ | Trace | Duyệt |
|---|---|---|---|---|---|---|---|
| CA-SCR-001 | Mở ca | Đăng nhập bằng tài khoản, mật khẩu và mở ca | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#CA-SCR-001) | CA-UC-001 |  |
| DON-SCR-001 | Bán hàng | Ghi đơn tại quán (một hoặc nhiều bàn; bàn có khách thì chọn nhóm) hoặc mang đi; đánh dấu từng nhóm về | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#DON-SCR-001) | DON-UC-001, DON-UC-003 |  |
| DON-SCR-002 | Thu tiền (hộp nổi) | Thu tiền mặt, chuyển khoản, kết hợp hoặc trả sau (hộp nổi trên DON-SCR-001) | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#DON-SCR-002) | DON-UC-001 |  |
| DON-SCR-003 | Hàng chờ pha | Xem công thức, đánh dấu món xong, ghi làm lại, lỗi tạm thời (hộp nổi trên DON-SCR-001) | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#DON-SCR-003) | DON-UC-002 |  |
| DON-SCR-004 | Chọn cho món | Chọn đường, đá, topping, ghi chú riêng cho từng món (hộp nổi trên DON-SCR-001) | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#DON-SCR-004) | DON-UC-001 |  |
| DON-SCR-005 | Mẫu phiếu in | Sửa chữ cố định của hoá đơn và phiếu pha | ACT-001 | Must | [bản vẽ](prototype/index.html#DON-SCR-005) | DON-UC-006 |  |
| DON-SCR-006 | Tổng quan quán | Màn chỉ xem: 12 bàn (trống hay có khách, giờ vào, thời gian ngồi, tiền), đơn chờ pha, đơn chưa thu, ca đang mở và tiền mặt dự kiến, món đang hết, nguyên liệu sắp hết | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#DON-SCR-006) | DON-UC-007, DON-UC-003 |  |
| CA-SCR-002 | Tài khoản | Quản trị tạo, khoá tài khoản, đặt lại mật khẩu | ACT-001 | Must | [bản vẽ](prototype/index.html#CA-SCR-002) | CA-UC-003 |  |
| CA-SCR-003 | Quyền của nhân viên | Cấp, thu hồi từng quyền (hộp nổi trên CA-SCR-002) | Cấp, thu hồi từng quyền, gồm việc 14 "xem tiền vốn" (mặc định không tích; hộp nổi trên CA-SCR-002) | Must | [bản vẽ](prototype/index.html#CA-SCR-003) | CA-UC-006 |  |
| CA-SCR-004 | Lịch sử thao tác | Tra ai làm gì, lúc nào | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Must | [bản vẽ](prototype/index.html#CA-SCR-004) | CA-UC-004 |  |
| CA-SCR-005 | Danh sách lý do | Cấu hình lý do theo loại thao tác | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Must | [bản vẽ](prototype/index.html#CA-SCR-005) | CA-UC-005 |  |
| CA-SCR-006 | Đổi mật khẩu | Người dùng tự đổi mật khẩu của mình (hộp nổi trên DON-SCR-001) | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#CA-SCR-006) | CA-UC-001 |  |
| KHO-SCR-001 | Nhập hàng | Ghi phiếu nhập | Ghi phiếu nhập: chỉ số lượng và tổng tiền, đơn giá chỉ hiện cho quản trị và việc 14; xem lại phiếu cũ, sửa tổng tiền bằng dòng điều chỉnh kèm lý do khi lô chưa được dùng (đã dùng thì khoá nút) | Must | [bản vẽ](prototype/index.html#KHO-SCR-001) | KHO-UC-001 |  |
| KHO-SCR-002 | Hao hụt, dùng thêm | Ghi lượng mất hoặc dùng ngoài công thức (hộp nổi trên DON-SCR-001) | Ghi lượng mất hoặc dùng ngoài công thức; cột giá trị chỉ hiện cho quản trị và việc 14 (hộp nổi trên DON-SCR-001) | Must | [bản vẽ](prototype/index.html#KHO-SCR-002) | KHO-UC-003 |  |
| KHO-SCR-003 | Đối soát | Đếm thực và điều chỉnh tồn | Đếm thực và điều chỉnh tồn; xác nhận số đếm khi chốt ca (việc 9); chênh quy ra tiền chỉ hiện cho quản trị và việc 14 | Must | [bản vẽ](prototype/index.html#KHO-SCR-003) | KHO-UC-004 |  |
| KHO-SCR-004 | Mức cho phép | Đặt cách kiểm soát và mức theo nhóm hoặc nguyên liệu | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Must | [bản vẽ](prototype/index.html#KHO-SCR-004) | KHO-UC-008 |  |
| KHO-SCR-005 | Báo cuối ngày | Báo nguyên liệu tự kiểm soát (hộp nổi trên DON-SCR-001) | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#KHO-SCR-005) | KHO-UC-009 |  |
| MENU-SCR-001 | Món và giá | Thêm, sửa, tạm ngừng món | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Must | [bản vẽ](prototype/index.html#MENU-SCR-001) | MENU-UC-001 |  |
| MENU-SCR-002 | Công thức món | Định lượng, các bước, tuỳ chọn gia giảm (hộp nổi trên MENU-SCR-001) | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Must | [bản vẽ](prototype/index.html#MENU-SCR-002) | MENU-UC-002 |  |
| MENU-SCR-003 | Báo hết | Báo hết món, nguyên liệu và mở bán lại (hộp nổi trên DON-SCR-001) | Báo hết: mọi người đăng nhập; mở bán lại: quản trị hoặc người có quyền (CA-BR-006) | Must | [bản vẽ](prototype/index.html#MENU-SCR-003) | MENU-UC-005 |  |
| TT-SCR-001 | Ghi khoản chi | Ghi tiền chi từ quỹ ca (hộp nổi trên DON-SCR-001) | ACT-001, ACT-002 | Must | [bản vẽ](prototype/index.html#TT-SCR-001) | TT-UC-001 |  |
| TT-SCR-002 | Chốt ca | Đếm tiền, đối soát quỹ, đóng ca (hộp nổi trên DON-SCR-001) | Đếm tiền, đối soát quỹ; đếm nguyên liệu ở bảng số lượng (không có số tiền nào; còn món Chờ pha thì không cho đếm và chốt ca); đóng ca (hộp nổi trên DON-SCR-001) | Must | [bản vẽ](prototype/index.html#TT-SCR-002) | TT-UC-002 |  |
| TT-SCR-003 | Báo cáo ngày | Xem số liệu cả ngày, gộp các ca đã chốt | Xem số liệu cả ngày, gộp các ca đã chốt; mọi người xem số lượng đã bán và doanh thu, phần còn lại cần việc 16 | Mọi người đăng nhập (số lượng đã bán, doanh thu); ACT-001 hoặc nhân viên được cấp việc 16 (phần còn lại) | [bản vẽ](prototype/index.html#TT-SCR-003) | TT-UC-004 |  |
| TT-SCR-004 | Tài khoản nhận chuyển khoản | Khai tối đa 3 tài khoản nhận tiền (hộp nổi trên CA-SCR-002) (hộp nổi trên CA-SCR-002) | ACT-001 | Must | [bản vẽ](prototype/index.html#TT-SCR-004) | TT-UC-005 |  |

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
| DON-UC-001 | AF-10 | DON-SCR-001 |
| DON-UC-001 | 4 | DON-SCR-002 |
| DON-UC-001 | 5 | DON-SCR-002 |
| DON-UC-001 | 7 | DON-SCR-002 |
| DON-UC-002 | 2 | DON-SCR-003 |
| DON-UC-002 | 5 | DON-SCR-003 |
| DON-UC-003 | 3 | DON-SCR-006 |
| DON-UC-003 | AF-1 | DON-SCR-001 |
| DON-UC-006 | 1 | DON-SCR-005 |
| DON-UC-006 | 3 | DON-SCR-005 |
| DON-UC-006 | 5 | DON-SCR-005 |
| DON-UC-007 | 1 | DON-SCR-001 |
| DON-UC-007 | AF-1 | DON-SCR-006 |
| DON-UC-007 | AF-2 | DON-SCR-006 |
| KHO-UC-001 | 1 | KHO-SCR-001 |
| KHO-UC-001 | 2 | KHO-SCR-001 |
| KHO-UC-001 | 5 | KHO-SCR-001 |
| KHO-UC-001 | AF-4 | KHO-SCR-001 |
| KHO-UC-001 | EF-3 | KHO-SCR-001 |
| KHO-UC-003 | 1 | KHO-SCR-002 |
| KHO-UC-003 | 2 | KHO-SCR-002 |
| KHO-UC-003 | 3 | KHO-SCR-002 |
| KHO-UC-004 | 1 | KHO-SCR-003 |
| KHO-UC-004 | 3 | KHO-SCR-003 |
| KHO-UC-004 | 6 | KHO-SCR-003 |
| KHO-UC-004 | 7 | KHO-SCR-003 |
| KHO-UC-004 | AF-4 | KHO-SCR-003 |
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
| TT-UC-002 | 5a | TT-SCR-002 |
| TT-UC-002 | 5b | TT-SCR-002 |
| TT-UC-002 | 5c | TT-SCR-002 |
| TT-UC-002 | 5d | TT-SCR-002 |
| TT-UC-002 | 5e | TT-SCR-002 |
| TT-UC-002 | 6 | TT-SCR-002 |
| TT-UC-002 | AF-5 | TT-SCR-002 |
| TT-UC-002 | AF-6 | TT-SCR-002 |
| TT-UC-002 | EF-4 | TT-SCR-002 |
| TT-UC-004 | 1 | TT-SCR-003 |
| TT-UC-004 | AF-3 | TT-SCR-003 |
| TT-UC-005 | 1 | TT-SCR-004 |
| TT-UC-005 | 3 | TT-SCR-004 |
| TT-UC-005 | 5 | TT-SCR-004 |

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

### DON-SCR-005 — Mẫu phiếu in

[Mở bản vẽ](prototype/index.html#DON-SCR-005)

### DON-SCR-006 — Tổng quan quán

[Mở bản vẽ](prototype/index.html#DON-SCR-006)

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

### TT-SCR-003 — Báo cáo ngày

[Mở bản vẽ](prototype/index.html#TT-SCR-003)

### TT-SCR-004 — Tài khoản nhận chuyển khoản

[Mở bản vẽ](prototype/index.html#TT-SCR-004)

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
  DONSCR001["DON-SCR-001 Bán hàng"] -- "Tổng quan" --> DONSCR006["DON-SCR-006 Tổng quan quán"]
  DONSCR002["DON-SCR-002 Thu tiền (hộp nổi)"] -- "Xác nhận đã thu" --> DONSCR003["DON-SCR-003 Hàng chờ pha"]
  DONSCR002["DON-SCR-002 Thu tiền (hộp nổi)"] -- "Quay lại" --> DONSCR001["DON-SCR-001 Bán hàng"]
  DONSCR004["DON-SCR-004 Chọn cho món"] -- "Xoá dòng" --> DONSCR001["DON-SCR-001 Bán hàng"]
  DONSCR006["DON-SCR-006 Tổng quan quán"] -- "Ghi đơn cho bàn" --> DONSCR001["DON-SCR-001 Bán hàng"]
  DONSCR006["DON-SCR-006 Tổng quan quán"] -- "Mở Chờ pha" --> DONSCR003["DON-SCR-003 Hàng chờ pha"]
  DONSCR006["DON-SCR-006 Tổng quan quán"] -- "Về Bán hàng" --> DONSCR001["DON-SCR-001 Bán hàng"]
  CASCR002["CA-SCR-002 Tài khoản"] -- "Phân quyền" --> CASCR003["CA-SCR-003 Quyền của nhân viên"]
  CASCR002["CA-SCR-002 Tài khoản"] -- "Tài khoản nhận chuyển khoản" --> TTSCR004["TT-SCR-004 Tài khoản nhận chuyển khoản"]
  CASCR003["CA-SCR-003 Quyền của nhân viên"] -- "Lưu quyền" --> CASCR002["CA-SCR-002 Tài khoản"]
  CASCR006["CA-SCR-006 Đổi mật khẩu"] -- "Đổi mật khẩu" --> DONSCR001["DON-SCR-001 Bán hàng"]
  MENUSCR001["MENU-SCR-001 Món và giá"] -- "Công thức" --> MENUSCR002["MENU-SCR-002 Công thức món"]
  MENUSCR002["MENU-SCR-002 Công thức món"] -- "Quay lại" --> MENUSCR001["MENU-SCR-001 Món và giá"]
  TTSCR002["TT-SCR-002 Chốt ca"] -- "Chốt ca" --> CASCR001["CA-SCR-001 Mở ca"]
  TTSCR002["TT-SCR-002 Chốt ca"] -- "Mở Chờ pha" --> DONSCR003["DON-SCR-003 Hàng chờ pha"]
  TTSCR002["TT-SCR-002 Chốt ca"] -- "Báo ngay" --> KHOSCR005["KHO-SCR-005 Báo cuối ngày"]
  TTSCR004["TT-SCR-004 Tài khoản nhận chuyển khoản"] -- "Đóng" --> CASCR002["CA-SCR-002 Tài khoản"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Bán hàng" --> DONSCR006["DON-SCR-006 Tổng quan quán"]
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
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Quản trị" --> DONSCR005["DON-SCR-005 Mẫu phiếu in"]
  CASCR001["CA-SCR-001 Mở ca"] -- "Menu Quản trị" --> TTSCR003["TT-SCR-003 Báo cáo ngày"]
```

## 5. Chi tiết màn hình

### CA-SCR-001 — Mở ca

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Tên tài khoản | Chữ không dấu và số, tự viết hoa | Có | 4–20 ký tự (gồm mốc), không khoảng trắng | CA-BR-008 |
| Mật khẩu | Ẩn ký tự, nút con mắt để xem / ẩn | Có | 6–50 ký tự (gồm mốc); trống thì nút Mở ca mờ, không hiện chữ, không tính là một lần sai | CA-BR-008, CA-FR-001 |
| Người chịu trách nhiệm ca | Chọn nhiều | Có | Ít nhất 1 người; bỏ hết thì nút Mở ca mờ, không hiện chữ | CA-BR-002, CA-FR-006 |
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
| Số bàn | Ô chọn 1–12, chọn một hoặc nhiều bàn (nhóm đông ghép bàn) | Khi tại quán | Ít nhất 1 bàn | DON-BR-003, DON-BR-010 |
| Món, số lượng | Bấm chọn | Có | Món phải có công thức, chưa báo hết | MENU-BR-002, MENU-BR-007 |
| Tuỳ chọn gia giảm | Chọn theo món | Không | Không chọn thì dùng mặc định | MENU-BR-006 |
| Tặng | Đánh dấu dòng + loại tặng | Không | Giá 0đ, bắt buộc loại tặng | DON-BR-006 |
| Thiếu nguyên liệu | Ghi trên dòng món | Không | Khách đồng ý mới bán | DON-BR-008 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |
| Ô bàn | Ô chọn; bàn đang có khách được tô màu và ghi số phút ngồi | — | Cùng dữ liệu với DON-SCR-006 (DON-FR-068) | DON-BR-010 |
| Chọn nhóm khi bàn có khách | Ô chọn một: gọi thêm cho nhóm đang ngồi (hiện bàn, giờ vào, số phút) hoặc nhóm mới ngồi chung | Khi bàn đã chọn đang có khách | Bàn chỉ có một nhóm thì chọn sẵn "gọi thêm" (đề xuất, DOC-05 câu 36); nhóm mới có giờ vào riêng | DON-BR-010 |
| Danh sách nhóm của bàn | Chỉ xem: đơn và tiền từng nhóm, nút "Nhóm (tên) về" | — | Hiện khi bàn đã chọn đang có khách | DON-BR-010 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Bấm món / bấm dòng đơn | ACT-001, ACT-002 | Mở hộp chọn cho riêng món đó | DON-SCR-004 |
| Thu tiền | ACT-001, ACT-002 | Mở hộp thu tiền | DON-SCR-002 |
| Chờ pha | ACT-001, ACT-002 | Mở hộp hàng chờ | DON-SCR-003 |
| Báo hết | ACT-001, ACT-002 (mọi người đăng nhập, không cần quyền; CR-013) | Mở hộp Báo hết; trong hộp, nút Mở bán lại chỉ hiện cho quản trị hoặc người có quyền | MENU-SCR-003 |
| Ghi chi | ACT-001, ACT-002 | Mở hộp | TT-SCR-001 |
| Hao hụt | ACT-001, ACT-002 | Mở hộp | KHO-SCR-002 |
| Báo cuối ngày | ACT-001, ACT-002 | Mở hộp | KHO-SCR-005 |
| Chốt ca | ACT-001, ACT-002 | Mở hộp | TT-SCR-002 |
| Huỷ đơn | ACT-001, ACT-002 | Chọn lý do, ghi Đã huỷ | DON-SCR-001 |
| Đổi mật khẩu | ACT-001, ACT-002 | Mở hộp | CA-SCR-006 |
| Tổng quan | ACT-001, ACT-002 | Mở màn Tổng quan quán | DON-SCR-006 |
| Nhóm (tên) về | ACT-001, ACT-002 | Ghi giờ ra cho nhóm; bàn chỉ Trống khi không còn nhóm nào chưa về; còn đơn chưa thu thì chặn (đề xuất, DOC-05 câu 35) | DON-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Chưa có ca mở | Chưa mở ca. Hãy mở ca trước khi bán. | lỗi | CA-BR-004 |
| Món chưa có công thức | Món chưa có công thức, chưa bán được. | lỗi | MENU-BR-002 |
| Món đã báo hết | Món đang báo hết. | lỗi | MENU-BR-007 |
| Nguyên liệu đã báo hết | Thiếu nguyên liệu. Hỏi khách trước khi bán. | cảnh báo | DON-BR-008 |
| Mất internet | Mất mạng: đơn lưu trên máy quầy, chờ đồng bộ. | cảnh báo | DON-UC-001 AF-2 |
| Chưa chọn bàn (tại quán) | Chọn ít nhất một bàn. | cảnh báo | DON-UC-001 bước 1 |
| Bàn có khách, chưa chọn nhóm | Bàn đang có khách. Chọn gọi thêm cho một nhóm hoặc nhóm mới ngồi chung. | cảnh báo | DON-UC-001 AF-10 (đề xuất, DOC-06 DON-FR-056) |
| Nhóm về còn đơn chưa thu | Bàn còn đơn chưa thu tiền. Thu tiền trước khi đánh dấu trống. | cảnh báo | DON-BR-002, DON-FR-069 |
| Nhóm về, bàn trống | Bàn (số) đã trống. Đã ghi giờ ra. | thành công | DON-UC-003 bước 4 |
| Nhóm về, bàn còn nhóm khác | Nhóm (tên) đã về. Đã ghi giờ ra. Bàn (số) vẫn còn nhóm khác. | thành công | DON-UC-003 AF-1 (đề xuất) |

### DON-SCR-002 — Thu tiền (hộp nổi)

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Cách trả | Tiền mặt / Chuyển khoản / Kết hợp / Trả sau | Có |  | TT-BR-003 |
| Tiền khách đưa | Số tiền (đ) | Khi có tiền mặt | Không nhỏ hơn phần tiền mặt phải trả | TT-BR-001 |
| Tài khoản nhận | Chọn | Khi chuyển khoản | Người thu xác nhận | TT-BR-002 |
| Lý do trả sau | Chọn danh sách | Khi trả sau | Theo cài đặt | DON-BR-002, CA-BR-005 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |
| Tài khoản nhận | Ô chọn một | Khi chuyển khoản | Trong tối đa 3 tài khoản quản trị đã khai | TT-BR-002 |
| In hoá đơn, In lại | Nút | Không | In theo mẫu; in lại có chữ "In lại"; in cả khi mất internet | DON-BR-009 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Xác nhận đã thu | ACT-001, ACT-002 | Cấp mã đơn, vào hàng chờ pha | DON-SCR-003 |
| Quay lại | ACT-001, ACT-002 | Về đơn đang ghi | DON-SCR-001 |
| In hoá đơn | ACT-001, ACT-002 | Gửi máy in | DON-SCR-002 |
| In lại | ACT-001, ACT-002 | In lại có chữ In lại | DON-SCR-002 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Đưa thiếu tiền | Còn thiếu (số tiền). | lỗi | TT-BR-001 |
| Chuyển khoản chưa về | Chưa thấy tiền về thì chưa xác nhận. | cảnh báo | TT-BR-002 |
| Thu xong | Đã thu. Mã đơn (mã). Thối (số tiền). | thành công | DON-BR-003, TT-BR-001 |
| Máy in không trả lời | Không in được: máy in không trả lời. Đơn vẫn lưu. | lỗi | DON-BR-009 |

### DON-SCR-003 — Hàng chờ pha

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Món chờ pha | Danh sách theo giờ | — | Chỉ đơn được phép pha | DON-BR-001, DON-BR-002 |
| Cách pha | Khung phải, hiện cùng lúc với danh sách bên trái | — | Công thức thực gồm tuỳ chọn của dòng món | MENU-BR-002, MENU-BR-006 |
| Lý do làm lại | Chọn danh sách | Khi làm lại | Gắn đơn gốc, không ra bill | DON-BR-007 |
| Lỗi tạm thời | Chọn trường hợp + ghi chú | Khi ghi lỗi | Phải đóng trước khi chốt ca | DON-BR-005 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |
| Công thức tạm | Chọn nguyên liệu, nhập lượng | Khi món thiếu công thức | Chỉ cho dòng món này, không thêm vào menu | MENU-BR-002, KHO-BR-008 |
| In phiếu pha | Nút | Không | In theo mẫu; máy in lỗi thì món vẫn ở hàng chờ | DON-BR-009 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Xong | ACT-001, ACT-002 | Ghi giờ, người pha | DON-SCR-003 |
| Làm lại | ACT-001, ACT-002 | Ghi bản ghi làm lại | DON-SCR-003 |
| Huỷ món | ACT-001, ACT-002 | Chọn lý do, hoàn tiền | DON-SCR-003 |
| Ghi lỗi tạm thời | ACT-001, ACT-002 | Ghi lỗi | DON-SCR-003 |
| Ghi công thức tạm | ACT-001, ACT-002 | Công thức dùng cho dòng này | DON-SCR-003 |
| In phiếu pha | ACT-001, ACT-002 | Gửi máy in | DON-SCR-003 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Đơn chưa thu | Đơn chưa thu tiền, chưa pha được. | lỗi | DON-BR-002 |
| Đánh dấu xong | Đã xong. | thành công | DON-UC-002 |
| Máy in không trả lời | Không in được. Món vẫn ở hàng chờ. | lỗi | DON-BR-009 |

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

### DON-SCR-005 — Mẫu phiếu in

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Mẫu | Ô chọn một: Hoá đơn / Phiếu pha | Có |  | DON-BR-009 |
| Dòng chữ cố định | Chữ nhiều dòng | Không | Chỉ sửa chữ cố định, không sửa phần số liệu | DON-BR-009 |
| Xem trước | Khung khổ 80 mm | — | Hiện lại khi sửa | DON-BR-009 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Lưu mẫu | ACT-001 | Ghi người, giờ, nội dung trước và sau; áp cho phiếu in sau giờ lưu | DON-SCR-005 |
| Bỏ thay đổi | ACT-001 | Giữ mẫu cũ | DON-SCR-005 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Lưu xong | Đã lưu mẫu. Áp cho phiếu in từ bây giờ. | thành công | DON-BR-009 |
| Không phải quản trị | Chỉ Quản trị làm được việc này. | lỗi | CA-BR-007, CA-FR-034 |

### DON-SCR-006 — Tổng quan quán

Màn chỉ xem (DON-FR-066): số liệu không sửa được ở đây; chỉ khung chi tiết của một bàn có nút ghi đơn và đánh dấu nhóm về (DON-FR-067).

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Bàn 1–12 | Ô bấm, tô màu: Trống / Có khách | — | Bàn có khách ghi số nhóm, giờ vào, thời gian ngồi (từ giờ vào sớm nhất của nhóm còn ngồi), tiền các đơn của bàn, tách phần chưa thu; chỉ trong phần mềm của quán (đề xuất, DOC-04 câu 45) | DON-BR-010 |
| Chi tiết bàn | Chỉ xem, hiện khi bấm một bàn | — | Các nhóm đang ngồi (giờ vào, đơn, tiền), nhóm đã về (giờ ra) | DON-BR-010 |
| Chờ pha | Chỉ xem | — | Số đơn và số món đang chờ pha | DON-FR-061 |
| Chưa thu | Chỉ xem | — | Số đơn và tổng tiền còn phải thu của ca đang mở (Chờ thanh toán, trả sau) | DON-BR-002 |
| Ca đang mở | Chỉ xem | — | Người chịu trách nhiệm, giờ mở; chưa mở ca thì ghi "Chưa mở ca" | CA-BR-004 |
| Tiền mặt dự kiến | Chỉ xem | — | Đầu ca + thu tiền mặt − chi tiền mặt tới lúc xem; mọi người đang đăng nhập đều xem, không có trường hợp ẩn (DOC-05 câu 34; CR-026) | TT-BR-004, DON-FR-063 |
| Món đang hết | Danh sách | — | Món và nguyên liệu đang báo hết | MENU-BR-007 |
| Nguyên liệu sắp hết | Danh sách | — | Từ cảnh báo của KHO-UC-005; chưa có thì để trống | KHO-BR-013 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Bấm một bàn | ACT-001, ACT-002 | Hiện nhóm và đơn của bàn | DON-SCR-006 |
| Ghi đơn cho bàn | ACT-001, ACT-002 | Mở màn Bán hàng với bàn đã chọn sẵn | DON-SCR-001 |
| Nhóm (tên) về | ACT-001, ACT-002 | Ghi giờ ra cho nhóm; bàn chỉ Trống khi không còn nhóm nào chưa về | DON-SCR-006 |
| Mở lại (nhóm về nhầm) | ACT-001, ACT-002 (mọi nhân viên, không cần cấp quyền) | Chọn lý do theo danh sách; nhóm ngồi lại, giữ giờ ra cũ trong nhật ký (DOC-05 câu 37) | DON-SCR-006 |
| Mở Chờ pha | ACT-001, ACT-002 | Mở màn hàng chờ pha | DON-SCR-003 |
| Về Bán hàng | ACT-001, ACT-002 | Mở màn Bán hàng | DON-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Bàn trống | Bàn (số) trống. | thành công | DON-UC-003 |
| Nhóm về, bàn trống | Bàn (số) đã trống. Đã ghi giờ ra. | thành công | DON-UC-003 bước 4 |
| Nhóm về, bàn còn nhóm khác | Nhóm (tên) đã về. Đã ghi giờ ra. Bàn (số) vẫn còn nhóm khác. | thành công | DON-UC-003 AF-1 (đề xuất) |
| Nhóm về còn đơn chưa thu | Bàn còn đơn chưa thu tiền. Thu tiền trước khi đánh dấu trống. | cảnh báo | DON-BR-002, DON-FR-069 |
| Chưa mở ca | Chưa mở ca. | cảnh báo | DON-FR-063 |
| Mở lại nhóm | Đã mở lại nhóm (tên). | cảnh báo | DON-FR-070 |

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
| Tài khoản nhận chuyển khoản | ACT-001 | Mở hộp khai tài khoản nhận | TT-SCR-004 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Sai quy tắc | Tên 4–20 chữ không dấu hoặc số; mật khẩu 6–50 ký tự và hai lần phải khớp. | lỗi | CA-BR-008 |
| Khoá quản trị cuối | Phải còn ít nhất một Quản trị. | lỗi | CA-UC-003 EF-3 |
| Không phải quản trị | Chỉ Quản trị làm được việc này. | lỗi | CA-BR-007, CA-FR-034 |

### CA-SCR-003 — Quyền của nhân viên

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Từng quyền | Bật / tắt | Không | Không có các việc cấm cấp; tài khoản mới chưa có quyền nào | CA-BR-006, CA-BR-007 |
| Xem tiền vốn (việc 14) | Bật / tắt, đặt riêng trong một khung có chú thích | Không | Mặc định tắt. Chú thích: giá nhập đã lưu (đơn giá, giá lô, tiền phiếu nhập cũ), giá vốn món, lãi gộp, tiền nguyên liệu, chênh đối soát quy ra tiền, báo cáo tiền vốn; người được cấp thấy toàn bộ tiền vốn ở mọi màn | CA-BR-003, CA-BR-010, CA-FR-031, CA-FR-036 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Lưu quyền | ACT-001 | Ghi người, giờ | CA-SCR-002 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Không phải quản trị (cấp, thu hồi quyền) | Chỉ Quản trị được cấp quyền. | lỗi | CA-BR-007, CA-FR-034 |
| Bật việc 14 | Nhân viên (tên) sẽ thấy giá nhập, giá vốn, lãi gộp và mọi số tiền vốn ở mọi màn. | cảnh báo | CA-BR-010, CA-UC-006 bước 2 (câu chữ: đề xuất) |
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
| Mật khẩu mới, nhập lại | Ẩn ký tự, có nút con mắt | Có | 6–50 ký tự (gồm mốc), hai lần khớp; được trùng mật khẩu cũ | CA-BR-008, CA-BR-009 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Đổi mật khẩu | ACT-001, ACT-002 | Lưu mật khẩu mới | DON-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Mật khẩu cũ sai | Mật khẩu cũ không đúng. | lỗi | CA-BR-009 |
| Mật khẩu mới sai độ dài hoặc nhập lại không khớp | Mật khẩu 6–50 ký tự và hai lần phải khớp. | lỗi | CA-BR-008, CA-FR-009 |
| Đổi xong | Đã đổi mật khẩu. | thành công | CA-BR-009 |

### KHO-SCR-001 — Nhập hàng

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Ngày, nơi mua | Ngày, chữ | Có |  | CA-BR-001 |
| Mặt hàng | Ô chọn một | Có | Mặt hàng đã khai | KHO-BR-004 |
| Số lượng theo đơn vị mua | Số | Có | Số dương; có quy đổi | KHO-BR-004 |
| Số trái, tổng kg (trái cây) | Số | Khi là trái cây |  | KHO-BR-005 |
| Tổng tiền đã trả | Số tiền (đ) | Có | Số dương; người có việc 8 chỉ nhập số lượng và tổng tiền | MENU-BR-004, CA-BR-010 |
| Quy đổi | Chỉ xem | — | Lượng quy đổi về đơn vị gốc, hiện cho mọi người nhập | KHO-BR-004, KHO-FR-006 |
| Hệ số quy đổi (khi đơn vị mua chưa có quy đổi) | Số: 1 đơn vị mua = (số) đơn vị gốc | Khi khai | Lớn hơn 0; quản trị hoặc người có việc 6 | KHO-BR-004, KHO-FR-005 |
| Đơn giá theo đơn vị gốc | Chỉ xem, cột và dòng xem trước | — | Chỉ quản trị và người có việc 14; người khác không thấy | CA-BR-010, KHO-FR-006, CA-FR-036 |
| Phiếu cũ | Chỉ xem, mở bằng nút Xem phiếu cũ | — | Mặt hàng, số lượng, đơn vị mua, tổng tiền đã trả từng dòng, hàng của dòng đã dùng hay chưa; đơn giá chỉ cho việc 14 | KHO-BR-001, KHO-FR-057 |
| Tổng tiền mới | Số tiền (đ) | Có, khi sửa | Số dương; chỉ khi lô của dòng chưa được dùng; ghi bằng dòng điều chỉnh, không sửa dòng cũ; giá lô tính lại | KHO-BR-001, KHO-FR-010, KHO-FR-057 |
| Ô chọn lý do (sửa tổng tiền) | Ô chọn theo danh sách cấu hình loại "Điều chỉnh kho", thêm ô Khác; chọn Khác thì hiện ô nhập | Có | Chưa chọn lý do hoặc Khác chưa nhập thì nút ghi mờ, không hiện chữ | CA-BR-005, KHO-FR-010 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Thêm dòng | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Thêm một dòng vào phiếu đang ghi | KHO-SCR-001 |
| Xác nhận phiếu | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Ghi lô, chỉ ghi thêm | KHO-SCR-001 |
| Xem phiếu cũ | Người có việc 8 | Hiện phiếu nhập cũ (không đơn giá nếu không có việc 14) | KHO-SCR-001 |
| Sửa tổng tiền | Người có việc 8; nút khoá khi lô của dòng đã được dùng | Mở khung nhập tổng tiền mới và lý do | KHO-SCR-001 |
| Ghi dòng điều chỉnh | Người có việc 8 | Ghi dòng điều chỉnh tiền kèm lý do; dòng cũ giữ nguyên; giá lô tính lại | KHO-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Số sai | Số lượng và tiền phải lớn hơn 0. | lỗi | KHO-UC-001 EF-1 |
| Chưa có quy đổi | Chưa khai quy đổi cho đơn vị này. | cảnh báo | KHO-BR-004 |
| Hệ số sai (0, âm) | Số không hợp lệ. | lỗi | KHO-FR-005 |
| Thêm dòng xong | Đã thêm dòng. Bấm Xác nhận phiếu để ghi. | thành công | KHO-UC-001 bước 2 (câu chữ: đề xuất) |
| Lưu xong | Đã ghi phiếu nhập. | thành công | KHO-BR-001 |
| Sửa tổng tiền xong | Đã ghi dòng điều chỉnh tiền kèm lý do. Dòng cũ giữ nguyên. Giá lô đã tính lại. | thành công | KHO-UC-001 AF-4, KHO-FR-057 |
| Lô đã dùng | Hàng của dòng này đã được dùng, không sửa được tổng tiền. | lỗi | KHO-UC-001 EF-3, KHO-FR-057 (DOC-06 câu 19) |
| Không có quyền việc 8 | Bạn không có quyền làm việc này. | lỗi | KHO-FR-057, CA-BR-003 |

### KHO-SCR-002 — Hao hụt, dùng thêm

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Nguyên liệu hoặc món | Chọn | Có | Trừ loại nhân viên tự kiểm soát | KHO-BR-016 |
| Số lượng | Số | Có | Lớn hơn 0 | KHO-BR-007 |
| Đơn liên quan | Chọn | Không |  | KHO-BR-007 |
| Lý do | Chọn danh sách | Theo cài đặt |  | KHO-BR-007, CA-BR-005 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |
| Giá trị (dòng đang ghi và cột "Giá trị" của bảng "Đã ghi trong ca") | Chỉ xem | — | Lượng × giá lô đang dùng; chỉ quản trị và người có việc 14, người khác không thấy cột này, vẫn thấy lượng | CA-BR-010, KHO-FR-015, CA-FR-036 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Ghi | ACT-001, ACT-002 | Trừ kho, vào danh sách cho quản trị | KHO-SCR-002 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Thiếu lý do | Chọn lý do. | lỗi | CA-BR-005 |
| Số lượng sai (0, âm) | Số không hợp lệ. | lỗi | KHO-FR-014 |
| Ghi xong | Đã ghi. | thành công | KHO-BR-008 |

### KHO-SCR-003 — Đối soát

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Danh sách số đếm khi chốt ca chờ xác nhận | Chỉ xem, mỗi nguyên liệu một dòng (số đếm mới nhất) | — | Nguyên liệu, ca, giờ đếm, người đếm, còn theo hệ thống, số đếm, chênh (đánh dấu vượt mức); số đếm cũ hơn của cùng nguyên liệu chỉ lưu | KHO-BR-019, KHO-FR-054 |
| Chênh quy ra tiền | Chỉ xem, cột | — | Lượng chênh × đơn giá theo đơn vị gốc của lô đang dùng; chỉ quản trị và người có việc 14 | CA-BR-010, KHO-FR-056 |
| Lý do của nhân viên | Ô chọn một trong danh sách loại "chênh số đếm khi chốt ca" | Có, khi xác nhận | Người có việc 9 giữ hoặc đổi lý do | KHO-BR-019, CA-BR-005 |
| Số đếm thực (đối soát theo lịch) | Số, 1 chữ số thập phân | Có | Đơn vị gốc hoặc đơn vị mua | KHO-BR-011, KHO-BR-012 |
| Lý do chênh (đối soát theo lịch) | Chọn danh sách | Khi vượt mức | Không tắt được | KHO-BR-002, KHO-BR-015 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Xác nhận (một nguyên liệu) | Người có việc 9 (CA-BR-006) | Ghi dòng điều chỉnh bằng chênh tính theo tồn tính tại giờ đếm; số đếm cũ hơn của cùng nguyên liệu đánh dấu "không dùng" | KHO-SCR-003 |
| Xác nhận tất cả | Người có việc 9 (CA-BR-006) | Như trên cho mọi dòng chờ | KHO-SCR-003 |
| Đếm lại | Người có việc 9 | Nhập số đếm mới ở bảng đối soát theo lịch | KHO-SCR-003 |
| Xác nhận đối soát | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Ghi dòng điều chỉnh, lưu biên bản | KHO-SCR-003 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Còn món chờ pha | Còn món chờ pha, tồn tính chưa đủ. | lỗi | KHO-UC-004 EF-2 |
| Thiếu lý do | Còn mặt hàng vượt mức chưa có lý do. | lỗi | KHO-BR-002 |
| Thiếu lý do (chênh trong mức) | Chọn lý do. | lỗi | KHO-BR-019, CA-BR-005 |
| Số đếm sai (âm, quá 1 chữ số thập phân) | Số không hợp lệ. | lỗi | KHO-FR-020 |
| Xác nhận số đếm xong | Đã xác nhận số đếm của (nguyên liệu). Đã ghi điều chỉnh tồn. | thành công | KHO-UC-004 AF-4, KHO-FR-055 (câu chữ: đề xuất) |
| Hết số đếm chờ | Không còn số đếm chờ xác nhận. | cảnh báo | KHO-FR-054 (câu chữ: đề xuất) |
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
| Tên nguyên liệu, đơn vị gốc (khai nguyên liệu) | Chữ; ô chọn một g / ml / cái | Có | Tên không trùng; chưa chọn đơn vị gốc thì ô Đơn vị gốc tô đỏ, không lưu; đã có dòng kho thì ô Đơn vị gốc khoá | KHO-BR-003, MENU-FR-012 |
| Dấu topping | Ô tích khi khai nguyên liệu | Không | Chỉ nguyên liệu có dấu mới được thay khi thiếu | DON-BR-008, KHO-BR-003 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Lưu phiên bản mới | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Tạo phiên bản công thức | MENU-SCR-001 |
| Quay lại | ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) | Không lưu | MENU-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Dòng sai | Lượng phải lớn hơn 0 và đủ cho từng hình thức bán. | lỗi | MENU-UC-002 EF-1 |
| Thiếu bước làm | Thiếu bước làm. | lỗi | MENU-FR-009 |
| Nguyên liệu không có trong danh mục | Nguyên liệu chưa có trong danh mục. | lỗi | MENU-FR-009 |
| Tên nguyên liệu trùng hoặc trống | Tên đã có hoặc giá không hợp lệ. | lỗi | MENU-FR-012 |
| Tuỳ chọn sai số (lượng hai chữ số thập phân, giá cộng thêm âm hoặc lẻ) | Số không hợp lệ. | lỗi | MENU-FR-014 |
| Còn món thiếu công thức | Món đang bán chưa có công thức: (danh sách). | cảnh báo | MENU-BR-002 |

### MENU-SCR-003 — Báo hết

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Món hoặc nguyên liệu | Chọn | Có | Ai đăng nhập cũng báo hết được | MENU-BR-007 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Báo hết | Mọi người đăng nhập | Ghi người, giờ | MENU-SCR-003 |
| Mở bán lại | Quản trị hoặc người có quyền | Bỏ trạng thái hết | MENU-SCR-003 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Đã báo | Đã báo hết. | thành công | MENU-BR-007 |
| Người không có quyền thử mở bán lại (vd. quyền vừa bị thu hồi khi hộp đang mở) | Bạn không có quyền mở bán lại. Nhờ quản trị. | lỗi | MENU-UC-005 EF-1, MENU-FR-018 |

### TT-SCR-001 — Ghi khoản chi

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Số tiền | Số tiền (đ) | Có | Lớn hơn 0, không quá tiền mặt phải có; lớn hơn ngưỡng tự chi thì cần duyệt | TT-BR-004, TT-BR-005 |
| Người nhận | Chữ | Có |  | CA-BR-001 |
| Mục đích | Chọn danh sách | Có | Theo cài đặt | CA-BR-005 |
| Người duyệt (khi vượt ngưỡng): tài khoản, mật khẩu, đồng ý / không đồng ý | Chữ, ẩn ký tự, ô chọn một | Khi vượt ngưỡng | Nhân viên không tự duyệt khoản của mình; quản trị tự duyệt được | TT-BR-005, CA-BR-003, TT-FR-004 |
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
| Người duyệt chọn không đồng ý | Khoản chi chưa được duyệt, không lưu. | lỗi | TT-FR-004 |
| Nhân viên tự duyệt khoản của mình | Không tự duyệt khoản chi của mình. | lỗi | TT-FR-004, CA-BR-003 |
| Lưu xong | Đã ghi khoản chi. | thành công | CA-BR-004 |

### TT-SCR-002 — Chốt ca

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Tiền mặt phải có | Chỉ xem | — | Đầu ca + thu − chi | TT-BR-004 |
| Tiền đếm thực | Số tiền (đ) | Có | Số không âm | TT-BR-004 |
| Lý do lệch | Chọn danh sách | Khi lệch khác 0 | Không tắt được | TT-BR-004, CA-BR-005 |
| Ô chọn lý do | Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập | Theo cài đặt từng loại | Khác: phải nhập; chưa đủ thì nút xác nhận mờ | CA-BR-005 |
| Bán ra theo món | Chỉ xem | — | Số ly từng món của ca, gồm dòng tặng; không có số tiền | TT-FR-026, CA-BR-010 |
| Đã dùng trong ca | Chỉ xem, từng nguyên liệu | — | Theo công thức, ngoài công thức, làm lại; không có số tiền | TT-FR-026, CA-BR-010 |
| Còn lại (hệ thống) | Chỉ xem, từng nguyên liệu | — | Tồn tính tại lúc đếm; không có số tiền | TT-FR-026, KHO-BR-019 |
| Số đếm | Số, 1 chữ số thập phân | Không (chưa đếm thì chỉ nhắc) | Khoá khi còn món Chờ pha; không âm; đơn vị gốc hoặc đơn vị mua; nguyên liệu tự kiểm soát (gồm trà ủ) báo số còn | KHO-BR-019, TT-FR-027 |
| Chênh | Chỉ xem | — | Số đếm − còn lại; đánh dấu vượt mức cho phép | KHO-BR-019, KHO-BR-015, TT-FR-027 |
| Lý do chênh (hộp lý do) | Ô chọn theo danh sách loại "chênh số đếm khi chốt ca", thêm ô Khác; hiện cho nguyên liệu đang chọn có chênh khác 0 | Chênh vượt mức: luôn bắt buộc; trong mức cũng bắt (theo cài đặt, mặc định bật; DOC-04 câu 46a) | Chưa có lý do thì không lưu số đếm của nguyên liệu đó (coi như chưa đếm) | KHO-BR-002, CA-BR-005, TT-FR-028 |
| Chặn khi còn món Chờ pha | Khung báo; nút Mở Chờ pha | — | Còn món Chờ pha thì ô số đếm khoá, bấm Chốt ca báo lỗi; pha xong hoặc huỷ món mới đếm và chốt được | TT-UC-002 AF-6, TT-FR-030, KHO-BR-019 |
| Nhắc nguyên liệu chưa đếm | Dòng nhắc; nút Đếm tiếp, Vẫn chốt ca; hiện khi bấm Chốt ca mà còn nguyên liệu chưa đếm hoặc chưa lưu | — | Chỉ nhắc, không chặn; chưa đếm thì tồn không đổi | TT-UC-002 AF-5, TT-FR-029 |
| Nhắc báo cuối ngày, đối soát | Dòng nhắc; nút Báo ngay, Bỏ qua | — | Không chặn chốt ca, không theo mốc ngày | KHO-BR-017 |
| Xem trước báo cáo ca | Chỉ xem, mở rộng được | — | Số đơn, doanh thu, hình thức, cách trả, khoản chi, lệch quỹ; phần số lượng: bán ra theo món, đã dùng, còn lại, số đếm, chênh, lý do; không có tiền vốn | TT-UC-002 bước 8, CA-BR-010 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Chốt ca | Người chịu trách nhiệm ca hoặc người có quyền | Đóng ca, lập báo cáo ca; số đếm lưu ở trạng thái chờ xác nhận, chưa điều chỉnh tồn; còn món Chờ pha thì không chốt; còn nguyên liệu chưa đếm thì nhắc trước | CA-SCR-001 |
| Mở Chờ pha | ACT-001, ACT-002 | Mở màn hàng chờ pha để pha xong hoặc huỷ món | DON-SCR-003 |
| Đếm tiếp | ACT-001, ACT-002 | Đưa con trỏ tới nguyên liệu chưa đếm đầu tiên | TT-SCR-002 |
| Vẫn chốt ca | Người chịu trách nhiệm ca hoặc người có quyền | Chốt dù còn nguyên liệu chưa đếm | CA-SCR-001 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Còn đơn chưa thu | Còn đơn chưa thu, chưa chốt được. | lỗi | TT-UC-002 AF-2 |
| Còn lỗi tạm thời | Còn lỗi tạm thời chưa đóng. | lỗi | DON-BR-005 |
| Lệch quỹ | Lệch (số tiền). Chọn lý do. | cảnh báo | TT-BR-004 |
| Chưa báo cuối ngày | Còn nguyên liệu chưa báo kể từ lần báo trước. Báo ngay hoặc bỏ qua. | cảnh báo | KHO-BR-017 |
| Còn món Chờ pha | Còn (số) món đang chờ pha. Pha xong hoặc huỷ món trước khi đếm và chốt ca. | lỗi | TT-UC-002 AF-6, TT-FR-030 (DOC-04 câu 46c) |
| Còn nguyên liệu chưa đếm | Còn (số) nguyên liệu chưa đếm: (tên). Chưa đếm thì không có số đếm và tồn không đổi. Đếm tiếp hoặc vẫn chốt ca. | cảnh báo | TT-UC-002 AF-5, TT-FR-029 (câu chữ: đề xuất) |
| Số đếm sai | Số không hợp lệ. | lỗi | TT-FR-027 |
| Chênh chưa có lý do | Chọn lý do. | lỗi | TT-UC-002 EF-4, TT-FR-028 |

### TT-SCR-003 — Báo cáo ngày

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Ngày | Ô chọn một | Có | Chỉ các ca đã chốt có giờ mở trong ngày | TT-BR-006 |
| Số lượng đã bán theo món | Chỉ xem | — | Mọi người đăng nhập đều xem | TT-BR-006, TT-FR-025 |
| Doanh thu (tổng, theo món, theo hình thức, theo cách trả) | Chỉ xem | — | Mọi người đăng nhập đều xem | TT-BR-006, TT-FR-025 |
| Số đơn, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, chuyển khoản cần kiểm | Chỉ xem | — | Chỉ quản trị và người có việc 16; nhân viên không có việc 16 không thấy (DOC-04 câu 47; DOC-07 TT-AC-081); không có giá vốn, lãi | TT-BR-006, CA-BR-003, CA-BR-010, TT-FR-025 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Chọn ngày | Mọi người đăng nhập | Hiện báo cáo ngày (đủ hoặc chỉ số lượng và doanh thu, theo quyền) | TT-SCR-003 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Quán nghỉ | Không có ca (quán nghỉ). | cảnh báo | TT-UC-004 AF-1 |
| Còn ca mở | Ca chưa chốt, không cộng vào báo cáo. | cảnh báo | TT-UC-004 AF-2 |
| Không có việc 16 | Bạn chỉ xem số lượng đã bán và doanh thu. Khoản chi, lệch quỹ, chuyển khoản cần kiểm cần quyền xem báo cáo mọi ca (việc 16). | cảnh báo | TT-UC-004 AF-3 (câu chữ: đề xuất, DOC-04 câu 47; ẩn cả số đơn và tổng giá niêm yết món tặng theo DOC-05 0.12, chủ quán quyết trong chat 2026-12-08) |

### TT-SCR-004 — Tài khoản nhận chuyển khoản

**Trường dữ liệu**

| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| Ngân hàng | Chữ | Có | Không trống | TT-BR-002 |
| Số tài khoản | Số | Có | Không trống, không trùng | TT-BR-002 |
| Tên chủ tài khoản | Chữ | Có | Không trống | TT-BR-002 |

**Hành động**

| Hành động | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| Lưu | ACT-001 | Ghi người, giờ, nội dung trước và sau | TT-SCR-004 |
| Sửa | ACT-001 | Đưa dòng lên ô nhập | TT-SCR-004 |
| Bỏ tài khoản | ACT-001 | Bỏ khỏi danh sách chọn (đề xuất) | TT-SCR-004 |
| Đóng | ACT-001 | Về Tài khoản | CA-SCR-002 |

**Thông báo**

| Khi nào | Nội dung hiển thị | Loại | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| Trống hoặc trùng | Ô trống hoặc tài khoản đã có. | lỗi | TT-UC-005 EF-2 |
| Đủ 3 tài khoản | Đã đủ 3 tài khoản. Hãy bỏ một tài khoản trước. | lỗi | TT-BR-002 |
| Lưu xong | Đã lưu tài khoản nhận. | thành công | TT-BR-002 |
| Không phải quản trị | Chỉ Quản trị làm được việc này. | lỗi | CA-BR-007, CA-FR-034 |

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
| Chủ quán | 2026-12-07 | 0.9 | Duyệt trong chat ("Đã duyệt" tất cả, chủ quán duyệt trong chat 2026-12-07); ý chính #1, #4 → `ok` |

- [x] Đã chốt → mở viết SRS (DOC-06).
- Bản 0.9 đổi DON-SCR-001, DON-SCR-006 theo CR-024, CR-025; chủ quán đã duyệt lại ngày 2026-12-07 (dòng chốt 0.9 ở trên).
- Duyệt (chủ quán duyệt trong chat 2026-12-08, "Duyệt tất cả", ghi vào bảng không đổi số phiên bản): ý chính #4 (kể cả mục 5 và prototype đổi theo CR-026; #1–#3 giữ ok) → `ok`. Bằng chứng `bang-chung/BA-06/15-ok-tat-ca.md`.
- Bản 0.13 (2026-12-08, BA-06): chủ quán quyết sửa trong chat 2026-12-08 ("quyết sửa doc 6 và 19") để khớp DOC-07 0.1 đã duyệt toàn bộ (mục 7 câu 1, 2, 4, 5, 6, 52, 61, 68, 71, 77, 88, 91; danh sách lệch ở `bang-chung/BA-07/08-ok-doc07.md`). Sửa DON-SCR-001 (Báo hết mọi người thấy), CA-SCR-001, CA-SCR-002, CA-SCR-003, CA-SCR-006, DON-SCR-005, KHO-SCR-001, 002, 003, MENU-SCR-002, 003, TT-SCR-001, 003, 004 ở mục 5 và prototype. Ý chính #1–#4 giữ `ok`: chữ đổi chỉ để khớp tài liệu đã duyệt (nguồn: chủ quán quyết sửa trong chat 2026-12-08); không mở CR. Sửa tay mục 5 và prototype, không chạy sinh-doc19.py (bằng chứng: `bang-chung/BA-06/18-ap.py`, bản trước `bang-chung/BA-06/18-truoc/`).
- Bản 0.12 (2026-12-08, BA-06): theo trả lời của chủ quán (chat 2026-12-07) cho DOC-04 câu 46c và DOC-06 câu 19: KHO-SCR-001 khoá sửa tổng tiền khi lô đã dùng, TT-SCR-002 chặn đếm và chốt ca khi còn món Chờ pha. Ý chính #4 giữ `hỏi lại` (thêm lý do); #1, #2, #3 giữ `ok` (số màn, bố cục, đường đi chính không đổi). Sửa tay mục 5 và prototype, không chạy sinh-doc19.py (bằng chứng: `bang-chung/BA-06/13-ap.py`, bản trước `bang-chung/BA-06/13-truoc/`).
- Bản 0.11 (2026-12-07, BA-05): vẽ lại CA-SCR-003, KHO-SCR-001, 002, 003, TT-SCR-002, 003, sửa chữ DON-SCR-006 theo CR-026 (chủ quán duyệt trong chat: "Duyệt, áp luôn"); thêm công tắc vai ở prototype. Ý chính #4 → `hỏi lại` (CR-026); #1, #2, #3 giữ `ok` (số màn vẫn 24, bố cục và đường đi chính không đổi). Sửa tay mục 5 và prototype, không chạy sinh-doc19.py (bằng chứng: `bang-chung/BA-05/v11.py`, `v11-doc.py`, bản trước `bang-chung/BA-05/truoc-0.11/`).
- Bản 0.10 (2026-12-07, BA-06): DON-SCR-006 nút "Mở lại" nhóm về nhầm cho mọi nhân viên, không cần cấp quyền, vẫn chọn lý do (chủ quán chốt DOC-05 câu 37 trong chat 2026-12-07). Ý chính #4 giữ `ok`: nội dung mới đúng quyết định của chủ quán (nguồn: `bang-chung/BA-06/11-cau37-va-cr026.md`). Sửa tay mục 5 và prototype, không chạy sinh-doc19.py.
