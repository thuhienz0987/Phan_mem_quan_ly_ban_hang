# DOC-07 (phần ghép) — Tiêu chí chấp nhận: quán HIÊN — Module DON, phần A

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.1 | 2026-12-08 | Draft | BA-07 | mvp |

> **Số AC:** DON-AC-001 … **DON-AC-114** (114 AC, liên tục). **Phần B bắt đầu từ DON-AC-115.**
> Phạm vi: DON-FR-001 … DON-FR-039 (39 FR mức Must, đợt 1). Nguồn FR: `partials/DON-fr.json` (file `DON-A-fr.json` không có; đã lọc 39 FR đầu) = DOC-06 0.8.
> Dựa trên: DOC-06 0.8, DOC-05 (DON-UC-001, DON-UC-002), DOC-04 (BR), DOC-19 (thông báo DON-SCR-001 … 004, TT-SCR-001, TT-SCR-002). Nguyên tắc: `quy-tac/BA/DOC-07-acceptance-criteria.md`.
> Mọi ô `Duyệt` để trống; BA-07 không tự đặt `ok`. Số câu hỏi mở ở cuối là số tạm, phiên chính đánh lại khi ghép.

### Dữ liệu giả dùng chung
Mỗi kịch bản tự ghi đủ dữ liệu ở "Cho trước"; bảng dưới chỉ để thống nhất số liệu.

- Ngày 08/12/2026, máy quầy 1. Ca sáng Đang mở từ 06:30, người chịu trách nhiệm An, tiền đầu ca 500.000đ. Ca chiều mở 13:00, người chịu trách nhiệm Bình.
- Người dùng: An, Bình (nhân viên, ACT-002); chị Hiên (quản trị, ACT-001).
- Mã đơn dạng giả `20261208-1-007` (ngày – máy – số thứ tự; định dạng thật chốt ở DOC-08).
- Số tiền trong thông báo viết dạng `7.000đ` (xem câu hỏi 2).
- Tài khoản nhận chuyển khoản (giả): TK1 Vietcombank 0123456789; TK2 MB 9876543210.
- Bàn 1–12.

| Món (giả) | Tại quán | Mang đi | Ghi chú |
|---|---|---|---|
| Cà phê sữa | 25.000đ | 22.000đ | có pha chế, có công thức cả hai hình thức |
| Cà phê đen | 22.000đ | 20.000đ | có pha chế, có công thức cả hai hình thức |
| Trà đào | 30.000đ | 28.000đ | có pha chế; công thức tại quán phiên bản 1: trà ủ 150 ml, syrup đào 20 ml, đào miếng 2 miếng |
| Trà sữa | 30.000đ | 27.000đ | có pha chế; công thức tại quán phiên bản 2: trà đen ủ 150 ml, sữa tươi 30 ml, syrup đường 20 ml |
| — tuỳ chọn Trà sữa | | | Đường (chọn một): "đường bình thường" (mặc định, 0đ), "ít đường" (−10 ml syrup đường, 0đ), "không đường" (−25 ml syrup đường, 0đ). Topping (chọn nhiều): trân châu +30 g, +5.000đ; thạch +30 g, +5.000đ |
| Nước suối | 10.000đ | 10.000đ | không pha chế, công thức 1 chai |
| Trà gừng | 25.000đ | — | có pha chế, chưa có công thức (chỉ dùng ở AC-110 … AC-114) |

Nguyên liệu có dấu topping: trân châu, thạch. Không có dấu topping: sữa tươi, đào miếng, syrup đường.

Danh sách lý do (giả, theo loại thao tác CA-BR-005): huỷ đơn/huỷ món "khách đổi ý"; trả sau "khách quen"; tặng "khách quen", "bù khách chờ lâu"; thay, bỏ nguyên liệu "hết nguyên liệu"; làm lại "khách làm đổ", "pha sai"; lỗi tạm thời "quên ly", "đông khách". Mặc định mọi loại bật bắt buộc lý do.

## Danh mục AC — DON (A)

| ID | Tên kịch bản | Loại (đúng / sai / biên / ngoại lệ) | Ưu tiên (MoSCoW) | Trace (FR, BR, UC) | Duyệt |
|---|---|---|---|---|---|
| DON-AC-001 | Đơn tại quán chọn một bàn trống thì sang được bước thu tiền | đúng | Must | DON-FR-001, DON-UC-001#1, DON-BR-010 | |
| DON-AC-002 | Nhóm đông ghép bàn 7 và 8 | đúng | Must | DON-FR-001, DON-UC-001#1, DON-BR-010 | |
| DON-AC-003 | Đơn tại quán chưa chọn bàn thì không sang bước thu tiền | sai | Must | DON-FR-001, DON-UC-001#1 | |
| DON-AC-004 | Bàn có hai nhóm đang ngồi mà chưa chọn nhóm thì không sang bước thu tiền | ngoại lệ | Must | DON-FR-001, DON-UC-001#AF-10, DON-BR-010 | |
| DON-AC-005 | Đơn mang đi không cần chọn bàn | biên | Must | DON-FR-001, DON-BR-010 | |
| DON-AC-006 | Ghi dòng món có số lượng, lựa chọn gia giảm và ghi chú | đúng | Must | DON-FR-002, DON-UC-001#2, MENU-BR-006 | |
| DON-AC-007 | Không chọn tuỳ chọn thì dùng lựa chọn mặc định, số lượng 1 | biên | Must | DON-FR-002, MENU-BR-006 | |
| DON-AC-008 | Số lượng 0 bị từ chối | sai | Must | DON-FR-002, DON-UC-001#2 | |
| DON-AC-009 | Số lượng không nguyên (1,5) bị từ chối | sai | Must | DON-FR-002, DON-UC-001#2 | |
| DON-AC-010 | Tính thành tiền dòng và số phải trả theo giá tại quán và giá topping | đúng | Must | DON-FR-003, DON-UC-001#3, MENU-BR-001, MENU-BR-006 | |
| DON-AC-011 | Cùng món nhưng mang đi thì tính theo giá mang đi | đúng | Must | DON-FR-003, MENU-BR-001 | |
| DON-AC-012 | Giá đổi giữa lúc ghi đơn: mỗi dòng giữ giá tại giờ thêm | biên | Must | DON-FR-003, MENU-BR-001 | |
| DON-AC-013 | Tiền thối = tiền khách đưa − số phải trả | đúng | Must | DON-FR-004, DON-UC-001#6, TT-BR-001 | |
| DON-AC-014 | Khách đưa đúng số phải trả thì tiền thối 0đ | biên | Must | DON-FR-004, TT-BR-001 | |
| DON-AC-015 | Tiền thối tính trên phần còn phải trả sau phần chuyển khoản đã nhận | biên | Must | DON-FR-004, TT-BR-001, TT-BR-003 | |
| DON-AC-016 | Tiền mặt đưa đủ thì cho xác nhận thu | đúng | Must | DON-FR-005, DON-UC-001#6, TT-BR-001 | |
| DON-AC-017 | Tiền mặt đưa thiếu, không có phần chuyển khoản thì chặn xác nhận | sai | Must | DON-FR-005, DON-UC-001#EF-2, TT-BR-001 | |
| DON-AC-018 | Đưa thiếu 1.000đ cũng bị chặn | biên | Must | DON-FR-005, DON-UC-001#EF-2, TT-BR-001 | |
| DON-AC-019 | Trả kết hợp: tiền mặt nhỏ hơn số phải trả không bị chặn | ngoại lệ | Must | DON-FR-005, DON-UC-001#AF-8, TT-BR-001 | |
| DON-AC-020 | Mã đơn kế tiếp tăng số thứ tự trong ngày trên máy | đúng | Must | DON-FR-006, DON-UC-001#8, DON-BR-003 | |
| DON-AC-021 | Sang ngày mới số thứ tự đặt lại 001 | biên | Must | DON-FR-006, DON-BR-003 | |
| DON-AC-022 | Mã của đơn đã huỷ không dùng lại | ngoại lệ | Must | DON-FR-006, DON-BR-003 | |
| DON-AC-023 | Mã cấp lúc ghi lần đầu, không đổi khi đơn được thu sau đó | biên | Must | DON-FR-006, DON-UC-001#AF-1, DON-BR-003 | |
| DON-AC-024 | Thu đủ thì lưu đơn Đã thu – Chờ pha với đủ thông tin | đúng | Must | DON-FR-007, DON-UC-001#8, DON-BR-002, CA-BR-001 | |
| DON-AC-025 | Mất điện giữa lúc lưu thì không có nửa đơn | sai | Must | DON-FR-007, DON-UC-001#8 | |
| DON-AC-026 | Không có ca Đang mở thì không ghi được đơn | sai | Must | DON-FR-007, DON-UC-001#EF-1, CA-BR-004 | |
| DON-AC-027 | Đơn vừa thu đủ thì các món vào hàng chờ pha | đúng | Must | DON-FR-008, DON-UC-001#9, DON-BR-002 | |
| DON-AC-028 | Quay lại từ hộp thu tiền thì không món nào vào hàng chờ | sai | Must | DON-FR-008, DON-BR-002 | |
| DON-AC-029 | Chọn chuyển khoản thì hiện VietQR có số tiền và mã đơn | đúng | Must | DON-FR-009, DON-UC-001#AF-1, TT-BR-002 | |
| DON-AC-030 | Trả kết hợp: VietQR chỉ có phần còn phải trả | biên | Must | DON-FR-009, DON-UC-001#AF-8, TT-BR-002 | |
| DON-AC-031 | Chưa khai tài khoản nhận thì không hiện VietQR | sai | Must | DON-FR-009, TT-BR-002 | |
| DON-AC-032 | Đơn chờ chuyển khoản ở Chờ thanh toán, ngoài hàng chờ pha | đúng | Must | DON-FR-010, DON-UC-001#AF-1, DON-BR-002 | |
| DON-AC-033 | Đơn Chờ thanh toán đổi sang tiền mặt | ngoại lệ | Must | DON-FR-010, DON-UC-001#EF-3 | |
| DON-AC-034 | Đơn Chờ thanh toán bị huỷ | ngoại lệ | Must | DON-FR-010, DON-UC-001#EF-3 | |
| DON-AC-035 | Xác nhận tiền về thì ghi khoản chuyển khoản đủ thông tin | đúng | Must | DON-FR-011, DON-UC-001#AF-1, TT-BR-002 | |
| DON-AC-036 | Chưa chọn tài khoản nhận thì không ghi khoản chuyển khoản | sai | Must | DON-FR-011, TT-BR-002 | |
| DON-AC-037 | Chuyển dư thì ghi khoản trả lại tiền mặt, tính là chi của ca | đúng | Must | DON-FR-012, DON-UC-001#AF-1, TT-BR-002, TT-BR-004 | |
| DON-AC-038 | Chuyển đúng số thì không có khoản trả lại | biên | Must | DON-FR-012, TT-BR-002 | |
| DON-AC-039 | Chuyển thiếu thì đơn chưa đã trả và báo số còn thiếu | đúng | Must | DON-FR-013, DON-UC-001#AF-1, TT-BR-003 | |
| DON-AC-040 | Thu thêm phần thiếu bằng tiền mặt thì đơn đã trả | đúng | Must | DON-FR-013, TT-BR-002, TT-BR-003 | |
| DON-AC-041 | Thu thêm phần thiếu bằng chuyển khoản | ngoại lệ | Must | DON-FR-013, TT-BR-002 | |
| DON-AC-042 | Trả kết hợp đủ tổng thì đơn đã trả | đúng | Must | DON-FR-014, DON-UC-001#AF-8, TT-BR-001, TT-BR-003 | |
| DON-AC-043 | Trả kết hợp chưa đủ tổng thì đơn chưa đã trả | sai | Must | DON-FR-014, TT-BR-003 | |
| DON-AC-044 | Mất internet vẫn ghi đơn, cấp mã, thu tiền, vào hàng chờ | đúng | Must | DON-FR-015, DON-UC-001#AF-2, DON-BR-003 | |
| DON-AC-045 | Mất internet vẫn xác nhận tay chuyển khoản | ngoại lệ | Must | DON-FR-015, DON-UC-001#AF-2 | |
| DON-AC-046 | Có internet lại thì đồng bộ mọi bản ghi chờ | đúng | Must | DON-FR-016, DON-UC-001#AF-2, DON-BR-003 | |
| DON-AC-047 | Gửi lỗi một bản ghi thì giữ chờ đồng bộ, thử lại sau | ngoại lệ | Must | DON-FR-016, DON-UC-001#AF-2 | |
| DON-AC-048 | Gửi lại bản ghi đã tới nơi thì không nhân đôi | biên | Must | DON-FR-016, DON-BR-003 | |
| DON-AC-049 | Đánh dấu trả sau có lý do thì đơn Chưa thu – Chờ pha, món vào hàng chờ | đúng | Must | DON-FR-017, DON-UC-001#AF-4, DON-BR-002, CA-BR-005 | |
| DON-AC-050 | Trả sau chưa chọn lý do khi bắt buộc đang bật | sai | Must | DON-FR-017, CA-BR-005 | |
| DON-AC-051 | Quản trị đã tắt bắt buộc lý do trả sau thì được để trống | ngoại lệ | Must | DON-FR-017, CA-BR-005 | |
| DON-AC-052 | Mở đơn từ danh sách chờ thu để thu tiếp từ bước chọn cách trả | đúng | Must | DON-FR-018, DON-UC-001#AF-4, DON-BR-002 | |
| DON-AC-053 | Thu xong đơn trả sau thì đơn rời danh sách chờ thu | đúng | Must | DON-FR-018, DON-BR-002, TT-BR-003 | |
| DON-AC-054 | Danh sách chờ thu không có đơn đã thu và đơn đã huỷ | biên | Must | DON-FR-018, DON-BR-002 | |
| DON-AC-055 | Dòng tặng ghi giá niêm yết gồm topping, giảm bằng giá đó, 0đ | đúng | Must | DON-FR-019, DON-UC-001#AF-6, DON-BR-006 | |
| DON-AC-056 | Dòng tặng chưa chọn loại tặng | sai | Must | DON-FR-019, DON-BR-006, CA-BR-005 | |
| DON-AC-057 | Tặng khi khách chưa có bill: bill mới 0đ đã trả ngay | đúng | Must | DON-FR-020, DON-UC-001#AF-6, DON-BR-006, TT-BR-003 | |
| DON-AC-058 | Bill mới có dòng tặng và một dòng thường thì phải qua bước thu | biên | Must | DON-FR-020, TT-BR-003 | |
| DON-AC-059 | Thêm dòng tặng vào bill đã thu: trạng thái và số phải trả không đổi | đúng | Must | DON-FR-021, DON-UC-001#AF-6, DON-BR-002, DON-BR-006 | |
| DON-AC-060 | Thêm dòng tặng vào bill đã thu mà chưa chọn loại tặng | sai | Must | DON-FR-021, DON-BR-006 | |
| DON-AC-061 | Chọn món có nguyên liệu đã báo hết thì cảnh báo hỏi khách | đúng | Must | DON-FR-022, DON-UC-001#AF-7, DON-BR-008 | |
| DON-AC-062 | Khách đồng ý bỏ nguyên liệu: ghi trên dòng, giá giữ nguyên | đúng | Must | DON-FR-022, DON-UC-001#AF-7, DON-BR-008 | |
| DON-AC-063 | Ghi bỏ nguyên liệu mà chưa chọn lý do | sai | Must | DON-FR-022, DON-BR-008, CA-BR-005 | |
| DON-AC-064 | Khách không đồng ý thì không bán món đó | ngoại lệ | Must | DON-FR-022, DON-UC-001#AF-7, DON-BR-008 | |
| DON-AC-065 | Phát hiện thiếu lúc pha: ghi trên dòng món ở hàng chờ | ngoại lệ | Must | DON-FR-022, DON-UC-002#AF-4, DON-BR-008 | |
| DON-AC-066 | Nhân viên tự chọn topping thay và lượng thay | đúng | Must | DON-FR-023, DON-UC-001#AF-7, DON-BR-008 | |
| DON-AC-067 | Nguyên liệu không có dấu topping thì không cho thay | sai | Must | DON-FR-023, DON-BR-008 | |
| DON-AC-068 | Hệ thống không tự gợi ý nguyên liệu thay | ngoại lệ | Must | DON-FR-023, DON-BR-008 | |
| DON-AC-069 | Huỷ đơn chưa thu có lý do | đúng | Must | DON-FR-024, DON-UC-001#EF-4, DON-BR-003 | |
| DON-AC-070 | Huỷ đơn chưa chọn lý do | sai | Must | DON-FR-024, DON-BR-003, CA-BR-005 | |
| DON-AC-071 | Đơn đã huỷ vẫn tra cứu được, không bị xoá | biên | Must | DON-FR-024, DON-BR-003 | |
| DON-AC-072 | Huỷ một món đã thu thì hoàn tiền mặt đúng thành tiền dòng | đúng | Must | DON-FR-025, DON-UC-002#AF-3, DON-BR-003, TT-BR-004 | |
| DON-AC-073 | Huỷ cả đơn đã trả thì hoàn toàn bộ số đã thu | ngoại lệ | Must | DON-FR-025, DON-BR-003 | |
| DON-AC-074 | Tiền mặt trong quỹ không đủ để hoàn | sai | Must | DON-FR-025, TT-BR-004 | |
| DON-AC-075 | Tiền mặt trong quỹ vừa bằng số hoàn | biên | Must | DON-FR-025, TT-BR-004 | |
| DON-AC-076 | Huỷ món của đơn trả sau chưa thu thì không có khoản hoàn | biên | Must | DON-FR-025, DON-BR-002 | |
| DON-AC-077 | Món có pha chế chưa có công thức cho hình thức đã chọn bị chặn | sai | Must | DON-FR-026, DON-UC-001#EF-5, MENU-BR-002 | |
| DON-AC-078 | Món có công thức cho hình thức đã chọn thì thêm được | đúng | Must | DON-FR-026, MENU-BR-002 | |
| DON-AC-079 | Món không pha chế (nước suối) thêm được | ngoại lệ | Must | DON-FR-026, MENU-BR-002 | |
| DON-AC-080 | Hàng chờ theo giờ vào, có bàn hoặc mang đi, ghi chú, số phút chờ | đúng | Must | DON-FR-027, DON-UC-002#1 | |
| DON-AC-081 | Món vừa vào hàng chờ hiện 0 phút, nằm cuối | biên | Must | DON-FR-027, DON-UC-002#1 | |
| DON-AC-082 | Món của đơn Chờ thanh toán không cho pha | sai | Must | DON-FR-028, DON-UC-002#EF-1, DON-BR-002 | |
| DON-AC-083 | Món của đơn Đã thu – Chờ pha được pha | đúng | Must | DON-FR-028, DON-UC-002#3, DON-BR-002 | |
| DON-AC-084 | Món của đơn trả sau được pha | ngoại lệ | Must | DON-FR-028, DON-BR-002 | |
| DON-AC-085 | Ly làm lại được pha ngay | ngoại lệ | Must | DON-FR-028, DON-BR-002, DON-BR-007 | |
| DON-AC-086 | Dòng tặng của bill 0đ được pha | ngoại lệ | Must | DON-FR-028, DON-BR-002, DON-BR-006 | |
| DON-AC-087 | Công thức thực cộng lựa chọn gia giảm và topping | đúng | Must | DON-FR-029, DON-UC-002#4, MENU-BR-006, KHO-BR-006 | |
| DON-AC-088 | Công thức đổi sau lúc bán: hiện phiên bản lúc bán | biên | Must | DON-FR-029, KHO-BR-006 | |
| DON-AC-089 | Lượng sau gia giảm nhỏ hơn 0 thì hiện 0 | ngoại lệ | Must | DON-FR-029, MENU-BR-006 | |
| DON-AC-090 | Dòng có bỏ và thay nguyên liệu: công thức thực theo phần thay, bỏ | ngoại lệ | Must | DON-FR-029, DON-BR-008, KHO-BR-006 | |
| DON-AC-091 | Đánh dấu xong ghi giờ xong và người pha | đúng | Must | DON-FR-030, DON-UC-002#6, CA-BR-001 | |
| DON-AC-092 | Người pha là người đánh dấu, giờ do hệ thống lấy | biên | Must | DON-FR-030, CA-BR-001 | |
| DON-AC-093 | Còn món chưa xong thì đơn giữ Chờ pha | đúng | Must | DON-FR-031, DON-UC-002#AF-1 | |
| DON-AC-094 | Mọi món xong thì đơn Hoàn tất | đúng | Must | DON-FR-031, DON-UC-002#7 | |
| DON-AC-095 | Món đã huỷ không tính khi xét Hoàn tất | ngoại lệ | Must | DON-FR-031, DON-UC-002#7 | |
| DON-AC-096 | Đơn Hoàn tất thêm dòng tặng thì mở lại, dòng tặng vào hàng chờ | đúng | Must | DON-FR-032, DON-UC-002#7, DON-BR-006 | |
| DON-AC-097 | Ly làm lại không mở lại đơn Hoàn tất | ngoại lệ | Must | DON-FR-032, DON-UC-002#7, DON-BR-007 | |
| DON-AC-098 | Ghi bản ghi làm lại gắn đơn gốc, bill không đổi | đúng | Must | DON-FR-033, DON-UC-002#AF-2, DON-BR-007 | |
| DON-AC-099 | Làm lại chưa chọn lý do | sai | Must | DON-FR-033, DON-BR-007, CA-BR-005 | |
| DON-AC-100 | Ly làm lại vào hàng chờ pha | đúng | Must | DON-FR-034, DON-UC-002#AF-2, DON-BR-007 | |
| DON-AC-101 | Đơn gốc thuộc ca đã chốt: làm lại ghi ở ca đang mở, vẫn vào hàng chờ | ngoại lệ | Must | DON-FR-034, DON-BR-007, CA-BR-004 | |
| DON-AC-102 | Huỷ một món chưa pha có lý do | đúng | Must | DON-FR-035, DON-UC-002#AF-3, DON-BR-003 | |
| DON-AC-103 | Huỷ món chưa chọn lý do | sai | Must | DON-FR-035, CA-BR-005 | |
| DON-AC-104 | Ghi lỗi tạm thời "đã thu quên làm" có đơn liên quan | đúng | Must | DON-FR-036, DON-UC-002#AF-5 | |
| DON-AC-105 | Ghi lỗi tạm thời "đã làm quên ghi đơn" không có đơn | ngoại lệ | Must | DON-FR-036, DON-UC-002#AF-5 | |
| DON-AC-106 | Ghi lỗi tạm thời chưa chọn lý do | sai | Must | DON-FR-036, CA-BR-005 | |
| DON-AC-107 | Đóng lỗi tạm thời kèm cách xử lý | đúng | Must | DON-FR-037, DON-UC-002#AF-5 | |
| DON-AC-108 | Đóng lỗi chưa chọn cách xử lý | sai | Must | DON-FR-037, DON-UC-002#AF-5 | |
| DON-AC-109 | Còn lỗi tạm thời chưa đóng thì không chốt được ca | ngoại lệ | Must | DON-FR-037, TT-UC-002#EF-3 | |
| DON-AC-110 | Món có pha chế không có công thức vào hàng chờ thì báo quản trị | đúng | Must | DON-FR-038, DON-UC-002#EF-3, MENU-BR-002 | |
| DON-AC-111 | Món không pha chế vào hàng chờ thì không báo | biên | Must | DON-FR-038, MENU-BR-002 | |
| DON-AC-112 | Ghi công thức tạm cho riêng dòng món thiếu công thức | đúng | Must | DON-FR-039, DON-UC-002#EF-3, MENU-BR-002, KHO-BR-008 | |
| DON-AC-113 | Công thức tạm có lượng 0 bị từ chối | sai | Must | DON-FR-039, MENU-BR-002 | |
| DON-AC-114 | Công thức tạm không thành công thức của món | ngoại lệ | Must | DON-FR-039, MENU-BR-002 | |

## Kịch bản — DON (A)

### DON-AC-001 — Đơn tại quán chọn một bàn trống thì sang được bước thu tiền (DON-FR-001)
```gherkin
Cho trước ca sáng 08/12/2026 Đang mở trên máy quầy 1, An đang ghi đơn
  Và đơn có hình thức Tại quán với 1 Cà phê sữa 25.000đ
  Và bàn 3 đang Trống và An đã chọn bàn 3
Khi An chuyển đơn sang bước thu tiền
Thì hộp thu tiền mở với số phải trả 25.000đ
  Và đơn ghi số bàn 3
```

### DON-AC-002 — Nhóm đông ghép bàn 7 và 8 (DON-FR-001)
```gherkin
Cho trước ca sáng Đang mở, An đang ghi đơn Tại quán cho nhóm 10 người: 4 Cà phê sữa, 6 Trà đào
  Và bàn 7, bàn 8 đang Trống
  Và An đã chọn cả bàn 7 và bàn 8
Khi An chuyển đơn sang bước thu tiền
Thì hộp thu tiền mở với số phải trả 280.000đ
  Và đơn ghi số bàn "7, 8"
```

### DON-AC-003 — Đơn tại quán chưa chọn bàn thì không sang bước thu tiền (DON-FR-001)
```gherkin
Cho trước ca sáng Đang mở, An đang ghi đơn Tại quán với 1 Cà phê sữa 25.000đ
  Và An chưa chọn bàn nào
Khi An chuyển đơn sang bước thu tiền
Thì hộp thu tiền không mở, đơn vẫn ở bước ghi món
  Và ô chọn bàn được tô đỏ
  Và hiện cảnh báo "Chọn ít nhất một bàn."
```

### DON-AC-004 — Bàn có hai nhóm đang ngồi mà chưa chọn nhóm thì không sang bước thu tiền (DON-FR-001)
```gherkin
Cho trước bàn 5 Có khách với nhóm A (giờ vào 09:00, 1 đơn) và nhóm B (giờ vào 09:30, 1 đơn)
  Và An đang ghi đơn Tại quán 1 Trà sữa 30.000đ, đã chọn bàn 5
  Và An chưa chọn gọi thêm cho nhóm nào, cũng chưa chọn nhóm mới ngồi chung
Khi An chuyển đơn sang bước thu tiền
Thì hộp thu tiền không mở
  Và hiện danh sách nhóm của bàn 5: nhóm A 09:00 1 đơn, nhóm B 09:30 1 đơn
  Và hiện cảnh báo "Bàn đang có khách. Chọn gọi thêm cho một nhóm hoặc nhóm mới ngồi chung."
```

### DON-AC-005 — Đơn mang đi không cần chọn bàn (DON-FR-001)
```gherkin
Cho trước ca sáng Đang mở, mọi bàn 1–12 đang Trống
  Và An đang ghi đơn hình thức Mang đi với 1 Cà phê sữa 22.000đ, không chọn bàn
Khi An chuyển đơn sang bước thu tiền
Thì hộp thu tiền mở với số phải trả 22.000đ
  Và đơn không gắn bàn nào
  Và cả 12 bàn vẫn Trống
```

### DON-AC-006 — Ghi dòng món có số lượng, lựa chọn gia giảm và ghi chú (DON-FR-002)
```gherkin
Cho trước An đang ghi đơn Tại quán bàn 3, mở hộp chọn cho món Trà sữa
  Và An đã chọn số lượng 2, đường "ít đường", topping trân châu 1 phần, ghi chú "ít đá"
Khi An thêm dòng vào đơn
Thì đơn có dòng: Trà sữa, số lượng 2, "ít đường", trân châu 1 phần, ghi chú "ít đá"
  Và hiện "Đã thêm vào đơn."
```

### DON-AC-007 — Không chọn tuỳ chọn thì dùng lựa chọn mặc định, số lượng 1 (DON-FR-002)
```gherkin
Cho trước An mở hộp chọn cho món Trà sữa, số lượng để mặc định 1
  Và An không chọn nhóm đường, không chọn topping
Khi An thêm dòng vào đơn
Thì đơn có dòng Trà sữa, số lượng 1, lựa chọn đường "đường bình thường", không topping
  Và thành tiền dòng 30.000đ, không cộng giá lựa chọn
```

### DON-AC-008 — Số lượng 0 bị từ chối (DON-FR-002)
```gherkin
Cho trước đơn đang ghi có dòng Cà phê sữa số lượng 1
Khi An nhập số lượng 0 cho dòng Cà phê sữa
Thì dòng giữ số lượng 1
  Và hiện "Số không hợp lệ."
```

### DON-AC-009 — Số lượng không nguyên (1,5) bị từ chối (DON-FR-002)
```gherkin
Cho trước đơn đang ghi có dòng Cà phê sữa số lượng 1
Khi An nhập số lượng 1,5 cho dòng Cà phê sữa
Thì dòng giữ số lượng 1
  Và hiện "Số không hợp lệ."
```

### DON-AC-010 — Tính thành tiền dòng và số phải trả theo giá tại quán và giá topping (DON-FR-003)
```gherkin
Cho trước đơn Tại quán bàn 3 có dòng Trà sữa số lượng 2 kèm trân châu 1 phần (giá 30.000đ, trân châu +5.000đ)
Khi An thêm dòng Cà phê sữa số lượng 1 (giá tại quán 25.000đ)
Thì dòng Trà sữa có thành tiền 70.000đ ((30.000 + 5.000) × 2)
  Và dòng Cà phê sữa có thành tiền 25.000đ
  Và số phải trả của đơn hiện 95.000đ
```

### DON-AC-011 — Cùng món nhưng mang đi thì tính theo giá mang đi (DON-FR-003)
```gherkin
Cho trước đơn hình thức Mang đi có dòng Trà sữa số lượng 2 kèm trân châu 1 phần (giá mang đi 27.000đ, trân châu +5.000đ)
Khi An thêm dòng Cà phê sữa số lượng 1 (giá mang đi 22.000đ)
Thì dòng Trà sữa có thành tiền 64.000đ
  Và dòng Cà phê sữa có thành tiền 22.000đ
  Và số phải trả của đơn hiện 86.000đ
```

### DON-AC-012 — Giá đổi giữa lúc ghi đơn: mỗi dòng giữ giá tại giờ thêm (DON-FR-003)
```gherkin
Cho trước lúc 09:00 An thêm 1 Cà phê sữa Tại quán vào đơn đang ghi, giá 25.000đ
  Và lúc 09:05 chị Hiên lưu giá Cà phê sữa tại quán mới là 27.000đ
Khi lúc 09:10 An thêm 1 dòng Cà phê sữa Tại quán nữa vào cùng đơn
Thì dòng thêm lúc 09:00 giữ 25.000đ
  Và dòng thêm lúc 09:10 có giá 27.000đ
  Và số phải trả của đơn hiện 52.000đ
```

### DON-AC-013 — Tiền thối = tiền khách đưa − số phải trả (DON-FR-004)
```gherkin
Cho trước đơn Tại quán bàn 1 có số phải trả 47.000đ (Cà phê sữa 25.000đ, Cà phê đen 22.000đ), cách trả Tiền mặt
Khi An nhập tiền khách đưa 100.000đ
Thì hộp thu tiền hiện tiền thối 53.000đ
```

### DON-AC-014 — Khách đưa đúng số phải trả thì tiền thối 0đ (DON-FR-004)
```gherkin
Cho trước đơn Tại quán bàn 1 có số phải trả 47.000đ, cách trả Tiền mặt
Khi An nhập tiền khách đưa 47.000đ
Thì hộp thu tiền hiện tiền thối 0đ
  Và cho xác nhận đã thu
```

### DON-AC-015 — Tiền thối tính trên phần còn phải trả sau phần chuyển khoản đã nhận (DON-FR-004)
```gherkin
Cho trước đơn Tại quán bàn 2 có số phải trả 80.000đ, cách trả Kết hợp
  Và phần chuyển khoản 30.000đ đã được xác nhận tiền về, còn phải trả 50.000đ bằng tiền mặt
Khi An nhập tiền khách đưa 100.000đ
Thì hộp thu tiền hiện tiền thối 50.000đ
```

### DON-AC-016 — Tiền mặt đưa đủ thì cho xác nhận thu (DON-FR-005)
```gherkin
Cho trước đơn Tại quán bàn 1 có số phải trả 47.000đ, cách trả Tiền mặt
  Và An đã nhập tiền khách đưa 50.000đ
Khi An xác nhận đã thu
Thì đơn được ghi Đã thu – Chờ pha, tiền thối 3.000đ
  Và không hiện thông báo "Còn thiếu"
```

### DON-AC-017 — Tiền mặt đưa thiếu, không có phần chuyển khoản thì chặn xác nhận (DON-FR-005)
```gherkin
Cho trước đơn Tại quán bàn 1 có số phải trả 47.000đ, cách trả Tiền mặt, không có phần chuyển khoản
  Và An đã nhập tiền khách đưa 40.000đ
Khi An xác nhận đã thu
Thì đơn không được ghi Đã thu, không có mã đơn mới, không món nào vào hàng chờ pha
  Và hiện "Còn thiếu 7.000đ."
  Và hộp thu tiền quay về ô nhập tiền khách đưa
```

### DON-AC-018 — Đưa thiếu 1.000đ cũng bị chặn (DON-FR-005)
```gherkin
Cho trước đơn Tại quán bàn 1 có số phải trả 47.000đ, cách trả Tiền mặt
  Và An đã nhập tiền khách đưa 46.000đ
Khi An xác nhận đã thu
Thì đơn không được ghi Đã thu
  Và hiện "Còn thiếu 1.000đ."
```

### DON-AC-019 — Trả kết hợp: tiền mặt nhỏ hơn số phải trả không bị chặn (DON-FR-005)
```gherkin
Cho trước đơn Tại quán bàn 1 có số phải trả 47.000đ, cách trả Kết hợp
  Và An đã ghi tiền mặt nhận 40.000đ, phần chuyển khoản 7.000đ
Khi An xác nhận phần tiền mặt
Thì không hiện thông báo "Còn thiếu"
  Và hộp thu tiền chuyển sang phần chuyển khoản với số 7.000đ
```

### DON-AC-020 — Mã đơn kế tiếp tăng số thứ tự trong ngày trên máy (DON-FR-006)
```gherkin
Cho trước hôm nay 08/12/2026 máy quầy 1 đã cấp các mã 20261208-1-001 … 20261208-1-006
  Và An đang thu đơn Tại quán bàn 2, số phải trả 55.000đ, khách đưa 100.000đ
Khi An xác nhận đã thu
Thì đơn được cấp mã 20261208-1-007
```

### DON-AC-021 — Sang ngày mới số thứ tự đặt lại 001 (DON-FR-006)
```gherkin
Cho trước mã cuối cùng máy quầy 1 cấp ngày 08/12/2026 là 20261208-1-045
  Và ngày 09/12/2026 lúc 06:45 ca sáng Đang mở, máy quầy 1 chưa cấp mã nào trong ngày
Khi An xác nhận đã thu đơn đầu tiên của ngày 09/12/2026
Thì đơn được cấp mã 20261209-1-001
  Và không trùng với mọi mã của ngày 08/12/2026
```

### DON-AC-022 — Mã của đơn đã huỷ không dùng lại (DON-FR-006)
```gherkin
Cho trước đơn 20261208-1-008 đã được ghi rồi chuyển Đã huỷ với lý do "khách đổi ý"
  Và mã lớn nhất máy quầy 1 đã cấp hôm nay là 20261208-1-008
Khi An xác nhận đã thu đơn kế tiếp
Thì đơn được cấp mã 20261208-1-009
  Và chỉ có đúng một đơn mang mã 20261208-1-008 (đơn đã huỷ)
```

### DON-AC-023 — Mã cấp lúc ghi lần đầu, không đổi khi đơn được thu sau đó (DON-FR-006)
```gherkin
Cho trước đơn bàn 4 số phải trả 55.000đ được ghi lần đầu lúc 09:40 ở trạng thái Chờ thanh toán với mã 20261208-1-011
  Và từ 09:40 tới 09:42 máy quầy 1 đã cấp thêm mã 20261208-1-012 cho đơn khác
Khi lúc 09:42 An xác nhận đã thấy 55.000đ về tài khoản TK1 cho đơn này
Thì đơn giữ mã 20261208-1-011
  Và không có mã mới nào được cấp cho đơn này
```

### DON-AC-024 — Thu đủ thì lưu đơn Đã thu – Chờ pha với đủ thông tin (DON-FR-007)
```gherkin
Cho trước ca sáng 08/12/2026 Đang mở, người chịu trách nhiệm An, An đăng nhập máy quầy 1
  Và đơn Tại quán bàn 2 có Cà phê sữa 25.000đ, ghi chú "ít ngọt", và Trà đào 30.000đ; số phải trả 55.000đ
  Và cách trả Tiền mặt, An đã nhập tiền khách đưa 100.000đ
Khi lúc 09:15 An xác nhận đã thu
Thì đơn 20261208-1-007 được lưu ở trạng thái Đã thu – Chờ pha
  Và đơn ghi: hình thức Tại quán, bàn 2, nhóm khách của bàn 2, từng dòng với giá lúc bán và lựa chọn, ghi chú "ít ngọt"
  Và đơn ghi: tiền mặt 55.000đ, tiền nhận 100.000đ, tiền thối 45.000đ, giờ 09:15, người thao tác An, người chịu trách nhiệm An, ca sáng 08/12/2026
  Và hiện "Đã thu. Mã đơn 20261208-1-007. Thối 45.000đ."
```

### DON-AC-025 — Mất điện giữa lúc lưu thì không có nửa đơn (DON-FR-007)
```gherkin
Cho trước đơn Tại quán bàn 2 có 2 dòng, số phải trả 55.000đ, khách đưa 100.000đ
  Và An đã xác nhận đã thu
Khi máy quầy 1 mất điện trước khi việc lưu đơn hoàn tất, rồi được bật lại và mở phần mềm
Thì hoặc đơn được lưu đủ 2 dòng, khoản thu và trạng thái Đã thu – Chờ pha, hoặc không có bản ghi nào của đơn này
  Và không có đơn nào chỉ có một phần dòng món, thiếu khoản thu hay có món ở hàng chờ mà không có đơn
```

### DON-AC-026 — Không có ca Đang mở thì không ghi được đơn (DON-FR-007)
```gherkin
Cho trước ca sáng 08/12/2026 đã chốt lúc 13:00 và chưa có ca nào Đang mở trên máy quầy 1
Khi An bắt đầu ghi đơn Tại quán bàn 3 với 1 Cà phê sữa
Thì không có đơn nào được ghi
  Và hiện "Chưa mở ca. Hãy mở ca trước khi bán."
```

### DON-AC-027 — Đơn vừa thu đủ thì các món vào hàng chờ pha (DON-FR-008)
```gherkin
Cho trước hàng chờ pha đang trống
  Và đơn Tại quán bàn 2 có 1 Cà phê sữa và 1 Trà đào, số phải trả 55.000đ, khách đưa 100.000đ
Khi An xác nhận đã thu
Thì hàng chờ pha có 2 món: Cà phê sữa và Trà đào của đơn 20261208-1-007, bàn 2
```

### DON-AC-028 — Quay lại từ hộp thu tiền thì không món nào vào hàng chờ (DON-FR-008)
```gherkin
Cho trước hàng chờ pha đang trống
  Và An đã mở hộp thu tiền cho đơn bàn 2 gồm 1 Cà phê sữa và 1 Trà đào, chưa xác nhận đã thu
Khi An chọn quay lại đơn đang ghi
Thì hàng chờ pha vẫn trống
  Và đơn không ở trạng thái Đã thu – Chờ pha
```

### DON-AC-029 — Chọn chuyển khoản thì hiện VietQR có số tiền và mã đơn (DON-FR-009)
```gherkin
Cho trước quản trị đã khai tài khoản nhận TK1 Vietcombank 0123456789
  Và đơn Tại quán bàn 4 có Trà sữa 30.000đ và Cà phê sữa 25.000đ, số phải trả 55.000đ
Khi An chọn cách trả Chuyển khoản với tài khoản TK1
Thì hộp thu tiền hiện mã VietQR của TK1 với số tiền 55.000đ
  Và nội dung chuyển khoản trong mã có mã đơn 20261208-1-011
```

### DON-AC-030 — Trả kết hợp: VietQR chỉ có phần còn phải trả (DON-FR-009)
```gherkin
Cho trước đơn Tại quán bàn 1 có số phải trả 47.000đ, cách trả Kết hợp
  Và An đã ghi tiền mặt nhận 40.000đ
Khi An chọn chuyển khoản cho phần còn lại với tài khoản TK1
Thì mã VietQR hiện số tiền 7.000đ
  Và nội dung chuyển khoản có mã đơn của đơn này
```

### DON-AC-031 — Chưa khai tài khoản nhận thì không hiện VietQR (DON-FR-009)
```gherkin
Cho trước quản trị chưa khai tài khoản nhận chuyển khoản nào
  Và đơn Tại quán bàn 4 có số phải trả 55.000đ
Khi An chọn cách trả Chuyển khoản
Thì không có mã VietQR nào được hiện
  Và hiện thông báo cần quản trị khai tài khoản nhận ở cài đặt (câu chữ: câu hỏi 4)
```

### DON-AC-032 — Đơn chờ chuyển khoản ở Chờ thanh toán, ngoài hàng chờ pha (DON-FR-010)
```gherkin
Cho trước hàng chờ pha đang trống
  Và đơn Tại quán bàn 4 có Trà sữa và Cà phê sữa, số phải trả 55.000đ
Khi An chọn cách trả Chuyển khoản với tài khoản TK1
Thì đơn 20261208-1-011 ở trạng thái Chờ thanh toán
  Và hàng chờ pha vẫn trống
  Và hiện cảnh báo "Chưa thấy tiền về thì chưa xác nhận."
```

### DON-AC-033 — Đơn Chờ thanh toán đổi sang tiền mặt (DON-FR-010)
```gherkin
Cho trước đơn 20261208-1-011 ở Chờ thanh toán, số phải trả 55.000đ, khách không chuyển khoản
  Và An đã đổi cách trả sang Tiền mặt và nhập tiền khách đưa 100.000đ
Khi An xác nhận đã thu
Thì đơn 20261208-1-011 chuyển Đã thu – Chờ pha, tiền thối 45.000đ
  Và đơn không có khoản chuyển khoản nào
  Và 2 món của đơn vào hàng chờ pha
```

### DON-AC-034 — Đơn Chờ thanh toán bị huỷ (DON-FR-010)
```gherkin
Cho trước đơn 20261208-1-011 ở Chờ thanh toán, số phải trả 55.000đ, tiền chưa về
Khi An huỷ đơn với lý do "khách đổi ý"
Thì đơn 20261208-1-011 chuyển Đã huỷ kèm lý do "khách đổi ý", người An, giờ huỷ
  Và không món nào của đơn vào hàng chờ pha
```

### DON-AC-035 — Xác nhận tiền về thì ghi khoản chuyển khoản đủ thông tin (DON-FR-011)
```gherkin
Cho trước đơn 20261208-1-011 ở Chờ thanh toán, số phải trả 55.000đ
  Và An thấy 55.000đ về tài khoản TK1 trên ứng dụng ngân hàng
Khi lúc 09:42 An xác nhận đã thấy tiền về với số thực nhận 55.000đ, tài khoản TK1
Thì đơn có khoản chuyển khoản: số thực nhận 55.000đ, tài khoản TK1, giờ xác nhận 09:42, người xác nhận An
  Và đơn chuyển Đã thu – Chờ pha, 2 món vào hàng chờ pha
```

### DON-AC-036 — Chưa chọn tài khoản nhận thì không ghi khoản chuyển khoản (DON-FR-011)
```gherkin
Cho trước quản trị đã khai 2 tài khoản nhận TK1 và TK2
  Và đơn 20261208-1-011 ở Chờ thanh toán, số phải trả 55.000đ
  Và An đã nhập số thực nhận 55.000đ nhưng chưa chọn tài khoản nhận
Khi An xác nhận đã thấy tiền về
Thì không có khoản chuyển khoản nào được ghi
  Và đơn giữ Chờ thanh toán, không món nào vào hàng chờ pha
```

### DON-AC-037 — Chuyển dư thì ghi khoản trả lại tiền mặt, tính là chi của ca (DON-FR-012)
```gherkin
Cho trước đơn 20261208-1-011 ở Chờ thanh toán, số phải trả 55.000đ
  Và tiền mặt phải có của ca sáng đang là 800.000đ
Khi An xác nhận tiền về với số thực nhận 60.000đ, tài khoản TK1
Thì đơn có khoản chuyển khoản 60.000đ và khoản trả lại tiền mặt 5.000đ kèm ghi chú "chuyển dư"
  Và khoản trả lại 5.000đ được tính là chi tiền mặt của ca sáng, tiền mặt phải có còn 795.000đ
  Và đơn chuyển Đã thu – Chờ pha
```

### DON-AC-038 — Chuyển đúng số thì không có khoản trả lại (DON-FR-012)
```gherkin
Cho trước đơn 20261208-1-011 ở Chờ thanh toán, số phải trả 55.000đ
  Và tiền mặt phải có của ca sáng đang là 800.000đ
Khi An xác nhận tiền về với số thực nhận 55.000đ, tài khoản TK1
Thì đơn không có khoản trả lại nào
  Và tiền mặt phải có của ca sáng vẫn 800.000đ
```

### DON-AC-039 — Chuyển thiếu thì đơn chưa đã trả và báo số còn thiếu (DON-FR-013)
```gherkin
Cho trước đơn 20261208-1-011 ở Chờ thanh toán, số phải trả 55.000đ
Khi An xác nhận tiền về với số thực nhận 50.000đ, tài khoản TK1
Thì đơn có khoản chuyển khoản 50.000đ nhưng chưa "đã trả"
  Và hiện "Còn thiếu 5.000đ."
  Và không món nào của đơn vào hàng chờ pha
  Và hộp thu tiền cho chọn thu thêm bằng tiền mặt hoặc chuyển khoản
```

### DON-AC-040 — Thu thêm phần thiếu bằng tiền mặt thì đơn đã trả (DON-FR-013)
```gherkin
Cho trước đơn 20261208-1-011 số phải trả 55.000đ đã có khoản chuyển khoản xác nhận 50.000đ, còn thiếu 5.000đ
  Và An chọn thu thêm bằng tiền mặt, nhập tiền khách đưa 5.000đ
Khi An xác nhận đã thu
Thì đơn "đã trả", trạng thái Đã thu – Chờ pha
  Và đơn ghi chuyển khoản 50.000đ, tiền mặt 5.000đ, tiền thối 0đ
  Và 2 món của đơn vào hàng chờ pha
```

### DON-AC-041 — Thu thêm phần thiếu bằng chuyển khoản (DON-FR-013)
```gherkin
Cho trước đơn 20261208-1-011 số phải trả 55.000đ đã có khoản chuyển khoản xác nhận 50.000đ, còn thiếu 5.000đ
Khi An chọn thu thêm phần thiếu bằng chuyển khoản với tài khoản TK1
Thì hộp thu tiền hiện mã VietQR số tiền 5.000đ, nội dung có mã đơn 20261208-1-011
  Và đơn vẫn chưa "đã trả" cho tới khi An xác nhận 5.000đ về
```

### DON-AC-042 — Trả kết hợp đủ tổng thì đơn đã trả (DON-FR-014)
```gherkin
Cho trước đơn Tại quán bàn 1 số phải trả 47.000đ, cách trả Kết hợp
  Và đơn đã ghi tiền mặt nhận 40.000đ, phần chuyển khoản 7.000đ đang chờ
Khi An xác nhận tiền về với số thực nhận 7.000đ, tài khoản TK1
Thì đơn "đã trả", trạng thái Đã thu – Chờ pha
  Và đơn ghi rõ tiền mặt 40.000đ, chuyển khoản 7.000đ
```

### DON-AC-043 — Trả kết hợp chưa đủ tổng thì đơn chưa đã trả (DON-FR-014)
```gherkin
Cho trước đơn Tại quán bàn 1 số phải trả 47.000đ, cách trả Kết hợp
  Và đơn đã ghi tiền mặt nhận 40.000đ, phần chuyển khoản 7.000đ đang chờ
Khi An xác nhận tiền về với số thực nhận 5.000đ, tài khoản TK1
Thì đơn chưa "đã trả", không món nào vào hàng chờ pha
  Và hiện "Còn thiếu 2.000đ."
```

### DON-AC-044 — Mất internet vẫn ghi đơn, cấp mã, thu tiền, vào hàng chờ (DON-FR-015)
```gherkin
Cho trước máy quầy 1 mất internet từ 10:00, ca sáng Đang mở
  Và đơn Tại quán bàn 4 có 1 Cà phê sữa 25.000đ, An đã nhập tiền khách đưa 50.000đ
Khi lúc 10:05 An xác nhận đã thu
Thì đơn được cấp mã 20261208-1-012, trạng thái Đã thu – Chờ pha, tiền thối 25.000đ
  Và món Cà phê sữa vào hàng chờ pha
  Và đơn và khoản thu được đánh dấu chờ đồng bộ
  Và hiện cảnh báo "Mất mạng: đơn lưu trên máy quầy, chờ đồng bộ."
```

### DON-AC-045 — Mất internet vẫn xác nhận tay chuyển khoản (DON-FR-015)
```gherkin
Cho trước máy quầy 1 mất internet, đơn 20261208-1-013 ở Chờ thanh toán số phải trả 55.000đ
  Và An thấy 55.000đ về TK1 trên ứng dụng ngân hàng của điện thoại
Khi An xác nhận đã thấy tiền về với số thực nhận 55.000đ, tài khoản TK1
Thì đơn 20261208-1-013 chuyển Đã thu – Chờ pha, món vào hàng chờ pha
  Và khoản chuyển khoản và đơn được đánh dấu chờ đồng bộ
```

### DON-AC-046 — Có internet lại thì đồng bộ mọi bản ghi chờ (DON-FR-016)
```gherkin
Cho trước máy quầy 1 có 6 bản ghi chờ đồng bộ: đơn 20261208-1-012, 013, 014 và 3 khoản thu của 3 đơn đó
Khi máy quầy 1 có internet lại
Thì cả 6 bản ghi được đồng bộ và bỏ dấu chờ đồng bộ
  Và dữ liệu đồng bộ có đúng 3 đơn mã 012, 013, 014, mỗi đơn một bản, mỗi đơn đúng một khoản thu
```

### DON-AC-047 — Gửi lỗi một bản ghi thì giữ chờ đồng bộ, thử lại sau (DON-FR-016)
```gherkin
Cho trước máy quầy 1 có 3 đơn chờ đồng bộ: 20261208-1-012, 013, 014
  Và internet đã có lại
Khi việc gửi đơn 20261208-1-014 bị lỗi, đơn 012 và 013 gửi thành công
Thì đơn 012 và 013 bỏ dấu chờ đồng bộ
  Và đơn 014 vẫn giữ dấu chờ đồng bộ, vẫn đủ dữ liệu trên máy quầy
  Và đơn 014 được gửi lại ở lần đồng bộ sau
```

### DON-AC-048 — Gửi lại bản ghi đã tới nơi thì không nhân đôi (DON-FR-016)
```gherkin
Cho trước đơn 20261208-1-013 đã được gửi tới nơi đồng bộ nhưng máy quầy 1 chưa nhận được phản hồi vì mạng rớt
  Và đơn 013 vẫn mang dấu chờ đồng bộ trên máy quầy
Khi máy quầy 1 gửi lại đơn 20261208-1-013
Thì dữ liệu đồng bộ chỉ có một đơn mã 20261208-1-013 và một khoản thu của đơn đó
  Và đơn 013 trên máy quầy bỏ dấu chờ đồng bộ
```

### DON-AC-049 — Đánh dấu trả sau có lý do thì đơn Chưa thu – Chờ pha, món vào hàng chờ (DON-FR-017)
```gherkin
Cho trước loại thao tác "trả sau" đang bật bắt buộc lý do
  Và đơn Tại quán bàn 6 có 1 Trà đào 30.000đ, khách quen xin trả sau
Khi lúc 10:10 An đánh dấu trả sau với lý do "khách quen"
Thì đơn 20261208-1-015 được ghi ở trạng thái Chưa thu – Chờ pha, lý do "khách quen", người An, giờ 10:10
  Và món Trà đào vào hàng chờ pha
  Và đơn 015 có trong danh sách đơn chờ thu của ca sáng
```

### DON-AC-050 — Trả sau chưa chọn lý do khi bắt buộc đang bật (DON-FR-017)
```gherkin
Cho trước loại thao tác "trả sau" đang bật bắt buộc lý do
  Và đơn Tại quán bàn 6 có 1 Trà đào 30.000đ
Khi An đánh dấu trả sau mà chưa chọn lý do
Thì đơn không được ghi Chưa thu – Chờ pha, món không vào hàng chờ pha
  Và hiện "Chọn lý do."
```

### DON-AC-051 — Quản trị đã tắt bắt buộc lý do trả sau thì được để trống (DON-FR-017)
```gherkin
Cho trước chị Hiên đã tắt bắt buộc lý do cho loại thao tác "trả sau"
  Và đơn Tại quán bàn 6 có 1 Trà đào 30.000đ
Khi An đánh dấu trả sau không chọn lý do
Thì đơn được ghi Chưa thu – Chờ pha, lý do để trống, người An, giờ
  Và món Trà đào vào hàng chờ pha
```

### DON-AC-052 — Mở đơn từ danh sách chờ thu để thu tiếp từ bước chọn cách trả (DON-FR-018)
```gherkin
Cho trước danh sách chờ thu của ca sáng có đơn 20261208-1-015 (bàn 6, 30.000đ) và 20261208-1-016 (bàn 9, 25.000đ), đều trả sau
Khi An chọn thu tiếp đơn 20261208-1-015
Thì hộp thu tiền mở ở bước chọn cách trả cho đơn 015, số phải trả 30.000đ
```

### DON-AC-053 — Thu xong đơn trả sau thì đơn rời danh sách chờ thu (DON-FR-018)
```gherkin
Cho trước danh sách chờ thu của ca sáng có đơn 015 (30.000đ) và 016 (25.000đ)
  Và An đang thu đơn 015 bằng tiền mặt, đã nhập tiền khách đưa 50.000đ
Khi An xác nhận đã thu
Thì đơn 015 "đã trả", tiền thối 20.000đ
  Và danh sách chờ thu chỉ còn đơn 016
  Và món của đơn 015 không vào hàng chờ pha thêm lần nữa
```

### DON-AC-054 — Danh sách chờ thu không có đơn đã thu và đơn đã huỷ (DON-FR-018)
```gherkin
Cho trước ca sáng có đơn 007 Đã thu – Chờ pha, đơn 008 Đã huỷ, đơn 015 và 016 trả sau chưa thu
Khi An mở danh sách đơn chờ thu của ca sáng
Thì danh sách chỉ có đơn 015 và 016
```

### DON-AC-055 — Dòng tặng ghi giá niêm yết gồm topping, giảm bằng giá đó, 0đ (DON-FR-019)
```gherkin
Cho trước đơn Tại quán bàn 3 đang ghi có 2 Cà phê sữa, số phải trả 50.000đ
Khi lúc 10:20 An thêm dòng tặng 1 Trà sữa kèm trân châu 1 phần, loại tặng "khách quen"
Thì đơn có dòng tặng: giá niêm yết 35.000đ, khoản giảm 35.000đ, thành tiền 0đ, loại tặng "khách quen", người An, giờ 10:20
  Và số phải trả của đơn vẫn 50.000đ
```

### DON-AC-056 — Dòng tặng chưa chọn loại tặng (DON-FR-019)
```gherkin
Cho trước đơn Tại quán bàn 3 đang ghi có 2 Cà phê sữa, số phải trả 50.000đ
Khi An thêm dòng tặng 1 Trà sữa mà chưa chọn loại tặng
Thì đơn không có thêm dòng nào, số phải trả vẫn 50.000đ
  Và hiện "Chọn lý do."
```

### DON-AC-057 — Tặng khi khách chưa có bill: bill mới 0đ đã trả ngay (DON-FR-020)
```gherkin
Cho trước khách quen ngồi bàn 1 chưa có bill nào, quán mời 1 ly
Khi An tạo bill Tại quán bàn 1 chỉ có 1 dòng tặng Cà phê sữa, loại tặng "khách quen"
Thì bill mới 20261208-1-017 có số phải trả 0đ và "đã trả" ngay, không mở hộp thu tiền
  Và món Cà phê sữa vào hàng chờ pha
```

### DON-AC-058 — Bill mới có dòng tặng và một dòng thường thì phải qua bước thu (DON-FR-020)
```gherkin
Cho trước An đang ghi bill Tại quán bàn 1 có 1 dòng tặng Cà phê sữa (loại "khách quen") và 1 Nước suối 10.000đ
Khi An chuyển bill sang bước thu tiền
Thì hộp thu tiền mở với số phải trả 10.000đ
  Và bill chưa "đã trả", không món nào vào hàng chờ pha
```

### DON-AC-059 — Thêm dòng tặng vào bill đã thu: trạng thái và số phải trả không đổi (DON-FR-021)
```gherkin
Cho trước đơn 20261208-1-007 ở Đã thu – Chờ pha, số phải trả 55.000đ, tiền mặt 55.000đ, thuộc ca sáng đang mở
Khi An thêm vào đơn 007 dòng tặng 1 Cà phê đen, loại tặng "bù khách chờ lâu"
Thì đơn 007 vẫn Đã thu – Chờ pha, số phải trả vẫn 55.000đ, khoản thu không đổi
  Và không mở hộp thu tiền
  Và dòng tặng Cà phê đen vào hàng chờ pha
```

### DON-AC-060 — Thêm dòng tặng vào bill đã thu mà chưa chọn loại tặng (DON-FR-021)
```gherkin
Cho trước đơn 20261208-1-007 ở Đã thu – Chờ pha có 2 dòng, số phải trả 55.000đ
Khi An thêm vào đơn 007 dòng tặng 1 Cà phê đen mà chưa chọn loại tặng
Thì đơn 007 vẫn 2 dòng, số phải trả 55.000đ
  Và hiện "Chọn lý do."
```

### DON-AC-061 — Chọn món có nguyên liệu đã báo hết thì cảnh báo hỏi khách (DON-FR-022)
```gherkin
Cho trước nguyên liệu đào miếng đã được báo hết lúc 08:00
  Và An đang ghi đơn Tại quán bàn 3
Khi An chọn thêm Trà đào vào đơn
Thì hiện cảnh báo "Thiếu nguyên liệu. Hỏi khách trước khi bán."
  Và Trà đào không bị chặn, An được ghi phần thiếu trên dòng món
```

### DON-AC-062 — Khách đồng ý bỏ nguyên liệu: ghi trên dòng, giá giữ nguyên (DON-FR-022)
```gherkin
Cho trước đơn Tại quán bàn 3 có dòng Trà đào 30.000đ, đào miếng đã báo hết, khách đồng ý uống không có đào miếng
Khi lúc 10:30 An ghi trên dòng Trà đào: bỏ "đào miếng", "khách đồng ý", lý do "hết nguyên liệu"
Thì dòng Trà đào ghi: nguyên liệu bị bỏ "đào miếng", "khách đồng ý", lý do "hết nguyên liệu", người An, giờ 10:30
  Và thành tiền dòng Trà đào vẫn 30.000đ
```

### DON-AC-063 — Ghi bỏ nguyên liệu mà chưa chọn lý do (DON-FR-022)
```gherkin
Cho trước đơn Tại quán bàn 3 có dòng Trà đào 30.000đ, đào miếng đã báo hết, khách đồng ý bỏ
Khi An ghi bỏ "đào miếng", "khách đồng ý" trên dòng Trà đào mà chưa chọn lý do
Thì dòng Trà đào không ghi phần bỏ nguyên liệu
  Và hiện "Chọn lý do."
```

### DON-AC-064 — Khách không đồng ý thì không bán món đó (DON-FR-022)
```gherkin
Cho trước đơn đang ghi Tại quán bàn 3 có Cà phê sữa 25.000đ và Trà đào 30.000đ, số phải trả 55.000đ
  Và đào miếng đã báo hết, khách không đồng ý uống Trà đào thiếu đào
Khi An bỏ dòng Trà đào khỏi đơn
Thì đơn chỉ còn dòng Cà phê sữa, số phải trả 25.000đ
  Và đơn không có dòng Trà đào nào
```

### DON-AC-065 — Phát hiện thiếu lúc pha: ghi trên dòng món ở hàng chờ (DON-FR-022)
```gherkin
Cho trước đơn 20261208-1-007 Đã thu – Chờ pha, dòng Trà đào 30.000đ đang ở hàng chờ pha
  Và lúc pha Bình thấy hết đào miếng, khách đồng ý bỏ
Khi Bình ghi trên dòng Trà đào ở hàng chờ: bỏ "đào miếng", "khách đồng ý", lý do "hết nguyên liệu"
Thì dòng Trà đào của đơn 007 ghi phần bỏ, "khách đồng ý", lý do, người Bình, giờ
  Và thành tiền dòng vẫn 30.000đ, số phải trả đơn 007 vẫn 55.000đ
  Và món vẫn ở hàng chờ pha
```

### DON-AC-066 — Nhân viên tự chọn topping thay và lượng thay (DON-FR-023)
```gherkin
Cho trước đơn Tại quán bàn 3 có dòng Trà sữa kèm trân châu 1 phần, thành tiền 35.000đ
  Và trân châu (có dấu topping) đã báo hết; khách muốn lấy thạch, An chấp nhận
Khi An ghi trên dòng Trà sữa: thay "trân châu" bằng "thạch" lượng 30 g, "khách đồng ý", lý do "hết nguyên liệu"
Thì dòng Trà sữa ghi: bỏ trân châu, thay thạch 30 g, "khách đồng ý", lý do "hết nguyên liệu", người An, giờ
  Và thành tiền dòng vẫn 35.000đ
```

### DON-AC-067 — Nguyên liệu không có dấu topping thì không cho thay (DON-FR-023)
```gherkin
Cho trước đơn Tại quán bàn 3 có dòng Trà sữa 30.000đ
  Và sữa tươi (không có dấu topping) đã báo hết
Khi An chọn thay "sữa tươi" bằng một nguyên liệu khác trên dòng Trà sữa
Thì không cho ghi nguyên liệu thay
  Và dòng Trà sữa chỉ cho chọn bỏ "sữa tươi" hoặc bỏ dòng món
```

### DON-AC-068 — Hệ thống không tự gợi ý nguyên liệu thay (DON-FR-023)
```gherkin
Cho trước đơn Tại quán bàn 3 có dòng Trà sữa kèm trân châu 1 phần, trân châu đã báo hết
  Và kho có thạch (có dấu topping) còn hàng
Khi An mở phần ghi thiếu nguyên liệu cho "trân châu" trên dòng Trà sữa
Thì ô nguyên liệu thay để trống, không có nguyên liệu nào được điền sẵn hay gợi ý
  Và mặc định là bỏ "trân châu"
```

### DON-AC-069 — Huỷ đơn chưa thu có lý do (DON-FR-024)
```gherkin
Cho trước đơn Tại quán bàn 10 đã ghi, chưa thu, có Trà sữa và Cà phê sữa, số phải trả 55.000đ
Khi lúc 10:40 An huỷ đơn với lý do "khách đổi ý"
Thì đơn chuyển Đã huỷ, lý do "khách đổi ý", người An, giờ 10:40
  Và không món nào của đơn vào hàng chờ pha
```

### DON-AC-070 — Huỷ đơn chưa chọn lý do (DON-FR-024)
```gherkin
Cho trước đơn Tại quán bàn 10 đã ghi, chưa thu, số phải trả 55.000đ
Khi An huỷ đơn mà chưa chọn lý do
Thì đơn giữ nguyên trạng thái, không thành Đã huỷ
  Và hiện "Chọn lý do."
```

### DON-AC-071 — Đơn đã huỷ vẫn tra cứu được, không bị xoá (DON-FR-024)
```gherkin
Cho trước đơn 20261208-1-018 đã huỷ lúc 10:40 bởi An với lý do "khách đổi ý"
Khi chị Hiên tra cứu đơn theo mã 20261208-1-018
Thì thấy đơn 018 ở trạng thái Đã huỷ với đủ dòng món, số tiền, lý do "khách đổi ý", người An, giờ 10:40
```

### DON-AC-072 — Huỷ một món đã thu thì hoàn tiền mặt đúng thành tiền dòng (DON-FR-025)
```gherkin
Cho trước đơn 20261208-1-007 Đã thu – Chờ pha (tiền mặt 55.000đ) có Cà phê sữa 25.000đ và Trà đào 30.000đ chưa pha
  Và tiền mặt phải có của ca sáng là 850.000đ
Khi Bình huỷ món Trà đào với lý do "khách đổi ý"
Thì ca sáng có khoản hoàn tiền mặt 30.000đ gắn đơn 007, tính là chi tiền mặt của ca
  Và tiền mặt phải có của ca sáng còn 820.000đ
```

### DON-AC-073 — Huỷ cả đơn đã trả thì hoàn toàn bộ số đã thu (DON-FR-025)
```gherkin
Cho trước đơn Tại quán bàn 1 "đã trả" 47.000đ bằng tiền mặt, chưa món nào pha
  Và tiền mặt phải có của ca sáng là 850.000đ
Khi An huỷ đơn với lý do "khách đổi ý"
Thì đơn chuyển Đã huỷ
  Và ca sáng có khoản hoàn tiền mặt 47.000đ, tiền mặt phải có còn 803.000đ
```

### DON-AC-074 — Tiền mặt trong quỹ không đủ để hoàn (DON-FR-025)
```gherkin
Cho trước đơn 20261208-1-007 Đã thu có Trà đào 30.000đ chưa pha
  Và tiền mặt phải có của ca sáng chỉ còn 20.000đ
Khi Bình huỷ món Trà đào với lý do "khách đổi ý"
Thì không có khoản hoàn nào được ghi, tiền mặt phải có vẫn 20.000đ
  Và hiện "Số tiền không hợp lệ hoặc lớn hơn tiền trong quỹ."
  Và Trà đào vẫn ở hàng chờ pha (xem câu hỏi 12)
```

### DON-AC-075 — Tiền mặt trong quỹ vừa bằng số hoàn (DON-FR-025)
```gherkin
Cho trước đơn 20261208-1-007 Đã thu có Trà đào 30.000đ chưa pha
  Và tiền mặt phải có của ca sáng đúng 30.000đ
Khi Bình huỷ món Trà đào với lý do "khách đổi ý"
Thì ca sáng có khoản hoàn tiền mặt 30.000đ
  Và tiền mặt phải có của ca sáng còn 0đ
```

### DON-AC-076 — Huỷ món của đơn trả sau chưa thu thì không có khoản hoàn (DON-FR-025)
```gherkin
Cho trước đơn 20261208-1-016 trả sau, chưa thu, có Cà phê sữa 25.000đ và Cà phê đen 22.000đ chưa pha, số phải trả 47.000đ
  Và tiền mặt phải có của ca sáng là 850.000đ
Khi An huỷ món Cà phê đen với lý do "khách đổi ý"
Thì không có khoản hoàn tiền nào được ghi, tiền mặt phải có vẫn 850.000đ
  Và số phải trả của đơn 016 còn 25.000đ
```

### DON-AC-077 — Món có pha chế chưa có công thức cho hình thức đã chọn bị chặn (DON-FR-026)
```gherkin
Cho trước Trà đào có công thức cho Tại quán nhưng chưa có công thức hợp lệ cho Mang đi
  Và An đang ghi đơn hình thức Mang đi
Khi An thêm Trà đào vào đơn
Thì đơn không có dòng Trà đào
  Và hiện "Món chưa có công thức, chưa bán được."
```

### DON-AC-078 — Món có công thức cho hình thức đã chọn thì thêm được (DON-FR-026)
```gherkin
Cho trước Trà đào có công thức hợp lệ cho Tại quán, chưa có cho Mang đi
  Và An đang ghi đơn Tại quán bàn 3
Khi An thêm Trà đào vào đơn
Thì đơn có dòng Trà đào 30.000đ
  Và hiện "Đã thêm vào đơn."
```

### DON-AC-079 — Món không pha chế (nước suối) thêm được (DON-FR-026)
```gherkin
Cho trước Nước suối là món không pha chế, công thức 1 chai
  Và An đang ghi đơn Mang đi
Khi An thêm Nước suối vào đơn
Thì đơn có dòng Nước suối 10.000đ
```

### DON-AC-080 — Hàng chờ theo giờ vào, có bàn hoặc mang đi, ghi chú, số phút chờ (DON-FR-027)
```gherkin
Cho trước hàng chờ pha có 3 món: Cà phê sữa bàn 3 ghi chú "ít ngọt" vào lúc 09:00; Trà sữa mang đi vào lúc 09:05; Trà đào bàn 5 vào lúc 09:12
Khi lúc 09:20 Bình mở hàng chờ pha
Thì danh sách theo thứ tự: Cà phê sữa – "Bàn 3" – "ít ngọt" – 20 phút; Trà sữa – "mang đi" – 15 phút; Trà đào – "Bàn 5" – 8 phút
```

### DON-AC-081 — Món vừa vào hàng chờ hiện 0 phút, nằm cuối (DON-FR-027)
```gherkin
Cho trước hàng chờ pha có Cà phê sữa bàn 3 vào lúc 09:00
  Và Nước suối mang đi vừa vào hàng chờ lúc 09:20:00
Khi lúc 09:20:30 Bình mở hàng chờ pha
Thì Nước suối nằm cuối danh sách, sau Cà phê sữa
  Và Nước suối hiện 0 phút đã chờ
```

### DON-AC-082 — Món của đơn Chờ thanh toán không cho pha (DON-FR-028)
```gherkin
Cho trước đơn 20261208-1-011 ở Chờ thanh toán (chưa thu, không trả sau) có Trà sữa
Khi Bình chọn pha món Trà sữa của đơn 011
Thì món không chuyển sang pha, không hiện công thức
  Và hiện "Đơn chưa thu tiền, chưa pha được."
```

### DON-AC-083 — Món của đơn Đã thu – Chờ pha được pha (DON-FR-028)
```gherkin
Cho trước đơn 20261208-1-007 ở Đã thu – Chờ pha, Trà đào đang ở hàng chờ pha
Khi Bình chọn pha Trà đào của đơn 007
Thì hệ thống cho pha và hiện công thức thực của dòng Trà đào
```

### DON-AC-084 — Món của đơn trả sau được pha (DON-FR-028)
```gherkin
Cho trước đơn 20261208-1-015 ở Chưa thu – Chờ pha (trả sau, lý do "khách quen"), Trà đào đang ở hàng chờ pha
Khi Bình chọn pha Trà đào của đơn 015
Thì hệ thống cho pha và hiện công thức thực của dòng Trà đào
  Và không hiện "Đơn chưa thu tiền, chưa pha được."
```

### DON-AC-085 — Ly làm lại được pha ngay (DON-FR-028)
```gherkin
Cho trước Bình đã ghi bản ghi làm lại 1 Trà đào cho đơn gốc 20261208-1-007, lý do "khách làm đổ"
  Và ly làm lại đang ở hàng chờ pha, không có khoản thu nào cho ly này
Khi Bình chọn pha ly Trà đào làm lại
Thì hệ thống cho pha và hiện công thức thực của dòng Trà đào
```

### DON-AC-086 — Dòng tặng của bill 0đ được pha (DON-FR-028)
```gherkin
Cho trước bill 20261208-1-017 chỉ có dòng tặng Cà phê sữa, số phải trả 0đ, "đã trả"
Khi Bình chọn pha Cà phê sữa của bill 017
Thì hệ thống cho pha và hiện công thức thực của dòng Cà phê sữa
```

### DON-AC-087 — Công thức thực cộng lựa chọn gia giảm và topping (DON-FR-029)
```gherkin
Cho trước dòng Trà sữa Tại quán bán theo công thức phiên bản 2: trà đen ủ 150 ml, sữa tươi 30 ml, syrup đường 20 ml
  Và dòng có lựa chọn "ít đường" (−10 ml syrup đường) và trân châu 1 phần (+30 g trân châu)
Khi Bình chọn dòng Trà sữa ở hàng chờ pha
Thì khung cách pha hiện: trà đen ủ 150 ml, sữa tươi 30 ml, syrup đường 10 ml, trân châu 30 g
  Và hiện các bước làm của phiên bản 2
```

### DON-AC-088 — Công thức đổi sau lúc bán: hiện phiên bản lúc bán (DON-FR-029)
```gherkin
Cho trước dòng Trà sữa Tại quán, "đường bình thường", được bán lúc 09:00 theo công thức phiên bản 2 (syrup đường 20 ml)
  Và lúc 09:10 chị Hiên lưu công thức Trà sữa phiên bản 3 (syrup đường 25 ml)
Khi lúc 09:15 Bình chọn dòng Trà sữa đó ở hàng chờ pha
Thì khung cách pha hiện syrup đường 20 ml theo phiên bản 2
```

### DON-AC-089 — Lượng sau gia giảm nhỏ hơn 0 thì hiện 0 (DON-FR-029)
```gherkin
Cho trước dòng Trà sữa Tại quán phiên bản 2 (syrup đường 20 ml) với lựa chọn "không đường" (−25 ml syrup đường)
Khi Bình chọn dòng Trà sữa ở hàng chờ pha
Thì khung cách pha hiện syrup đường 0 ml, không hiện số âm
```

### DON-AC-090 — Dòng có bỏ và thay nguyên liệu: công thức thực theo phần thay, bỏ (DON-FR-029)
```gherkin
Cho trước dòng Trà sữa Tại quán phiên bản 2 kèm trân châu 1 phần
  Và dòng đã ghi: bỏ trân châu, thay thạch 30 g, "khách đồng ý"
Khi Bình chọn dòng Trà sữa ở hàng chờ pha
Thì khung cách pha hiện thạch 30 g và không có trân châu
  Và các nguyên liệu khác theo phiên bản 2: trà đen ủ 150 ml, sữa tươi 30 ml, syrup đường 20 ml
```

### DON-AC-091 — Đánh dấu xong ghi giờ xong và người pha (DON-FR-030)
```gherkin
Cho trước Cà phê sữa của đơn 20261208-1-007 đang ở hàng chờ pha, Bình đăng nhập máy quầy 1
Khi lúc 09:25 Bình đánh dấu Cà phê sữa đã xong
Thì món Cà phê sữa ở trạng thái Đã xong, giờ xong 09:25, người pha Bình
  Và món rời hàng chờ pha
  Và hiện "Đã xong."
```

### DON-AC-092 — Người pha là người đánh dấu, giờ do hệ thống lấy (DON-FR-030)
```gherkin
Cho trước đơn 20261208-1-007 do An ghi lúc 09:15, Trà đào đang ở hàng chờ pha
  Và Bình đang đăng nhập máy quầy 1, đồng hồ máy là 09:31
Khi Bình đánh dấu Trà đào đã xong
Thì người pha của Trà đào là Bình, không phải An
  Và giờ xong là 09:31 do hệ thống tự lấy, không có ô nhập giờ tay
```

### DON-AC-093 — Còn món chưa xong thì đơn giữ Chờ pha (DON-FR-031)
```gherkin
Cho trước đơn 20261208-1-007 Đã thu – Chờ pha có Cà phê sữa và Trà đào, cả hai đang chờ pha
Khi Bình đánh dấu Cà phê sữa đã xong
Thì đơn 007 vẫn ở trạng thái Chờ pha
  Và Trà đào vẫn ở hàng chờ pha
```

### DON-AC-094 — Mọi món xong thì đơn Hoàn tất (DON-FR-031)
```gherkin
Cho trước đơn 20261208-1-007 có Cà phê sữa đã xong và Trà đào đang chờ pha
Khi Bình đánh dấu Trà đào đã xong
Thì đơn 007 chuyển Hoàn tất
```

### DON-AC-095 — Món đã huỷ không tính khi xét Hoàn tất (DON-FR-031)
```gherkin
Cho trước đơn 20261208-1-020 có 3 dòng: Cà phê sữa đã xong, Trà đào đã huỷ (lý do "khách đổi ý"), Trà sữa đang chờ pha
Khi Bình đánh dấu Trà sữa đã xong
Thì đơn 020 chuyển Hoàn tất
```

### DON-AC-096 — Đơn Hoàn tất thêm dòng tặng thì mở lại, dòng tặng vào hàng chờ (DON-FR-032)
```gherkin
Cho trước đơn 20261208-1-007 ở Hoàn tất, số phải trả 55.000đ, thuộc ca sáng đang mở
Khi An thêm vào đơn 007 dòng tặng 1 Cà phê đen, loại tặng "khách quen"
Thì đơn 007 chuyển lại Chờ pha
  Và dòng tặng Cà phê đen vào hàng chờ pha
  Và số phải trả đơn 007 vẫn 55.000đ
```

### DON-AC-097 — Ly làm lại không mở lại đơn Hoàn tất (DON-FR-032)
```gherkin
Cho trước đơn 20261208-1-007 ở Hoàn tất
Khi Bình ghi làm lại 1 Trà đào cho đơn 007 với lý do "khách làm đổ"
Thì đơn 007 vẫn ở Hoàn tất
  Và ly Trà đào làm lại vào hàng chờ pha theo bản ghi làm lại riêng
```

### DON-AC-098 — Ghi bản ghi làm lại gắn đơn gốc, bill không đổi (DON-FR-033)
```gherkin
Cho trước đơn 20261208-1-007 ở Hoàn tất có 2 dòng (Cà phê sữa 25.000đ, Trà đào 30.000đ), số phải trả 55.000đ, thuộc ca sáng đang mở
  Và khách bàn 2 làm đổ ly Trà đào
Khi lúc 10:50 Bình ghi làm lại dòng Trà đào số lượng 1 với lý do "khách làm đổ"
Thì có bản ghi làm lại: đơn gốc 007, dòng gốc Trà đào, món Trà đào, số lượng 1, lý do "khách làm đổ", người làm Bình, giờ 10:50, ca sáng
  Và đơn 007 vẫn 2 dòng, số phải trả vẫn 55.000đ
```

### DON-AC-099 — Làm lại chưa chọn lý do (DON-FR-033)
```gherkin
Cho trước đơn 20261208-1-007 ở Hoàn tất có dòng Trà đào
Khi Bình ghi làm lại dòng Trà đào số lượng 1 mà chưa chọn lý do
Thì không có bản ghi làm lại nào được ghi, không ly nào vào hàng chờ pha
  Và hiện "Chọn lý do."
```

### DON-AC-100 — Ly làm lại vào hàng chờ pha (DON-FR-034)
```gherkin
Cho trước đơn 20261208-1-007 bàn 2 ở Hoàn tất, hàng chờ pha đang trống
Khi Bình ghi làm lại 1 Trà đào cho đơn 007 với lý do "pha sai"
Thì hàng chờ pha có 1 Trà đào làm lại, ghi đơn gốc 20261208-1-007, "Bàn 2"
```

### DON-AC-101 — Đơn gốc thuộc ca đã chốt: làm lại ghi ở ca đang mở, vẫn vào hàng chờ (DON-FR-034)
```gherkin
Cho trước đơn 20261208-1-003 bàn 5 thuộc ca sáng, ca sáng đã chốt lúc 13:00
  Và ca chiều Đang mở, Bình chịu trách nhiệm
Khi lúc 14:00 Bình ghi làm lại 1 Cà phê sữa cho đơn 003 với lý do "khách làm đổ"
Thì bản ghi làm lại thuộc ca chiều và trỏ về đơn gốc 003
  Và ly Cà phê sữa làm lại vào hàng chờ pha
  Và ca sáng và bill đơn 003 không có thêm dòng nào
```

### DON-AC-102 — Huỷ một món chưa pha có lý do (DON-FR-035)
```gherkin
Cho trước đơn 20261208-1-007 có Cà phê sữa đã xong và Trà đào đang chờ pha
Khi lúc 09:28 Bình huỷ món Trà đào với lý do "khách đổi ý"
Thì dòng Trà đào ở trạng thái Đã huỷ, lý do "khách đổi ý", người Bình, giờ 09:28
  Và Trà đào rời hàng chờ pha
```

### DON-AC-103 — Huỷ món chưa chọn lý do (DON-FR-035)
```gherkin
Cho trước đơn 20261208-1-007 có Trà đào đang chờ pha
Khi Bình huỷ món Trà đào mà chưa chọn lý do
Thì Trà đào không bị huỷ, vẫn ở hàng chờ pha
  Và hiện "Chọn lý do."
```

### DON-AC-104 — Ghi lỗi tạm thời "đã thu quên làm" có đơn liên quan (DON-FR-036)
```gherkin
Cho trước đơn 20261208-1-007 đã thu nhưng nhân viên quên làm Trà đào
Khi lúc 11:00 An ghi lỗi tạm thời: trường hợp "đã thu quên làm", đơn 20261208-1-007, lý do "quên ly"
Thì có lỗi tạm thời: trường hợp "đã thu quên làm", đơn 007, lý do "quên ly", người An, giờ 11:00, trạng thái Chưa đóng
```

### DON-AC-105 — Ghi lỗi tạm thời "đã làm quên ghi đơn" không có đơn (DON-FR-036)
```gherkin
Cho trước Bình đã làm 1 Cà phê đen cho khách bàn 8 nhưng chưa ghi đơn nào
Khi Bình ghi lỗi tạm thời: trường hợp "đã làm quên ghi đơn", không chọn đơn, lý do "đông khách"
Thì có lỗi tạm thời: trường hợp "đã làm quên ghi đơn", đơn liên quan để trống, lý do "đông khách", người Bình, giờ, trạng thái Chưa đóng
```

### DON-AC-106 — Ghi lỗi tạm thời chưa chọn lý do (DON-FR-036)
```gherkin
Cho trước loại thao tác "lỗi tạm thời" đang bật bắt buộc lý do
Khi An ghi lỗi tạm thời trường hợp "đã thu quên làm", đơn 20261208-1-007, mà chưa chọn lý do
Thì không có lỗi tạm thời nào được ghi
  Và hiện "Chọn lý do."
```

### DON-AC-107 — Đóng lỗi tạm thời kèm cách xử lý (DON-FR-037)
```gherkin
Cho trước lỗi tạm thời "đã thu quên làm" của đơn 20261208-1-007 ở trạng thái Chưa đóng
  Và Bình đã làm bù ly Trà đào cho khách
Khi lúc 11:10 An đóng lỗi với cách xử lý "làm bù"
Thì lỗi chuyển Đã đóng, cách xử lý "làm bù", người An, giờ 11:10
```

### DON-AC-108 — Đóng lỗi chưa chọn cách xử lý (DON-FR-037)
```gherkin
Cho trước lỗi tạm thời "đã thu quên làm" của đơn 20261208-1-007 ở trạng thái Chưa đóng
Khi An đóng lỗi mà chưa chọn cách xử lý
Thì lỗi vẫn ở trạng thái Chưa đóng, không ghi người, giờ đóng
```

### DON-AC-109 — Còn lỗi tạm thời chưa đóng thì không chốt được ca (DON-FR-037)
```gherkin
Cho trước ca sáng Đang mở còn 1 lỗi tạm thời "đã làm quên ghi đơn" ở trạng thái Chưa đóng
Khi An chốt ca sáng
Thì ca sáng vẫn Đang mở
  Và hiện "Còn lỗi tạm thời chưa đóng."
```

### DON-AC-110 — Món có pha chế không có công thức vào hàng chờ thì báo quản trị (DON-FR-038)
```gherkin
Cho trước Trà gừng là món có pha chế, chưa có công thức cho Tại quán
  Và đơn 20261208-1-021 bàn 11 có dòng Trà gừng 25.000đ đã lỡ vào đơn (dữ liệu chuẩn bị cho kiểm thử, xem câu hỏi 16)
Khi đơn 021 được xác nhận thu và dòng Trà gừng vào hàng chờ pha
Thì quản trị chị Hiên nhận được thông báo thiếu công thức cho món Trà gừng của đơn 021
  Và dòng Trà gừng ở hàng chờ được đánh dấu thiếu công thức
```

### DON-AC-111 — Món không pha chế vào hàng chờ thì không báo (DON-FR-038)
```gherkin
Cho trước Nước suối là món không pha chế, công thức 1 chai
Khi đơn Mang đi có 1 Nước suối được xác nhận thu và Nước suối vào hàng chờ pha
Thì không có thông báo thiếu công thức nào gửi cho quản trị
  Và dòng Nước suối không bị đánh dấu thiếu công thức
```

### DON-AC-112 — Ghi công thức tạm cho riêng dòng món thiếu công thức (DON-FR-039)
```gherkin
Cho trước dòng Trà gừng của đơn 20261208-1-021 ở hàng chờ pha, đánh dấu thiếu công thức
Khi lúc 11:30 Bình ghi công thức tạm cho dòng đó: gừng tươi 20 g, mật ong 15 ml
Thì dòng Trà gừng của đơn 021 có công thức tạm: gừng tươi 20 g, mật ong 15 ml
  Và Bình được pha dòng đó theo công thức tạm
  Và dòng vào danh sách riêng cho quản trị với ngày 08/12/2026, đơn 021, món Trà gừng, người Bình, giờ 11:30
```

### DON-AC-113 — Công thức tạm có lượng 0 bị từ chối (DON-FR-039)
```gherkin
Cho trước dòng Trà gừng của đơn 20261208-1-021 ở hàng chờ pha, đánh dấu thiếu công thức
Khi Bình ghi công thức tạm cho dòng đó với gừng tươi lượng 0 g
Thì dòng Trà gừng không có công thức tạm
  Và hiện "Số không hợp lệ."
```

### DON-AC-114 — Công thức tạm không thành công thức của món (DON-FR-039)
```gherkin
Cho trước dòng Trà gừng của đơn 20261208-1-021 đã có công thức tạm gừng tươi 20 g, mật ong 15 ml
  Và món Trà gừng vẫn chưa được quản trị khai công thức
Khi An thêm Trà gừng Tại quán vào một đơn mới cho bàn 12
Thì đơn mới không có dòng Trà gừng
  Và hiện "Món chưa có công thức, chưa bán được."
```

## Bảng phủ — DON (A)

| FR | Ưu tiên | AC đúng | AC sai / biên / ngoại lệ | Đủ? |
|---|---|---|---|---|
| DON-FR-001 | Must | DON-AC-001, DON-AC-002 | DON-AC-003, DON-AC-004, DON-AC-005 | ✅ |
| DON-FR-002 | Must | DON-AC-006 | DON-AC-007, DON-AC-008, DON-AC-009 | ✅ |
| DON-FR-003 | Must | DON-AC-010, DON-AC-011 | DON-AC-012 | ✅ |
| DON-FR-004 | Must | DON-AC-013 | DON-AC-014, DON-AC-015 | ✅ |
| DON-FR-005 | Must | DON-AC-016 | DON-AC-017, DON-AC-018, DON-AC-019 | ✅ |
| DON-FR-006 | Must | DON-AC-020 | DON-AC-021, DON-AC-022, DON-AC-023 | ✅ |
| DON-FR-007 | Must | DON-AC-024 | DON-AC-025, DON-AC-026 | ✅ |
| DON-FR-008 | Must | DON-AC-027 | DON-AC-028 | ✅ |
| DON-FR-009 | Must | DON-AC-029 | DON-AC-030, DON-AC-031 | ✅ |
| DON-FR-010 | Must | DON-AC-032 | DON-AC-033, DON-AC-034 | ✅ |
| DON-FR-011 | Must | DON-AC-035 | DON-AC-036 | ✅ |
| DON-FR-012 | Must | DON-AC-037 | DON-AC-038 | ✅ |
| DON-FR-013 | Must | DON-AC-039, DON-AC-040 | DON-AC-041 | ✅ |
| DON-FR-014 | Must | DON-AC-042 | DON-AC-043 | ✅ |
| DON-FR-015 | Must | DON-AC-044 | DON-AC-045 | ✅ |
| DON-FR-016 | Must | DON-AC-046 | DON-AC-047, DON-AC-048 | ✅ |
| DON-FR-017 | Must | DON-AC-049 | DON-AC-050, DON-AC-051 | ✅ |
| DON-FR-018 | Must | DON-AC-052, DON-AC-053 | DON-AC-054 | ✅ |
| DON-FR-019 | Must | DON-AC-055 | DON-AC-056 | ✅ |
| DON-FR-020 | Must | DON-AC-057 | DON-AC-058 | ✅ |
| DON-FR-021 | Must | DON-AC-059 | DON-AC-060 | ✅ |
| DON-FR-022 | Must | DON-AC-061, DON-AC-062 | DON-AC-063, DON-AC-064, DON-AC-065 | ✅ |
| DON-FR-023 | Must | DON-AC-066 | DON-AC-067, DON-AC-068 | ✅ |
| DON-FR-024 | Must | DON-AC-069 | DON-AC-070, DON-AC-071 | ✅ |
| DON-FR-025 | Must | DON-AC-072 | DON-AC-073, DON-AC-074, DON-AC-075, DON-AC-076 | ✅ |
| DON-FR-026 | Must | DON-AC-078 | DON-AC-077, DON-AC-079 | ✅ |
| DON-FR-027 | Must | DON-AC-080 | DON-AC-081 | ✅ |
| DON-FR-028 | Must | DON-AC-083 | DON-AC-082, DON-AC-084, DON-AC-085, DON-AC-086 | ✅ (phần đơn QR: câu hỏi 17) |
| DON-FR-029 | Must | DON-AC-087 | DON-AC-088, DON-AC-089, DON-AC-090 | ✅ |
| DON-FR-030 | Must | DON-AC-091 | DON-AC-092 | ✅ |
| DON-FR-031 | Must | DON-AC-093, DON-AC-094 | DON-AC-095 | ✅ |
| DON-FR-032 | Must | DON-AC-096 | DON-AC-097 | ✅ |
| DON-FR-033 | Must | DON-AC-098 | DON-AC-099 | ✅ |
| DON-FR-034 | Must | DON-AC-100 | DON-AC-101 | ✅ |
| DON-FR-035 | Must | DON-AC-102 | DON-AC-103 | ✅ |
| DON-FR-036 | Must | DON-AC-104 | DON-AC-105, DON-AC-106 | ✅ |
| DON-FR-037 | Must | DON-AC-107 | DON-AC-108, DON-AC-109 | ✅ |
| DON-FR-038 | Must | DON-AC-110 | DON-AC-111 | ✅ |
| DON-FR-039 | Must | DON-AC-112 | DON-AC-113, DON-AC-114 | ✅ |

39/39 FR có ít nhất 1 AC đúng và 1 AC sai / biên / ngoại lệ.

Quy tắc mức Must được kiểm qua các AC trên (đúng / sai / ngoại lệ): DON-BR-002 (AC-027, 082, 084–086), DON-BR-003 (AC-020–023, 069–071, 073), DON-BR-006 (AC-055–060, 096), DON-BR-007 (AC-085, 097–101), DON-BR-008 (AC-061–068, 090), DON-BR-010 (AC-001–005), TT-BR-001 (AC-013–019), TT-BR-002 (AC-029–041), TT-BR-003 (AC-039–043, 057–058), MENU-BR-001 (AC-010–012), MENU-BR-002 (AC-077–079, 110–114), MENU-BR-006 (AC-006–007, 087–089). Mốc số có giá trị biên: tiền đưa (AC-014 bằng, AC-018 thiếu 1.000đ), quỹ hoàn tiền (AC-075 bằng, AC-074 thiếu), số lượng (AC-007 = 1, AC-008 = 0), chuyển khoản (AC-038 bằng, AC-037 dư, AC-039 thiếu), lượng sau gia giảm (AC-089).

## Câu hỏi mở — DON (A)

| # | Câu hỏi | Liên quan tới (AC / FR / BR) | Hỏi ai (SH) | Hạn | Trả lời | Duyệt |
|---|---|---|---|---|---|---|
| 1 | Mã đơn cấp "khi đơn được ghi lần đầu": lần đầu là lúc nào — lúc chọn chuyển khoản (cần mã trong VietQR), lúc xác nhận thu, lúc trả sau, hay cả lúc huỷ đơn chưa thu (DON-UC-001 EF-4 ghi đơn Đã huỷ)? Đề xuất: cấp mã ở lần lưu đầu tiên của đơn (chọn chuyển khoản, xác nhận thu, trả sau, bill tặng 0đ, hoặc huỷ); đơn huỷ khi chưa lưu lần nào cũng được lưu Đã huỷ kèm mã | DON-AC-020 … 023, DON-AC-069; DON-FR-006, DON-BR-003 | SH chủ quán | trước DEV-01 | | |
| 2 | Số tiền trong thông báo "(số tiền)" hiện theo dạng nào? AC đang viết "7.000đ". Đề xuất: dấu chấm ngăn nghìn, chữ "đ" liền sau | DON-AC-017, 018, 024, 039, 043; DON-FR-005, 007, 013, 014 | SH chủ quán | trước DEV-01 | | |
| 3 | Hàng chờ pha tính theo dòng món hay theo từng ly? Dòng "Trà sữa × 2" là 1 hay 2 món chờ (ảnh hưởng đánh dấu xong, huỷ món, số món chờ ở DON-FR-061)? Đề xuất: theo từng ly, mỗi ly đánh dấu xong riêng | DON-AC-027, 080; DON-FR-008, DON-FR-027, DON-FR-030 | SH chủ quán | trước DEV-01 | | |
| 4 | Chưa khai tài khoản nhận mà nhân viên chọn chuyển khoản: câu chữ thông báo chưa có ở DOC-19. Đề xuất: "Chưa có tài khoản nhận chuyển khoản. Quản trị khai ở Cài đặt." | DON-AC-031; DON-FR-009 | SH chủ quán | trước DEV-01 | | |
| 5 | Xác nhận tiền về mà chưa chọn tài khoản nhận: chặn bằng nút xác nhận mờ hay báo chữ? Cảnh báo "Chưa thấy tiền về thì chưa xác nhận." hiện thường trực khi đơn Chờ thanh toán hay chỉ khi bấm xác nhận? Đề xuất: chỉ có 1 tài khoản thì chọn sẵn; có 2–3 tài khoản thì nút xác nhận mờ tới khi chọn; cảnh báo hiện thường trực trên hộp VietQR | DON-AC-032, 036; DON-FR-011, TT-BR-002 | SH chủ quán | trước DEV-01 | | |
| 6 | Ghi chú của khoản trả lại khi chuyển dư có bắt buộc không? Đề xuất: điền sẵn "chuyển dư", nhân viên sửa được | DON-AC-037; DON-FR-012 | SH chủ quán | trước DEV-01 | | |
| 7 | Đơn trả sau khi thu xong thì trạng thái hiện là gì, nhất là khi món đã pha xong (đơn Hoàn tất)? Đề xuất: trạng thái pha giữ nguyên (Chờ pha hoặc Hoàn tất), chỉ thêm "đã trả" và rời danh sách chờ thu | DON-AC-053; DON-FR-018 | SH chủ quán | trước DEV-01 | | |
| 8 | DON-BR-006 ghi "bắt buộc chọn loại tặng", nhưng CA-BR-005 cho quản trị tắt bắt buộc lý do với loại "tặng" (không nằm trong các loại khoá). Quản trị tắt thì dòng tặng có được để trống loại không? Đề xuất: loại tặng luôn bắt buộc, thêm "tặng" vào nhóm loại khoá qua CR | DON-AC-056, 060; DON-FR-019, DON-FR-021, DON-BR-006, CA-BR-005 | SH chủ quán | trước DEV-01 | | |
| 9 | Thêm dòng tặng vào bill đã thu thuộc ca đã chốt thì sao (CA-BR-004: ca đã chốt không ghi thêm)? Đề xuất: không cho; tặng thêm thì tạo bill tặng mới ở ca đang mở (DON-FR-020). Chưa viết AC tới khi có trả lời | DON-FR-021, CA-BR-004 | SH chủ quán | trước DEV-01 | | |
| 10 | Bỏ một topping khách đã trả thêm (ví dụ trân châu +5.000đ) vì hết mà không thay: giá dòng vẫn giữ nguyên gồm 5.000đ theo DON-BR-008, hay bỏ lựa chọn topping để bớt giá? Đề xuất: bỏ lựa chọn topping (bớt giá cộng thêm), không ghi là "bỏ nguyên liệu". AC hiện chỉ dùng nguyên liệu trong công thức gốc (đào miếng) | DON-AC-061 … 065; DON-FR-022, DON-BR-008 | SH chủ quán | trước DEV-01 | | |
| 11 | Nguyên liệu dùng để thay có phải cũng có dấu topping không, hay chỉ cần nguyên liệu bị thiếu có dấu topping? Đề xuất: cả hai đều phải có dấu topping | DON-AC-066; DON-FR-023, DON-BR-008 | SH chủ quán | trước DEV-01 | | |
| 12 | Huỷ món hoặc đơn đã thu mà tiền mặt trong quỹ không đủ để hoàn: chặn cả việc huỷ (món vẫn ở hàng chờ) hay vẫn huỷ và ghi nợ hoàn? Đề xuất: chặn cả việc huỷ, báo "Số tiền không hợp lệ hoặc lớn hơn tiền trong quỹ." | DON-AC-074; DON-FR-025 | SH chủ quán | trước DEV-01 | | |
| 13 | Đánh dấu "xong" nhầm có bỏ được không? Món đã xong có được huỷ (KHO-BR-006 nhắc "món bị huỷ sau khi đã xong") hay chỉ huỷ món chưa pha như DON-FR-035? Đề xuất: không bỏ đánh dấu xong; món đã xong muốn bỏ thì huỷ món kèm lý do, không hoàn kho | DON-AC-091, 102; DON-FR-030, DON-FR-035 | SH chủ quán | trước DEV-01 | | |
| 14 | Đơn mà mọi món đều bị huỷ thì đơn thành Hoàn tất hay Đã huỷ? Đề xuất: Đã huỷ | DON-AC-095; DON-FR-031 | SH chủ quán | trước DEV-01 | | |
| 15 | Số lượng làm lại có được lớn hơn số lượng của dòng món gốc không (ví dụ dòng 1 ly, khách làm đổ 2 lần)? Đề xuất: được, mỗi lần làm lại một bản ghi riêng, số lượng nguyên từ 1 | DON-AC-098; DON-FR-033 | SH chủ quán | trước DEV-01 | | |
| 16 | Thông báo thiếu công thức cho quản trị hiện ở đâu và câu chữ thế nào? Ở đợt 1 (chưa có đơn QR) khi nào món thiếu công thức vào được hàng chờ? Đề xuất: hiện ở màn quản trị và danh sách KHO-BR-008, câu "Món đang bán chưa có công thức: (danh sách)." như DOC-19; AC-110 dùng dữ liệu chuẩn bị sẵn | DON-AC-110 … 114; DON-FR-038, DON-FR-039 | SH chủ quán | trước DEV-01 | | |
| 17 | DON-FR-028 có phần "đơn QR đã xác nhận" nhưng DON-UC-004 làm ở đợt 3, nên phần A chưa viết AC cho phần này. Đề xuất: thêm AC cho đơn QR (xác nhận thì cho pha, chưa xác nhận thì chuyển tới bước xác nhận) khi làm DON-UC-004 | DON-FR-028, DON-BR-001 | SH chủ quán | trước đợt 3 | | |
| 18 | Đóng lỗi tạm thời mà chưa chọn cách xử lý: báo chữ gì? Đề xuất: nút đóng mờ như ô lý do ở DOC-19, không cần câu báo | DON-AC-108; DON-FR-037 | SH chủ quán | trước DEV-01 | | |
