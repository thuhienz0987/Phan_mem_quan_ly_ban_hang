# Bản nháp DOC-07 — Module DON, phần B (DON-FR-040 … DON-FR-070)

> Partial để phiên chính ghép vào `tai-lieu/DOC-07-acceptance-criteria.md`. Dải ID tạm DON-AC-115 … DON-AC-188 (phiên chính đánh lại số nếu cần).
> Dựa trên: DOC-06 0.8 (FR), DOC-05 (DON-UC-001, 002, 003, 006, 007), DOC-04 (DON-BR-002, 009, 010; CA-BR-001, 005, 007; TT-BR-004; MENU-BR-007; KHO-BR-013), DOC-19 (DON-SCR-001, 002, 003, 005, 006).
> Dữ liệu chung (giả): ngày 08/12/2026, máy quầy 1; ca sáng mở 07:00:00, người chịu trách nhiệm An (Nhân viên); Bình (Nhân viên, chưa được cấp quyền nào); Hoa (Quản trị). Mã đơn dạng giả theo ví dụ DON-BR-003: `20261208-1-007`. Tên nhóm "A", "B", "C", "G" là tên giả (cách đặt tên nhóm: câu hỏi 1).

## Danh mục AC — DON (B)

| ID | Tên kịch bản | Loại (đúng / sai / biên / ngoại lệ) | Ưu tiên (MoSCoW) | Trace (FR, BR, UC) | Duyệt |
|---|---|---|---|---|---|
| DON-AC-115 | Ghi đơn tại quán cho bàn trống: tạo nhóm mới, giờ vào = giờ ghi đơn, bàn Có khách | đúng | Must | DON-FR-040, DON-BR-010, DON-UC-003 | |
| DON-AC-116 | Đơn mang đi không tạo nhóm, không đổi trạng thái bàn nào | ngoại lệ | Must | DON-FR-040, DON-BR-010, DON-UC-003 | |
| DON-AC-117 | Chưa có ca Đang mở: không ghi được đơn, bàn giữ Trống | sai | Must | DON-FR-040, DON-UC-003 | |
| DON-AC-118 | Mất điện giữa lúc lưu đơn cho bàn trống: không có nhóm hay bàn lưu dở | ngoại lệ | Must | DON-FR-040, DON-BR-010, DON-UC-003 | |
| DON-AC-119 | Đánh dấu nhóm duy nhất của bàn đã về: ghi giờ ra, người, giờ thao tác; bàn Trống | đúng | Must | DON-FR-041, DON-BR-010, CA-BR-001, DON-UC-003 | |
| DON-AC-120 | Mất internet vẫn đánh dấu nhóm về, giờ ra lấy theo đồng hồ máy quầy | ngoại lệ | Must | DON-FR-041, CA-BR-001, DON-UC-003 | |
| DON-AC-121 | Bàn có 2 nhóm, chưa chọn nhóm nào: không ghi giờ ra cho nhóm nào | sai | Must | DON-FR-041, DON-BR-010, DON-UC-003 | |
| DON-AC-122 | Hiện 12 bàn; bàn 2 nhóm hiện giờ vào sớm nhất, thời gian ngồi, số nhóm | đúng | Must | DON-FR-042, DON-BR-010, DON-UC-003 | |
| DON-AC-123 | Nhóm vào sớm nhất về: thời gian ngồi tính lại từ nhóm còn ngồi | biên | Must | DON-FR-042, DON-BR-010, DON-UC-003 | |
| DON-AC-124 | Hoá đơn in cho khách không có giờ vào, giờ ra, thời gian ngồi | sai | Must | DON-FR-042, DON-BR-010, DON-UC-003 | |
| DON-AC-125 | In hoá đơn đơn đã trả theo mẫu đang dùng, đủ các dòng của mẫu | đúng | Must | DON-FR-051, DON-BR-009, DON-UC-001 | |
| DON-AC-126 | Mất internet vẫn in được hoá đơn | ngoại lệ | Must | DON-FR-051, DON-BR-009, DON-UC-001 | |
| DON-AC-127 | Máy in không trả lời: báo không in được, đơn vẫn lưu, trạng thái không đổi | ngoại lệ | Must | DON-FR-051, DON-BR-009, DON-UC-001 | |
| DON-AC-128 | Xác nhận đã thu không tự in hoá đơn | sai | Must | DON-FR-051, DON-BR-009, DON-UC-001 | |
| DON-AC-129 | In phiếu pha của món chờ pha, đơn tại quán | đúng | Must | DON-FR-052, DON-BR-009, MENU-BR-006, DON-UC-002 | |
| DON-AC-130 | Phiếu pha của đơn mang đi ghi "Mang đi" thay số bàn | biên | Must | DON-FR-052, DON-BR-009, DON-UC-002 | |
| DON-AC-131 | Máy in không trả lời khi in phiếu pha: món vẫn ở hàng chờ | ngoại lệ | Must | DON-FR-052, DON-BR-009, DON-UC-002 | |
| DON-AC-132 | Món vào hàng chờ pha không tự in phiếu pha | sai | Must | DON-FR-052, DON-BR-009, DON-UC-002 | |
| DON-AC-133 | Mới cài có sẵn mẫu hoá đơn với các dòng mặc định, khổ 80 mm | đúng | Must | DON-FR-053, DON-BR-009, DON-UC-006 | |
| DON-AC-134 | Mới cài có sẵn mẫu phiếu pha với các dòng mặc định, khổ 80 mm | đúng | Must | DON-FR-053, DON-BR-009, DON-UC-006 | |
| DON-AC-135 | Chưa ai sửa mẫu: in dùng mẫu mặc định, nhật ký sửa mẫu chưa có dòng nào | biên | Must | DON-FR-053, DON-BR-009, DON-UC-006 | |
| DON-AC-136 | Quản trị sửa lời cảm ơn và lưu: ghi người, giờ, trước và sau | đúng | Must | DON-FR-054, DON-BR-009, CA-BR-001, DON-UC-006 | |
| DON-AC-137 | Đã sửa trên xem trước nhưng chưa lưu: phiếu in lúc đó vẫn theo mẫu cũ | biên | Must | DON-FR-054, DON-BR-009, DON-UC-006 | |
| DON-AC-138 | Phiếu in sau giờ lưu dùng mẫu mới | đúng | Must | DON-FR-054, DON-BR-009, DON-UC-006 | |
| DON-AC-139 | Quản trị bỏ không lưu: mẫu cũ giữ nguyên, không có dòng nhật ký sửa | ngoại lệ | Must | DON-FR-054, DON-BR-009, DON-UC-006 | |
| DON-AC-140 | Nhân viên không phải Quản trị sửa mẫu: bị từ chối, ghi nhật ký | sai | Must | DON-FR-054, CA-BR-007, DON-UC-006 | |
| DON-AC-141 | Mất điện trước khi lưu mẫu xong: mẫu cũ giữ nguyên, không lưu nửa chừng | ngoại lệ | Must | DON-FR-054, DON-BR-009, DON-UC-006 | |
| DON-AC-142 | Bàn có khách, chọn gọi thêm cho nhóm đang ngồi: đơn gắn nhóm đó, giờ vào không đổi | đúng | Must | DON-FR-056, DON-BR-010, DON-UC-001 | |
| DON-AC-143 | Bàn có khách, chọn nhóm mới ngồi chung: tạo nhóm mới với giờ vào riêng | đúng | Must | DON-FR-056, DON-BR-010, DON-UC-003 | |
| DON-AC-144 | Bàn chỉ có một nhóm: chọn sẵn "gọi thêm" cho nhóm đó | biên | Must | DON-FR-056, DON-BR-010, DON-UC-001 | |
| DON-AC-145 | Bàn có 2 nhóm, chưa chọn nhóm: cảnh báo, không sang bước thu tiền | sai | Must | DON-FR-056, DON-BR-010, DON-UC-001 | |
| DON-AC-146 | Hai nhóm cùng bàn giữ riêng đơn, giờ vào, giờ ra | đúng | Must | DON-FR-057, DON-BR-010, DON-UC-003 | |
| DON-AC-147 | Một nhóm về không đổi giờ vào, giờ ra, đơn của nhóm còn ngồi | biên | Must | DON-FR-057, DON-BR-010, DON-UC-003 | |
| DON-AC-148 | Ghép bàn 7 và 8: một nhóm gắn cả hai bàn, cả hai Có khách, đơn ghi "Bàn 7, 8" | đúng | Must | DON-FR-058, DON-BR-010, DON-UC-003 | |
| DON-AC-149 | Phiếu pha của nhóm ghép bàn ghi đủ hai số bàn | đúng | Must | DON-FR-058, DON-BR-009, DON-UC-003 | |
| DON-AC-150 | Ghép bàn khi một bàn đã có nhóm khác, chọn nhóm mới: bàn đó có 2 nhóm | biên | Must | DON-FR-058, DON-BR-010, DON-UC-003 | |
| DON-AC-151 | Một nhóm về, bàn còn nhóm khác: bàn vẫn Có khách | biên | Must | DON-FR-059, DON-BR-010, DON-UC-003 | |
| DON-AC-152 | Nhóm cuối cùng của bàn về: bàn chuyển Trống | đúng | Must | DON-FR-059, DON-BR-010, DON-UC-003 | |
| DON-AC-153 | Nhóm ghép bàn về, không còn nhóm khác: cả hai bàn chuyển Trống | đúng | Must | DON-FR-059, DON-BR-010, DON-UC-003 | |
| DON-AC-154 | Nhóm ghép bàn về, một bàn còn nhóm khác: bàn đó giữ Có khách | ngoại lệ | Must | DON-FR-059, DON-BR-010, DON-UC-003 | |
| DON-AC-155 | Tổng quan: tiền của bàn = tổng các đơn của nhóm còn ngồi, tách phần chưa thu | đúng | Must | DON-FR-060, DON-BR-010, DON-UC-007 | |
| DON-AC-156 | Đơn đã huỷ và đơn của nhóm đã về không tính vào tiền của bàn | biên | Must | DON-FR-060, DON-BR-010, DON-UC-007 | |
| DON-AC-157 | Nhóm ghép bàn: tiền hiện ở mọi bàn của nhóm kèm chữ "ghép với bàn …" | ngoại lệ | Must | DON-FR-060, DON-BR-010, DON-UC-007 | |
| DON-AC-158 | Tổng quan đếm số đơn còn món chờ pha và số món chờ pha | đúng | Must | DON-FR-061, DON-UC-007 | |
| DON-AC-159 | Đơn Chờ thanh toán và đơn Hoàn tất không tính vào số chờ pha | biên | Must | DON-FR-061, DON-BR-002, DON-UC-007 | |
| DON-AC-160 | Hàng chờ pha trống: hiện 0 đơn, 0 món | biên | Must | DON-FR-061, DON-UC-007 | |
| DON-AC-161 | Tổng quan hiện số đơn chưa thu và tổng tiền còn phải thu của ca đang mở | đúng | Must | DON-FR-062, DON-BR-002, DON-UC-007 | |
| DON-AC-162 | Đơn kết hợp đã nhận một phần tiền mặt: chỉ tính phần còn phải thu | biên | Must | DON-FR-062, DON-BR-002, DON-UC-007 | |
| DON-AC-163 | Ca không còn đơn chưa thu: hiện 0 đơn, 0đ; đơn Đã thu, Đã huỷ không tính | sai | Must | DON-FR-062, DON-BR-002, DON-UC-007 | |
| DON-AC-164 | Tổng quan hiện ca đang mở và tiền mặt dự kiến = đầu ca + thu tiền mặt − chi tiền mặt | đúng | Must | DON-FR-063, TT-BR-004, DON-UC-007 | |
| DON-AC-165 | Nhân viên không phải Quản trị vẫn xem được tiền mặt dự kiến | đúng | Must | DON-FR-063, TT-BR-004, DON-UC-007 | |
| DON-AC-166 | Chưa có ca Đang mở: ghi "Chưa mở ca", ẩn đơn chưa thu và tiền mặt dự kiến | ngoại lệ | Must | DON-FR-063, DON-UC-007 | |
| DON-AC-167 | Tổng quan hiện món và nguyên liệu đang báo hết | đúng | Must | DON-FR-064, MENU-BR-007, DON-UC-007 | |
| DON-AC-168 | Món đã mở bán lại không còn trong danh sách đang hết | biên | Must | DON-FR-064, MENU-BR-007, DON-UC-007 | |
| DON-AC-169 | Đợt 1 chưa có cảnh báo sắp hết: ô nguyên liệu sắp hết để trống | ngoại lệ | Must | DON-FR-065, KHO-BR-013, DON-UC-007 | |
| DON-AC-170 | Nguyên liệu có tồn dưới mức tối thiểu hiện trong ô sắp hết | đúng | Must | DON-FR-065, KHO-BR-013, DON-UC-007 | |
| DON-AC-171 | Tồn bằng mức tối thiểu thì hiện; tồn trên mức thì không | biên | Must | DON-FR-065, KHO-BR-013, DON-UC-007 | |
| DON-AC-172 | Pha xong một món: số chờ pha trên Tổng quan tự giảm, không phải mở lại màn | đúng | Must | DON-FR-066, DON-UC-007 | |
| DON-AC-173 | Màn Tổng quan không cho sửa dữ liệu | sai | Must | DON-FR-066, DON-UC-007 | |
| DON-AC-174 | Bấm bàn có khách: hiện các nhóm, đơn, tiền của bàn và nhóm đã về | đúng | Must | DON-FR-067, DON-BR-010, DON-UC-007 | |
| DON-AC-175 | Ghi đơn cho bàn từ Tổng quan: mở Bán hàng với bàn chọn sẵn | đúng | Must | DON-FR-067, DON-UC-007 | |
| DON-AC-176 | Mở Chờ pha từ Tổng quan: mở hàng chờ pha | đúng | Must | DON-FR-067, DON-UC-007 | |
| DON-AC-177 | Bấm bàn trống: báo bàn trống, không có nhóm, vẫn ghi đơn cho bàn được | biên | Must | DON-FR-067, DON-BR-010, DON-UC-007 | |
| DON-AC-178 | Ô chọn bàn ở Bán hàng: bàn có khách tô màu, ghi số phút; bàn trống không | đúng | Must | DON-FR-068, DON-BR-010, DON-UC-001 | |
| DON-AC-179 | Bàn có 2 nhóm: số phút tính từ giờ vào sớm nhất | biên | Must | DON-FR-068, DON-BR-010, DON-UC-001 | |
| DON-AC-180 | Nhóm cuối về: ô bàn hết tô màu, không còn số phút | biên | Must | DON-FR-068, DON-BR-010, DON-UC-001 | |
| DON-AC-181 | Nhóm còn đơn trả sau: chặn đánh dấu về, báo đúng chữ | ngoại lệ | Must | DON-FR-069, DON-BR-002, DON-UC-003 | |
| DON-AC-182 | Nhóm còn đơn Chờ thanh toán: chặn đánh dấu về | ngoại lệ | Must | DON-FR-069, DON-BR-002, DON-UC-003 | |
| DON-AC-183 | Thu xong đơn còn lại thì đánh dấu nhóm về được | đúng | Must | DON-FR-069, DON-BR-010, DON-UC-003 | |
| DON-AC-184 | Đơn chưa thu của nhóm khác cùng bàn không chặn nhóm đã thu đủ | biên | Must | DON-FR-069, DON-BR-010, DON-UC-003 | |
| DON-AC-185 | Nhân viên chưa được cấp quyền mở lại nhóm về nhầm, có lý do | đúng | Must | DON-FR-070, DON-BR-010, CA-BR-005, DON-UC-003 | |
| DON-AC-186 | Mở lại nhóm khi chưa chọn lý do (bắt buộc lý do đang bật): không cho | sai | Must | DON-FR-070, CA-BR-005, DON-UC-003 | |
| DON-AC-187 | Mở lại nhóm ghép bàn: mọi bàn của nhóm về Có khách | ngoại lệ | Must | DON-FR-070, DON-BR-010, DON-UC-003 | |
| DON-AC-188 | Quản trị đã tắt bắt buộc lý do cho loại mở lại nhóm: mở lại không cần lý do | ngoại lệ | Must | DON-FR-070, CA-BR-005, DON-UC-003 | |

## Kịch bản — DON (B)

Dữ liệu là dữ liệu giả. Thông báo trong ngoặc kép lấy đúng chữ ở DOC-19 (trừ chỗ ghi "chờ câu hỏi").

### DON-AC-115 — Ghi đơn tại quán cho bàn trống (DON-FR-040)
```gherkin
Cho trước ca sáng ngày 08/12/2026 đang mở, người chịu trách nhiệm An
  Và bàn 5 đang Trống, không có nhóm nào
Khi lúc 09:00:00 An ghi xong đơn 20261208-1-007 tại quán cho bàn 5 (Cà phê sữa đá, tiền mặt, đã thu)
Thì có một nhóm khách mới gắn bàn 5 với giờ vào 09:00:00, người thao tác An
  Và đơn 20261208-1-007 gắn nhóm đó và bàn 5
  Và bàn 5 chuyển sang Có khách, số nhóm 1
```

### DON-AC-116 — Đơn mang đi không đổi trạng thái bàn (DON-FR-040)
```gherkin
Cho trước ca sáng đang mở; 12 bàn đều Trống
Khi lúc 09:05:00 An ghi xong đơn 20261208-1-008 hình thức Mang đi (Bạc xỉu, tiền mặt, đã thu)
Thì đơn 20261208-1-008 không gắn bàn và không gắn nhóm khách nào
  Và không có nhóm khách mới nào được tạo
  Và cả 12 bàn vẫn Trống
```

### DON-AC-117 — Chưa mở ca thì không ghi đơn, bàn không đổi (DON-FR-040)
```gherkin
Cho trước An đã đăng nhập nhưng không có ca nào ở trạng thái Đang mở
  Và bàn 5 đang Trống
Khi An ghi đơn tại quán cho bàn 5
Thì đơn không được ghi
  Và hiện "Chưa mở ca. Hãy mở ca trước khi bán."
  Và không có nhóm khách mới; bàn 5 vẫn Trống
```

### DON-AC-118 — Mất điện giữa lúc lưu đơn cho bàn trống (DON-FR-040)
```gherkin
Cho trước ca sáng đang mở; bàn 6 đang Trống
  Và An vừa xác nhận đã thu đơn tại quán cho bàn 6, hệ thống đang lưu
Khi máy quầy mất điện trước khi việc lưu hoàn tất, rồi khởi động lại
Thì hoặc có cả đơn, nhóm mới (giờ vào = giờ ghi đơn) và bàn 6 Có khách, hoặc không có cái nào trong ba
  Và không có nhóm khách nào không gắn đơn, không có bàn Có khách mà không có nhóm
```

### DON-AC-119 — Đánh dấu nhóm duy nhất đã về (DON-FR-041)
```gherkin
Cho trước bàn 5 chỉ có nhóm A, giờ vào 09:00:00, đơn 20261208-1-007 Đã thu – Chờ pha
  Và nhóm A không còn đơn Chờ thanh toán hay Chưa thu
Khi lúc 10:15:00 An xác nhận nhóm A đã về
Thì nhóm A có giờ ra 10:15:00, người thao tác An, giờ thao tác 10:15:00
  Và bàn 5 chuyển Trống
  Và hiện "Bàn 5 đã trống. Đã ghi giờ ra."
```

### DON-AC-120 — Mất internet vẫn đánh dấu nhóm về (DON-FR-041)
```gherkin
Cho trước máy quầy 1 mất internet từ 10:00:00
  Và bàn 2 chỉ có nhóm C, giờ vào 09:20:00, mọi đơn của nhóm đã thu
Khi lúc 10:10:30 theo đồng hồ máy quầy, Bình xác nhận nhóm C đã về
Thì nhóm C có giờ ra 10:10:30 lấy từ đồng hồ máy quầy, người thao tác Bình
  Và bàn 2 chuyển Trống
  Và dữ liệu được đánh dấu chờ đồng bộ, không ai phải nhập tay giờ
```

### DON-AC-121 — Bàn 2 nhóm, chưa chọn nhóm về (DON-FR-041)
```gherkin
Cho trước bàn 5 có nhóm A (vào 09:00:00) và nhóm B (vào 09:30:00), cả hai chưa về
Khi An xác nhận khách về ở bàn 5 mà chưa chọn nhóm nào
Thì không nhóm nào được ghi giờ ra
  Và bàn 5 vẫn Có khách, số nhóm 2
  Và hệ thống yêu cầu chọn nhóm (cách báo: chờ câu hỏi 2)
```

### DON-AC-122 — Hiện trạng thái 12 bàn (DON-FR-042)
```gherkin
Cho trước bàn 5 có nhóm A vào 09:00:00 và nhóm B vào 09:30:00, cả hai chưa về
  Và bàn 7 có nhóm D vào 09:40:00; 10 bàn còn lại Trống
Khi lúc 09:45:00 An xem trạng thái bàn trên màn Tổng quan quán
Thì hiện đủ 12 ô bàn, mỗi ô ghi Trống hoặc Có khách
  Và bàn 5: Có khách, giờ vào 09:00, thời gian ngồi 45 phút, 2 nhóm
  Và bàn 7: Có khách, giờ vào 09:40, thời gian ngồi 5 phút, 1 nhóm
  Và 10 bàn còn lại ghi Trống, không có giờ vào
```

### DON-AC-123 — Nhóm vào sớm nhất về, thời gian ngồi tính lại (DON-FR-042)
```gherkin
Cho trước bàn 5 có nhóm A vào 09:00:00 và nhóm B vào 09:30:00
  Và nhóm A đã được đánh dấu về lúc 09:40:00
Khi lúc 09:50:00 An xem bàn 5 trên màn Tổng quan quán
Thì bàn 5 vẫn Có khách, 1 nhóm
  Và giờ vào hiện 09:30, thời gian ngồi 20 phút (tính từ nhóm B)
```

### DON-AC-124 — Hoá đơn của khách không có giờ vào, giờ ra (DON-FR-042)
```gherkin
Cho trước nhóm A ngồi bàn 5, giờ vào 09:00:00; đơn 20261208-1-007 của nhóm A đã thu lúc 09:00:00
Khi lúc 09:50:00 An in hoá đơn đơn 20261208-1-007 đưa khách
Thì phiếu hoá đơn không có dòng giờ vào, giờ ra hay thời gian ngồi của nhóm A
  Và dòng giờ trên phiếu là giờ của đơn (09:00), không phải thời gian ngồi
```

### DON-AC-125 — In hoá đơn đơn đã trả (DON-FR-051)
```gherkin
Cho trước đơn 20261208-1-007 bàn 5, giờ 09:00, Đã thu – Chờ pha:
  | Món           | SL | Thành tiền |
  | Cà phê sữa đá | 2  | 50.000đ    |
  | Bạc xỉu       | 1  | 29.000đ    |
  Và tổng 79.000đ, tiền mặt, khách đưa 100.000đ, thối 21.000đ
  Và mẫu hoá đơn đang dùng có lời cảm ơn "Cảm ơn quý khách"
Khi An in hoá đơn của đơn 20261208-1-007
Thì máy in nhận một phiếu khổ 80 mm gồm tên quán, địa chỉ, số điện thoại theo mẫu đang dùng
  Và mã đơn 20261208-1-007, giờ 09:00, Bàn 5
  Và 2 dòng món với số lượng và thành tiền như trên, tổng 79.000đ
  Và cách trả Tiền mặt, tiền thối 21.000đ, dòng "Cảm ơn quý khách"
```

### DON-AC-126 — Mất internet vẫn in hoá đơn (DON-FR-051)
```gherkin
Cho trước máy quầy 1 mất internet từ 10:00:00, máy in nối với máy quầy vẫn chạy
  Và đơn 20261208-1-012 mang đi, 35.000đ, đã thu bằng tiền mặt lúc 10:05:00 (đơn chờ đồng bộ)
Khi An in hoá đơn của đơn 20261208-1-012
Thì máy in ra phiếu hoá đơn của đơn 20261208-1-012 theo mẫu đang dùng, ghi "Mang đi"
  Và không có thông báo lỗi nào về internet chặn việc in
```

### DON-AC-127 — Máy in không trả lời khi in hoá đơn (DON-FR-051)
```gherkin
Cho trước đơn 20261208-1-007 Đã thu – Chờ pha
  Và máy in đang tắt
Khi An in hoá đơn của đơn 20261208-1-007
Thì hiện "Không in được: máy in không trả lời. Đơn vẫn lưu."
  Và đơn 20261208-1-007 vẫn lưu, trạng thái vẫn Đã thu – Chờ pha
  Và các món của đơn vẫn ở hàng chờ pha
```

### DON-AC-128 — Thu xong không tự in hoá đơn (DON-FR-051)
```gherkin
Cho trước máy in đang bật
  Và đơn mang đi Bạc xỉu 29.000đ, khách đưa 50.000đ
Khi An xác nhận đã thu
Thì hiện "Đã thu. Mã đơn 20261208-1-013. Thối 21.000đ."
  Và máy in không nhận lệnh in nào cho tới khi An ra lệnh In
```

### DON-AC-129 — In phiếu pha đơn tại quán (DON-FR-052)
```gherkin
Cho trước đơn 20261208-1-007 bàn 5 Đã thu – Chờ pha có dòng Bạc xỉu, lựa chọn "Ít ngọt", ghi chú "Không ống hút"
  Và dòng Bạc xỉu đang ở hàng chờ pha
Khi An in phiếu pha cho dòng Bạc xỉu
Thì máy in ra phiếu pha khổ 80 mm theo mẫu phiếu pha đang dùng
  Và phiếu ghi mã đơn 20261208-1-007, Bàn 5, món Bạc xỉu, lựa chọn "Ít ngọt", ghi chú "Không ống hút"
```

### DON-AC-130 — Phiếu pha của đơn mang đi (DON-FR-052)
```gherkin
Cho trước đơn 20261208-1-008 Mang đi Đã thu – Chờ pha có dòng Cà phê đen, lựa chọn mặc định, không ghi chú
Khi An in phiếu pha cho dòng Cà phê đen
Thì phiếu pha ghi mã đơn 20261208-1-008 và chữ "Mang đi" ở chỗ số bàn
  Và phiếu ghi món Cà phê đen với lựa chọn mặc định của món; ô ghi chú để trống
```

### DON-AC-131 — Máy in không trả lời khi in phiếu pha (DON-FR-052)
```gherkin
Cho trước dòng Bạc xỉu của đơn 20261208-1-007 đang ở hàng chờ pha, trạng thái Chờ pha
  Và máy in đang tắt
Khi An in phiếu pha cho dòng Bạc xỉu
Thì hiện "Không in được. Món vẫn ở hàng chờ."
  Và dòng Bạc xỉu vẫn ở hàng chờ pha với trạng thái Chờ pha
```

### DON-AC-132 — Món vào hàng chờ không tự in phiếu pha (DON-FR-052)
```gherkin
Cho trước máy in đang bật; hàng chờ pha đang trống
Khi An xác nhận đã thu đơn 20261208-1-014 bàn 3 gồm Trà sữa trân châu
Thì dòng Trà sữa trân châu vào hàng chờ pha
  Và máy in không nhận lệnh in phiếu pha nào cho tới khi An ra lệnh In ở món đó
```

### DON-AC-133 — Mẫu hoá đơn mặc định khi mới cài (DON-FR-053)
```gherkin
Cho trước phần mềm vừa cài mới trên máy quầy 1, chưa có dữ liệu cũ
Khi Hoa (Quản trị) mở mẫu hoá đơn
Thì có sẵn đúng một mẫu hoá đơn đang dùng, khổ 80 mm
  Và mẫu có các dòng chữ cố định tên quán, địa chỉ, số điện thoại, lời cảm ơn với nội dung mặc định (giá trị: chờ câu hỏi 8)
  Và mẫu có các phần số liệu: mã đơn, giờ, bàn hoặc mang đi, từng món (số lượng, thành tiền), tổng, cách trả, tiền thối
```

### DON-AC-134 — Mẫu phiếu pha mặc định khi mới cài (DON-FR-053)
```gherkin
Cho trước phần mềm vừa cài mới trên máy quầy 1, chưa có dữ liệu cũ
Khi Hoa (Quản trị) mở mẫu phiếu pha
Thì có sẵn đúng một mẫu phiếu pha đang dùng, khổ 80 mm
  Và mẫu có các phần: mã đơn, bàn hoặc mang đi, món, lựa chọn gia giảm, ghi chú
```

### DON-AC-135 — Chưa ai sửa mẫu thì in theo mẫu mặc định (DON-FR-053)
```gherkin
Cho trước phần mềm vừa cài mới, chưa ai lưu mẫu phiếu nào
  Và đơn 20261208-1-001 mang đi đã thu 25.000đ
Khi An in hoá đơn của đơn 20261208-1-001
Thì phiếu in ra theo mẫu hoá đơn mặc định (nội dung dòng chữ cố định giống mẫu mặc định khi cài)
  Và nhật ký sửa mẫu phiếu chưa có dòng nào
```

### DON-AC-136 — Quản trị sửa và lưu mẫu hoá đơn (DON-FR-054)
```gherkin
Cho trước Hoa (Quản trị) đang mở mẫu hoá đơn, lời cảm ơn đang là "Cảm ơn quý khách"
  Và Hoa đã sửa lời cảm ơn thành "Hẹn gặp lại ở HIÊN" và bản xem trước đã hiện dòng mới
Khi lúc 14:00:00 Hoa xác nhận lưu mẫu
Thì mẫu hoá đơn đang dùng có lời cảm ơn "Hẹn gặp lại ở HIÊN"
  Và nhật ký ghi người Hoa, giờ 14:00:00, trước "Cảm ơn quý khách", sau "Hẹn gặp lại ở HIÊN"
  Và hiện "Đã lưu mẫu. Áp cho phiếu in từ bây giờ."
```

### DON-AC-137 — Sửa trên xem trước chưa lưu thì in vẫn theo mẫu cũ (DON-FR-054)
```gherkin
Cho trước Hoa đã sửa lời cảm ơn thành "Hẹn gặp lại ở HIÊN" trên bản xem trước nhưng chưa lưu
  Và mẫu hoá đơn đang dùng vẫn có lời cảm ơn "Cảm ơn quý khách"
Khi lúc 13:58:00 An in hoá đơn đơn 20261208-1-020 đã thu
Thì phiếu in ra có dòng "Cảm ơn quý khách"
  Và nhật ký sửa mẫu không có dòng mới
```

### DON-AC-138 — Phiếu in sau giờ lưu dùng mẫu mới (DON-FR-054)
```gherkin
Cho trước Hoa đã lưu mẫu hoá đơn lúc 14:00:00 với lời cảm ơn "Hẹn gặp lại ở HIÊN"
  Và đơn 20261208-1-021 đã thu lúc 13:55:00 (trước giờ lưu), chưa in lần nào
Khi lúc 14:02:00 An in hoá đơn đơn 20261208-1-021
Thì phiếu in ra có dòng "Hẹn gặp lại ở HIÊN"
```

### DON-AC-139 — Quản trị bỏ không lưu (DON-FR-054)
```gherkin
Cho trước mẫu phiếu pha đang dùng không có dòng chữ cố định nào ở cuối phiếu
  Và Hoa đã thêm dòng "Pha đúng định lượng" trên bản xem trước
Khi Hoa bỏ thay đổi
Thì mẫu phiếu pha đang dùng vẫn không có dòng "Pha đúng định lượng"
  Và nhật ký sửa mẫu không có dòng mới
```

### DON-AC-140 — Nhân viên không phải Quản trị sửa mẫu (DON-FR-054)
```gherkin
Cho trước An đăng nhập với vai trò Nhân viên
  Và mẫu hoá đơn đang dùng có lời cảm ơn "Cảm ơn quý khách"
Khi lúc 11:00:00 An yêu cầu sửa mẫu hoá đơn
Thì hệ thống từ chối, hiện "Bạn không có quyền làm việc này." (chữ: chờ câu hỏi 9)
  Và nhật ký ghi lần bị từ chối: người An, giờ 11:00:00, việc sửa mẫu phiếu in
  Và mẫu hoá đơn vẫn có lời cảm ơn "Cảm ơn quý khách"
```

### DON-AC-141 — Mất điện trước khi lưu mẫu xong (DON-FR-054)
```gherkin
Cho trước mẫu hoá đơn đang dùng có số điện thoại "0901 234 567"
  Và Hoa đã sửa số điện thoại thành "0909 876 543" và vừa xác nhận lưu
Khi máy quầy mất điện trước khi việc lưu hoàn tất, rồi khởi động lại
Thì mẫu hoá đơn đang dùng có số điện thoại "0901 234 567"
  Và nhật ký sửa mẫu không có dòng nào ghi dở
```

### DON-AC-142 — Gọi thêm cho nhóm đang ngồi (DON-FR-056)
```gherkin
Cho trước bàn 5 có nhóm A (vào 09:00:00) và nhóm B (vào 09:30:00)
  Và An đang ghi đơn tại quán cho bàn 5, chọn "gọi thêm" cho nhóm A
Khi lúc 09:40:00 An xác nhận đã thu đơn 20261208-1-015 (Bánh flan 15.000đ)
Thì đơn 20261208-1-015 gắn nhóm A
  Và giờ vào nhóm A vẫn 09:00:00; bàn 5 vẫn 2 nhóm
```

### DON-AC-143 — Nhóm mới ngồi chung bàn (DON-FR-056)
```gherkin
Cho trước bàn 5 chỉ có nhóm A (vào 09:00:00)
  Và An đang ghi đơn tại quán cho bàn 5, đổi lựa chọn sang "nhóm mới ngồi chung"
Khi lúc 09:30:00 An xác nhận đã thu đơn 20261208-1-010 (Trà đào 25.000đ)
Thì có nhóm mới B gắn bàn 5, giờ vào 09:30:00; đơn 20261208-1-010 gắn nhóm B
  Và giờ vào nhóm A vẫn 09:00:00
  Và bàn 5 vẫn Có khách, số nhóm 2
```

### DON-AC-144 — Bàn một nhóm thì chọn sẵn gọi thêm (DON-FR-056)
```gherkin
Cho trước bàn 5 chỉ có nhóm A (vào 09:00:00)
Khi An chọn bàn 5 cho đơn tại quán mới
Thì hiện nhóm A với giờ vào 09:00 và số đơn của nhóm
  Và lựa chọn "gọi thêm" cho nhóm A được chọn sẵn
  Và An vẫn đổi được sang "nhóm mới ngồi chung"
```

### DON-AC-145 — Bàn 2 nhóm chưa chọn nhóm (DON-FR-056)
```gherkin
Cho trước bàn 5 có nhóm A (vào 09:00:00) và nhóm B (vào 09:30:00)
  Và An chọn bàn 5 cho đơn tại quán, thêm Bạc xỉu, chưa chọn nhóm
Khi An chuyển sang bước thu tiền
Thì hiện "Bàn đang có khách. Chọn gọi thêm cho một nhóm hoặc nhóm mới ngồi chung."
  Và hộp thu tiền không mở; không có đơn mới nào được ghi
```

### DON-AC-146 — Mỗi nhóm cùng bàn giữ dữ liệu riêng (DON-FR-057)
```gherkin
Cho trước bàn 5: nhóm A vào 09:00:00 có đơn 20261208-1-007 và 20261208-1-015; nhóm B vào 09:30:00 có đơn 20261208-1-010
  Và nhóm A đã về lúc 10:00:00
Khi An xem chi tiết bàn 5
Thì nhóm A hiện giờ vào 09:00, giờ ra 10:00, hai đơn 20261208-1-007 và 20261208-1-015
  Và nhóm B hiện giờ vào 09:30, chưa có giờ ra, một đơn 20261208-1-010
  Và không đơn nào hiện ở cả hai nhóm
```

### DON-AC-147 — Một nhóm về không đổi dữ liệu nhóm kia (DON-FR-057)
```gherkin
Cho trước bàn 5: nhóm A vào 09:00:00, nhóm B vào 09:30:00 có đơn 20261208-1-010; cả hai chưa về; mọi đơn của nhóm A đã thu
Khi lúc 10:00:00 An xác nhận nhóm A đã về
Thì nhóm A có giờ ra 10:00:00
  Và nhóm B vẫn giờ vào 09:30:00, chưa có giờ ra, vẫn có đơn 20261208-1-010
```

### DON-AC-148 — Ghép bàn 7 và 8 (DON-FR-058)
```gherkin
Cho trước bàn 7 và bàn 8 đều Trống
  Và An ghi đơn tại quán cho nhóm 10 người, chọn bàn 7 và bàn 8
Khi lúc 10:30:00 An xác nhận đã thu đơn 20261208-1-016 (120.000đ)
Thì có một nhóm G gắn cả bàn 7 và bàn 8, giờ vào 10:30:00
  Và bàn 7 và bàn 8 đều Có khách
  Và đơn 20261208-1-016 ghi "Bàn 7, 8"
```

### DON-AC-149 — Phiếu pha của nhóm ghép bàn (DON-FR-058)
```gherkin
Cho trước đơn 20261208-1-016 của nhóm G (bàn 7, 8) có dòng Cà phê sữa đá đang chờ pha
Khi An in phiếu pha cho dòng Cà phê sữa đá
Thì phiếu pha ghi "Bàn 7, 8" ở chỗ số bàn
  Và hàng chờ pha hiện dòng này kèm "Bàn 7, 8"
```

### DON-AC-150 — Ghép bàn khi một bàn đã có nhóm khác (DON-FR-058)
```gherkin
Cho trước bàn 7 Trống; bàn 8 có nhóm C vào 10:00:00
  Và An ghi đơn tại quán, chọn bàn 7 và bàn 8, chọn "nhóm mới ngồi chung"
Khi lúc 10:30:00 An xác nhận đã thu đơn 20261208-1-017
Thì có nhóm mới G gắn bàn 7 và bàn 8, giờ vào 10:30:00
  Và bàn 7 có 1 nhóm (G); bàn 8 có 2 nhóm (C, G); giờ vào nhóm C vẫn 10:00:00
  Và bàn 8 thời gian ngồi tính từ 10:00:00
```

### DON-AC-151 — Một nhóm về, bàn còn nhóm khác (DON-FR-059)
```gherkin
Cho trước bàn 5 có nhóm A và nhóm B, cả hai chưa về; mọi đơn của nhóm A đã thu
Khi lúc 10:00:00 An xác nhận nhóm A đã về
Thì bàn 5 vẫn Có khách, số nhóm 1
  Và hiện "Nhóm A đã về. Đã ghi giờ ra. Bàn 5 vẫn còn nhóm khác."
```

### DON-AC-152 — Nhóm cuối cùng của bàn về (DON-FR-059)
```gherkin
Cho trước bàn 5 chỉ còn nhóm B chưa về (nhóm A đã về lúc 10:00:00); mọi đơn của nhóm B đã thu
Khi lúc 10:20:00 An xác nhận nhóm B đã về
Thì bàn 5 chuyển Trống, số nhóm 0
  Và hiện "Bàn 5 đã trống. Đã ghi giờ ra."
```

### DON-AC-153 — Nhóm ghép bàn về, không còn nhóm khác (DON-FR-059)
```gherkin
Cho trước nhóm G gắn bàn 7 và bàn 8; hai bàn không có nhóm nào khác; mọi đơn của nhóm G đã thu
Khi lúc 11:30:00 An xác nhận nhóm G đã về
Thì nhóm G có giờ ra 11:30:00
  Và bàn 7 và bàn 8 đều chuyển Trống
```

### DON-AC-154 — Nhóm ghép bàn về, một bàn còn nhóm khác (DON-FR-059)
```gherkin
Cho trước nhóm G gắn bàn 7 và bàn 8; bàn 8 còn nhóm C chưa về; mọi đơn của nhóm G đã thu
Khi lúc 11:30:00 An xác nhận nhóm G đã về
Thì bàn 7 chuyển Trống
  Và bàn 8 vẫn Có khách, số nhóm 1 (nhóm C)
  Và thông báo hiện ra theo câu hỏi 3
```

### DON-AC-155 — Tiền của bàn trên Tổng quan (DON-FR-060)
```gherkin
Cho trước bàn 5 có hai nhóm còn ngồi:
  | Nhóm | Đơn            | Thành tiền | Trạng thái                |
  | A    | 20261208-1-007 | 79.000đ    | Đã thu – Chờ pha          |
  | A    | 20261208-1-009 | 30.000đ    | Chưa thu – Chờ pha (trả sau) |
  | B    | 20261208-1-010 | 25.000đ    | Chờ thanh toán            |
Khi lúc 09:45:00 An mở màn Tổng quan quán
Thì ô bàn 5 ghi Có khách, giờ vào 09:00, thời gian ngồi 45 phút
  Và tiền của bàn 134.000đ, phần chưa thu 55.000đ
```

### DON-AC-156 — Đơn đã huỷ và nhóm đã về không tính tiền bàn (DON-FR-060)
```gherkin
Cho trước bàn 5 có dữ liệu như DON-AC-155
  Và thêm đơn 20261208-1-011 của nhóm B, 35.000đ, Đã huỷ
  Và thêm nhóm C đã về lúc 08:50:00 với đơn 20261208-1-005, 45.000đ, Đã thu
Khi lúc 09:45:00 An mở màn Tổng quan quán
Thì tiền của bàn 5 vẫn 134.000đ, phần chưa thu vẫn 55.000đ
```

### DON-AC-157 — Tiền của nhóm ghép bàn (DON-FR-060)
```gherkin
Cho trước nhóm G gắn bàn 7 và bàn 8, đơn 20261208-1-016 120.000đ Đã thu; hai bàn không có nhóm khác
Khi An mở màn Tổng quan quán
Thì ô bàn 7 ghi tiền 120.000đ kèm chữ "ghép với bàn 8"
  Và ô bàn 8 ghi tiền 120.000đ kèm chữ "ghép với bàn 7"
  Và phần chưa thu của cả hai ô là 0đ
```

### DON-AC-158 — Số đơn và số món chờ pha (DON-FR-061)
```gherkin
Cho trước hàng chờ pha (mỗi dòng số lượng 1):
  | Đơn            | Món chờ pha                 | Món đã xong |
  | 20261208-1-018 | Cà phê đen, Bạc xỉu         | —           |
  | 20261208-1-019 | Trà đào                     | Nước cam    |
Khi An mở màn Tổng quan quán
Thì ô Chờ pha ghi 2 đơn, 3 món
```

### DON-AC-159 — Đơn chưa vào hàng chờ và đơn Hoàn tất không tính (DON-FR-061)
```gherkin
Cho trước hàng chờ pha như DON-AC-158
  Và đơn 20261208-1-020 Chờ thanh toán có 2 dòng món (chưa vào hàng chờ)
  Và đơn 20261208-1-007 Hoàn tất (mọi món đã xong)
Khi An mở màn Tổng quan quán
Thì ô Chờ pha vẫn ghi 2 đơn, 3 món
```

### DON-AC-160 — Hàng chờ pha trống (DON-FR-061)
```gherkin
Cho trước mọi món của các đơn trong ca đã được đánh dấu xong; không có đơn Chưa thu – Chờ pha nào còn món chờ
Khi An mở màn Tổng quan quán
Thì ô Chờ pha ghi 0 đơn, 0 món
```

### DON-AC-161 — Đơn chưa thu của ca đang mở (DON-FR-062)
```gherkin
Cho trước ca sáng đang mở có các đơn:
  | Đơn            | Thành tiền | Trạng thái                   |
  | 20261208-1-009 | 30.000đ    | Chưa thu – Chờ pha (trả sau) |
  | 20261208-1-010 | 25.000đ    | Chờ thanh toán               |
  | 20261208-1-007 | 79.000đ    | Đã thu – Chờ pha             |
Khi An mở màn Tổng quan quán
Thì ô Chưa thu ghi 2 đơn, tổng còn phải thu 55.000đ
```

### DON-AC-162 — Đơn kết hợp đã nhận một phần (DON-FR-062)
```gherkin
Cho trước ca sáng có các đơn như DON-AC-161
  Và đơn 20261208-1-022 tổng 50.000đ, đã nhận 20.000đ tiền mặt, phần 30.000đ chờ chuyển khoản, trạng thái Chờ thanh toán
Khi An mở màn Tổng quan quán
Thì ô Chưa thu ghi 3 đơn, tổng còn phải thu 85.000đ (chờ câu hỏi 11)
```

### DON-AC-163 — Không còn đơn chưa thu (DON-FR-062)
```gherkin
Cho trước ca sáng đang mở chỉ có đơn 20261208-1-007 (79.000đ, Đã thu – Chờ pha) và 20261208-1-011 (35.000đ, Đã huỷ)
Khi An mở màn Tổng quan quán
Thì ô Chưa thu ghi 0 đơn, tổng còn phải thu 0đ
```

### DON-AC-164 — Ca đang mở và tiền mặt dự kiến (DON-FR-063)
```gherkin
Cho trước ca sáng mở lúc 07:00:00, người chịu trách nhiệm An, tiền đầu ca 500.000đ
  Và tới 11:00:00: thu tiền mặt (sau tiền thối) 820.000đ; thu chuyển khoản 300.000đ
  Và chi tiền mặt: khoản chi mua đá 100.000đ, trả lại phần chuyển dư 20.000đ
Khi lúc 11:00:00 An mở màn Tổng quan quán
Thì ô Ca đang mở ghi giờ mở 07:00, người chịu trách nhiệm An
  Và tiền mặt dự kiến 1.200.000đ (500.000 + 820.000 − 120.000; không cộng 300.000đ chuyển khoản)
```

### DON-AC-165 — Nhân viên xem được tiền mặt dự kiến (DON-FR-063)
```gherkin
Cho trước ca sáng như DON-AC-164
  Và Bình đăng nhập với vai trò Nhân viên, chưa được cấp quyền nào
Khi lúc 11:00:00 Bình mở màn Tổng quan quán
Thì Bình thấy tiền mặt dự kiến 1.200.000đ, giống số An và Hoa thấy
```

### DON-AC-166 — Chưa mở ca (DON-FR-063)
```gherkin
Cho trước An đã đăng nhập; ca sáng đã chốt lúc 13:00:00, chưa có ca nào Đang mở
Khi lúc 13:05:00 An mở màn Tổng quan quán
Thì ô Ca đang mở ghi "Chưa mở ca"
  Và không hiện ô đơn chưa thu và ô tiền mặt dự kiến
  Và vẫn hiện 12 bàn, món đang hết, nguyên liệu sắp hết
```

### DON-AC-167 — Món và nguyên liệu đang báo hết (DON-FR-064)
```gherkin
Cho trước An báo hết món Nước cam lúc 08:30:00
  Và Bình báo hết nguyên liệu Trân châu lúc 08:40:00
Khi An mở màn Tổng quan quán
Thì ô đang hết có món Nước cam và nguyên liệu Trân châu
```

### DON-AC-168 — Món đã mở bán lại không còn trong danh sách hết (DON-FR-064)
```gherkin
Cho trước Nước cam và Trân châu đang báo hết như DON-AC-167
  Và Hoa (Quản trị) đã mở bán lại Nước cam lúc 10:00:00
Khi lúc 10:01:00 An mở màn Tổng quan quán
Thì ô đang hết chỉ còn Trân châu; không có Nước cam
```

### DON-AC-169 — Đợt 1 chưa có cảnh báo sắp hết (DON-FR-065)
```gherkin
Cho trước phần mềm chạy đợt 1, chưa có cảnh báo sắp hết của kho (làm ở đợt 2)
Khi An mở màn Tổng quan quán
Thì ô nguyên liệu sắp hết để trống
  Và không có thông báo lỗi nào trên màn
```

### DON-AC-170 — Nguyên liệu dưới mức tối thiểu (DON-FR-065)
```gherkin
Cho trước phần mềm chạy đợt 2
  Và Cà phê bột có tồn tính 0,8 kg, mức tối thiểu 1,0 kg, đang trong danh sách cảnh báo sắp hết
Khi An mở màn Tổng quan quán
Thì ô nguyên liệu sắp hết có Cà phê bột
```

### DON-AC-171 — Tồn bằng mức thì hiện, trên mức thì không (DON-FR-065)
```gherkin
Cho trước phần mềm chạy đợt 2
  Và Sữa đặc có tồn tính 2 hộp, mức tối thiểu 2 hộp
  Và Đường có tồn tính 2,1 kg, mức tối thiểu 2,0 kg
Khi An mở màn Tổng quan quán
Thì ô nguyên liệu sắp hết có Sữa đặc
  Và không có Đường
```

### DON-AC-172 — Tổng quan tự cập nhật sau khi pha xong (DON-FR-066)
```gherkin
Cho trước Hoa đang mở màn Tổng quan quán, ô Chờ pha ghi 2 đơn, 3 món như DON-AC-158
Khi Bình đánh dấu xong món Trà đào của đơn 20261208-1-019 trên máy quầy
Thì ô Chờ pha trên màn của Hoa đổi thành 1 đơn, 2 món mà Hoa không mở lại màn (độ trễ: chờ câu hỏi 12)
```

### DON-AC-173 — Màn Tổng quan không cho sửa dữ liệu (DON-FR-066)
```gherkin
Cho trước An đang mở màn Tổng quan quán; bàn 5 Có khách, tiền của bàn 134.000đ
Khi An tìm cách sửa trạng thái bàn 5, tiền của bàn 5, số chờ pha hay tiền mặt dự kiến ngay trên màn
Thì màn không có ô nhập hay lệnh sửa cho các số liệu đó
  Và các lệnh có trên màn chỉ là: bấm một bàn, ghi đơn cho bàn, đánh dấu nhóm về, mở lại nhóm, mở Chờ pha, về Bán hàng
  Và dữ liệu bàn 5 không đổi
```

### DON-AC-174 — Chi tiết bàn có khách (DON-FR-067)
```gherkin
Cho trước bàn 5: nhóm C đã về lúc 08:50:00; nhóm A vào 09:00:00 có đơn 20261208-1-007 (79.000đ) và 20261208-1-009 (30.000đ, trả sau); nhóm B vào 09:30:00 có đơn 20261208-1-010 (25.000đ)
Khi An bấm bàn 5 trên màn Tổng quan quán
Thì khung chi tiết hiện nhóm A (vào 09:00, 2 đơn, 109.000đ) và nhóm B (vào 09:30, 1 đơn, 25.000đ) là nhóm đang ngồi
  Và nhóm C ở phần đã về với giờ ra 08:50
  Và có lệnh ghi đơn cho bàn 5 và lệnh đánh dấu về cho từng nhóm A, B
```

### DON-AC-175 — Ghi đơn cho bàn từ Tổng quan (DON-FR-067)
```gherkin
Cho trước An đang xem chi tiết bàn 5 trên màn Tổng quan quán
Khi An chọn ghi đơn cho bàn 5
Thì màn Bán hàng mở ra với hình thức Tại quán và bàn 5 đã chọn sẵn
```

### DON-AC-176 — Mở Chờ pha từ Tổng quan (DON-FR-067)
```gherkin
Cho trước An đang mở màn Tổng quan quán, ô Chờ pha ghi 2 đơn, 3 món
Khi An chọn Mở Chờ pha
Thì màn hàng chờ pha mở ra, hiện 3 món chờ pha của đơn 20261208-1-018 và 20261208-1-019 theo thứ tự thời gian
```

### DON-AC-177 — Bấm bàn trống (DON-FR-067)
```gherkin
Cho trước bàn 3 Trống, không có nhóm nào trong ca
Khi An bấm bàn 3 trên màn Tổng quan quán
Thì hiện "Bàn 3 trống."
  Và khung chi tiết không có nhóm nào, không có lệnh đánh dấu về
  Và vẫn có lệnh ghi đơn cho bàn 3
```

### DON-AC-178 — Ô chọn bàn trên màn Bán hàng (DON-FR-068)
```gherkin
Cho trước bàn 5 có nhóm A vào 09:00:00; bàn 3 Trống
Khi lúc 09:25:00 An mở ô chọn bàn trên màn Bán hàng
Thì ô bàn 5 được tô màu Có khách và ghi 25 phút
  Và ô bàn 3 không tô màu, không ghi số phút
```

### DON-AC-179 — Số phút của bàn có 2 nhóm (DON-FR-068)
```gherkin
Cho trước bàn 5 có nhóm A vào 09:00:00 và nhóm B vào 09:30:00, cả hai chưa về
Khi lúc 09:40:00 An mở ô chọn bàn trên màn Bán hàng
Thì ô bàn 5 ghi 40 phút (tính từ nhóm A), không phải 10 phút
  Và số phút trùng với thời gian ngồi của bàn 5 trên màn Tổng quan quán cùng lúc
```

### DON-AC-180 — Nhóm cuối về thì ô bàn hết tô màu (DON-FR-068)
```gherkin
Cho trước bàn 5 chỉ có nhóm A; nhóm A đã được đánh dấu về lúc 10:15:00
Khi lúc 10:16:00 An mở ô chọn bàn trên màn Bán hàng
Thì ô bàn 5 không tô màu, không ghi số phút
```

### DON-AC-181 — Nhóm còn đơn trả sau (DON-FR-069)
```gherkin
Cho trước bàn 5 chỉ có nhóm A; nhóm A có đơn 20261208-1-009 30.000đ Chưa thu – Chờ pha (trả sau)
Khi lúc 10:15:00 An đánh dấu nhóm A đã về
Thì hiện "Bàn còn đơn chưa thu tiền. Thu tiền trước khi đánh dấu trống."
  Và nhóm A không có giờ ra; bàn 5 vẫn Có khách
```

### DON-AC-182 — Nhóm còn đơn Chờ thanh toán (DON-FR-069)
```gherkin
Cho trước bàn 5 có nhóm B; nhóm B có đơn 20261208-1-010 25.000đ Chờ thanh toán (chuyển khoản chưa về)
Khi lúc 10:15:00 An đánh dấu nhóm B đã về
Thì hiện "Bàn còn đơn chưa thu tiền. Thu tiền trước khi đánh dấu trống."
  Và nhóm B không có giờ ra; bàn 5 vẫn Có khách
```

### DON-AC-183 — Thu xong rồi đánh dấu về được (DON-FR-069)
```gherkin
Cho trước nhóm A ở bàn 5 bị chặn đánh dấu về vì đơn 20261208-1-009 trả sau
  Và lúc 10:18:00 An đã thu đơn 20261208-1-009 bằng tiền mặt 30.000đ, đơn thành Đã thu
Khi lúc 10:19:00 An đánh dấu nhóm A đã về
Thì nhóm A có giờ ra 10:19:00, người thao tác An
  Và bàn 5 chuyển Trống (bàn chỉ có nhóm A)
```

### DON-AC-184 — Đơn chưa thu của nhóm khác không chặn (DON-FR-069)
```gherkin
Cho trước bàn 5 có nhóm A (mọi đơn Đã thu) và nhóm B (đơn 20261208-1-010 Chờ thanh toán)
Khi lúc 10:00:00 An đánh dấu nhóm A đã về
Thì nhóm A có giờ ra 10:00:00
  Và không hiện "Bàn còn đơn chưa thu tiền. Thu tiền trước khi đánh dấu trống."
  Và bàn 5 vẫn Có khách vì còn nhóm B
```

### DON-AC-185 — Nhân viên mở lại nhóm về nhầm (DON-FR-070)
```gherkin
Cho trước nhóm A bàn 5 bị An đánh dấu về nhầm lúc 10:15:00; bàn 5 đã Trống
  Và Bình đăng nhập vai trò Nhân viên, chưa được cấp quyền nào
  Và loại "mở lại nhóm khách" đang bật bắt buộc lý do; danh sách có lý do "Đánh dấu nhầm"
Khi lúc 10:20:00 Bình mở lại nhóm A với lý do "Đánh dấu nhầm"
Thì nhóm A thành nhóm đang ngồi, không còn giờ ra; bàn 5 chuyển Có khách
  Và nhật ký vẫn giữ dòng đánh dấu về lúc 10:15:00 của An
  Và nhật ký có dòng mở lại: người Bình, giờ 10:20:00, lý do "Đánh dấu nhầm"
  Và hiện "Đã mở lại nhóm A."
```

### DON-AC-186 — Mở lại nhóm khi chưa chọn lý do (DON-FR-070)
```gherkin
Cho trước nhóm A bàn 5 đã đánh dấu về lúc 10:15:00; bàn 5 Trống
  Và loại "mở lại nhóm khách" đang bật bắt buộc lý do (mặc định khi cài)
Khi Bình xác nhận mở lại nhóm A mà chưa chọn lý do
Thì nhóm A vẫn ở trạng thái đã về với giờ ra 10:15:00; bàn 5 vẫn Trống
  Và hiện "Chọn lý do." (cách báo: chờ câu hỏi 14)
  Và không có dòng nhật ký mở lại nào
```

### DON-AC-187 — Mở lại nhóm ghép bàn (DON-FR-070)
```gherkin
Cho trước nhóm G gắn bàn 7 và bàn 8 bị đánh dấu về nhầm lúc 11:30:00; bàn 7 và bàn 8 đã Trống
Khi lúc 11:32:00 An mở lại nhóm G với lý do "Đánh dấu nhầm"
Thì nhóm G thành nhóm đang ngồi
  Và bàn 7 và bàn 8 đều chuyển Có khách
  Và nhật ký giữ giờ ra cũ 11:30:00, có dòng mở lại người An, giờ 11:32:00, lý do "Đánh dấu nhầm"
```

### DON-AC-188 — Bắt buộc lý do đã tắt (DON-FR-070)
```gherkin
Cho trước Hoa (Quản trị) đã tắt bắt buộc lý do cho loại "mở lại nhóm khách"
  Và nhóm A bàn 5 đã đánh dấu về lúc 10:15:00
Khi lúc 10:20:00 Bình mở lại nhóm A không chọn lý do
Thì nhóm A thành nhóm đang ngồi; bàn 5 chuyển Có khách
  Và nhật ký có dòng mở lại: người Bình, giờ 10:20:00, lý do để trống
```

## Bảng phủ — DON (B)

| FR | Ưu tiên | AC đúng | AC sai / biên / ngoại lệ | Đủ? |
|---|---|---|---|---|
| DON-FR-040 | Must | DON-AC-115 | DON-AC-116, DON-AC-117, DON-AC-118 | ✅ |
| DON-FR-041 | Must | DON-AC-119 | DON-AC-120, DON-AC-121 | ✅ |
| DON-FR-042 | Must | DON-AC-122 | DON-AC-123, DON-AC-124 | ✅ |
| DON-FR-051 | Must | DON-AC-125 | DON-AC-126, DON-AC-127, DON-AC-128 | ✅ |
| DON-FR-052 | Must | DON-AC-129 | DON-AC-130, DON-AC-131, DON-AC-132 | ✅ |
| DON-FR-053 | Must | DON-AC-133, DON-AC-134 | DON-AC-135 | ✅ |
| DON-FR-054 | Must | DON-AC-136, DON-AC-138 | DON-AC-137, DON-AC-139, DON-AC-140, DON-AC-141 | ✅ |
| DON-FR-056 | Must | DON-AC-142, DON-AC-143 | DON-AC-144, DON-AC-145 | ✅ |
| DON-FR-057 | Must | DON-AC-146 | DON-AC-147 | ✅ |
| DON-FR-058 | Must | DON-AC-148, DON-AC-149 | DON-AC-150 | ✅ |
| DON-FR-059 | Must | DON-AC-152, DON-AC-153 | DON-AC-151, DON-AC-154 | ✅ |
| DON-FR-060 | Must | DON-AC-155 | DON-AC-156, DON-AC-157 | ✅ |
| DON-FR-061 | Must | DON-AC-158 | DON-AC-159, DON-AC-160 | ✅ |
| DON-FR-062 | Must | DON-AC-161 | DON-AC-162, DON-AC-163 | ✅ |
| DON-FR-063 | Must | DON-AC-164, DON-AC-165 | DON-AC-166 | ✅ |
| DON-FR-064 | Must | DON-AC-167 | DON-AC-168 | ✅ |
| DON-FR-065 | Must | DON-AC-170 | DON-AC-169, DON-AC-171 | ✅ |
| DON-FR-066 | Must | DON-AC-172 | DON-AC-173 | ✅ |
| DON-FR-067 | Must | DON-AC-174, DON-AC-175, DON-AC-176 | DON-AC-177 | ✅ |
| DON-FR-068 | Must | DON-AC-178 | DON-AC-179, DON-AC-180 | ✅ |
| DON-FR-069 | Must | DON-AC-183 | DON-AC-181, DON-AC-182, DON-AC-184 | ✅ |
| DON-FR-070 | Must | DON-AC-185 | DON-AC-186, DON-AC-187, DON-AC-188 | ✅ |

## Câu hỏi mở — DON (B)

| # | Câu hỏi | Liên quan tới (AC / FR / BR) | Hỏi ai (SH) | Hạn | Trả lời | Duyệt |
|---|---|---|---|---|---|---|
| 1 | Nhóm khách hiện tên thế nào trên màn hình và trong thông báo "Nhóm (tên) …"? Đề xuất: số thứ tự trong ngày của bàn ("Bàn 5 – nhóm 1", "nhóm 2"). AC đang dùng tên giả A, B, C, G | DON-AC-119, DON-AC-151, DON-AC-185; DON-BR-010 | Chủ quán | trước đợt 1 | | |
| 2 | Bàn có từ 2 nhóm, nhân viên xác nhận khách về mà chưa chọn nhóm: làm mờ nút xác nhận (đề xuất, giống ô chọn lý do) hay hiện thông báo? DOC-19 DON-SCR-006 chưa có chữ | DON-AC-121 | Chủ quán / BA (DOC-19) | trước đợt 1 | | |
| 3 | Nhóm ghép bàn về mà một bàn còn nhóm khác (bàn 7 trống, bàn 8 còn nhóm C): hiện thông báo nào? Đề xuất: "Nhóm G đã về. Đã ghi giờ ra. Bàn 7 đã trống. Bàn 8 vẫn còn nhóm khác." | DON-AC-154; DON-BR-010 | BA (DOC-19) | trước đợt 1 | | |
| 4 | Nhóm mới có đơn duy nhất bị huỷ (Đã huỷ) trước khi thu: bàn vẫn Có khách tới khi đánh dấu về (đề xuất, vì khách có thể còn ngồi), hay tự chuyển Trống? | DON-AC-115; DON-BR-010 | Chủ quán | trước đợt 1 | | |
| 5 | Ghép bàn 7 + 8 khi bàn 8 đang có nhóm C mà nhân viên chọn "gọi thêm" cho nhóm C: nhóm C được gắn thêm bàn 7 (đề xuất), hay bắt buộc chọn nhóm mới? AC hiện chỉ kiểm trường hợp chọn nhóm mới | DON-AC-150; DON-BR-010 | Chủ quán | trước đợt 1 | | |
| 6 | Có cho in hoá đơn (phiếu tạm tính) cho đơn chưa trả (Chờ thanh toán, trả sau) không? FR chỉ nói "đơn đã trả"; đề xuất: không, chỉ in sau khi thu | DON-AC-125; DON-BR-009 | Chủ quán | trước DEV-01 | | |
| 7 | Phiếu pha in theo từng dòng món (một phiếu cho "Cà phê sữa đá ×2") hay từng ly? Một lần In ra một món hay cả các món chờ của đơn? AC đang dùng một dòng, số lượng 1 | DON-AC-129; DON-BR-009 | Chủ quán | trước DEV-01 | | |
| 8 | Khi mới cài, các dòng chữ cố định mặc định là gì (tên quán "HIÊN"? địa chỉ, số điện thoại để trống hay điền sẵn? lời cảm ơn "Cảm ơn quý khách"?). Cập nhật phần mềm có giữ mẫu quản trị đã sửa không (đề xuất: giữ, không ghi đè)? | DON-AC-133, DON-AC-135; DON-BR-009 | Chủ quán | trước DEV-01 | | |
| 9 | Chữ báo khi người không phải Quản trị sửa mẫu: "Bạn không có quyền làm việc này." (DOC-06 xử lý lỗi của việc sửa mẫu; DOC-19 CA-SCR) hay "Chỉ Quản trị được cấp quyền." (DOC-06 xử lý lỗi kiểm vai trò Quản trị)? Cần thống nhất và thêm vào DOC-19 DON-SCR-005. Có giới hạn độ dài mỗi dòng chữ cố định trên khổ 80 mm không? | DON-AC-140; CA-BR-007 | BA (DOC-06, DOC-19) | trước đợt 1 | | |
| 10 | "Số món chờ pha" đếm theo dòng món hay theo số ly (dòng "Trà sữa ×2" là 1 hay 2)? Ly làm lại đang chờ có tính vào số đơn, số món không? AC đang dùng dòng số lượng 1, không có ly làm lại | DON-AC-158 | Chủ quán | trước đợt 1 | | |
| 11 | Đơn trả kết hợp đã nhận một phần tiền mặt, phần còn lại chờ chuyển khoản: ô Chưa thu tính phần còn phải thu (đề xuất, 30.000đ) hay cả giá trị đơn (50.000đ)? | DON-AC-162; DON-BR-002 | Chủ quán | trước đợt 1 | | |
| 12 | Màn Tổng quan tự cập nhật trong bao lâu sau thao tác (đề xuất ≤ 5 giây)? Chưa có NFR cho ngưỡng này. Khi có máy thứ 2 (NFR-SC01), thao tác ở máy khác có phải hiện trên màn không? | DON-AC-172 | Chủ quán / BA (DOC-06 NFR) | trước đợt 1 | | |
| 13 | Số phút ngồi làm tròn thế nào (đề xuất: làm tròn xuống theo phút, 09:00:00 → 09:25:59 ghi 25 phút)? Ngồi trên 60 phút ghi "75 phút" hay "1 giờ 15 phút"? AC đang tránh các mốc này | DON-AC-122, DON-AC-178; DON-BR-010 | Chủ quán | trước đợt 1 | | |
| 14 | Mở lại nhóm về nhầm: (a) chưa chọn lý do thì làm mờ nút hay hiện "Chọn lý do."? DOC-19 DON-SCR-006 chưa có chữ này; (b) giờ vào giữ như cũ (đề xuất)? (c) bàn đã có nhóm mới ngồi sau đó thì vẫn mở lại được, bàn có 2 nhóm (đề xuất)? (d) có giới hạn chỉ mở lại trong ca đang mở không (đề xuất: có)? | DON-AC-186, DON-AC-185; CA-BR-005, DON-BR-010 | Chủ quán / BA (DOC-19) | trước đợt 1 | | |
