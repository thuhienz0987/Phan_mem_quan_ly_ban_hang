## Danh mục — KHO (A)

Phạm vi phần A: KHO-FR-001 … KHO-FR-008, KHO-FR-010 … KHO-FR-020 (19 FR mức Must, đợt 1). KHO-FR-009 là Could, không thuộc phần này.

| ID | Tên kịch bản | Loại (đúng / sai / biên / ngoại lệ) | Ưu tiên (MoSCoW) | Trace (FR, BR, UC) | Duyệt |
|---|---|---|---|---|---|
| KHO-AC-001 | Ghi dòng nhập hàng thường vào phiếu | đúng | Must | KHO-FR-001, KHO-UC-001 | |
| KHO-AC-002 | Ghi dòng trái cây có đếm trái và cân | đúng | Must | KHO-FR-001, KHO-BR-005, KHO-UC-001 | |
| KHO-AC-003 | Trái cây mua theo kg không đếm: để trống số trái | ngoại lệ | Must | KHO-FR-001, KHO-BR-005, KHO-UC-001 | |
| KHO-AC-004 | Dòng trái cây thiếu tổng khối lượng cân bị từ chối | sai | Must | KHO-FR-001, KHO-BR-005, KHO-UC-001 | |
| KHO-AC-005 | Người không có việc 8 không ghi được phiếu nhập | sai | Must | KHO-FR-001, CA-BR-003, KHO-UC-001 | |
| KHO-AC-006 | Số lượng và tiền dương được nhận | đúng | Must | KHO-FR-002, KHO-BR-004, KHO-UC-001 | |
| KHO-AC-007 | Số lượng bằng 0 bị từ chối | biên | Must | KHO-FR-002, KHO-BR-004, KHO-UC-001 | |
| KHO-AC-008 | Tổng tiền bằng 0đ bị từ chối | biên | Must | KHO-FR-002, KHO-BR-004, KHO-UC-001 | |
| KHO-AC-009 | Số lượng âm bị từ chối | sai | Must | KHO-FR-002, KHO-BR-004, KHO-UC-001 | |
| KHO-AC-010 | Quy đổi túi cà phê ra g | đúng | Must | KHO-FR-003, KHO-BR-004, KHO-UC-001 | |
| KHO-AC-011 | Quy đổi số lượng mua có số lẻ | biên | Must | KHO-FR-003, KHO-BR-004, KHO-UC-001 | |
| KHO-AC-012 | Trái cây: lượng gốc là khối lượng cân, không theo hệ số trái | ngoại lệ | Must | KHO-FR-003, KHO-BR-005, KHO-UC-001 | |
| KHO-AC-013 | Đơn vị mua đã có hệ số được nhận | đúng | Must | KHO-FR-004, KHO-BR-004, KHO-UC-001 | |
| KHO-AC-014 | Đơn vị mua chưa có hệ số bị từ chối | sai | Must | KHO-FR-004, KHO-BR-004, KHO-UC-001 | |
| KHO-AC-015 | Hệ số của mặt hàng khác không dùng chung | sai | Must | KHO-FR-004, KHO-BR-004, KHO-UC-001 | |
| KHO-AC-016 | Quản trị khai hệ số quy đổi mới rồi ghi tiếp dòng | đúng | Must | KHO-FR-005, KHO-BR-004, KHO-UC-001 | |
| KHO-AC-017 | Hệ số bằng 0 bị từ chối | biên | Must | KHO-FR-005, KHO-BR-004, KHO-UC-001 | |
| KHO-AC-018 | Người không có việc 6 không khai được hệ số | sai | Must | KHO-FR-005, CA-BR-003, KHO-UC-001 | |
| KHO-AC-019 | Quản trị thấy lượng quy đổi và đơn giá trước khi xác nhận | đúng | Must | KHO-FR-006, KHO-BR-004, CA-BR-010, KHO-UC-001 | |
| KHO-AC-020 | Người có việc 14 thấy đơn giá theo đơn vị gốc | đúng | Must | KHO-FR-006, CA-BR-010, KHO-UC-001 | |
| KHO-AC-021 | Người có việc 8, không có việc 14: chỉ thấy lượng quy đổi | ngoại lệ | Must | KHO-FR-006, CA-BR-010, KHO-UC-001 | |
| KHO-AC-022 | Xác nhận phiếu: mỗi dòng thành một lô, tồn tăng đúng lượng gốc | đúng | Must | KHO-FR-007, KHO-BR-004, KHO-BR-001, KHO-UC-001 | |
| KHO-AC-023 | Hai dòng cùng mặt hàng trong một phiếu thành hai lô | biên | Must | KHO-FR-007, KHO-BR-004, MENU-BR-004, KHO-UC-001 | |
| KHO-AC-024 | Mất điện khi đang ghi phiếu: không có nửa phiếu | sai | Must | KHO-FR-007, KHO-BR-001, KHO-UC-001 | |
| KHO-AC-025 | Phiếu nhập trả bằng quỹ ca gắn với khoản chi | đúng | Must | KHO-FR-008, KHO-UC-001, TT-UC-001 | |
| KHO-AC-026 | Tiền mua không lấy từ quỹ ca: phiếu không có khoản chi | ngoại lệ | Must | KHO-FR-008, KHO-UC-001 | |
| KHO-AC-027 | Nhập nhầm lượng: sửa bằng dòng điều chỉnh âm | đúng | Must | KHO-FR-010, KHO-BR-001, KHO-UC-001 | |
| KHO-AC-028 | Sửa tổng tiền dòng nhập khi lô chưa dùng, giá lô tính lại | đúng | Must | KHO-FR-010, KHO-BR-001, KHO-UC-001 | |
| KHO-AC-029 | Lô đã pha nhiều ly: khoá sửa tổng tiền | ngoại lệ | Must | KHO-FR-010, KHO-BR-001, KHO-UC-001 | |
| KHO-AC-030 | Lô chỉ có một dòng hao hụt cũng tính là đã dùng | biên | Must | KHO-FR-010, KHO-BR-001, KHO-UC-001 | |
| KHO-AC-031 | Dòng điều chỉnh thiếu lý do không ghi được, kể cả quản trị | sai | Must | KHO-FR-010, KHO-BR-001, CA-BR-005, KHO-UC-001 | |
| KHO-AC-032 | Không ai sửa hay xoá trực tiếp dòng kho đã ghi | sai | Must | KHO-FR-010, KHO-BR-001, CA-BR-003, KHO-UC-001 | |
| KHO-AC-033 | Món xong: ghi dòng dùng từng nguyên liệu × số lượng | đúng | Must | KHO-FR-011, KHO-BR-006, DON-UC-002 | |
| KHO-AC-034 | Tuỳ chọn "ít ngọt" giảm lượng trừ | đúng | Must | KHO-FR-011, KHO-BR-006, MENU-BR-006, DON-UC-002 | |
| KHO-AC-035 | Thay nguyên liệu: trừ nguyên liệu thay, không trừ nguyên liệu gốc | ngoại lệ | Must | KHO-FR-011, KHO-BR-006, DON-BR-008, DON-UC-002 | |
| KHO-AC-036 | Lượng sau gia giảm âm thì lấy 0, không ghi dòng âm | biên | Must | KHO-FR-011, KHO-BR-006, DON-UC-002 | |
| KHO-AC-037 | Dòng tặng 0đ vẫn trừ kho đủ công thức | ngoại lệ | Must | KHO-FR-011, KHO-BR-006, DON-BR-006, DON-UC-002 | |
| KHO-AC-038 | Ly làm lại trừ kho khi đánh dấu xong, gắn đơn gốc | ngoại lệ | Must | KHO-FR-011, KHO-BR-006, DON-BR-007, DON-UC-002 | |
| KHO-AC-039 | Công thức sửa sau lúc bán: trừ theo phiên bản lúc bán | ngoại lệ | Must | KHO-FR-011, KHO-BR-006, MENU-BR-003, DON-UC-002 | |
| KHO-AC-040 | Món huỷ trước khi xong không trừ kho | sai | Must | KHO-FR-011, KHO-BR-006, DON-UC-002 | |
| KHO-AC-041 | Nguyên liệu tự kiểm soát (đá) không có dòng dùng | đúng | Must | KHO-FR-012, KHO-BR-016, DON-UC-002 | |
| KHO-AC-042 | Nguyên liệu có lượng 0 sau gia giảm không có dòng dùng | đúng | Must | KHO-FR-012, KHO-BR-006, DON-UC-002 | |
| KHO-AC-043 | Nguyên liệu bị bỏ không có dòng dùng | ngoại lệ | Must | KHO-FR-012, KHO-BR-006, DON-BR-008, DON-UC-002 | |
| KHO-AC-044 | Nguyên liệu theo định lượng vẫn bị trừ | sai | Must | KHO-FR-012, KHO-BR-016, DON-UC-002 | |
| KHO-AC-045 | Công thức theo trái đổi ra g bằng bình quân lô đang dùng | đúng | Must | KHO-FR-013, KHO-BR-005, DON-UC-002 | |
| KHO-AC-046 | Lô cũ hết: dùng bình quân của lô kế tiếp | biên | Must | KHO-FR-013, KHO-BR-005, MENU-BR-004, DON-UC-002 | |
| KHO-AC-047 | Lô đang dùng không đếm trái: dùng lô gần nhất có đếm | ngoại lệ | Must | KHO-FR-013, KHO-BR-005, DON-UC-002 | |
| KHO-AC-048 | Chưa có lô nào đếm trái: báo quản trị, ghi dòng chờ xem | sai | Must | KHO-FR-013, KHO-BR-005, DON-UC-002 | |
| KHO-AC-049 | Ghi dùng thêm nguyên liệu cho một đơn, có lý do | đúng | Must | KHO-FR-014, KHO-BR-007, KHO-UC-003 | |
| KHO-AC-050 | Ghi món bị bỏ trước khi xong | đúng | Must | KHO-FR-014, KHO-BR-007, KHO-UC-003 | |
| KHO-AC-051 | Số lượng hao hụt bằng 0 bị từ chối | biên | Must | KHO-FR-014, KHO-BR-007, KHO-UC-003 | |
| KHO-AC-052 | Không chọn được nguyên liệu tự kiểm soát | sai | Must | KHO-FR-014, KHO-BR-016, KHO-UC-003 | |
| KHO-AC-053 | Thiếu lý do khi loại đang bật bắt buộc | sai | Must | KHO-FR-014, KHO-BR-007, CA-BR-005, KHO-UC-003 | |
| KHO-AC-054 | Món bị bỏ: tính lượng theo công thức thực và giá trị | đúng | Must | KHO-FR-015, KHO-BR-006, MENU-BR-004, KHO-UC-003 | |
| KHO-AC-055 | Người có việc 14 thấy giá trị hao hụt | đúng | Must | KHO-FR-015, CA-BR-010, KHO-UC-003 | |
| KHO-AC-056 | Người không có việc 14 chỉ thấy lượng | ngoại lệ | Must | KHO-FR-015, CA-BR-010, KHO-UC-003 | |
| KHO-AC-057 | Giá trị tính theo lô cũ nhất còn tồn | biên | Must | KHO-FR-015, MENU-BR-004, KHO-UC-003 | |
| KHO-AC-058 | Ghi dòng trừ kho đủ trường, tồn giảm | đúng | Must | KHO-FR-016, KHO-BR-001, KHO-UC-003 | |
| KHO-AC-059 | Không có đơn liên quan vẫn ghi được | ngoại lệ | Must | KHO-FR-016, KHO-BR-001, KHO-UC-003 | |
| KHO-AC-060 | Dòng trừ kho đã ghi không sửa trực tiếp được | sai | Must | KHO-FR-016, KHO-BR-001, KHO-UC-003 | |
| KHO-AC-061 | Dòng dùng ngoài công thức vào danh sách riêng | đúng | Must | KHO-FR-017, KHO-BR-008, KHO-UC-003 | |
| KHO-AC-062 | Dòng tặng 0đ vào danh sách riêng | đúng | Must | KHO-FR-017, KHO-BR-008, DON-BR-006, KHO-UC-003 | |
| KHO-AC-063 | Bản ghi làm lại vào danh sách riêng | đúng | Must | KHO-FR-017, KHO-BR-008, DON-BR-007, KHO-UC-003 | |
| KHO-AC-064 | Nhiều dòng trong ngày vẫn không chặn việc ghi | ngoại lệ | Must | KHO-FR-017, KHO-BR-008, KHO-UC-003 | |
| KHO-AC-065 | Dòng dùng theo công thức của ly bán thường không vào danh sách | sai | Must | KHO-FR-017, KHO-BR-008, KHO-UC-003 | |
| KHO-AC-066 | Không còn món Chờ pha: bắt đầu đối soát được | đúng | Must | KHO-FR-018, KHO-BR-011, KHO-UC-004 | |
| KHO-AC-067 | Còn món Chờ pha: từ chối bắt đầu đối soát | sai | Must | KHO-FR-018, KHO-BR-011, KHO-UC-004 | |
| KHO-AC-068 | Chỉ còn một ly làm lại chờ pha cũng bị từ chối | ngoại lệ | Must | KHO-FR-018, KHO-BR-011, KHO-UC-004 | |
| KHO-AC-069 | Món Chờ pha cuối cùng vừa huỷ: bắt đầu được | biên | Must | KHO-FR-018, KHO-BR-011, KHO-UC-004 | |
| KHO-AC-070 | Danh sách đếm theo mặt hàng và tần suất đã cấu hình | đúng | Must | KHO-FR-019, KHO-BR-012, KHO-UC-004 | |
| KHO-AC-071 | Thêm mặt hàng ngoài danh sách | ngoại lệ | Must | KHO-FR-019, KHO-BR-012, KHO-UC-004 | |
| KHO-AC-072 | Đếm toàn bộ: không gồm nguyên liệu tự kiểm soát | ngoại lệ | Must | KHO-FR-019, KHO-BR-016, KHO-UC-004 | |
| KHO-AC-073 | Không thêm được nguyên liệu tự kiểm soát vào danh sách đếm | sai | Must | KHO-FR-019, KHO-BR-016, KHO-UC-004 | |
| KHO-AC-074 | Số đếm theo đơn vị gốc: tính chênh lệch thiếu | đúng | Must | KHO-FR-020, KHO-BR-011, KHO-UC-004 | |
| KHO-AC-075 | Số đếm theo đơn vị mua có số lẻ: quy đổi rồi tính chênh | đúng | Must | KHO-FR-020, KHO-BR-011, KHO-BR-004, KHO-UC-004 | |
| KHO-AC-076 | Số đếm có 2 chữ số thập phân bị từ chối | biên | Must | KHO-FR-020, KHO-BR-011, KHO-UC-004 | |
| KHO-AC-077 | Tồn tính 0, đếm được 12,5 g: chênh dương | biên | Must | KHO-FR-020, KHO-BR-011, KHO-UC-004 | |
| KHO-AC-078 | Số đếm âm bị từ chối | sai | Must | KHO-FR-020, KHO-BR-011, KHO-UC-004 | |
| KHO-AC-079 | Chênh tính theo tồn tính tại giờ đếm, không theo giờ xác nhận | ngoại lệ | Must | KHO-FR-020, KHO-BR-011, KHO-UC-004 | |

## Kịch bản — KHO (A)

Dữ liệu giả dùng chung (chỉ để đọc kịch bản; mỗi kịch bản vẫn ghi lại số cần dùng):
- Người: **Quản trị** (vai trò Quản trị); **An** (nhân viên, có việc 8 "nhập hàng" và việc 9 "đối soát", không có việc 6, không có việc 14); **Bình** (nhân viên, có việc 8 và việc 14 "xem tiền vốn"); **Cường** (nhân viên, không có việc 6, 8, 9, 14).
- Nguyên liệu và hệ số quy đổi: cà phê hạt (g; 1 túi = 500 g); sữa tươi (ml; 1 lít = 1.000 ml); sữa đặc (g; 1 hộp = 1.000 g; 1 thùng = 12.000 g); đường (g; 1 kg = 1.000 g); cam, chanh dây (nhóm trái cây, g; 1 kg = 1.000 g); trà đen (g; 1 gói = 500 g); syrup đào (ml; 1 chai = 750 ml); ly nhựa mang đi (cái; 1 cây = 50 cái); ống hút (cái; 1 bịch = 100 cái); đá viên (loại "nhân viên tự kiểm soát"; 1 bao). Mọi nguyên liệu khác là loại "theo định lượng".
- Công thức (phiên bản đang dùng): cà phê sữa mang đi = 20 g cà phê hạt, 30 g sữa đặc, 1 ly nhựa, 1 ống hút; tuỳ chọn "ít ngọt" −10 g sữa đặc. Cà phê đá = 20 g cà phê hạt, 150 g đá viên. Cà phê đen = 20 g cà phê hạt, 10 g đường; tuỳ chọn "không đường" −10 g đường. Trà đào mang đi = 8 g trà đen, 30 ml syrup đào, 1 ly nhựa; tuỳ chọn "ít ngọt" −10 ml syrup đào. Bạc xỉu = 10 g cà phê hạt, 40 g sữa đặc, 50 ml sữa tươi. Nước cam = 2 trái cam. Chanh dây đá = 3 trái chanh dây. Latte = 18 g cà phê hạt, 100 ml sữa tươi.
- Ngày bán: 08/12/2026, ca sáng Đang mở.

### KHO-AC-001 — Ghi dòng nhập hàng thường vào phiếu (KHO-FR-001)
```gherkin
Cho trước Quản trị đang ghi phiếu nhập ngày 08/12/2026, nơi mua "Đại lý cà phê Mang Yang", phiếu chưa có dòng nào
  Và cà phê hạt có đơn vị mua "túi"
Khi Quản trị thêm dòng: cà phê hạt, 2 túi, tổng tiền 360.000đ
Thì phiếu đang ghi có 1 dòng: cà phê hạt, số lượng 2, đơn vị mua túi, tổng tiền 360.000đ
  Và phiếu giữ ngày 08/12/2026 và nơi mua "Đại lý cà phê Mang Yang"
  Và hiện "Đã thêm dòng. Bấm Xác nhận phiếu để ghi."
```

### KHO-AC-002 — Ghi dòng trái cây có đếm trái và cân (KHO-FR-001, KHO-BR-005)
```gherkin
Cho trước Quản trị đang ghi phiếu nhập ngày 08/12/2026, nơi mua "Chợ Mang Yang"
  Và cam thuộc nhóm trái cây, đơn vị gốc g
Khi Quản trị thêm dòng: cam, số trái 20, tổng khối lượng cân 3,6 kg, tổng tiền 90.000đ
Thì phiếu đang ghi có dòng cam với số trái 20, tổng khối lượng 3,6 kg, tổng tiền 90.000đ
  Và hiện "Đã thêm dòng. Bấm Xác nhận phiếu để ghi."
```

### KHO-AC-003 — Trái cây mua theo kg không đếm: để trống số trái (KHO-FR-001, KHO-BR-005)
```gherkin
Cho trước Quản trị đang ghi phiếu nhập ngày 08/12/2026, nơi mua "Chợ Mang Yang"
  Và chanh dây thuộc nhóm trái cây
Khi Quản trị thêm dòng: chanh dây, để trống số trái, tổng khối lượng cân 2 kg, tổng tiền 70.000đ
Thì phiếu đang ghi có dòng chanh dây với số trái trống, tổng khối lượng 2 kg, tổng tiền 70.000đ
  Và không có thông báo lỗi
  Và hiện "Đã thêm dòng. Bấm Xác nhận phiếu để ghi."
```

### KHO-AC-004 — Dòng trái cây thiếu tổng khối lượng cân bị từ chối (KHO-FR-001, KHO-BR-005)
```gherkin
Cho trước Quản trị đang ghi phiếu nhập ngày 08/12/2026, phiếu chưa có dòng nào
Khi Quản trị thêm dòng: cam, số trái 20, để trống tổng khối lượng cân, tổng tiền 90.000đ
Thì dòng cam không được thêm vào phiếu, phiếu vẫn 0 dòng
  Và ô tổng khối lượng của dòng cam được đánh dấu bắt buộc
  Và hiện thông báo lỗi (chữ: TBD — câu hỏi mở KHO-A-1)
```

### KHO-AC-005 — Người không có việc 8 không ghi được phiếu nhập (KHO-FR-001, CA-BR-003)
```gherkin
Cho trước Cường đang đăng nhập, không có việc 8 "nhập hàng"
Khi Cường chọn ghi phiếu nhập
Thì không có phiếu nhập mới nào được mở
  Và hiện "Bạn không có quyền làm việc này."
```

### KHO-AC-006 — Số lượng và tiền dương được nhận (KHO-FR-002, KHO-BR-004)
```gherkin
Cho trước An đang ghi phiếu nhập ngày 08/12/2026
Khi An thêm dòng: sữa tươi, 3 lít, tổng tiền 105.000đ
Thì dòng sữa tươi được thêm vào phiếu với số lượng 3 lít, tổng tiền 105.000đ
  Và không có thông báo "Số lượng và tiền phải lớn hơn 0."
```

### KHO-AC-007 — Số lượng bằng 0 bị từ chối (KHO-FR-002, KHO-BR-004)
```gherkin
Cho trước An đang ghi phiếu nhập ngày 08/12/2026, phiếu chưa có dòng nào
Khi An thêm dòng: sữa tươi, 0 lít, tổng tiền 105.000đ
Thì dòng sữa tươi không được thêm, phiếu vẫn 0 dòng
  Và dòng sai được đánh dấu
  Và hiện "Số lượng và tiền phải lớn hơn 0."
```

### KHO-AC-008 — Tổng tiền bằng 0đ bị từ chối (KHO-FR-002, KHO-BR-004)
```gherkin
Cho trước An đang ghi phiếu nhập ngày 08/12/2026, phiếu chưa có dòng nào
Khi An thêm dòng: ống hút, 1 bịch, tổng tiền 0đ
Thì dòng ống hút không được thêm, phiếu vẫn 0 dòng
  Và hiện "Số lượng và tiền phải lớn hơn 0."
```

### KHO-AC-009 — Số lượng âm bị từ chối (KHO-FR-002, KHO-BR-004)
```gherkin
Cho trước An đang ghi phiếu nhập ngày 08/12/2026, phiếu chưa có dòng nào
Khi An thêm dòng: cà phê hạt, −2 túi, tổng tiền 360.000đ
Thì dòng cà phê hạt không được thêm, phiếu vẫn 0 dòng
  Và hiện "Số lượng và tiền phải lớn hơn 0."
```

### KHO-AC-010 — Quy đổi túi cà phê ra g (KHO-FR-003, KHO-BR-004)
```gherkin
Cho trước cà phê hạt có hệ số "1 túi = 500 g"
  Và Quản trị đang ghi phiếu nhập ngày 08/12/2026
Khi Quản trị thêm dòng: cà phê hạt, 2 túi, tổng tiền 360.000đ
Thì lượng gốc của dòng là 1.000 g (2 × 500 g)
  Và dòng ghi hệ số đã dùng 500 g/túi
```

### KHO-AC-011 — Quy đổi số lượng mua có số lẻ (KHO-FR-003, KHO-BR-004)
```gherkin
Cho trước đường có hệ số "1 kg = 1.000 g"
  Và Quản trị đang ghi phiếu nhập ngày 08/12/2026
Khi Quản trị thêm dòng: đường, 1,5 kg, tổng tiền 33.000đ
Thì lượng gốc của dòng là 1.500 g (1,5 × 1.000 g)
```

### KHO-AC-012 — Trái cây: lượng gốc là khối lượng cân, không theo hệ số trái (KHO-FR-003, KHO-BR-005)
```gherkin
Cho trước cam thuộc nhóm trái cây và có khai thêm đơn vị mua "trái = 200 g"
  Và Quản trị đang ghi phiếu nhập ngày 08/12/2026
Khi Quản trị thêm dòng: cam, số trái 20, tổng khối lượng cân 3,6 kg, tổng tiền 90.000đ
Thì lượng gốc của dòng là 3.600 g (bằng khối lượng cân)
  Và lượng gốc không phải 4.000 g (20 × 200 g)
  Và bình quân 1 trái của lô là 180 g (3.600 g ÷ 20)
```

### KHO-AC-013 — Đơn vị mua đã có hệ số được nhận (KHO-FR-004, KHO-BR-004)
```gherkin
Cho trước sữa tươi có hệ số "1 lít = 1.000 ml"
  Và An đang ghi phiếu nhập ngày 08/12/2026
Khi An thêm dòng: sữa tươi, 3 lít, tổng tiền 105.000đ
Thì dòng được thêm với lượng gốc 3.000 ml
  Và không có thông báo "Chưa khai quy đổi cho đơn vị này."
```

### KHO-AC-014 — Đơn vị mua chưa có hệ số bị từ chối (KHO-FR-004, KHO-BR-004)
```gherkin
Cho trước sữa tươi chỉ có hệ số cho đơn vị "lít", chưa có hệ số cho đơn vị "thùng"
  Và An đang ghi phiếu nhập ngày 08/12/2026, phiếu chưa có dòng nào
Khi An thêm dòng: sữa tươi, 1 thùng, tổng tiền 380.000đ
Thì dòng sữa tươi không được thêm, phiếu vẫn 0 dòng
  Và tồn tính sữa tươi không đổi
  Và hiện "Chưa khai quy đổi cho đơn vị này."
```

### KHO-AC-015 — Hệ số của mặt hàng khác không dùng chung (KHO-FR-004, KHO-BR-004)
```gherkin
Cho trước sữa đặc có hệ số "1 thùng = 12.000 g"
  Và sữa tươi chưa có hệ số cho đơn vị "thùng"
  Và An đang ghi phiếu nhập ngày 08/12/2026, phiếu chưa có dòng nào
Khi An thêm dòng: sữa tươi, 1 thùng, tổng tiền 380.000đ
Thì dòng sữa tươi không được thêm, hệ số 12.000 của sữa đặc không được dùng
  Và hiện "Chưa khai quy đổi cho đơn vị này."
```

### KHO-AC-016 — Quản trị khai hệ số quy đổi mới rồi ghi tiếp dòng (KHO-FR-005, KHO-BR-004)
```gherkin
Cho trước Quản trị đang ghi phiếu nhập ngày 08/12/2026 và dòng "sữa tươi, 1 thùng, 380.000đ" vừa bị từ chối vì chưa có hệ số
Khi Quản trị khai hệ số cho sữa tươi: "1 thùng = 12.000 ml"
Thì bảng quy đổi của sữa tươi có thêm "thùng = 12.000 ml", hệ số "lít = 1.000 ml" giữ nguyên
  Và dòng sữa tươi 1 thùng được quy đổi thành 12.000 ml trên phiếu đang ghi
  Và thông báo khai xong (chữ: TBD — câu hỏi mở KHO-A-5)
```

### KHO-AC-017 — Hệ số bằng 0 bị từ chối (KHO-FR-005, KHO-BR-004)
```gherkin
Cho trước sữa tươi chưa có hệ số cho đơn vị "thùng"
Khi Quản trị khai hệ số cho sữa tươi: "1 thùng = 0 ml"
Thì bảng quy đổi của sữa tươi không có đơn vị "thùng"
  Và hiện "Số không hợp lệ." (chữ lấy từ DOC-06; DOC-19 KHO-SCR-001 chưa có — câu hỏi mở KHO-A-4)
```

### KHO-AC-018 — Người không có việc 6 không khai được hệ số (KHO-FR-005, CA-BR-003)
```gherkin
Cho trước An có việc 8 "nhập hàng", không có việc 6 "khai báo hệ số quy đổi"
  Và dòng "sữa tươi, 1 thùng, 380.000đ" của An vừa bị từ chối vì chưa có hệ số
Khi An khai hệ số cho sữa tươi: "1 thùng = 12.000 ml"
Thì bảng quy đổi của sữa tươi không có đơn vị "thùng"
  Và dòng sữa tươi 1 thùng vẫn không được thêm vào phiếu
  Và hiện "Bạn không có quyền làm việc này."
```

### KHO-AC-019 — Quản trị thấy lượng quy đổi và đơn giá trước khi xác nhận (KHO-FR-006, CA-BR-010)
```gherkin
Cho trước Quản trị đang ghi phiếu nhập ngày 08/12/2026 có dòng "cà phê hạt, 2 túi, 360.000đ" và dòng "sữa tươi, 3 lít, 105.000đ"
  Và phiếu chưa được xác nhận
Khi Quản trị xem lại phiếu trước khi xác nhận
Thì dòng cà phê hạt hiện quy đổi 1.000 g và đơn giá theo đơn vị gốc 360 đ/g
  Và dòng sữa tươi hiện quy đổi 3.000 ml và đơn giá theo đơn vị gốc 35 đ/ml
  Và chưa có lô nào được ghi, tồn tính chưa đổi
```

### KHO-AC-020 — Người có việc 14 thấy đơn giá theo đơn vị gốc (KHO-FR-006, CA-BR-010)
```gherkin
Cho trước Bình có việc 8 và việc 14 đang ghi phiếu nhập có dòng "cà phê hạt, 2 túi, 360.000đ"
Khi Bình xem lại phiếu trước khi xác nhận
Thì dòng cà phê hạt hiện quy đổi 1.000 g
  Và cột "Đơn giá theo đơn vị gốc" hiện 360 đ/g
```

### KHO-AC-021 — Người có việc 8, không có việc 14: chỉ thấy lượng quy đổi (KHO-FR-006, CA-BR-010)
```gherkin
Cho trước An có việc 8, không có việc 14, đang ghi phiếu nhập có dòng "cà phê hạt, 2 túi, 360.000đ"
Khi An xem lại phiếu trước khi xác nhận
Thì dòng cà phê hạt hiện quy đổi 1.000 g và tổng tiền đã trả 360.000đ An vừa nhập
  Và không có cột, ô hay dòng nào hiện 360 đ/g hoặc 180.000đ/túi
```

### KHO-AC-022 — Xác nhận phiếu: mỗi dòng thành một lô, tồn tăng đúng lượng gốc (KHO-FR-007, KHO-BR-004)
```gherkin
Cho trước tồn tính cà phê hạt 250 g, tồn tính sữa tươi 400 ml
  Và An đang ghi phiếu nhập PN-0812-01 ngày 08/12/2026 có dòng "cà phê hạt, 2 túi, 360.000đ" và dòng "sữa tươi, 3 lít, 105.000đ"
Khi An xác nhận phiếu lúc 08:40
Thì có 2 lô mới: lô cà phê hạt (2 túi, hệ số 500 g/túi, lượng gốc 1.000 g, giá nhập 360.000đ, người An, giờ 08:40) và lô sữa tươi (3 lít, hệ số 1.000 ml/lít, lượng gốc 3.000 ml, giá nhập 105.000đ, người An, giờ 08:40)
  Và tồn tính cà phê hạt là 1.250 g, tồn tính sữa tươi là 3.400 ml
  Và hiện "Đã ghi phiếu nhập."
```

### KHO-AC-023 — Hai dòng cùng mặt hàng trong một phiếu thành hai lô (KHO-FR-007, KHO-BR-004)
```gherkin
Cho trước tồn tính cà phê hạt 250 g
  Và Quản trị đang ghi phiếu nhập PN-0812-02 có dòng "cà phê hạt, 2 túi, 360.000đ" và dòng "cà phê hạt, 1 túi, 190.000đ"
Khi Quản trị xác nhận phiếu
Thì có 2 lô cà phê hạt riêng: lô 1.000 g giá nhập 360.000đ và lô 500 g giá nhập 190.000đ
  Và hai lô không bị gộp thành một lô 1.500 g
  Và tồn tính cà phê hạt là 1.750 g
```

### KHO-AC-024 — Mất điện khi đang ghi phiếu: không có nửa phiếu (KHO-FR-007, KHO-BR-001)
```gherkin
Cho trước tồn tính cà phê hạt 250 g
  Và An vừa xác nhận phiếu PN-0812-03 có 3 dòng: cà phê hạt 2 túi, sữa tươi 3 lít, đường 1 kg
Khi máy quầy mất điện trong lúc hệ thống đang ghi phiếu PN-0812-03
Thì sau khi mở lại máy, phiếu PN-0812-03 hoặc có đủ 3 lô, hoặc không có lô nào
  Và không có phiếu nào chỉ có 1 hoặc 2 trong 3 dòng
  Và tồn tính cà phê hạt chỉ là 250 g (phiếu chưa ghi) hoặc 1.250 g (phiếu đã ghi đủ)
```

### KHO-AC-025 — Phiếu nhập trả bằng quỹ ca gắn với khoản chi (KHO-FR-008)
```gherkin
Cho trước ca sáng 08/12/2026 Đang mở có khoản chi C-0812-01 "mua nguyên liệu" 105.000đ lấy từ quỹ ca
  Và hệ thống đang gợi ý ghi phiếu nhập cho khoản chi C-0812-01
Khi An ghi và xác nhận phiếu nhập PN-0812-04 "sữa tươi, 3 lít, 105.000đ" theo gợi ý đó
Thì phiếu PN-0812-04 có khoản chi đi kèm C-0812-01
  Và khoản chi C-0812-01 trỏ về phiếu PN-0812-04
  Và quỹ ca chỉ bị trừ 105.000đ một lần (khoản chi C-0812-01), không có khoản chi thứ hai
```

### KHO-AC-026 — Tiền mua không lấy từ quỹ ca: phiếu không có khoản chi (KHO-FR-008)
```gherkin
Cho trước ca sáng 08/12/2026 Đang mở, tiền mặt dự kiến trong quỹ 1.500.000đ
  Và chủ quán trả tiền mua bằng chuyển khoản riêng, không lấy từ quỹ ca
Khi Quản trị xác nhận phiếu nhập PN-0812-05 "cà phê hạt, 2 túi, 360.000đ" không chọn lấy tiền từ quỹ ca
Thì phiếu PN-0812-05 không có khoản chi đi kèm
  Và ca sáng không có khoản chi mới
  Và tiền mặt dự kiến trong quỹ vẫn 1.500.000đ
```

### KHO-AC-027 — Nhập nhầm lượng: sửa bằng dòng điều chỉnh âm (KHO-FR-010, KHO-BR-001)
```gherkin
Cho trước dòng nhập cam của phiếu PN-0806-01 ghi 5 kg (lượng gốc 5.000 g) trong khi thực nhận 3 kg
  Và tồn tính cam là 5.000 g
Khi Quản trị ghi dòng điều chỉnh cho dòng nhập đó: giảm 2.000 g, lý do "nhập nhầm"
Thì có dòng điều chỉnh mới: dòng gốc PN-0806-01 / cam, lượng chênh −2.000 g, lý do "nhập nhầm", người Quản trị, giờ ghi
  Và dòng nhập gốc vẫn ghi 5 kg, 5.000 g
  Và tồn tính cam là 3.000 g
```

### KHO-AC-028 — Sửa tổng tiền dòng nhập khi lô chưa dùng, giá lô tính lại (KHO-FR-010, KHO-BR-001)
```gherkin
Cho trước dòng nhập sữa đặc của phiếu PN-0806-02: 6 hộp, lượng gốc 6.000 g, tổng tiền đã trả 312.000đ (giá lô 52 đ/g)
  Và lô này chưa có dòng dùng, hao hụt, huỷ hay điều chỉnh nào trừ vào
  Và An có việc 8, không có việc 14
Khi An sửa tổng tiền đã trả của dòng đó thành 300.000đ, lý do "nhập nhầm giá"
Thì có dòng điều chỉnh tiền mới trỏ về dòng nhập sữa đặc PN-0806-02: tiền chênh −12.000đ, lý do "nhập nhầm giá", người An, giờ ghi
  Và dòng nhập gốc vẫn ghi 312.000đ
  Và giá lô sữa đặc PN-0806-02 tính lại là 50 đ/g (300.000đ ÷ 6.000 g)
  Và hiện "Đã ghi dòng điều chỉnh tiền kèm lý do. Dòng cũ giữ nguyên. Giá lô đã tính lại."
  Và An không thấy 52 đ/g hay 50 đ/g
```

### KHO-AC-029 — Lô đã pha nhiều ly: khoá sửa tổng tiền (KHO-FR-010, KHO-BR-001)
```gherkin
Cho trước dòng nhập sữa đặc của phiếu PN-0802-01: 3 hộp, tổng tiền đã trả 156.000đ
  Và lô này đã có 25 dòng dùng của các ly cà phê sữa bán ngày 02/12 và 03/12
Khi An mở sửa tổng tiền của dòng nhập đó
Thì nút sửa tổng tiền của dòng bị khoá
  Và không có dòng điều chỉnh tiền nào được ghi, tổng tiền vẫn 156.000đ, giá lô không đổi
  Và hiện "Hàng của dòng này đã được dùng, không sửa được tổng tiền."
```

### KHO-AC-030 — Lô chỉ có một dòng hao hụt cũng tính là đã dùng (KHO-FR-010, KHO-BR-001)
```gherkin
Cho trước dòng nhập sữa đặc của phiếu PN-0807-01: 2 hộp, tổng tiền đã trả 104.000đ
  Và lô này không có dòng dùng theo công thức nào, chỉ có 1 dòng hao hụt 20 g lý do "đổ vỡ"
Khi An mở sửa tổng tiền của dòng nhập đó
Thì nút sửa tổng tiền của dòng bị khoá
  Và hiện "Hàng của dòng này đã được dùng, không sửa được tổng tiền."
```

### KHO-AC-031 — Dòng điều chỉnh thiếu lý do không ghi được, kể cả quản trị (KHO-FR-010, KHO-BR-001)
```gherkin
Cho trước dòng nhập cam của phiếu PN-0806-01 ghi 5.000 g, tồn tính cam 5.000 g
  Và Quản trị đã tắt bắt buộc lý do ở các loại thao tác cho phép tắt
Khi Quản trị ghi dòng điều chỉnh giảm 2.000 g cho dòng nhập đó mà không chọn lý do
Thì nút ghi dòng điều chỉnh còn mờ, không có dòng điều chỉnh nào được ghi
  Và tồn tính cam vẫn 5.000 g
```

### KHO-AC-032 — Không ai sửa hay xoá trực tiếp dòng kho đã ghi (KHO-FR-010, KHO-BR-001)
```gherkin
Cho trước dòng nhập cà phê hạt của phiếu PN-0812-01 đã ghi: 2 túi, 1.000 g, 360.000đ
  Và Quản trị đang đăng nhập với vai trò Quản trị
Khi Quản trị tìm cách sửa số lượng dòng đó từ 2 túi thành 3 túi hoặc xoá dòng đó
Thì không có thao tác sửa hay xoá nào cho dòng kho đã ghi, chỉ có thao tác ghi dòng điều chỉnh
  Và dòng nhập vẫn ghi 2 túi, 1.000 g, 360.000đ
```

### KHO-AC-033 — Món xong: ghi dòng dùng từng nguyên liệu × số lượng (KHO-FR-011, KHO-BR-006)
```gherkin
Cho trước đơn D-0012 có dòng "cà phê sữa mang đi × 2", không có tuỳ chọn, ở trạng thái Chờ pha
  Và tồn tính cà phê hạt 1.250 g, sữa đặc 6.000 g, ly nhựa 200 cái, ống hút 300 cái
Khi An đánh dấu dòng cà phê sữa của D-0012 đã xong lúc 09:15
Thì có 4 dòng dùng gắn D-0012, người An, giờ 09:15: cà phê hạt 40 g, sữa đặc 60 g, ly nhựa 2 cái, ống hút 2 cái
  Và tồn tính cà phê hạt 1.210 g, sữa đặc 5.940 g, ly nhựa 198 cái, ống hút 298 cái
```

### KHO-AC-034 — Tuỳ chọn "ít ngọt" giảm lượng trừ (KHO-FR-011, KHO-BR-006)
```gherkin
Cho trước đơn D-0013 có dòng "cà phê sữa mang đi × 2" chọn tuỳ chọn "ít ngọt" (−10 g sữa đặc mỗi ly)
  Và tồn tính sữa đặc 6.000 g
Khi An đánh dấu dòng đó đã xong
Thì dòng dùng sữa đặc gắn D-0013 là 40 g ((30 g − 10 g) × 2)
  Và tồn tính sữa đặc là 5.960 g
  Và dòng dùng cà phê hạt vẫn là 40 g
```

### KHO-AC-035 — Thay nguyên liệu: trừ nguyên liệu thay, không trừ nguyên liệu gốc (KHO-FR-011, KHO-BR-006)
```gherkin
Cho trước sữa đặc đã hết, khách đơn D-0014 đồng ý thay 30 g sữa đặc bằng 25 ml sữa tươi, đã ghi trên dòng "cà phê sữa mang đi × 1"
  Và tồn tính sữa tươi 3.400 ml, sữa đặc 0 g
Khi An đánh dấu dòng đó đã xong
Thì có dòng dùng sữa tươi 25 ml gắn D-0014
  Và không có dòng dùng sữa đặc nào gắn D-0014
  Và tồn tính sữa tươi 3.375 ml, sữa đặc vẫn 0 g
```

### KHO-AC-036 — Lượng sau gia giảm âm thì lấy 0, không ghi dòng âm (KHO-FR-011, KHO-BR-006)
```gherkin
Cho trước món cà phê sữa có tuỳ chọn "không ngọt" được khai là −40 g sữa đặc (công thức chỉ có 30 g)
  Và đơn D-0016 có dòng "cà phê sữa mang đi × 1" chọn "không ngọt"
  Và tồn tính sữa đặc 6.000 g
Khi An đánh dấu dòng đó đã xong
Thì lượng sữa đặc tính cho dòng là 0 g, không phải −10 g
  Và không có dòng dùng sữa đặc nào với lượng âm gắn D-0016
  Và tồn tính sữa đặc vẫn 6.000 g, không tăng
```

### KHO-AC-037 — Dòng tặng 0đ vẫn trừ kho đủ công thức (KHO-FR-011, KHO-BR-006)
```gherkin
Cho trước đơn D-0015 có dòng tặng "bạc xỉu × 1" giá 0đ
  Và tồn tính cà phê hạt 1.210 g, sữa đặc 5.940 g, sữa tươi 3.400 ml
Khi Bình đánh dấu dòng bạc xỉu tặng đã xong
Thì có dòng dùng gắn D-0015: cà phê hạt 10 g, sữa đặc 40 g, sữa tươi 50 ml
  Và tồn tính cà phê hạt 1.200 g, sữa đặc 5.900 g, sữa tươi 3.350 ml
```

### KHO-AC-038 — Ly làm lại trừ kho khi đánh dấu xong, gắn đơn gốc (KHO-FR-011, KHO-BR-006)
```gherkin
Cho trước đơn D-0020 có dòng "trà đào mang đi × 1" đã xong và đã trừ kho
  Và có bản ghi làm lại cho dòng trà đào của D-0020, lý do "khách làm đổ", ly mới đang chờ pha
  Và tồn tính trà đen 500 g, syrup đào 750 ml, ly nhựa 198 cái
Khi An đánh dấu ly làm lại đã xong
Thì có dòng dùng gắn D-0020: trà đen 8 g, syrup đào 30 ml, ly nhựa 1 cái
  Và tồn tính trà đen 492 g, syrup đào 720 ml, ly nhựa 197 cái
  Và dòng dùng của ly trà đào ban đầu không bị ghi lại lần nữa
```

### KHO-AC-039 — Công thức sửa sau lúc bán: trừ theo phiên bản lúc bán (KHO-FR-011, MENU-BR-003)
```gherkin
Cho trước đơn D-0017 có dòng "cà phê sữa mang đi × 1" được bán lúc 09:00 khi công thức ghi 20 g cà phê hạt
  Và lúc 09:05 Quản trị lưu phiên bản công thức mới: 22 g cà phê hạt
Khi An đánh dấu dòng của D-0017 đã xong lúc 09:10
Thì dòng dùng cà phê hạt gắn D-0017 là 20 g, không phải 22 g
```

### KHO-AC-040 — Món huỷ trước khi xong không trừ kho (KHO-FR-011, KHO-BR-006)
```gherkin
Cho trước đơn D-0018 có dòng "cà phê sữa mang đi × 1" ở trạng thái Chờ pha
  Và tồn tính cà phê hạt 1.200 g, sữa đặc 5.900 g
Khi An huỷ dòng đó với lý do "khách đổi ý" trước khi pha
Thì không có dòng dùng nào gắn D-0018
  Và tồn tính cà phê hạt vẫn 1.200 g, sữa đặc vẫn 5.900 g
```

### KHO-AC-041 — Nguyên liệu tự kiểm soát (đá) không có dòng dùng (KHO-FR-012, KHO-BR-016)
```gherkin
Cho trước đá viên là loại "nhân viên tự kiểm soát"
  Và đơn D-0021 có dòng "cà phê đá × 1" (20 g cà phê hạt, 150 g đá viên)
Khi An đánh dấu dòng đó đã xong
Thì có dòng dùng cà phê hạt 20 g gắn D-0021
  Và không có dòng dùng đá viên nào gắn D-0021
```

### KHO-AC-042 — Nguyên liệu có lượng 0 sau gia giảm không có dòng dùng (KHO-FR-012, KHO-BR-006)
```gherkin
Cho trước đơn D-0022 có dòng "cà phê đen × 1" chọn "không đường" (10 g − 10 g = 0 g đường)
  Và tồn tính đường 1.500 g
Khi An đánh dấu dòng đó đã xong
Thì có dòng dùng cà phê hạt 20 g gắn D-0022
  Và không có dòng dùng đường nào gắn D-0022, kể cả dòng 0 g
  Và tồn tính đường vẫn 1.500 g
```

### KHO-AC-043 — Nguyên liệu bị bỏ không có dòng dùng (KHO-FR-012, KHO-BR-006)
```gherkin
Cho trước đơn D-0023 có dòng "cà phê sữa mang đi × 1" ghi bỏ ống hút theo yêu cầu khách
  Và tồn tính ống hút 298 cái
Khi An đánh dấu dòng đó đã xong
Thì có dòng dùng cà phê hạt 20 g, sữa đặc 30 g, ly nhựa 1 cái gắn D-0023
  Và không có dòng dùng ống hút nào gắn D-0023
  Và tồn tính ống hút vẫn 298 cái
```

### KHO-AC-044 — Nguyên liệu theo định lượng vẫn bị trừ (KHO-FR-012, KHO-BR-016)
```gherkin
Cho trước sữa tươi là loại "theo định lượng"
  Và đơn D-0024 có dòng "latte × 1" (18 g cà phê hạt, 100 ml sữa tươi)
  Và tồn tính sữa tươi 3.350 ml
Khi An đánh dấu dòng đó đã xong
Thì có dòng dùng sữa tươi 100 ml gắn D-0024
  Và tồn tính sữa tươi là 3.250 ml
```

### KHO-AC-045 — Công thức theo trái đổi ra g bằng bình quân lô đang dùng (KHO-FR-013, KHO-BR-005)
```gherkin
Cho trước lô cam nhập 06/12 (20 trái, 3.600 g, bình quân 180 g/trái) là lô cũ nhất còn tồn, còn 2.000 g
  Và lô cam nhập 08/12 (25 trái, 5.000 g, bình quân 200 g/trái) chưa dùng
  Và đơn D-0030 có dòng "nước cam × 1" (công thức 2 trái cam)
Khi An đánh dấu dòng đó đã xong
Thì dòng dùng cam gắn D-0030 là 360 g (2 × 180 g)
  Và lô cam 06/12 còn 1.640 g, lô cam 08/12 vẫn 5.000 g
```

### KHO-AC-046 — Lô cũ hết: dùng bình quân của lô kế tiếp (KHO-FR-013, KHO-BR-005)
```gherkin
Cho trước lô cam nhập 06/12 (bình quân 180 g/trái) còn 0 g
  Và lô cam nhập 08/12 (25 trái, 5.000 g, bình quân 200 g/trái) còn 5.000 g
  Và đơn D-0031 có dòng "nước cam × 1" (công thức 2 trái cam)
Khi An đánh dấu dòng đó đã xong
Thì dòng dùng cam gắn D-0031 là 400 g (2 × 200 g)
  Và lô cam 08/12 còn 4.600 g
```

### KHO-AC-047 — Lô đang dùng không đếm trái: dùng lô gần nhất có đếm (KHO-FR-013, KHO-BR-005)
```gherkin
Cho trước lô chanh dây đang dùng nhập 08/12 mua theo kg, không đếm trái, 2.000 g
  Và lô chanh dây nhập 01/12 (30 trái, 1.500 g, bình quân 50 g/trái) là lô gần nhất có đếm trái
  Và đơn D-0032 có dòng "chanh dây đá × 1" (công thức 3 trái chanh dây)
Khi An đánh dấu dòng đó đã xong
Thì dòng dùng chanh dây gắn D-0032 là 150 g (3 × 50 g)
  Và lô chanh dây 08/12 còn 1.850 g
```

### KHO-AC-048 — Chưa có lô nào đếm trái: báo quản trị, ghi dòng chờ xem (KHO-FR-013, KHO-BR-005)
```gherkin
Cho trước chanh dây chỉ có các lô mua theo kg, chưa từng có lô nào đếm trái
  Và đơn D-0033 có dòng "chanh dây đá × 1" (công thức 3 trái chanh dây)
Khi An đánh dấu dòng đó đã xong
Thì không có dòng dùng chanh dây nào với lượng g tự đoán gắn D-0033
  Và có một dòng chờ xem cho quản trị: chanh dây, 3 trái, đơn D-0033, lý do không có bình quân trái
  Và Quản trị nhận được báo (chữ và cách xử lý dòng chờ: TBD — câu hỏi mở KHO-A-11)
```

### KHO-AC-049 — Ghi dùng thêm nguyên liệu cho một đơn, có lý do (KHO-FR-014, KHO-BR-007)
```gherkin
Cho trước ca sáng 08/12/2026 Đang mở
  Và đơn D-0012 đang có dòng "nước cam × 1", cam ít nước phải thêm 1 trái
Khi An ghi dùng ngoài công thức: cam, 180 g, đơn liên quan D-0012, lý do "trái ít nước"
Thì dòng được nhận và ghi
  Và hiện "Đã ghi."
```

### KHO-AC-050 — Ghi món bị bỏ trước khi xong (KHO-FR-014, KHO-BR-007)
```gherkin
Cho trước đơn D-0025 có dòng "trà đào mang đi × 1" đang pha, chưa đánh dấu xong, ly bị pha sai phải bỏ
Khi An ghi hao hụt: chọn món trà đào mang đi, số lượng 1, đơn liên quan D-0025, lý do "bỏ ly pha sai"
Thì dòng được nhận và ghi, nguyên liệu bị trừ tính theo công thức của món
  Và hiện "Đã ghi."
```

### KHO-AC-051 — Số lượng hao hụt bằng 0 bị từ chối (KHO-FR-014, KHO-BR-007)
```gherkin
Cho trước tồn tính sữa tươi 3.250 ml
Khi An ghi hao hụt: sữa tươi, 0 ml, lý do "đổ vỡ"
Thì không có dòng hao hụt nào được ghi
  Và tồn tính sữa tươi vẫn 3.250 ml
  Và hiện "Số không hợp lệ." (chữ lấy từ DOC-06; DOC-19 KHO-SCR-002 chưa có — câu hỏi mở KHO-A-4)
```

### KHO-AC-052 — Không chọn được nguyên liệu tự kiểm soát (KHO-FR-014, KHO-BR-016)
```gherkin
Cho trước đá viên là loại "nhân viên tự kiểm soát"
Khi An mở danh sách chọn nguyên liệu để ghi hao hụt
Thì danh sách không có đá viên
  Và danh sách có cà phê hạt, sữa tươi, sữa đặc, cam (loại theo định lượng)
```

### KHO-AC-053 — Thiếu lý do khi loại đang bật bắt buộc (KHO-FR-014, KHO-BR-007)
```gherkin
Cho trước loại thao tác "dùng ngoài công thức" đang bật bắt buộc lý do
  Và tồn tính cam 1.640 g
Khi An ghi dùng ngoài công thức: cam, 180 g, đơn liên quan D-0012, không chọn lý do
Thì không có dòng nào được ghi
  Và tồn tính cam vẫn 1.640 g
  Và hiện "Chọn lý do."
```

### KHO-AC-054 — Món bị bỏ: tính lượng theo công thức thực và giá trị (KHO-FR-015, KHO-BR-006)
```gherkin
Cho trước đơn D-0026 có dòng "trà đào mang đi × 1" chọn "ít ngọt", bị bỏ trước khi đánh dấu xong
  Và giá lô đang dùng: trà đen 200 đ/g, syrup đào 100 đ/ml, ly nhựa 500 đ/cái
Khi Quản trị ghi hao hụt: chọn món trà đào mang đi của D-0026, số lượng 1, lý do "bỏ ly pha sai"
Thì lượng bị trừ ghi theo công thức thực: trà đen 8 g, syrup đào 20 ml (30 ml − 10 ml), ly nhựa 1 cái
  Và giá trị hiện: trà đen 1.600đ, syrup đào 2.000đ, ly nhựa 500đ, tổng 4.100đ
```

### KHO-AC-055 — Người có việc 14 thấy giá trị hao hụt (KHO-FR-015, CA-BR-010)
```gherkin
Cho trước Bình có việc 14
  Và lô sữa tươi đang dùng có giá lô 35 đ/ml
Khi Bình ghi hao hụt: sữa tươi, 200 ml, lý do "đổ vỡ"
Thì dòng đang ghi hiện lượng 200 ml và giá trị 7.000đ
  Và bảng "Đã ghi trong ca" có cột "Giá trị" với 7.000đ ở dòng này
```

### KHO-AC-056 — Người không có việc 14 chỉ thấy lượng (KHO-FR-015, CA-BR-010)
```gherkin
Cho trước An không có việc 14
  Và lô sữa tươi đang dùng có giá lô 35 đ/ml
Khi An ghi hao hụt: sữa tươi, 200 ml, lý do "đổ vỡ"
Thì dòng đang ghi hiện lượng 200 ml, không hiện 7.000đ
  Và bảng "Đã ghi trong ca" không có cột "Giá trị", vẫn hiện lượng 200 ml
```

### KHO-AC-057 — Giá trị tính theo lô cũ nhất còn tồn (KHO-FR-015, MENU-BR-004)
```gherkin
Cho trước lô sữa tươi nhập 01/12 giá lô 30 đ/ml còn 500 ml
  Và lô sữa tươi nhập 08/12 giá lô 35 đ/ml còn 3.000 ml
  Và Quản trị đang đăng nhập
Khi Quản trị ghi hao hụt: sữa tươi, 200 ml, lý do "hư hỏng"
Thì giá trị hiện 6.000đ (200 ml × 30 đ/ml của lô 01/12), không phải 7.000đ
  Và lô 01/12 còn 300 ml, lô 08/12 vẫn 3.000 ml
```

### KHO-AC-058 — Ghi dòng trừ kho đủ trường, tồn giảm (KHO-FR-016, KHO-BR-001)
```gherkin
Cho trước tồn tính cam 3.600 g
Khi An ghi dùng ngoài công thức lúc 10:20: cam, 180 g, đơn liên quan D-0012, lý do "trái ít nước"
Thì có dòng trừ kho mới: loại "dùng ngoài công thức", lý do "trái ít nước", lượng 180 g, người An, người chịu trách nhiệm An, giờ 10:20, mã đơn D-0012
  Và tồn tính cam là 3.420 g
  Và hiện "Đã ghi."
```

### KHO-AC-059 — Không có đơn liên quan vẫn ghi được (KHO-FR-016, KHO-BR-001)
```gherkin
Cho trước tồn tính sữa tươi 2.400 ml
Khi An ghi hao hụt lúc 11:05: sữa tươi, 200 ml, không chọn đơn liên quan, lý do "đổ vỡ"
Thì có dòng trừ kho mới: loại "hao hụt", lý do "đổ vỡ", lượng 200 ml, người An, giờ 11:05, mã đơn để trống
  Và tồn tính sữa tươi là 2.200 ml
```

### KHO-AC-060 — Dòng trừ kho đã ghi không sửa trực tiếp được (KHO-FR-016, KHO-BR-001)
```gherkin
Cho trước dòng dùng ngoài công thức "cam, 180 g, D-0012" đã ghi lúc 10:20, thực tế chỉ dùng 18 g
Khi An tìm cách sửa lượng của dòng đó từ 180 g thành 18 g
Thì không có thao tác sửa hay xoá cho dòng đó, chỉ có thao tác ghi dòng điều chỉnh
  Và dòng lúc 10:20 vẫn ghi 180 g
```

### KHO-AC-061 — Dòng dùng ngoài công thức vào danh sách riêng (KHO-FR-017, KHO-BR-008)
```gherkin
Cho trước danh sách riêng cho quản trị ngày 08/12/2026 chưa có dòng nào
Khi An ghi dùng ngoài công thức lúc 10:20: cam, 180 g, đơn D-0012, lý do "trái ít nước"
Thì danh sách riêng ngày 08/12/2026 có dòng: cam 180 g, D-0012, "trái ít nước", An, 10:20, trạng thái chưa xem
  Và hiện "Đã ghi."
```

### KHO-AC-062 — Dòng tặng 0đ vào danh sách riêng (KHO-FR-017, KHO-BR-008)
```gherkin
Cho trước đơn D-0015 có dòng tặng "bạc xỉu × 1" giá 0đ
Khi Bình đánh dấu dòng bạc xỉu tặng đã xong lúc 09:40
Thì danh sách riêng ngày 08/12/2026 có dòng tặng: bạc xỉu × 1, D-0015, lượng cà phê hạt 10 g, sữa đặc 40 g, sữa tươi 50 ml, trạng thái chưa xem
```

### KHO-AC-063 — Bản ghi làm lại vào danh sách riêng (KHO-FR-017, KHO-BR-008)
```gherkin
Cho trước đơn D-0020 có dòng "trà đào mang đi × 1" đã xong
Khi An ghi bản ghi làm lại cho dòng trà đào của D-0020 lúc 14:10, lý do "khách làm đổ"
Thì danh sách riêng ngày 08/12/2026 có dòng làm lại: trà đào × 1, đơn gốc D-0020, "khách làm đổ", An, 14:10, trạng thái chưa xem
```

### KHO-AC-064 — Nhiều dòng trong ngày vẫn không chặn việc ghi (KHO-FR-017, KHO-BR-008)
```gherkin
Cho trước danh sách riêng ngày 08/12/2026 đã có 20 dòng chưa xem
  Và Quản trị chưa đánh dấu đã xem dòng nào
Khi An ghi hao hụt: sữa tươi, 200 ml, lý do "đổ vỡ"
Thì dòng hao hụt được ghi ngay, không cần ai duyệt
  Và danh sách riêng ngày 08/12/2026 có 21 dòng chưa xem
  Và hiện "Đã ghi."
```

### KHO-AC-065 — Dòng dùng theo công thức của ly bán thường không vào danh sách (KHO-FR-017, KHO-BR-008)
```gherkin
Cho trước danh sách riêng ngày 08/12/2026 có 3 dòng
  Và đơn D-0027 có dòng "cà phê sữa mang đi × 1" giá 25.000đ, không phải dòng tặng, không phải ly làm lại
Khi An đánh dấu dòng đó đã xong
Thì có dòng dùng theo công thức gắn D-0027
  Và danh sách riêng ngày 08/12/2026 vẫn 3 dòng, không có dòng nào của D-0027
```

### KHO-AC-066 — Không còn món Chờ pha: bắt đầu đối soát được (KHO-FR-018, KHO-BR-011)
```gherkin
Cho trước hàng chờ pha lúc 21:00 ngày 08/12/2026 không còn món nào
Khi Quản trị chọn đối soát
Thì đối soát được bắt đầu và hiện danh sách mặt hàng cần đếm
  Và không có thông báo "Còn món chờ pha, tồn tính chưa đủ."
```

### KHO-AC-067 — Còn món Chờ pha: từ chối bắt đầu đối soát (KHO-FR-018, KHO-BR-011)
```gherkin
Cho trước đơn D-0041 có dòng "trà đào mang đi × 1" ở trạng thái Chờ pha lúc 21:00
Khi Quản trị chọn đối soát
Thì đối soát không được bắt đầu, không có danh sách đếm, không có biên bản
  Và tồn tính mọi nguyên liệu không đổi
  Và hiện "Còn món chờ pha, tồn tính chưa đủ."
```

### KHO-AC-068 — Chỉ còn một ly làm lại chờ pha cũng bị từ chối (KHO-FR-018, KHO-BR-011)
```gherkin
Cho trước mọi món của các đơn đã xong
  Và còn 1 ly làm lại trà đào của đơn D-0020 đang ở hàng chờ pha
Khi An (có việc 9) chọn đối soát
Thì đối soát không được bắt đầu
  Và hiện "Còn món chờ pha, tồn tính chưa đủ."
```

### KHO-AC-069 — Món Chờ pha cuối cùng vừa huỷ: bắt đầu được (KHO-FR-018, KHO-BR-011)
```gherkin
Cho trước đơn D-0041 có món Chờ pha duy nhất "trà đào mang đi × 1" vừa bị huỷ lúc 20:58 với lý do "khách đổi ý"
  Và hàng chờ pha không còn món nào khác
Khi Quản trị chọn đối soát lúc 21:00
Thì đối soát được bắt đầu và hiện danh sách mặt hàng cần đếm
```

### KHO-AC-070 — Danh sách đếm theo mặt hàng và tần suất đã cấu hình (KHO-FR-019, KHO-BR-012)
```gherkin
Cho trước Quản trị đã cấu hình: sữa tươi và cà phê hạt đếm mỗi ngày (lần đếm trước 07/12/2026); ly nhựa đếm mỗi tuần (lần đếm trước 05/12/2026)
  Và đá viên là loại "nhân viên tự kiểm soát"
  Và không còn món Chờ pha
Khi Quản trị chọn đối soát ngày 08/12/2026
Thì danh sách cần đếm gồm sữa tươi và cà phê hạt
  Và danh sách không có ly nhựa (chưa tới lịch tuần) và không có đá viên
```

### KHO-AC-071 — Thêm mặt hàng ngoài danh sách (KHO-FR-019, KHO-BR-012)
```gherkin
Cho trước danh sách cần đếm ngày 08/12/2026 đang gồm sữa tươi và cà phê hạt
Khi Quản trị thêm ly nhựa vào lần đối soát này
Thì danh sách cần đếm gồm sữa tươi, cà phê hạt và ly nhựa
  Và lịch đếm mỗi tuần của ly nhựa trong cấu hình không đổi
```

### KHO-AC-072 — Đếm toàn bộ: không gồm nguyên liệu tự kiểm soát (KHO-FR-019, KHO-BR-016)
```gherkin
Cho trước danh mục có cà phê hạt, sữa tươi, sữa đặc, đường, cam, chanh dây, trà đen, syrup đào, ly nhựa, ống hút (theo định lượng) và đá viên (nhân viên tự kiểm soát)
Khi Quản trị chọn đếm toàn bộ trong lần đối soát ngày 08/12/2026
Thì danh sách cần đếm gồm đủ 10 nguyên liệu theo định lượng
  Và danh sách không có đá viên
```

### KHO-AC-073 — Không thêm được nguyên liệu tự kiểm soát vào danh sách đếm (KHO-FR-019, KHO-BR-016)
```gherkin
Cho trước danh sách cần đếm ngày 08/12/2026 đang gồm sữa tươi và cà phê hạt
  Và đá viên là loại "nhân viên tự kiểm soát"
Khi Quản trị mở danh sách chọn mặt hàng để thêm vào lần đối soát
Thì danh sách chọn không có đá viên
  Và danh sách cần đếm vẫn gồm sữa tươi và cà phê hạt
```

### KHO-AC-074 — Số đếm theo đơn vị gốc: tính chênh lệch thiếu (KHO-FR-020, KHO-BR-011)
```gherkin
Cho trước tồn tính sữa tươi tại giờ đếm 21:05 là 2.400 ml
Khi Quản trị nhập số đếm thực sữa tươi 2.250 ml lúc 21:05
Thì chênh lệch sữa tươi hiện −150 ml (2.250 − 2.400)
```

### KHO-AC-075 — Số đếm theo đơn vị mua có số lẻ: quy đổi rồi tính chênh (KHO-FR-020, KHO-BR-004)
```gherkin
Cho trước cà phê hạt có hệ số "1 túi = 500 g"
  Và tồn tính cà phê hạt tại giờ đếm là 1.265 g
  Và An có việc 9, không có việc 14
Khi An nhập số đếm thực cà phê hạt 2,5 túi
Thì số đếm được quy đổi thành 1.250 g (2,5 × 500 g)
  Và chênh lệch cà phê hạt hiện −15 g
```

### KHO-AC-076 — Số đếm có 2 chữ số thập phân bị từ chối (KHO-FR-020, KHO-BR-011)
```gherkin
Cho trước tồn tính cà phê hạt tại giờ đếm là 1.265 g
Khi Quản trị nhập số đếm thực cà phê hạt 2,55 túi
Thì số đếm không được nhận, chưa có chênh lệch cho cà phê hạt
  Và hiện "Số không hợp lệ." (chữ lấy từ DOC-06; DOC-19 KHO-SCR-003 chưa có — câu hỏi mở KHO-A-4)
```

### KHO-AC-077 — Tồn tính 0, đếm được 12,5 g: chênh dương (KHO-FR-020, KHO-BR-011)
```gherkin
Cho trước tồn tính cà phê hạt tại giờ đếm là 0 g
Khi Quản trị nhập số đếm thực cà phê hạt 12,5 g
Thì chênh lệch cà phê hạt hiện +12,5 g (dư)
```

### KHO-AC-078 — Số đếm âm bị từ chối (KHO-FR-020, KHO-BR-011)
```gherkin
Cho trước tồn tính sữa tươi tại giờ đếm là 2.400 ml
Khi Quản trị nhập số đếm thực sữa tươi −50 ml
Thì số đếm không được nhận, chưa có chênh lệch cho sữa tươi
  Và hiện "Số không hợp lệ." (chữ lấy từ DOC-06; DOC-19 KHO-SCR-003 chưa có — câu hỏi mở KHO-A-4)
```

### KHO-AC-079 — Chênh tính theo tồn tính tại giờ đếm, không theo giờ xác nhận (KHO-FR-020, KHO-BR-011)
```gherkin
Cho trước Quản trị đã nhập số đếm thực sữa tươi 2.250 ml lúc 21:05, khi tồn tính sữa tươi là 2.400 ml
  Và lúc 21:08 một ly latte được đánh dấu xong, trừ 100 ml sữa tươi (tồn tính còn 2.300 ml)
Khi Quản trị xem chênh lệch sữa tươi lúc 21:10 trước khi xác nhận đối soát
Thì chênh lệch sữa tươi vẫn là −150 ml (theo tồn tính tại 21:05), không phải −50 ml
```

## Bảng phủ — KHO (A)

| FR | Ưu tiên | AC đúng | AC sai / biên / ngoại lệ | Đủ? |
|---|---|---|---|---|
| KHO-FR-001 | Must | KHO-AC-001, KHO-AC-002 | KHO-AC-003, KHO-AC-004, KHO-AC-005 | ✅ |
| KHO-FR-002 | Must | KHO-AC-006 | KHO-AC-007, KHO-AC-008, KHO-AC-009 | ✅ |
| KHO-FR-003 | Must | KHO-AC-010 | KHO-AC-011, KHO-AC-012 | ✅ |
| KHO-FR-004 | Must | KHO-AC-013 | KHO-AC-014, KHO-AC-015 | ✅ |
| KHO-FR-005 | Must | KHO-AC-016 | KHO-AC-017, KHO-AC-018 | ✅ |
| KHO-FR-006 | Must | KHO-AC-019, KHO-AC-020 | KHO-AC-021 | ✅ |
| KHO-FR-007 | Must | KHO-AC-022 | KHO-AC-023, KHO-AC-024 | ✅ |
| KHO-FR-008 | Must | KHO-AC-025 | KHO-AC-026 | ✅ |
| KHO-FR-010 | Must | KHO-AC-027, KHO-AC-028 | KHO-AC-029, KHO-AC-030, KHO-AC-031, KHO-AC-032 | ✅ |
| KHO-FR-011 | Must | KHO-AC-033, KHO-AC-034 | KHO-AC-035, KHO-AC-036, KHO-AC-037, KHO-AC-038, KHO-AC-039, KHO-AC-040 | ✅ |
| KHO-FR-012 | Must | KHO-AC-041, KHO-AC-042 | KHO-AC-043, KHO-AC-044 | ✅ |
| KHO-FR-013 | Must | KHO-AC-045 | KHO-AC-046, KHO-AC-047, KHO-AC-048 | ✅ |
| KHO-FR-014 | Must | KHO-AC-049, KHO-AC-050 | KHO-AC-051, KHO-AC-052, KHO-AC-053 | ✅ |
| KHO-FR-015 | Must | KHO-AC-054, KHO-AC-055 | KHO-AC-056, KHO-AC-057 | ✅ |
| KHO-FR-016 | Must | KHO-AC-058 | KHO-AC-059, KHO-AC-060 | ✅ |
| KHO-FR-017 | Must | KHO-AC-061, KHO-AC-062, KHO-AC-063 | KHO-AC-064, KHO-AC-065 | ✅ |
| KHO-FR-018 | Must | KHO-AC-066 | KHO-AC-067, KHO-AC-068, KHO-AC-069 | ✅ |
| KHO-FR-019 | Must | KHO-AC-070 | KHO-AC-071, KHO-AC-072, KHO-AC-073 | ✅ |
| KHO-FR-020 | Must | KHO-AC-074, KHO-AC-075 | KHO-AC-076, KHO-AC-077, KHO-AC-078, KHO-AC-079 | ✅ |

## Câu hỏi mở — KHO (A)

| # | Câu hỏi | Liên quan tới (AC / FR / BR) | Hỏi ai (SH) | Hạn | Trả lời | Duyệt |
|---|---|---|---|---|---|---|
| KHO-A-1 | Dòng trái cây thiếu tổng khối lượng cân: DOC-19 KHO-SCR-001 chưa có câu thông báo. Đề xuất: "Nhập tổng khối lượng cân." Đồng ý? | KHO-AC-004; KHO-FR-001; KHO-BR-005 | Chủ quán | trước đợt 1 | | |
| KHO-A-2 | Số lượng mua được nhập số lẻ tới mấy chữ số (ví dụ 1,5 kg đường; 0,25 kg trà)? Đề xuất: 1 chữ số sau dấu phẩy như số đếm đối soát. | KHO-AC-011; KHO-FR-002, KHO-FR-003 | Chủ quán | trước đợt 1 | | |
| KHO-A-3 | Hàng nhà cung cấp tặng kèm (0đ) thì ghi thế nào, vì dòng tiền 0đ bị từ chối? Đề xuất: ghi chung một dòng với hàng mua cùng loại (tổng lượng, tổng tiền đã trả), giá lô tự chia đều. | KHO-AC-008; KHO-FR-002; MENU-BR-004 | Chủ quán | trước đợt 1 | | |
| KHO-A-4 | Câu "Số không hợp lệ." có ở DOC-06 (khai hệ số, hao hụt lượng 0, số đếm sai) nhưng DOC-19 KHO-SCR-001, 002, 003 chưa có dòng thông báo này. Đề xuất: thêm vào bảng thông báo của ba màn, giữ đúng chữ "Số không hợp lệ." | KHO-AC-017, KHO-AC-051, KHO-AC-076, KHO-AC-078; KHO-FR-005, KHO-FR-014, KHO-FR-020 | BA (sửa DOC-19) / Chủ quán | trước đợt 1 | | |
| KHO-A-5 | Khai hệ số quy đổi làm ở màn nào (ngay trên KHO-SCR-001 khi dòng bị từ chối, hay màn khai nguyên liệu)? Khai xong hiện chữ gì? Đề xuất: hộp nổi ngay trên KHO-SCR-001, chữ "Đã lưu quy đổi." | KHO-AC-016; KHO-FR-005; KHO-UC-001 | Chủ quán | trước đợt 1 | | |
| KHO-A-6 | Đơn giá theo đơn vị gốc hiện làm tròn thế nào khi chia không chẵn (ví dụ 156.000đ ÷ 380 g = 410,526… đ/g)? Đề xuất: lưu đủ số lẻ để tính, hiện 1 chữ số sau dấu phẩy. | KHO-AC-019, KHO-AC-020; KHO-FR-006; MENU-BR-004 | Chủ quán | trước đợt 1 | | |
| KHO-A-7 | Sửa tổng tiền thiếu lý do: DOC-06 ghi báo "Chọn lý do.", DOC-19 KHO-SCR-001 ghi nút ghi mờ. AC KHO-AC-031 viết theo DOC-19 (nút mờ, không báo chữ). Giữ như vậy hay cần cả câu "Chọn lý do."? | KHO-AC-031; KHO-FR-010; CA-BR-005 | BA / Chủ quán | trước đợt 1 | | |
| KHO-A-8 | Dòng điều chỉnh giảm lượng lớn hơn tồn tính hiện có (ví dụ giảm 2.000 g cam khi tồn chỉ còn 1.500 g vì đã dùng một phần) có được ghi không, tồn có được âm không? Đề xuất: vẫn cho ghi, tồn âm hiện đỏ để đối soát xử lý. | KHO-AC-027; KHO-FR-010; KHO-BR-001 | Chủ quán | trước đợt 1 | | |
| KHO-A-9 | Phiếu nhập trả bằng quỹ ca: tổng tiền phiếu khác số tiền khoản chi (chi 110.000đ, phiếu 105.000đ) thì xử lý sao? Một khoản chi gắn được nhiều phiếu không? Ghi phiếu trước rồi mới ghi khoản chi được không? Đề xuất: cho lệch nhưng hiện cảnh báo; một khoản chi một phiếu; luôn đi từ khoản chi. | KHO-AC-025; KHO-FR-008; TT-UC-001 | Chủ quán | trước đợt 1 | | |
| KHO-A-10 | Nguyên liệu đổi cách kiểm soát giữa lúc bán và lúc món xong (bán 13:50 theo định lượng, 14:00 đổi sang tự kiểm soát, xong 14:05): trừ hay không? Đề xuất: theo cách kiểm soát tại giờ món xong (giờ ghi dòng dùng). | KHO-AC-041; KHO-FR-012; KHO-BR-016 | Chủ quán | trước đợt 1 | | |
| KHO-A-11 | Món trái cây không đổi được ra g (chưa có lô nào đếm trái): món vẫn được đánh dấu xong không? Báo quản trị bằng chữ gì, ở đâu? Quản trị xử lý dòng chờ xem thế nào (nhập g tay rồi ghi dòng dùng)? Đề xuất: không chặn pha; báo "Chưa có số trái để đổi ra g: (nguyên liệu), đơn (mã)."; quản trị nhập g để ghi dòng dùng. | KHO-AC-048; KHO-FR-013; KHO-BR-005 | Chủ quán | trước đợt 1 | | |
| KHO-A-12 | Một dòng dùng lấn qua hai lô (lô cũ còn ít hơn lượng cần): bình quân trái và giá trị tính theo phần của từng lô (đề xuất ở MENU-BR-004), hay theo lô cũ cho cả dòng? AC hiện chỉ thử trường hợp lô cũ đủ hoặc đã hết. | KHO-AC-045, KHO-AC-046, KHO-AC-057; KHO-FR-013, KHO-FR-015; MENU-BR-004 | Chủ quán | trước đợt 1 | | |
| KHO-A-13 | Dòng trừ kho có "người" và "người chịu trách nhiệm": khác nhau thế nào? Người ghi có chọn người chịu trách nhiệm khác mình không? Đề xuất: mặc định là người ghi, được chọn nhân viên khác trong ca. | KHO-AC-058; KHO-FR-016; KHO-UC-003 | Chủ quán | trước đợt 1 | | |
| KHO-A-14 | Màn xem danh sách riêng (KHO-UC-007) ở đợt 2, nhưng dòng được ghi vào danh sách từ đợt 1. Nghiệm thu đợt 1 kiểm KHO-AC-061 … 065 bằng cách nào? Đề xuất: kiểm qua dữ liệu (bản xuất hoặc công cụ kiểm thử), không cần màn. | KHO-AC-061 … KHO-AC-065; KHO-FR-017; KHO-BR-008 | Chủ quán / TEST | trước đợt 1 | | |
| KHO-A-15 | Món ở trạng thái "Chưa thu – Chờ pha" và đơn QR "chờ xác nhận" có tính là "còn món Chờ pha" khi bắt đầu đối soát không? Đề xuất: "Chưa thu – Chờ pha" có tính; đơn QR chờ xác nhận không tính (chưa vào hàng chờ pha). | KHO-AC-066 … KHO-AC-069; KHO-FR-018; KHO-BR-011 | Chủ quán | trước đợt 1 | | |
| KHO-A-16 | "Tồn tính tại giờ đếm" là giờ nhập số đếm của từng mặt hàng hay giờ bắt đầu đối soát? Trong lúc đối soát có cho bán và trừ kho tiếp không? KHO-AC-079 viết theo giờ nhập số đếm từng mặt hàng và vẫn cho bán. | KHO-AC-079; KHO-FR-020; KHO-BR-011 | Chủ quán | trước đợt 1 | | |
| KHO-A-17 | Tần suất "mỗi tuần" tính 7 ngày lịch hay 7 ngày quán mở (ngày quán nghỉ không tính, KHO-BR-012)? KHO-AC-070 giả định 05/12 → 08/12 là chưa tới lịch theo cả hai cách. | KHO-AC-070; KHO-FR-019; KHO-BR-012 | Chủ quán | trước đợt 1 | | |
