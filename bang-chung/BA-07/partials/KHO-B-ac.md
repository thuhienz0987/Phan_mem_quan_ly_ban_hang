# DOC-07 phần ghép — Module KHO (phần B): đối soát, mức cho phép, báo cuối ngày, xác nhận số đếm, sửa tổng tiền phiếu nhập

> Nguồn: `partials/KHO-B-fr.json` (19 FR Must, đợt 1). Dựa trên DOC-06 0.8, DOC-04 0.10, DOC-05, DOC-19 0.12.
> Mỗi AC trỏ đúng một FR (cột Trace có thêm BR, UC để biết quy tắc nào đã kiểm). Dữ liệu là dữ liệu giả.
> Câu hỏi mở ở mục 7 đánh số K-B1…; phiên chính đánh số lại khi ghép.

## 2. Danh mục tiêu chí chấp nhận — KHO (phần B)

| ID | Tên kịch bản | Loại (đúng / sai / biên / ngoại lệ) | Ưu tiên (MoSCoW) | Trace (FR, BR, UC) | Duyệt |
|---|---|---|---|---|---|
| KHO-AC-080 | Sữa tươi lệch vượt mức % tồn tính thì được đánh dấu vượt mức | đúng | Must | KHO-FR-021, KHO-BR-015, KHO-BR-002, KHO-UC-004 | |
| KHO-AC-081 | Chênh lệch bằng đúng mức cho phép thì không đánh dấu | biên | Must | KHO-FR-021, KHO-BR-002, KHO-BR-015 | |
| KHO-AC-082 | Chênh lệch lớn hơn mức cho phép 0,1 thì đánh dấu | biên | Must | KHO-FR-021, KHO-BR-002, KHO-BR-015 | |
| KHO-AC-083 | Tồn tính bằng 0 với kiểu % tồn tính thì mức bằng 0, mọi chênh khác 0 đều đánh dấu | ngoại lệ | Must | KHO-FR-021, KHO-BR-015 | |
| KHO-AC-084 | Mức kiểu % lượng đã dùng tính theo lượng dùng trong kỳ | đúng | Must | KHO-FR-021, KHO-BR-015, KHO-UC-004 | |
| KHO-AC-085 | Mức kiểu lượng cố định 2 cái, ly nhựa lệch 3 cái thì đánh dấu | đúng | Must | KHO-FR-021, KHO-BR-015, KHO-BR-002 | |
| KHO-AC-086 | Mọi mặt hàng vượt mức đã có lý do thì xác nhận đối soát được | đúng | Must | KHO-FR-022, KHO-BR-002, KHO-UC-004 | |
| KHO-AC-087 | Còn mặt hàng vượt mức chưa có lý do thì không xác nhận được | sai | Must | KHO-FR-022, KHO-BR-002, KHO-UC-004 | |
| KHO-AC-088 | Chênh lệch trong mức không có lý do vẫn xác nhận được | ngoại lệ | Must | KHO-FR-022, KHO-BR-002 | |
| KHO-AC-089 | Quản trị tắt bắt buộc lý do loại "chênh lệch đối soát" vẫn bị chặn khi vượt mức | ngoại lệ | Must | KHO-FR-022, KHO-BR-002, CA-BR-005 | |
| KHO-AC-090 | Đối soát xác nhận ghi dòng điều chỉnh âm bằng đúng chênh, dòng cũ giữ nguyên | đúng | Must | KHO-FR-023, KHO-BR-011, KHO-BR-001, KHO-UC-004 | |
| KHO-AC-091 | Đếm dư ghi dòng điều chỉnh dương | đúng | Must | KHO-FR-023, KHO-BR-011 | |
| KHO-AC-092 | Chênh lệch bằng 0 thì không ghi dòng điều chỉnh | ngoại lệ | Must | KHO-FR-023, KHO-BR-011 | |
| KHO-AC-093 | Biên bản đối soát lưu khoảng thời gian, số liệu, mức đã dùng, lý do, người, giờ | đúng | Must | KHO-FR-024, KHO-BR-011, KHO-BR-012, KHO-UC-004 | |
| KHO-AC-094 | Không mặt hàng nào lệch thì lưu biên bản không lệch | ngoại lệ | Must | KHO-FR-024, KHO-UC-004 | |
| KHO-AC-095 | Mới cài, nhóm sữa hiện mức khởi điểm % tồn tính 5,0 | đúng | Must | KHO-FR-027, KHO-BR-015, KHO-UC-008 | |
| KHO-AC-096 | Nguyên liệu tự kiểm soát không hiện giá trị mức | ngoại lệ | Must | KHO-FR-027, KHO-BR-016 | |
| KHO-AC-097 | Nguyên liệu có mức riêng thì hiện mức riêng thay mức nhóm | ngoại lệ | Must | KHO-FR-027, KHO-BR-015 | |
| KHO-AC-098 | Lưu mức kiểu % lượng đã dùng giá trị 3,5 | đúng | Must | KHO-FR-028, KHO-BR-015, KHO-UC-008 | |
| KHO-AC-099 | Giá trị 0 được nhận | biên | Must | KHO-FR-028, KHO-BR-015 | |
| KHO-AC-100 | Giá trị âm −0,1 bị từ chối | sai | Must | KHO-FR-028, KHO-BR-015, KHO-UC-008 | |
| KHO-AC-101 | Giá trị không phải số bị từ chối | sai | Must | KHO-FR-028, KHO-UC-008 | |
| KHO-AC-102 | Lưu mức mới ghi người, giờ, giá trị trước và sau | đúng | Must | KHO-FR-029, KHO-BR-015, KHO-UC-008 | |
| KHO-AC-103 | Mức mới áp cho lần đối soát sau, biên bản cũ giữ mức đã dùng | ngoại lệ | Must | KHO-FR-029, KHO-BR-015 | |
| KHO-AC-104 | Nhân viên không có việc 7 không lưu được mức | sai | Must | KHO-FR-029, CA-BR-003, KHO-UC-008 | |
| KHO-AC-105 | Mức riêng của sữa tươi được dùng thay mức nhóm khi đối soát | đúng | Must | KHO-FR-030, KHO-BR-015, KHO-UC-008 | |
| KHO-AC-106 | Nguyên liệu cùng nhóm không có mức riêng vẫn dùng mức nhóm | ngoại lệ | Must | KHO-FR-030, KHO-BR-015 | |
| KHO-AC-107 | Đặt Đá loại "nhân viên tự kiểm soát" với đơn vị báo và đầu kỳ | đúng | Must | KHO-FR-031, KHO-BR-016, KHO-UC-008 | |
| KHO-AC-108 | Đổi cách kiểm soát chỉ áp từ lúc lưu, dòng kho cũ giữ nguyên | ngoại lệ | Must | KHO-FR-031, KHO-BR-016 | |
| KHO-AC-109 | Số còn đầu kỳ âm bị từ chối | sai | Must | KHO-FR-031, KHO-BR-016 | |
| KHO-AC-110 | Danh sách báo cuối ngày có đơn vị mua, đầu kỳ, nhập trong kỳ | đúng | Must | KHO-FR-032, KHO-BR-017, KHO-UC-009 | |
| KHO-AC-111 | Nguyên liệu theo định lượng không có trong danh sách báo cuối ngày | ngoại lệ | Must | KHO-FR-032, KHO-BR-016 | |
| KHO-AC-112 | Nhận số còn, chưa hết, đã dùng hợp lệ | đúng | Must | KHO-FR-033, KHO-BR-017, KHO-UC-009 | |
| KHO-AC-113 | Số còn 0 kèm "đã hết" được nhận | biên | Must | KHO-FR-033, KHO-BR-017 | |
| KHO-AC-114 | "Đã hết" mà số còn 0,5 bị từ chối | sai | Must | KHO-FR-033, KHO-BR-017, KHO-UC-009 | |
| KHO-AC-115 | Số còn 0 mà không đánh dấu "đã hết" bị từ chối | sai | Must | KHO-FR-033, KHO-BR-017 | |
| KHO-AC-116 | Số đã dùng âm bị từ chối | sai | Must | KHO-FR-033, KHO-BR-017, KHO-UC-009 | |
| KHO-AC-117 | Số báo không khớp đầu kỳ + nhập − còn thì hiện chênh, vẫn cho lưu | đúng | Must | KHO-FR-034, KHO-BR-018, KHO-UC-009 | |
| KHO-AC-118 | Số báo khớp thì không hiện chênh | ngoại lệ | Must | KHO-FR-034, KHO-BR-018 | |
| KHO-AC-119 | Lần báo đầu tiên lấy đầu kỳ là số còn lúc đặt loại | ngoại lệ | Must | KHO-FR-034, KHO-BR-018, KHO-BR-016 | |
| KHO-AC-120 | Số còn lớn hơn đầu kỳ + nhập thì cảnh báo, vẫn lưu kèm ghi chú | đúng | Must | KHO-FR-035, KHO-BR-018, KHO-UC-009 | |
| KHO-AC-121 | Số còn bằng đúng đầu kỳ + nhập thì không cảnh báo | biên | Must | KHO-FR-035, KHO-BR-018 | |
| KHO-AC-122 | Lưu lần báo có chênh ghi dòng dùng và dòng điều chỉnh, tồn bằng số còn | đúng | Must | KHO-FR-036, KHO-BR-018, KHO-BR-001, KHO-UC-009 | |
| KHO-AC-123 | Lưu lần báo chênh 0 chỉ ghi dòng dùng | ngoại lệ | Must | KHO-FR-036, KHO-BR-018 | |
| KHO-AC-124 | Chốt ca khi còn nguyên liệu chưa báo thì hiện nhắc | đúng | Must | KHO-FR-039, KHO-BR-017, KHO-UC-009, TT-UC-002 | |
| KHO-AC-125 | Nhân viên bỏ qua nhắc vẫn chốt được ca | ngoại lệ | Must | KHO-FR-039, KHO-BR-017, TT-UC-002 | |
| KHO-AC-126 | Đã báo trong ca thì chốt ca không nhắc | ngoại lệ | Must | KHO-FR-039, KHO-BR-017 | |
| KHO-AC-127 | Ngày quán nghỉ không tính là thiếu báo | ngoại lệ | Must | KHO-FR-039, KHO-BR-017 | |
| KHO-AC-128 | Người có việc 9 thấy số đếm khi chốt ca đang chờ xác nhận | đúng | Must | KHO-FR-054, KHO-BR-019, KHO-UC-004 | |
| KHO-AC-129 | Nguyên liệu có 2 lần đếm chờ thì chỉ hiện lần mới nhất | ngoại lệ | Must | KHO-FR-054, KHO-BR-019 | |
| KHO-AC-130 | Người không có việc 9 không thấy danh sách chờ xác nhận | sai | Must | KHO-FR-054, KHO-BR-019, CA-BR-003 | |
| KHO-AC-131 | Không còn số đếm chờ thì báo hết | biên | Must | KHO-FR-054, KHO-BR-019 | |
| KHO-AC-132 | Xác nhận số đếm ghi điều chỉnh theo tồn tính tại giờ đếm | đúng | Must | KHO-FR-055, KHO-BR-019, KHO-BR-011, KHO-UC-004 | |
| KHO-AC-133 | Xác nhận chỉ dùng số đếm mới nhất, số đếm cũ hơn thành "không dùng" | ngoại lệ | Must | KHO-FR-055, KHO-BR-019 | |
| KHO-AC-134 | Số đếm chưa xác nhận thì tồn không đổi | sai | Must | KHO-FR-055, KHO-BR-019, KHO-BR-011 | |
| KHO-AC-135 | Quản trị thấy chênh đối soát quy ra tiền | đúng | Must | KHO-FR-056, CA-BR-010, KHO-BR-011, KHO-UC-004 | |
| KHO-AC-136 | Nhân viên có việc 9 và việc 14 thấy chênh quy ra tiền | đúng | Must | KHO-FR-056, CA-BR-010 | |
| KHO-AC-137 | Nhân viên có việc 9 không có việc 14 chỉ thấy lượng chênh | sai | Must | KHO-FR-056, CA-BR-010 | |
| KHO-AC-138 | Quản trị xem lại phiếu nhập cũ | đúng | Must | KHO-FR-057, KHO-UC-001 | |
| KHO-AC-139 | Sửa tổng tiền dòng nhập có lô chưa dùng, giá lô tính lại | đúng | Must | KHO-FR-057, KHO-BR-001, KHO-UC-001 | |
| KHO-AC-140 | Lô đã dùng thì khoá sửa tổng tiền | sai | Must | KHO-FR-057, KHO-BR-001, KHO-UC-001 | |
| KHO-AC-141 | Lô mới bị trừ 20 ml cũng tính là đã dùng | biên | Must | KHO-FR-057, KHO-BR-001 | |
| KHO-AC-142 | Người có việc 8 không có việc 14 xem phiếu cũ không thấy đơn giá | sai | Must | KHO-FR-057, CA-BR-010 | |
| KHO-AC-143 | Người không có việc 8 không xem được phiếu cũ | sai | Must | KHO-FR-057, CA-BR-003 | |

## 3. Kịch bản Cho trước / Khi / Thì — KHO (phần B)

Dữ liệu chung (giả): quản trị đăng nhập tên `QUANTRI`; nhân viên `LAN01` (Lan), `HOA01` (Hoa). Mức khởi điểm theo bảng dưới
DOC-04 KHO-BR-015: nhóm "Sữa đặc, sữa tươi, kem béo" % tồn tính 5,0; nhóm "Cà phê hạt, cà phê bột" % tồn tính 3,0;
nhóm "Đồ dùng một lần" lượng cố định 2 cái; nhóm "Hàng nguyên chai, lon, gói" lượng cố định 0 cái.

### KHO-AC-080 — Sữa tươi lệch vượt mức % tồn tính thì được đánh dấu vượt mức (KHO-FR-021)
```gherkin
Cho trước sữa tươi thuộc nhóm "Sữa đặc, sữa tươi, kem béo", mức nhóm % tồn tính 5,0, sữa tươi không có mức riêng
  Và tồn tính sữa tươi lúc đếm 07/12 21:00 là 1.200,0 ml
Khi quản trị nhập số đếm sữa tươi 1.050,0 ml trong đối soát
Thì chênh lệch sữa tươi hiện −150,0 ml
  Và mức cho phép hiện 60,0 ml
  Và sữa tươi được đánh dấu vượt mức
```

### KHO-AC-081 — Chênh lệch bằng đúng mức cho phép thì không đánh dấu (KHO-FR-021)
```gherkin
Cho trước sữa tươi mức % tồn tính 5,0, tồn tính lúc đếm 1.200,0 ml (mức 60,0 ml)
Khi quản trị nhập số đếm sữa tươi 1.140,0 ml
Thì chênh lệch hiện −60,0 ml
  Và sữa tươi không bị đánh dấu vượt mức (KHO-BR-002 không tính mốc)
```

### KHO-AC-082 — Chênh lệch lớn hơn mức cho phép 0,1 thì đánh dấu (KHO-FR-021)
```gherkin
Cho trước sữa tươi mức % tồn tính 5,0, tồn tính lúc đếm 1.200,0 ml (mức 60,0 ml)
Khi quản trị nhập số đếm sữa tươi 1.139,9 ml
Thì chênh lệch hiện −60,1 ml
  Và sữa tươi được đánh dấu vượt mức
```

### KHO-AC-083 — Tồn tính bằng 0 với kiểu % tồn tính thì mức bằng 0 (KHO-FR-021)
```gherkin
Cho trước cà phê hạt thuộc nhóm "Cà phê hạt, cà phê bột", mức % tồn tính 3,0
  Và tồn tính cà phê hạt lúc đếm là 0,0 g
Khi quản trị nhập số đếm cà phê hạt 12,5 g
Thì chênh lệch hiện +12,5 g
  Và mức cho phép hiện 0,0 g
  Và cà phê hạt được đánh dấu vượt mức
```

### KHO-AC-084 — Mức kiểu % lượng đã dùng tính theo lượng dùng trong kỳ (KHO-FR-021)
```gherkin
Cho trước quản trị đã đặt nhóm "Trà khô, bột" kiểu % lượng đã dùng, giá trị 3,0
  Và lần đối soát trước của trà khô lúc 05/12 21:00
  Và từ 05/12 21:00 tới 07/12 21:00 trà khô có dòng dùng theo công thức 1.900,0 g và dòng dùng ngoài công thức 100,0 g
  Và tồn tính trà khô lúc đếm 07/12 21:00 là 850,0 g
Khi quản trị nhập số đếm trà khô 805,0 g
Thì mức cho phép hiện 60,0 g (2.000,0 g × 3,0 ÷ 100)
  Và chênh lệch hiện −45,0 g
  Và trà khô không bị đánh dấu vượt mức
```

### KHO-AC-085 — Mức kiểu lượng cố định 2 cái, ly nhựa lệch 3 cái thì đánh dấu (KHO-FR-021)
```gherkin
Cho trước ly nhựa mang đi thuộc nhóm "Đồ dùng một lần", mức lượng cố định 2 cái
  Và tồn tính ly nhựa lúc đếm là 150 cái
Khi quản trị nhập số đếm ly nhựa 147 cái
Thì chênh lệch hiện −3 cái
  Và mức cho phép hiện 2 cái
  Và ly nhựa được đánh dấu vượt mức
```

### KHO-AC-086 — Mọi mặt hàng vượt mức đã có lý do thì xác nhận đối soát được (KHO-FR-022)
```gherkin
Cho trước đối soát lúc 07/12 21:00 có sữa tươi chênh −150,0 ml và ly nhựa chênh −3 cái, cả hai được đánh dấu vượt mức
  Và quản trị đã chọn lý do "pha dư" cho sữa tươi và lý do "Khác" kèm ghi chú "rơi hỏng 3 cái" cho ly nhựa
Khi quản trị xác nhận đối soát
Thì đối soát được lưu
  Và hiện thông báo "Đã lưu đối soát."
```

### KHO-AC-087 — Còn mặt hàng vượt mức chưa có lý do thì không xác nhận được (KHO-FR-022)
```gherkin
Cho trước đối soát lúc 07/12 21:00 có sữa tươi tồn tính 1.200,0 ml, đếm 1.050,0 ml, được đánh dấu vượt mức
  Và sữa tươi chưa có lý do
Khi quản trị xác nhận đối soát
Thì đối soát không được lưu, chưa có biên bản
  Và tồn tính sữa tươi vẫn là 1.200,0 ml
  Và hiện thông báo "Còn mặt hàng vượt mức chưa có lý do."
```

### KHO-AC-088 — Chênh lệch trong mức không có lý do vẫn xác nhận được (KHO-FR-022)
```gherkin
Cho trước đối soát có sữa tươi tồn tính 1.200,0 ml, đếm 1.157,5 ml, chênh −42,5 ml, mức 60,0 ml, không bị đánh dấu
  Và sữa tươi không có lý do
Khi quản trị xác nhận đối soát
Thì đối soát được lưu
  Và hiện thông báo "Đã lưu đối soát."
```

### KHO-AC-089 — Tắt bắt buộc lý do loại "chênh lệch đối soát" vẫn bị chặn khi vượt mức (KHO-FR-022)
```gherkin
Cho trước quản trị đã tắt bắt buộc lý do của loại thao tác "chênh lệch đối soát" (CA-BR-005)
  Và đối soát có sữa tươi chênh −150,0 ml, mức 60,0 ml, được đánh dấu vượt mức, chưa có lý do
Khi quản trị xác nhận đối soát
Thì đối soát không được lưu
  Và hiện thông báo "Còn mặt hàng vượt mức chưa có lý do."
```

### KHO-AC-090 — Đối soát xác nhận ghi dòng điều chỉnh âm bằng đúng chênh (KHO-FR-023)
```gherkin
Cho trước tồn tính sữa tươi lúc đếm 07/12 21:00 là 2.400,0 ml, gồm dòng nhập 05/12 10.000,0 ml và các dòng dùng sau đó
  Và quản trị đã nhập số đếm 2.250,0 ml và chọn lý do "pha dư"
Khi quản trị xác nhận đối soát
Thì có một dòng điều chỉnh mới của sữa tươi −150,0 ml kèm người QUANTRI, giờ 07/12 21:00
  Và dòng nhập 05/12 và các dòng dùng cũ không đổi
  Và tồn tính sữa tươi sau đối soát là 2.250,0 ml
```

### KHO-AC-091 — Đếm dư ghi dòng điều chỉnh dương (KHO-FR-023)
```gherkin
Cho trước tồn tính cà phê hạt lúc đếm là 500,0 g, mức % tồn tính 3,0 (15,0 g)
  Và quản trị đã nhập số đếm 512,5 g
Khi quản trị xác nhận đối soát
Thì có dòng điều chỉnh cà phê hạt +12,5 g
  Và tồn tính cà phê hạt là 512,5 g
```

### KHO-AC-092 — Chênh lệch bằng 0 thì không ghi dòng điều chỉnh (KHO-FR-023)
```gherkin
Cho trước tồn tính đường lúc đếm là 500,0 g
  Và quản trị đã nhập số đếm đường 500,0 g
Khi quản trị xác nhận đối soát
Thì không có dòng điều chỉnh nào của đường
  Và lần đếm đường 500,0 g được ghi trong biên bản
```

### KHO-AC-093 — Biên bản đối soát lưu khoảng thời gian, số liệu, mức, lý do, người, giờ (KHO-FR-024)
```gherkin
Cho trước lần đối soát trước của sữa tươi lúc 05/12 21:00
  Và đối soát lúc 07/12 21:10: sữa tươi tồn tính 2.400,0 ml, đếm 2.250,0 ml, chênh −150,0 ml, mức % tồn tính 5,0 (120,0 ml), lý do "pha dư"
Khi quản trị xác nhận đối soát
Thì biên bản lưu khoảng thời gian của sữa tươi từ 05/12 21:00 tới 07/12 21:10
  Và biên bản lưu dòng sữa tươi: tồn tính 2.400,0 ml, tồn đếm 2.250,0 ml, chênh −150,0 ml, kiểu % tồn tính, giá trị 5,0, lý do "pha dư"
  Và biên bản lưu người QUANTRI, giờ 07/12 21:10
```

### KHO-AC-094 — Không mặt hàng nào lệch thì lưu biên bản không lệch (KHO-FR-024)
```gherkin
Cho trước đối soát lúc 07/12 21:00 chỉ có cà phê hạt (tồn tính 500,0 g, đếm 500,0 g) và đường (tồn tính 500,0 g, đếm 500,0 g)
Khi quản trị xác nhận đối soát
Thì biên bản được lưu và ghi là biên bản không lệch
  Và không có dòng điều chỉnh nào được ghi
  Và hiện thông báo "Đã lưu đối soát."
```

### KHO-AC-095 — Mới cài, nhóm sữa hiện mức khởi điểm (KHO-FR-027)
```gherkin
Cho trước phần mềm vừa cài, chưa ai sửa mức cho phép
Khi quản trị chọn nhóm "Sữa đặc, sữa tươi, kem béo" ở màn mức cho phép
Thì màn hiện kiểu mức "% tồn tính" và giá trị 5,0
```

### KHO-AC-096 — Nguyên liệu tự kiểm soát không hiện giá trị mức (KHO-FR-027)
```gherkin
Cho trước Đá đã đặt loại "nhân viên tự kiểm soát"
Khi quản trị chọn nguyên liệu Đá ở màn mức cho phép
Thì màn hiện kiểu "Nhân viên tự kiểm soát"
  Và không có giá trị mức cho phép nào của Đá
```

### KHO-AC-097 — Nguyên liệu có mức riêng thì hiện mức riêng (KHO-FR-027)
```gherkin
Cho trước nhóm "Sữa đặc, sữa tươi, kem béo" có mức % tồn tính 5,0
  Và sữa tươi có mức riêng lượng cố định 50,0 ml
Khi quản trị chọn nguyên liệu sữa tươi ở màn mức cho phép
Thì màn hiện kiểu "lượng cố định" và giá trị 50,0 ml
```

### KHO-AC-098 — Lưu mức kiểu % lượng đã dùng giá trị 3,5 (KHO-FR-028)
```gherkin
Cho trước nhóm "Trà khô, bột" đang có mức % tồn tính 3,0
Khi quản trị lưu mức nhóm "Trà khô, bột" kiểu "% lượng đã dùng", giá trị 3,5
Thì mức của nhóm là "% lượng đã dùng" 3,5
  Và hiện thông báo "Đã lưu."
```

### KHO-AC-099 — Giá trị 0 được nhận (KHO-FR-028)
```gherkin
Cho trước nhóm "Hàng nguyên chai, lon, gói" đang có mức lượng cố định 0 cái
  Và quản trị đã đổi tạm giá trị thành 1 cái rồi muốn đặt lại
Khi quản trị lưu mức nhóm kiểu "lượng cố định", giá trị 0
Thì mức của nhóm là lượng cố định 0 cái
  Và hiện thông báo "Đã lưu."
```

### KHO-AC-100 — Giá trị âm −0,1 bị từ chối (KHO-FR-028)
```gherkin
Cho trước nhóm "Sữa đặc, sữa tươi, kem béo" đang có mức % tồn tính 5,0
Khi quản trị lưu mức nhóm với giá trị −0,1
Thì mức không được lưu, nhóm vẫn là % tồn tính 5,0
  Và hiện thông báo "Giá trị phải là số không âm."
```

### KHO-AC-101 — Giá trị không phải số bị từ chối (KHO-FR-028)
```gherkin
Cho trước nhóm "Sữa đặc, sữa tươi, kem béo" đang có mức % tồn tính 5,0
Khi quản trị lưu mức nhóm với giá trị "năm"
Thì mức không được lưu, nhóm vẫn là % tồn tính 5,0
  Và hiện thông báo "Giá trị phải là số không âm."
```

### KHO-AC-102 — Lưu mức mới ghi người, giờ, giá trị trước và sau (KHO-FR-029)
```gherkin
Cho trước nhóm "Sữa đặc, sữa tươi, kem béo" đang có mức % tồn tính 5,0
Khi quản trị lưu mức nhóm % tồn tính 4,0 lúc 08/12 09:00
Thì có bản ghi thay đổi mức: người QUANTRI, giờ 08/12 09:00, trước "% tồn tính 5,0", sau "% tồn tính 4,0"
  Và hiện thông báo "Đã lưu."
```

### KHO-AC-103 — Mức mới áp cho lần đối soát sau, biên bản cũ giữ mức đã dùng (KHO-FR-029)
```gherkin
Cho trước biên bản đối soát 07/12 21:00 của sữa tươi đã lưu kiểu % tồn tính, giá trị 5,0
  Và lúc 08/12 09:00 quản trị đã đổi mức nhóm sữa thành % tồn tính 4,0
  Và tồn tính sữa tươi lúc đếm 08/12 21:00 là 1.000,0 ml
Khi quản trị nhập số đếm sữa tươi 955,0 ml trong đối soát 08/12 21:00
Thì mức cho phép hiện 40,0 ml và sữa tươi được đánh dấu vượt mức (chênh −45,0 ml)
  Và biên bản 07/12 21:00 vẫn ghi kiểu % tồn tính, giá trị 5,0 và kết quả đánh dấu cũ
```

### KHO-AC-104 — Nhân viên không có việc 7 không lưu được mức (KHO-FR-029)
```gherkin
Cho trước Hoa đăng nhập, không được cấp việc 7 "đặt cách kiểm soát và mức cho phép" (CA-BR-003)
  Và nhóm "Sữa đặc, sữa tươi, kem béo" có mức % tồn tính 5,0
Khi Hoa lưu mức nhóm % tồn tính 8,0
Thì mức nhóm vẫn là % tồn tính 5,0
  Và nhật ký có dòng từ chối thao tác của HOA01
  Và hiện thông báo "Bạn không có quyền làm việc này."
```

### KHO-AC-105 — Mức riêng của sữa tươi được dùng thay mức nhóm khi đối soát (KHO-FR-030)
```gherkin
Cho trước nhóm "Sữa đặc, sữa tươi, kem béo" có mức % tồn tính 5,0
  Và quản trị đã lưu mức riêng của sữa tươi: lượng cố định 50,0 ml
  Và tồn tính sữa tươi lúc đếm 2.400,0 ml (theo mức nhóm sẽ là 120,0 ml)
Khi quản trị nhập số đếm sữa tươi 2.340,0 ml
Thì mức cho phép của sữa tươi hiện 50,0 ml
  Và sữa tươi được đánh dấu vượt mức (chênh −60,0 ml)
```

### KHO-AC-106 — Nguyên liệu cùng nhóm không có mức riêng vẫn dùng mức nhóm (KHO-FR-030)
```gherkin
Cho trước sữa tươi có mức riêng lượng cố định 50,0 ml; sữa đặc cùng nhóm không có mức riêng
  Và tồn tính sữa đặc lúc đếm 1.000,0 ml
Khi quản trị nhập số đếm sữa đặc 960,0 ml
Thì mức cho phép của sữa đặc hiện 50,0 ml theo mức nhóm % tồn tính 5,0
  Và sữa đặc không bị đánh dấu vượt mức (chênh −40,0 ml)
```

### KHO-AC-107 — Đặt Đá loại "nhân viên tự kiểm soát" với đơn vị báo và đầu kỳ (KHO-FR-031)
```gherkin
Cho trước Đá đang theo định lượng, đã khai đơn vị mua "bao"
Khi quản trị lưu Đá loại "nhân viên tự kiểm soát", đơn vị báo "bao", số còn thực tế 2,0 bao lúc 08/12 10:00
Thì Đá thuộc loại "nhân viên tự kiểm soát" với đầu kỳ 2,0 bao tính từ 08/12 10:00
  Và Đá không có mức cho phép
  Và hiện thông báo "Đã lưu."
```

### KHO-AC-108 — Đổi cách kiểm soát chỉ áp từ lúc lưu, dòng kho cũ giữ nguyên (KHO-FR-031)
```gherkin
Cho trước Đá có dòng dùng theo công thức của đơn D-0035 lúc 07/12 15:00 khi còn theo định lượng
  Và Đá đã đổi sang loại "nhân viên tự kiểm soát" lúc 08/12 10:00
Khi ly cà phê đá của đơn D-0041 được đánh dấu pha xong lúc 08/12 10:30
Thì không có dòng dùng Đá nào gắn đơn D-0041
  Và dòng dùng Đá của đơn D-0035 vẫn còn, không đổi
```

### KHO-AC-109 — Số còn đầu kỳ âm bị từ chối (KHO-FR-031)
```gherkin
Cho trước Đá đang theo định lượng
Khi quản trị lưu Đá loại "nhân viên tự kiểm soát", đơn vị báo "bao", số còn −1,0
Thì Đá vẫn theo định lượng, không có đầu kỳ nào được ghi
  Và hiện thông báo "Số không hợp lệ."
```

### KHO-AC-110 — Danh sách báo cuối ngày có đơn vị mua, đầu kỳ, nhập trong kỳ (KHO-FR-032)
```gherkin
Cho trước Đá loại "nhân viên tự kiểm soát", đơn vị báo "bao"
  Và lần báo trước của Đá lúc 06/12 21:00 ghi số còn 0,5 bao
  Và phiếu nhập 07/12 08:00 có Đá 3,0 bao
Khi Lan mở báo cuối ngày lúc 07/12 20:50
Thì danh sách có dòng Đá: đơn vị "bao", đầu kỳ 0,5, nhập trong kỳ 3,0
```

### KHO-AC-111 — Nguyên liệu theo định lượng không có trong danh sách báo cuối ngày (KHO-FR-032)
```gherkin
Cho trước sữa tươi theo định lượng, Đá loại "nhân viên tự kiểm soát" chưa báo kể từ 06/12 21:00
Khi Lan mở báo cuối ngày lúc 07/12 20:50
Thì danh sách có Đá
  Và danh sách không có sữa tươi
```

### KHO-AC-112 — Nhận số còn, chưa hết, đã dùng hợp lệ (KHO-FR-033)
```gherkin
Cho trước Đá đầu kỳ 0,5 bao, nhập trong kỳ 3,0 bao
Khi Lan gửi báo cáo Đá: còn 0,5, đã hết "không", đã dùng 3,0
Thì lần báo được lưu với còn 0,5 bao, đã hết "không", đã dùng 3,0 bao, người LAN01, giờ gửi
  Và hiện thông báo "Đã gửi báo cáo."
```

### KHO-AC-113 — Số còn 0 kèm "đã hết" được nhận (KHO-FR-033)
```gherkin
Cho trước Đá đầu kỳ 0,5 bao, nhập trong kỳ 3,0 bao
Khi Lan gửi báo cáo Đá: còn 0,0, đã hết "có", đã dùng 3,5
Thì lần báo được lưu với còn 0,0 bao, đã hết "có"
  Và hiện thông báo "Đã gửi báo cáo."
```

### KHO-AC-114 — "Đã hết" mà số còn 0,5 bị từ chối (KHO-FR-033)
```gherkin
Cho trước Đá đầu kỳ 0,5 bao, nhập trong kỳ 3,0 bao
Khi Lan gửi báo cáo Đá: còn 0,5, đã hết "có", đã dùng 3,0
Thì lần báo không được lưu, tồn Đá không đổi
  Và hiện thông báo "Số không hợp lệ."
```

### KHO-AC-115 — Số còn 0 mà không đánh dấu "đã hết" bị từ chối (KHO-FR-033)
```gherkin
Cho trước Đá đầu kỳ 0,5 bao, nhập trong kỳ 3,0 bao
Khi Lan gửi báo cáo Đá: còn 0,0, đã hết "không", đã dùng 3,5
Thì lần báo không được lưu, tồn Đá không đổi
  Và hiện thông báo "Số không hợp lệ."
```

### KHO-AC-116 — Số đã dùng âm bị từ chối (KHO-FR-033)
```gherkin
Cho trước Đá đầu kỳ 0,5 bao, nhập trong kỳ 3,0 bao
Khi Lan gửi báo cáo Đá: còn 0,5, đã hết "không", đã dùng −1,0
Thì lần báo không được lưu, tồn Đá không đổi
  Và hiện thông báo "Số không hợp lệ."
```

### KHO-AC-117 — Số báo không khớp thì hiện chênh, vẫn cho lưu (KHO-FR-034)
```gherkin
Cho trước Đá đầu kỳ 1,0 bao, nhập trong kỳ 3,0 bao
Khi Lan nhập cho Đá: còn 0,5, đã hết "không", đã dùng 3,0
Thì hệ thống tính đã dùng tính 3,5 bao (1,0 + 3,0 − 0,5) và chênh −0,5 bao (3,0 − 3,5)
  Và hiện cảnh báo "Chênh −0,5 so với đầu kỳ + nhập − còn."
  Và nút Gửi báo cáo vẫn dùng được
```

### KHO-AC-118 — Số báo khớp thì không hiện chênh (KHO-FR-034)
```gherkin
Cho trước Đá đầu kỳ 1,0 bao, nhập trong kỳ 3,0 bao
Khi Lan nhập cho Đá: còn 0,5, đã hết "không", đã dùng 3,5
Thì chênh bằng 0
  Và không hiện cảnh báo chênh
```

### KHO-AC-119 — Lần báo đầu tiên lấy đầu kỳ là số còn lúc đặt loại (KHO-FR-034)
```gherkin
Cho trước Đá đặt loại "nhân viên tự kiểm soát" lúc 08/12 10:00 với số còn 2,0 bao, chưa có lần báo nào
  Và không có phiếu nhập Đá sau 08/12 10:00
Khi Lan nhập cho Đá lúc 08/12 20:50: còn 0,5, đã hết "không", đã dùng 1,5
Thì đầu kỳ hiện 2,0 bao, nhập trong kỳ 0,0 bao
  Và đã dùng tính 1,5 bao, chênh 0, không hiện cảnh báo chênh
```

### KHO-AC-120 — Số còn lớn hơn đầu kỳ + nhập thì cảnh báo, vẫn lưu kèm ghi chú (KHO-FR-035)
```gherkin
Cho trước Đá đầu kỳ 1,0 bao, nhập trong kỳ 0,0 bao
  Và Lan đã nhập còn 1,5, đã hết "không", đã dùng 0,0 và hệ thống đang hiện cảnh báo kiểm lại phiếu nhập và số còn (câu chữ: câu hỏi K-B5)
Khi Lan gửi báo cáo kèm ghi chú "quên ghi phiếu nhập 1 bao ngày 07/12"
Thì lần báo được lưu với số còn 1,5 bao và ghi chú "quên ghi phiếu nhập 1 bao ngày 07/12"
  Và hiện thông báo "Đã gửi báo cáo."
```

### KHO-AC-121 — Số còn bằng đúng đầu kỳ + nhập thì không cảnh báo (KHO-FR-035)
```gherkin
Cho trước Đá đầu kỳ 1,0 bao, nhập trong kỳ 0,0 bao
Khi Lan nhập cho Đá: còn 1,0, đã hết "không", đã dùng 0,0
Thì không hiện cảnh báo kiểm lại phiếu nhập và số còn
```

### KHO-AC-122 — Lưu lần báo có chênh ghi dòng dùng và dòng điều chỉnh (KHO-FR-036)
```gherkin
Cho trước Đá đầu kỳ 1,0 bao, nhập trong kỳ 3,0 bao, tồn Đá trước lần báo là 4,0 bao
  Và Lan đã nhập còn 0,5, đã hết "không", đã dùng 3,0 (chênh −0,5)
Khi Lan gửi báo cáo
Thì kho có một dòng dùng Đá 3,0 bao và một dòng điều chỉnh Đá −0,5 bao với lý do "chênh số báo cuối ngày"
  Và tồn Đá sau lần báo là 0,5 bao
  Và lần báo lưu chênh −0,5 bao
  Và hiện thông báo "Đã gửi báo cáo."
```

### KHO-AC-123 — Lưu lần báo chênh 0 chỉ ghi dòng dùng (KHO-FR-036)
```gherkin
Cho trước Đá đầu kỳ 1,0 bao, nhập trong kỳ 3,0 bao
  Và Lan đã nhập còn 0,5, đã hết "không", đã dùng 3,5 (chênh 0)
Khi Lan gửi báo cáo
Thì kho có một dòng dùng Đá 3,5 bao
  Và không có dòng điều chỉnh Đá nào của lần báo này
  Và tồn Đá sau lần báo là 0,5 bao
```

### KHO-AC-124 — Chốt ca khi còn nguyên liệu chưa báo thì hiện nhắc (KHO-FR-039)
```gherkin
Cho trước Lan là người chịu trách nhiệm ca chiều 07/12, không được cấp việc nào
  Và lần báo trước của Đá lúc 06/12 21:00, từ đó chưa báo
  Và không còn đơn chưa thu, không còn món Chờ pha
Khi Lan chốt ca chiều 07/12
Thì hiện nhắc "Còn nguyên liệu chưa báo kể từ lần báo trước. Báo ngay hoặc bỏ qua."
  Và có nút Báo ngay và Bỏ qua
```

### KHO-AC-125 — Nhân viên bỏ qua nhắc vẫn chốt được ca (KHO-FR-039)
```gherkin
Cho trước Lan đang ở bước chốt ca chiều 07/12, hệ thống đang hiện nhắc "Còn nguyên liệu chưa báo kể từ lần báo trước. Báo ngay hoặc bỏ qua."
Khi Lan chọn Bỏ qua
Thì ca chiều 07/12 được chốt
  Và tồn Đá không đổi, Đá vẫn ở trạng thái chưa báo kể từ 06/12 21:00
```

### KHO-AC-126 — Đã báo trong ca thì chốt ca không nhắc (KHO-FR-039)
```gherkin
Cho trước Đá là nguyên liệu tự kiểm soát duy nhất, đã được báo lúc 07/12 20:50 trong ca chiều
Khi Lan chốt ca chiều 07/12 lúc 21:00
Thì không hiện nhắc báo cuối ngày
```

### KHO-AC-127 — Ngày quán nghỉ không tính là thiếu báo (KHO-FR-039)
```gherkin
Cho trước lần báo trước của Đá lúc 05/12 21:00 ghi số còn 1,0 bao
  Và ngày 06/12 quán nghỉ, không mở ca nào
Khi Lan chốt ca sáng 07/12
Thì hiện một lời nhắc "Còn nguyên liệu chưa báo kể từ lần báo trước. Báo ngay hoặc bỏ qua."
  Và không có ghi nhận nào về thiếu báo ngày 06/12
  Và khi mở báo cuối ngày, Đá có đầu kỳ 1,0 bao tính từ 05/12 21:00
```

### KHO-AC-128 — Người có việc 9 thấy số đếm khi chốt ca đang chờ xác nhận (KHO-FR-054)
```gherkin
Cho trước ca chiều 07/12 đã chốt lúc 17:05; Lan đếm sữa tươi 800,0 ml, còn theo hệ thống 840,0 ml, chênh −40,0 ml, lý do "pha dư"
  Và số đếm đó đang chờ xác nhận
Khi quản trị mở đối soát
Thì danh sách chờ xác nhận có dòng sữa tươi: ca chiều 07/12, giờ đếm 17:05, người đếm LAN01, còn theo hệ thống 840,0 ml, số đếm 800,0 ml, chênh −40,0 ml, lý do "pha dư"
```

### KHO-AC-129 — Nguyên liệu có 2 lần đếm chờ thì chỉ hiện lần mới nhất (KHO-FR-054)
```gherkin
Cho trước ly nhựa có 2 số đếm chờ xác nhận: Hoa đếm lúc 07/12 13:55 chênh −2 cái; Lan đếm lúc 07/12 17:05 chênh −3 cái
Khi quản trị mở đối soát
Thì danh sách chờ xác nhận có đúng một dòng ly nhựa: giờ đếm 17:05, người đếm LAN01, chênh −3 cái
```

### KHO-AC-130 — Người không có việc 9 không thấy danh sách chờ xác nhận (KHO-FR-054)
```gherkin
Cho trước Hoa đăng nhập, được cấp việc 8 nhưng không có việc 9
  Và sữa tươi có số đếm chờ xác nhận của ca chiều 07/12
Khi Hoa mở màn đối soát
Thì Hoa không thấy danh sách số đếm chờ xác nhận
  Và không có nút Xác nhận, Xác nhận tất cả
```

### KHO-AC-131 — Không còn số đếm chờ thì báo hết (KHO-FR-054)
```gherkin
Cho trước mọi số đếm khi chốt ca đã được xác nhận
Khi quản trị mở đối soát
Thì danh sách chờ xác nhận trống
  Và hiện thông báo "Không còn số đếm chờ xác nhận."
```

### KHO-AC-132 — Xác nhận số đếm ghi điều chỉnh theo tồn tính tại giờ đếm (KHO-FR-055)
```gherkin
Cho trước số đếm sữa tươi của ca chiều 07/12 lúc 17:05: còn theo hệ thống 840,0 ml, số đếm 800,0 ml, chờ xác nhận
  Và ca tối sau đó đã dùng thêm 30,0 ml sữa tươi, tồn tính lúc 21:00 là 810,0 ml
Khi quản trị xác nhận số đếm sữa tươi lúc 07/12 21:00
Thì có dòng điều chỉnh sữa tươi −40,0 ml (800,0 − 840,0)
  Và tồn tính sữa tươi sau xác nhận là 770,0 ml
  Và hiện thông báo "Đã xác nhận số đếm của Sữa tươi. Đã ghi điều chỉnh tồn."
```

### KHO-AC-133 — Xác nhận chỉ dùng số đếm mới nhất, số đếm cũ hơn thành "không dùng" (KHO-FR-055)
```gherkin
Cho trước ly nhựa có 2 số đếm chờ xác nhận: 13:55 chênh −2 cái; 17:05 chênh −3 cái
Khi quản trị xác nhận số đếm ly nhựa
Thì có đúng một dòng điều chỉnh ly nhựa −3 cái
  Và số đếm lúc 13:55 được đánh dấu "không dùng", vẫn còn lưu
```

### KHO-AC-134 — Số đếm chưa xác nhận thì tồn không đổi (KHO-FR-055)
```gherkin
Cho trước Lan đã nhập số đếm sữa tươi 800,0 ml lúc 17:05, còn theo hệ thống 840,0 ml
Khi Lan chốt ca chiều 07/12
Thì số đếm sữa tươi ở trạng thái "chờ xác nhận"
  Và không có dòng điều chỉnh sữa tươi nào được ghi
  Và tồn tính sữa tươi vẫn là 840,0 ml
```

### KHO-AC-135 — Quản trị thấy chênh đối soát quy ra tiền (KHO-FR-056)
```gherkin
Cho trước số đếm sữa tươi lúc 17:05 chênh −40,0 ml đang chờ xác nhận
  Và lô sữa tươi đang dùng lúc 17:05 là lô của phiếu nhập 05/12: 10 lít, tổng tiền 260.000 đ, đơn giá 26 đ/ml
Khi quản trị mở đối soát
Thì dòng sữa tươi hiện chênh quy ra tiền −1.040 đ
```

### KHO-AC-136 — Nhân viên có việc 9 và việc 14 thấy chênh quy ra tiền (KHO-FR-056)
```gherkin
Cho trước Hoa được cấp việc 9 và việc 14 "xem tiền vốn"
  Và số đếm sữa tươi chênh −40,0 ml, lô đang dùng đơn giá 26 đ/ml
Khi Hoa mở đối soát
Thì dòng sữa tươi hiện chênh −40,0 ml và chênh quy ra tiền −1.040 đ
```

### KHO-AC-137 — Nhân viên có việc 9 không có việc 14 chỉ thấy lượng chênh (KHO-FR-056)
```gherkin
Cho trước Lan được cấp việc 9, không có việc 14
  Và số đếm sữa tươi chênh −40,0 ml, lô đang dùng đơn giá 26 đ/ml
Khi Lan mở đối soát
Thì dòng sữa tươi hiện chênh −40,0 ml
  Và màn không có cột chênh quy ra tiền, không có số tiền nào của sữa tươi
```

### KHO-AC-138 — Quản trị xem lại phiếu nhập cũ (KHO-FR-057)
```gherkin
Cho trước phiếu nhập 06/12 có dòng sữa tươi 12 lít (12.000,0 ml), tổng tiền đã trả 312.000 đ, lô chưa bị trừ lượng nào
Khi quản trị xem phiếu nhập 06/12
Thì dòng sữa tươi hiện mặt hàng "Sữa tươi", số lượng 12, đơn vị mua "lít", tổng tiền đã trả 312.000 đ, hàng của dòng "chưa dùng"
  Và quản trị thấy đơn giá theo đơn vị gốc 26 đ/ml
```

### KHO-AC-139 — Sửa tổng tiền dòng nhập có lô chưa dùng, giá lô tính lại (KHO-FR-057)
```gherkin
Cho trước phiếu nhập 06/12 dòng sữa tươi 12.000,0 ml, tổng tiền 312.000 đ, lô chưa dùng
Khi quản trị ghi dòng điều chỉnh tiền cho dòng đó: tổng tiền mới 300.000 đ, lý do "nhập nhầm"
Thì có dòng điều chỉnh tiền trỏ về dòng nhập 06/12, tổng tiền mới 300.000 đ (chênh −12.000 đ), lý do "nhập nhầm", người QUANTRI, giờ ghi
  Và dòng nhập 06/12 vẫn ghi 312.000 đ
  Và giá lô sữa tươi 06/12 là 25 đ/ml (300.000 ÷ 12.000)
  Và hiện thông báo "Đã ghi dòng điều chỉnh tiền kèm lý do. Dòng cũ giữ nguyên. Giá lô đã tính lại."
```

### KHO-AC-140 — Lô đã dùng thì khoá sửa tổng tiền (KHO-FR-057)
```gherkin
Cho trước phiếu nhập 02/12 dòng sữa đặc tổng tiền 156.000 đ, lô đã bị trừ bởi các dòng dùng của nhiều ly
Khi quản trị chọn sửa tổng tiền dòng sữa đặc của phiếu 02/12
Thì nút Sửa tổng tiền khoá, không mở khung nhập tổng tiền mới
  Và không có dòng điều chỉnh tiền nào được ghi
  Và hiện thông báo "Hàng của dòng này đã được dùng, không sửa được tổng tiền."
```

### KHO-AC-141 — Lô mới bị trừ 20 ml cũng tính là đã dùng (KHO-FR-057)
```gherkin
Cho trước phiếu nhập 07/12 dòng sữa tươi 12.000,0 ml, tổng tiền 312.000 đ
  Và lô đó chỉ bị trừ một dòng hao hụt 20,0 ml lý do "đổ vỡ"
Khi quản trị chọn sửa tổng tiền dòng sữa tươi của phiếu 07/12
Thì hàng của dòng hiện "đã dùng" và nút Sửa tổng tiền khoá
  Và hiện thông báo "Hàng của dòng này đã được dùng, không sửa được tổng tiền."
```

### KHO-AC-142 — Người có việc 8 không có việc 14 xem phiếu cũ không thấy đơn giá (KHO-FR-057)
```gherkin
Cho trước Hoa được cấp việc 8 "nhập hàng", không có việc 14
  Và phiếu nhập 06/12 có dòng sữa tươi 12 lít, tổng tiền 312.000 đ
Khi Hoa xem phiếu nhập 06/12
Thì Hoa thấy mặt hàng, số lượng 12, đơn vị "lít", tổng tiền đã trả 312.000 đ, hàng của dòng "chưa dùng"
  Và màn không hiện đơn giá theo đơn vị gốc, giá vốn, lãi
```

### KHO-AC-143 — Người không có việc 8 không xem được phiếu cũ (KHO-FR-057)
```gherkin
Cho trước Lan đăng nhập, không được cấp việc 8
Khi Lan mở xem phiếu nhập cũ
Thì không có phiếu nào được hiện
  Và hiện thông báo "Bạn không có quyền làm việc này."
```

## 5. Bảng phủ FR → AC — KHO (phần B)

| FR | Ưu tiên | AC đúng | AC sai / biên / ngoại lệ | Đủ? |
|---|---|---|---|---|
| KHO-FR-021 | Must | KHO-AC-080, KHO-AC-084, KHO-AC-085 | KHO-AC-081, KHO-AC-082, KHO-AC-083 | ✅ |
| KHO-FR-022 | Must | KHO-AC-086 | KHO-AC-087, KHO-AC-088, KHO-AC-089 | ✅ |
| KHO-FR-023 | Must | KHO-AC-090, KHO-AC-091 | KHO-AC-092 | ✅ |
| KHO-FR-024 | Must | KHO-AC-093 | KHO-AC-094 | ✅ |
| KHO-FR-027 | Must | KHO-AC-095 | KHO-AC-096, KHO-AC-097 | ✅ |
| KHO-FR-028 | Must | KHO-AC-098 | KHO-AC-099, KHO-AC-100, KHO-AC-101 | ✅ |
| KHO-FR-029 | Must | KHO-AC-102 | KHO-AC-103, KHO-AC-104 | ✅ |
| KHO-FR-030 | Must | KHO-AC-105 | KHO-AC-106 | ✅ |
| KHO-FR-031 | Must | KHO-AC-107 | KHO-AC-108, KHO-AC-109 | ✅ |
| KHO-FR-032 | Must | KHO-AC-110 | KHO-AC-111 | ✅ |
| KHO-FR-033 | Must | KHO-AC-112 | KHO-AC-113, KHO-AC-114, KHO-AC-115, KHO-AC-116 | ✅ |
| KHO-FR-034 | Must | KHO-AC-117 | KHO-AC-118, KHO-AC-119 | ✅ |
| KHO-FR-035 | Must | KHO-AC-120 | KHO-AC-121 | ✅ |
| KHO-FR-036 | Must | KHO-AC-122 | KHO-AC-123 | ✅ |
| KHO-FR-039 | Must | KHO-AC-124 | KHO-AC-125, KHO-AC-126, KHO-AC-127 | ✅ |
| KHO-FR-054 | Must | KHO-AC-128 | KHO-AC-129, KHO-AC-130, KHO-AC-131 | ✅ |
| KHO-FR-055 | Must | KHO-AC-132 | KHO-AC-133, KHO-AC-134 | ✅ |
| KHO-FR-056 | Must | KHO-AC-135, KHO-AC-136 | KHO-AC-137 | ✅ |
| KHO-FR-057 | Must | KHO-AC-138, KHO-AC-139 | KHO-AC-140, KHO-AC-141, KHO-AC-142, KHO-AC-143 | ✅ |

BR được kiểm ở phần này: KHO-BR-002 (đúng 101/106, sai 108, biên 102/103, ngoại lệ 109/110), KHO-BR-015 (ba kiểu 101/105/106, biên 104, mức riêng 126/127, giá trị 119–122),
KHO-BR-011 (âm 111, dương 112, bằng 0 113), KHO-BR-016 (128–130, 117, 132), KHO-BR-017 (133–137, 145–148), KHO-BR-018 (138–144),
KHO-BR-019 (149–155), KHO-BR-001 (111, 143, 160–162), CA-BR-010 (156–158, 163).

## 7. Câu hỏi mở — KHO (phần B)

| # | Câu hỏi | Liên quan tới (AC / FR / BR) | Hỏi ai (SH) | Hạn | Trả lời | Duyệt |
|---|---|---|---|---|---|---|
| K-B1 | Mức cho phép tính ra theo % (ví dụ 5% × 1.225 ml = 61,25 ml) làm tròn thế nào, và so chênh lệch với mức trước hay sau khi làm tròn? Chênh quy ra tiền có phần lẻ (ví dụ −40 ml × 121,875 đ/ml) làm tròn về đồng thế nào? Đề xuất: so trên số chưa làm tròn; hiện mức làm tròn gần nhất 1 chữ số thập phân; tiền làm tròn gần nhất về đồng. AC 101–106, 156 đã chọn dữ liệu không phải làm tròn. | KHO-AC-080 … KHO-AC-085, KHO-AC-135; KHO-BR-015, CA-BR-010 | SH chủ quán | trước DEV-01 | | |
| K-B2 | Nhập giá trị mức có 2 chữ số sau dấu phẩy (ví dụ 2,55): từ chối hay tự làm tròn? Thông báo hiện có "Giá trị phải là số không âm." không nói về số chữ số. Đề xuất: ô nhập không cho gõ chữ số thứ hai sau dấu phẩy. | KHO-AC-098 … KHO-AC-101; KHO-BR-015 | SH chủ quán | trước DEV-01 | | |
| K-B3 | Lần đối soát đầu tiên của một mặt hàng (chưa có lần đối soát trước): khoảng thời gian trong biên bản bắt đầu từ đâu? Đề xuất: từ dòng kho đầu tiên của mặt hàng. | KHO-AC-093; KHO-BR-011, KHO-BR-012 | SH chủ quán | trước DEV-01 | | |
| K-B4 | "Chưa báo kể từ lần báo trước" khi một ngày có 2 ca: Đá đã báo lúc chốt ca sáng 14:00, lúc chốt ca chiều 21:00 có nhắc lại Đá không? AC 147 đang hiểu "đã báo trong ca này thì không nhắc"; chưa có AC cho trường hợp báo ở ca trước cùng ngày. Đề xuất: nhắc khi nguyên liệu chưa được báo kể từ lần chốt ca trước. | KHO-AC-110, KHO-AC-126; KHO-BR-017 | SH chủ quán | trước DEV-01 | | |
| K-B5 | DOC-19 KHO-SCR-005 chưa có câu chữ cảnh báo khi số còn lớn hơn đầu kỳ + nhập, và chưa nói ghi chú có bắt buộc không. Đề xuất: "Số còn lớn hơn đầu kỳ + nhập. Kiểm lại phiếu nhập và số còn, ghi chú rồi gửi."; ghi chú bắt buộc trong trường hợp này. | KHO-AC-120; KHO-BR-018 | SH chủ quán | trước DEV-01 | | |
| K-B6 | Thông báo "Chênh (số) so với đầu kỳ + nhập − còn." hiện số kèm dấu và đơn vị không? AC 138 đang viết "Chênh −0,5 so với …". Đề xuất: kèm dấu và đơn vị mua ("Chênh −0,5 bao so với …"). | KHO-AC-117; KHO-BR-018 | SH chủ quán | trước DEV-01 | | |
| K-B7 | Dòng dùng và dòng điều chỉnh của lần báo cuối ngày lưu theo đơn vị mua (bao) hay quy về đơn vị gốc theo hệ số? KHO-BR-001 ghi dòng điều chỉnh theo đơn vị gốc. Đề xuất: lưu theo đơn vị gốc (bao × hệ số), hiện theo đơn vị mua. AC 143, 144 đang viết theo bao. | KHO-AC-122, KHO-AC-123; KHO-BR-018, KHO-BR-001 | SH chủ quán | trước DEV-01 | | |
| K-B8 | DOC-19 KHO-SCR-004 chưa có trường "đơn vị báo" và "số còn thực tế" khi chọn loại "nhân viên tự kiểm soát", chưa có thông báo khi thiếu số còn, và chưa có dòng thông báo "không có quyền". AC 125, 130 đang dùng "Bạn không có quyền làm việc này." và "Số không hợp lệ." (cùng chữ ở KHO-SCR-001 và DOC-06). Đề xuất: bổ sung vào DOC-19 đúng các chữ này (qua CR nếu đã baseline). | KHO-AC-104, KHO-AC-107, KHO-AC-109; KHO-BR-016 | SH chủ quán | trước DEV-01 | | |
| K-B9 | Người không có việc 9 mở màn đối soát: chỉ ẩn danh sách chờ xác nhận (AC 151) hay hiện thông báo "Bạn không có quyền làm việc này."? KHO-SCR-003 chưa ghi. Đề xuất: ẩn danh sách và nút, không báo. | KHO-AC-130; KHO-BR-019 | SH chủ quán | trước DEV-01 | | |
| K-B10 | Ghi chú: KHO-FR-054 ở DOC-06 0.8 còn ô Duyệt trống (các FR khác của phần này đã `ok`). AC 149–152 viết theo nội dung hiện hành; FR đổi thì AC xem lại. | KHO-AC-128 … KHO-AC-131 | SH chủ quán | trước khi duyệt DOC-07 | | |
