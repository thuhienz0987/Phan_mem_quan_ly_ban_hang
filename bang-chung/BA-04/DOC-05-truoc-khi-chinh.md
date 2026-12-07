# DOC-05 — Kịch bản sử dụng (Use Cases): Phần mềm quản lý bán hàng quán HIÊN — mọi module

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.1 | 2026-12-03 | Draft | BA-04 | mvp |

> Nguyên tắc: `quy-tac/BA/DOC-05-use-cases.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.

Dựa trên: DOC-03 phiên bản 1.0. DOC-04: chưa có (BA-03 viết song song); tài liệu này chỉ dẫn chiếu BR đã đăng ký ở DOC-03 mục 7,
quy tắc chưa có ID ghi `TBD` kèm câu hỏi ở mục 5.

Bối cảnh giữ gọn: 12 bàn, khoảng 30 đơn mỗi ngày (A-001), một máy quầy dùng chung, chủ quán vừa pha vừa phục vụ (C-003),
bán được khi mất internet (C-002). Cột "Đợt" theo DOC-03 mục 3.1: đợt 1 trước khai trương, đợt 2 kho và đối soát, đợt 3 QR, tự xác nhận chuyển khoản, tích điểm.

## 1. Danh mục tác nhân
| ID | Tác nhân (vai trò) | Loại (người / hệ thống ngoài) | Mô tả | SH tương ứng |
|---|---|---|---|---|
| ACT-001 | Quản trị | người | Toàn quyền: menu, giá, công thức, tài khoản, kho, đối soát, duyệt khoản vượt ngưỡng, xem lịch sử | Chủ quán (DOC-03 mục 3.3); mvp không có DOC-02 nên chưa có mã SH |
| ACT-002 | Nhân viên | người | Người đứng quầy trong ca: ghi đơn, thu tiền, pha, ghi hao hụt, chốt ca. Chủ quán khi làm ca cũng đóng vai này | Chủ quán và nhân viên phụ (DOC-03 mục 3.3); chưa có mã SH |
| ACT-003 | Khách tại bàn | người | Khách quét QR ở bàn để tự gửi món (đợt 3); với tích điểm thì khách chỉ đồng ý, nhân viên nhập | Khách của quán; chưa có mã SH |
| ACT-004 | Dịch vụ báo biến động số dư | hệ thống ngoài | Dịch vụ báo tiền chuyển khoản đã về (ví dụ SePay, payOS, Casso; chưa chọn). Cần internet | Không áp dụng (hệ thống ngoài) |

## 2. Danh sách use case
| ID | Tên use case (động từ + danh từ) | Tác nhân chính | Ưu tiên (MoSCoW) | Cách viết (đầy đủ / rút gọn) | Trace | Đợt |
|---|---|---|---|---|---|---|
| MENU-UC-001 | Cập nhật món và giá | ACT-001 | Must | đầy đủ | MENU-BRD-001 | 1 |
| MENU-UC-002 | Khai báo công thức món | ACT-001 | Must | đầy đủ | MENU-BRD-002 | 1 |
| MENU-UC-003 | Xem giá vốn và lãi gộp món | ACT-001 | Should | rút gọn | MENU-BRD-003 | 2 |
| MENU-UC-004 | Tạo mã khuyến mãi | ACT-001 | Could | rút gọn | MENU-BRD-004 | 3 (đề xuất, câu 5) |
| DON-UC-001 | Bán và thu tiền đơn tại quầy | ACT-002 | Must | đầy đủ | DON-BRD-001, TT-BRD-001, TT-BRD-002, MENU-BRD-001, CA-BRD-001 | 1 |
| DON-UC-002 | Pha món và đánh dấu xong | ACT-002 | Must | đầy đủ | DON-BRD-002, MENU-BRD-002, KHO-BRD-002 | 1 (trừ kho từ đợt 2) |
| DON-UC-003 | Theo dõi trạng thái bàn | ACT-002 | Should | rút gọn | DON-BRD-003 | 1 (đề xuất, câu 6) |
| DON-UC-004 | Gọi món qua QR bàn | ACT-003 | Could | rút gọn | DON-BRD-004 | 3 |
| TT-UC-001 | Ghi khoản chi từ quỹ ca | ACT-002 | Must | đầy đủ | TT-BRD-004 | 1 |
| TT-UC-002 | Chốt ca và đối soát quỹ | ACT-002 | Must | đầy đủ | TT-BRD-004, TT-BRD-002 | 1 |
| TT-UC-003 | Tự xác nhận chuyển khoản | ACT-004 | Could | rút gọn | TT-BRD-003 | 3 |
| CA-UC-001 | Mở ca làm việc | ACT-002 | Must | đầy đủ | CA-BRD-001, TT-BRD-004, CA-BRD-002 | 1 |
| CA-UC-002 | Đổi người chịu trách nhiệm | ACT-002 | Should | rút gọn | CA-BRD-002 | 1 |
| CA-UC-003 | Quản lý tài khoản nhân viên | ACT-001 | Must | đầy đủ | CA-BRD-003, CA-BRD-001 | 1 |
| CA-UC-004 | Tra lịch sử thao tác | ACT-001 | Must | đầy đủ | CA-BRD-001, CA-BRD-003 | 1 |
| KHO-UC-001 | Nhập hàng | ACT-001 | Must | đầy đủ | KHO-BRD-001 | 2 |
| KHO-UC-002 | Ghi mẻ bán thành phẩm | ACT-002 | Should | rút gọn | KHO-BRD-003 | 2 |
| KHO-UC-003 | Ghi hao hụt, làm lại, món 0 đồng | ACT-002 | Must | đầy đủ | KHO-BRD-004 | 2 (câu 4) |
| KHO-UC-004 | Đối soát tồn kho | ACT-001 | Must | đầy đủ | KHO-BRD-005 | 2 |
| KHO-UC-005 | Xem cảnh báo sắp hết | ACT-001 | Should | rút gọn | KHO-BRD-006 | 2 |
| KHO-UC-006 | Theo dõi đồ dùng lại | ACT-002 | Could | rút gọn | KHO-BRD-007 | 2 |
| KH-UC-001 | Đăng ký khách tích điểm | ACT-002 | Could | rút gọn | KH-BRD-001 | 3 |
| KH-UC-002 | Tích và đổi điểm | ACT-002 | Could | rút gọn | KH-BRD-001, KH-BRD-002 | 3 |
| KH-UC-003 | Cấu hình số ly đổi thưởng | ACT-001 | Could | rút gọn | KH-BRD-002 | 3 |
| KH-UC-004 | Xoá dữ liệu khách | ACT-001 | Could | rút gọn | KH-BRD-001 | 3 |

### Bảng phủ yêu cầu nghiệp vụ
| BRD | Ưu tiên | Được phủ bởi UC | Lý do nếu không cần UC |
|---|---|---|---|
| MENU-BRD-001 | Must | MENU-UC-001, DON-UC-001 | |
| MENU-BRD-002 | Must | MENU-UC-002, DON-UC-002 | |
| MENU-BRD-003 | Should | MENU-UC-003 | |
| MENU-BRD-004 | Could | MENU-UC-004, DON-UC-001 | |
| DON-BRD-001 | Must | DON-UC-001 | |
| DON-BRD-002 | Must | DON-UC-002 | |
| DON-BRD-003 | Should | DON-UC-003 | |
| DON-BRD-004 | Could | DON-UC-004 | |
| TT-BRD-001 | Must | DON-UC-001 | |
| TT-BRD-002 | Must | DON-UC-001, TT-UC-002 | |
| TT-BRD-003 | Could | TT-UC-003 | |
| TT-BRD-004 | Must | CA-UC-001, TT-UC-001, TT-UC-002 | |
| CA-BRD-001 | Must | DON-UC-001, CA-UC-001, CA-UC-003, CA-UC-004 | |
| CA-BRD-002 | Should | CA-UC-001, CA-UC-002 | |
| CA-BRD-003 | Must | CA-UC-003, CA-UC-004 | |
| KHO-BRD-001 | Must | KHO-UC-001 | |
| KHO-BRD-002 | Must | DON-UC-002 | |
| KHO-BRD-003 | Should | KHO-UC-002 | |
| KHO-BRD-004 | Must | KHO-UC-003 | |
| KHO-BRD-005 | Must | KHO-UC-004 | |
| KHO-BRD-006 | Should | KHO-UC-005 | |
| KHO-BRD-007 | Could | KHO-UC-006 | |
| KH-BRD-001 | Could | KH-UC-001, KH-UC-002, KH-UC-004 | |
| KH-BRD-002 | Could | KH-UC-002, KH-UC-003 | |

## 3. Sơ đồ use case ▸ full

> Nợ tài liệu: chế độ mvp; danh sách ở mục 2 đủ cho 25 UC.

## 4. Đặc tả use case

Quy ước chung cho mọi UC: mỗi thao tác ghi người đang đăng nhập, danh sách người chịu trách nhiệm của ca và thời điểm (CA-BRD-001).
Khi mất internet, máy quầy vẫn ghi đơn, thu tiền, pha, ghi kho; phần cần internet (ACT-004, QR bàn) tạm ngừng (C-002).

### MENU-UC-001 — Cập nhật món và giá (đầy đủ)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tác nhân phụ | Không có |
| Mục tiêu | Menu có đúng món, giá uống tại quán và giá mang đi để bán |
| Kích hoạt (Trigger) | Quản trị thêm món mới, đổi giá hoặc tạm ngừng một món |
| Điều kiện trước (Precondition) | Người thao tác đã đăng nhập bằng tài khoản vai trò Quản trị |
| Điều kiện sau khi thành công | Món ở trạng thái Đang bán hoặc Tạm ngừng với giá mới; đơn tạo trước thời điểm lưu vẫn giữ giá cũ; có dòng nhật ký |
| Điều kiện sau khi thất bại | Menu giữ nguyên như trước khi bắt đầu |
| Ưu tiên · Tần suất | Must · vài lần mỗi tháng |
| Đợt | 1 |
| Trace | MENU-BRD-001 |

**Luồng chính**
| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-001 | Quản trị chọn thêm món mới hoặc chọn một món có sẵn | |
| 2 | Hệ thống | Hệ thống hiện thông tin hiện tại của món (nếu có) | |
| 3 | ACT-001 | Quản trị nhập tên, nhóm món, giá uống tại quán, giá mang đi | |
| 4 | Hệ thống | Hệ thống kiểm tên không trùng món đang bán, giá là số không âm | |
| 5 | ACT-001 | Quản trị xác nhận lưu | |
| 6 | Hệ thống | Hệ thống lưu món ở trạng thái Đang bán; giá mới chỉ áp cho đơn tạo sau thời điểm lưu; ghi nhật ký giá cũ, giá mới | |

**Luồng thay thế**
| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 1 | Quản trị muốn tạm ngừng bán một món | Quản trị chọn tạm ngừng; hệ thống chuyển món sang Tạm ngừng, không cho chọn khi ghi đơn, giữ lịch sử | Kết thúc |
| AF-2 | 3 | Món chỉ bán một hình thức (chỉ tại quán hoặc chỉ mang đi) | Quản trị để trống giá hình thức còn lại; hệ thống chỉ cho bán hình thức có giá | Bước 4 |

**Luồng ngoại lệ**
| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 4 | Tên trùng hoặc giá không hợp lệ | Báo trường sai, không lưu | Quay lại bước 3 |
| EF-2 | 1 | Người đăng nhập không có vai trò Quản trị | Từ chối, ghi nhật ký lần thử | Điều kiện sau khi thất bại |

### MENU-UC-002 — Khai báo công thức món (đầy đủ)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tác nhân phụ | Không có (nhân viên xem công thức ở DON-UC-002) |
| Mục tiêu | Mỗi món có pha chế đều có định lượng và các bước làm, để người mới pha đúng |
| Kích hoạt (Trigger) | Có món mới, hoặc quản trị đổi cách pha |
| Điều kiện trước (Precondition) | Đăng nhập vai trò Quản trị; món đã có trong menu (MENU-UC-001) |
| Điều kiện sau khi thành công | Món có một phiên bản công thức mới đang dùng; đơn đã bán vẫn gắn phiên bản cũ |
| Điều kiện sau khi thất bại | Công thức đang dùng giữ nguyên |
| Ưu tiên · Tần suất | Must · khoảng 15–18 món lúc đầu (A-002), sau đó vài lần mỗi tháng |
| Đợt | 1 |
| Trace | MENU-BRD-002 |

**Luồng chính**
| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-001 | Quản trị chọn một món | |
| 2 | Hệ thống | Hệ thống hiện công thức đang dùng của món (nếu có) | |
| 3 | ACT-001 | Quản trị nhập từng nguyên liệu với lượng theo đơn vị gốc (g, ml, cái) và các bước làm | |
| 4 | Hệ thống | Hệ thống kiểm nguyên liệu có trong danh mục, lượng là số dương | |
| 5 | ACT-001 | Quản trị xác nhận lưu | |
| 6 | Hệ thống | Hệ thống lưu thành phiên bản công thức mới, ghi người và thời điểm | |
| 7 | Hệ thống | Hệ thống báo danh sách món đang bán mà chưa có công thức | |

**Luồng thay thế**
| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 3 | Nguyên liệu chưa có trong danh mục | Quản trị thêm nguyên liệu với tên và đơn vị gốc; hệ thống lưu vào danh mục | Bước 3 |
| AF-2 | 3 | Món không cần pha chế (ví dụ nước đóng chai) | Quản trị đánh dấu "không cần công thức" và chọn mặt hàng kho tương ứng; hệ thống không tính món này là thiếu công thức | Bước 5 |

**Luồng ngoại lệ**
| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 4 | Lượng không phải số dương hoặc thiếu bước làm | Báo dòng sai, không lưu | Quay lại bước 3 |
| EF-2 | 1 | Người đăng nhập không có vai trò Quản trị | Từ chối, ghi nhật ký | Điều kiện sau khi thất bại |

### MENU-UC-003 — Xem giá vốn và lãi gộp món (rút gọn)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tóm tắt | Quản trị chọn xem giá vốn. Hệ thống tính giá vốn từng món theo công thức đang dùng và giá mua gần nhất của từng nguyên liệu (từ KHO-UC-001), hiện cùng giá bán và lãi gộp từng hình thức. Nguyên liệu chưa có giá mua thì hệ thống ghi rõ món đó "thiếu giá" thay vì tính bằng 0 |
| Đợt | 2 |
| Trace | MENU-BRD-003 |

### MENU-UC-004 — Tạo mã khuyến mãi (rút gọn)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tóm tắt | Quản trị tạo mã với mức giảm (số tiền hoặc phần trăm), ngày bắt đầu, ngày hết hạn, số lần dùng tối đa. Nhân viên nhập mã khi bán (DON-UC-001/AF-3); hệ thống kiểm mã còn hiệu lực, ghi mã và số tiền giảm vào đơn. Mã hết hạn hoặc hết lượt thì báo và bán giá thường |
| Đợt | 3 (đề xuất, câu 5) |
| Trace | MENU-BRD-004 |

### DON-UC-001 — Bán và thu tiền đơn tại quầy (đầy đủ)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-002 |
| Tác nhân phụ | Không có (đợt 3: ACT-004 qua TT-UC-003) |
| Mục tiêu | Ghi đúng món khách gọi, thu đủ tiền và đưa món vào hàng chờ pha |
| Kích hoạt (Trigger) | Khách gọi món tại quầy (uống tại quán hoặc mang đi) |
| Điều kiện trước (Precondition) | Có ca ở trạng thái Đang mở trên máy quầy (CA-UC-001); món được chọn ở trạng thái Đang bán |
| Điều kiện sau khi thành công | Đơn có mã không trùng, trạng thái Đã thu – Chờ pha; ghi hình thức, số bàn (nếu tại quán), giá từng món tại thời điểm bán, cách trả, tiền nhận, tiền thối hoặc nội dung chuyển khoản, giờ, người thao tác, người chịu trách nhiệm ca |
| Điều kiện sau khi thất bại | Không có đơn Đã thu mới; không món nào vào hàng chờ pha |
| Ưu tiên · Tần suất | Must · khoảng 30 lần mỗi ngày (A-001) |
| Đợt | 1 |
| Trace | DON-BRD-001, TT-BRD-001, TT-BRD-002, MENU-BRD-001, CA-BRD-001 |

**Luồng chính**
| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-002 | Nhân viên chọn hình thức: uống tại quán (kèm số bàn) hoặc mang đi | |
| 2 | ACT-002 | Nhân viên chọn món, số lượng, ghi chú cho từng món | |
| 3 | Hệ thống | Hệ thống tính tiền theo giá hiện hành của hình thức đã chọn và hiện tổng tiền | |
| 4 | ACT-002 | Nhân viên chọn cách trả tiền mặt | |
| 5 | ACT-002 | Nhân viên nhập số tiền khách đưa | |
| 6 | Hệ thống | Hệ thống kiểm tiền đưa không nhỏ hơn tổng tiền và tính tiền thối | |
| 7 | ACT-002 | Nhân viên xác nhận đã thu | |
| 8 | Hệ thống | Hệ thống cấp mã đơn không trùng và ghi đơn ở trạng thái Đã thu – Chờ pha cùng các thông tin ở điều kiện sau | DON-BR-002 |
| 9 | Hệ thống | Hệ thống đưa các món của đơn vào hàng chờ pha (DON-UC-002) | DON-BR-002 |

**Luồng thay thế**
| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 4 | Khách trả chuyển khoản | Hệ thống hiện mã VietQR có sẵn số tiền và mã đơn, ghi đơn Chờ thanh toán; nhân viên xem tiền về trên ứng dụng ngân hàng rồi xác nhận đã nhận và chọn tài khoản nhận; hệ thống ghi số tiền, giờ, nội dung chuyển khoản. Đợt 3: bước xác nhận do TT-UC-003 làm | Bước 8 |
| AF-2 | 1 | Mất internet | Hệ thống vẫn ghi đơn và cấp mã không trùng trên máy quầy, đánh dấu chờ đồng bộ (C-002); chuyển khoản vẫn xác nhận tay như AF-1 | Bước đang làm |
| AF-3 | 3 | Khách có mã khuyến mãi (đợt 3) | Nhân viên nhập mã; hệ thống kiểm theo MENU-UC-004, tính số tiền giảm, ghi mã và số tiền giảm vào đơn | Bước 4 |
| AF-4 | 7 | Khách được trả sau (ngoại lệ của quy tắc thu trước) | Nhân viên chọn trả sau và ghi lý do; hệ thống ghi đơn ở trạng thái Chưa thu – Chờ pha, đưa vào danh sách chờ thu của ca. Ai được cho trả sau: TBD (câu 2). Khi khách trả, nhân viên mở đơn và làm tiếp từ bước 4 | Bước 9 |
| AF-5 | 2 | Khách là thành viên tích điểm (đợt 3) | Nhân viên nhập số điện thoại; hệ thống gắn đơn với khách để tích điểm (KH-UC-002) | Bước 3 |

**Luồng ngoại lệ**
| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 1 | Không có ca Đang mở | Không cho ghi đơn, yêu cầu mở ca (CA-UC-001) | Điều kiện sau khi thất bại |
| EF-2 | 6 | Tiền đưa nhỏ hơn tổng tiền | Báo số còn thiếu, không cho xác nhận | Quay lại bước 5 |
| EF-3 | AF-1 | Tiền chưa về hoặc sai số tiền | Nhân viên không xác nhận; đơn giữ Chờ thanh toán, không vào hàng chờ pha; nhân viên đổi sang tiền mặt (bước 4) hoặc huỷ đơn | Bước 4 hoặc điều kiện sau khi thất bại |
| EF-4 | 7 | Khách bỏ không mua trước khi thu | Nhân viên huỷ đơn; hệ thống ghi đơn Đã huỷ kèm người và giờ, không vào hàng chờ pha | Điều kiện sau khi thất bại |

### DON-UC-002 — Pha món và đánh dấu xong (đầy đủ)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-002 |
| Tác nhân phụ | Không có |
| Mục tiêu | Pha đúng công thức và biết món nào còn chờ, món nào xong |
| Kích hoạt (Trigger) | Hàng chờ pha có món mới |
| Điều kiện trước (Precondition) | Món thuộc đơn ở trạng thái Đã thu – Chờ pha, hoặc Chưa thu – Chờ pha (AF-4 của DON-UC-001), hoặc đơn QR đã được xác nhận (DON-UC-004) |
| Điều kiện sau khi thành công | Món ở trạng thái Đã xong với giờ xong, người pha; đơn chuyển Hoàn tất khi mọi món đã xong; từ đợt 2: có dòng dùng nguyên liệu theo phiên bản công thức, gắn mã đơn |
| Điều kiện sau khi thất bại | Món vẫn ở trạng thái Chờ pha; kho không bị trừ |
| Ưu tiên · Tần suất | Must · khoảng 30 đơn, 40–60 món mỗi ngày (suy từ A-001) |
| Đợt | 1 (bước 6 từ đợt 2) |
| Trace | DON-BRD-002, MENU-BRD-002, KHO-BRD-002 |

**Luồng chính**
| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | Hệ thống | Hệ thống hiện các món chờ pha theo thứ tự thời gian, kèm số bàn hoặc mang đi, ghi chú, thời gian đã chờ | |
| 2 | ACT-002 | Nhân viên chọn món để pha | |
| 3 | Hệ thống | Hệ thống kiểm đơn của món được phép pha | DON-BR-002, DON-BR-001 |
| 4 | Hệ thống | Hệ thống hiện công thức đang gắn với món: nguyên liệu, định lượng, các bước | |
| 5 | ACT-002 | Nhân viên pha xong và đánh dấu món đã xong | |
| 6 | Hệ thống | Hệ thống ghi giờ xong, người pha; từ đợt 2 ghi thêm dòng dùng nguyên liệu theo công thức, gắn mã đơn, chỉ ghi thêm | KHO-BR-001 |
| 7 | Hệ thống | Hệ thống chuyển đơn sang Hoàn tất khi mọi món đã xong | |

**Luồng thay thế**
| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 5 | Đơn còn món khác chưa pha | Hệ thống giữ đơn ở Chờ pha với các món còn lại | Bước 2 |
| AF-2 | 5 | Pha hỏng, phải làm lại | Nhân viên ghi làm lại kèm lý do (KHO-UC-003) | Bước 4 |
| AF-3 | 2 | Khách huỷ món chưa pha | Nhân viên huỷ món và ghi lý do; hệ thống ghi dòng huỷ và khoản hoàn tiền vào quỹ ca. Ai được duyệt hoàn tiền: TBD (câu 3) | Kết thúc |

**Luồng ngoại lệ**
| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 3 | Đơn ở Chờ thanh toán (chưa thu, không phải trả sau được cho phép) | Không cho pha, báo đơn chưa thu | Điều kiện sau khi thất bại |
| EF-2 | 3 | Đơn QR chưa được nhân viên xác nhận | Không cho pha, chuyển tới bước xác nhận của DON-UC-004 | Điều kiện sau khi thất bại |
| EF-3 | 4 | Món chưa có công thức | Báo thiếu công thức; nhân viên vẫn pha được; hệ thống ghi món vào danh sách thiếu công thức cho quản trị (MENU-UC-002) | Bước 5 |

### DON-UC-003 — Theo dõi trạng thái bàn (rút gọn)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-002 |
| Tóm tắt | Khi ghi đơn tại quán có số bàn, hệ thống chuyển bàn sang Có khách và ghi giờ vào (nếu bàn đang trống). Khi khách về, nhân viên đánh dấu bàn trống; hệ thống ghi giờ ra. Nhân viên xem trạng thái và thời gian ngồi của 12 bàn. Giờ vào, giờ ra chỉ hiện trong phần mềm của quán, không hiện cho khách. Bàn có khách mà không có đơn quá lâu thì hệ thống nhắc kiểm |
| Đợt | 1 (đề xuất, câu 6) |
| Trace | DON-BRD-003 |

### DON-UC-004 — Gọi món qua QR bàn (rút gọn)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-003 |
| Tóm tắt | Khách quét QR dán ở bàn, xem menu và gửi món; hệ thống tạo đơn ở trạng thái Chờ xác nhận gắn đúng số bàn và báo cho máy quầy. Nhân viên (ACT-002) đến bàn hoặc nhìn bàn, xác nhận đơn và thu tiền theo DON-UC-001 bước 4; chỉ khi đó đơn mới vào hàng chờ pha (DON-BR-001, DON-BR-002). Đơn không có khách ở bàn hoặc khách không nhận thì nhân viên từ chối, hệ thống ghi Đã huỷ kèm lý do. Mất internet thì QR chỉ báo "gọi tại quầy". Cách trả tiền cho đơn QR: TBD (câu 11) |
| Đợt | 3 |
| Trace | DON-BRD-004 |

### TT-UC-001 — Ghi khoản chi từ quỹ ca (đầy đủ)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-002 |
| Tác nhân phụ | ACT-001 (duyệt khi vượt ngưỡng) |
| Mục tiêu | Mọi khoản tiền mặt lấy ra khỏi quỹ trong ca đều có số tiền, mục đích, người lấy |
| Kích hoạt (Trigger) | Nhân viên lấy tiền quỹ để mua đá, trái cây, đồ dùng gấp hoặc trả tiền giao hàng |
| Điều kiện trước (Precondition) | Có ca Đang mở |
| Điều kiện sau khi thành công | Ca có thêm một khoản chi với số tiền, mục đích, người làm, giờ; tiền mặt phải có của ca giảm đúng số đó |
| Điều kiện sau khi thất bại | Quỹ ca không đổi |
| Ưu tiên · Tần suất | Must · 0–3 lần mỗi ngày |
| Đợt | 1 |
| Trace | TT-BRD-004 |

**Luồng chính**
| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-002 | Nhân viên chọn ghi khoản chi | |
| 2 | ACT-002 | Nhân viên nhập số tiền, mục đích, người nhận tiền | |
| 3 | Hệ thống | Hệ thống kiểm số tiền dương, không lớn hơn tiền mặt phải có của ca, không vượt ngưỡng nhân viên được tự chi | TBD (câu 1) |
| 4 | ACT-002 | Nhân viên xác nhận | |
| 5 | Hệ thống | Hệ thống ghi khoản chi vào ca đang mở, chỉ ghi thêm | |

**Luồng thay thế**
| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 3 | Số tiền vượt ngưỡng nhân viên được tự chi | Quản trị nhập mã PIN để duyệt; hệ thống ghi người duyệt | Bước 4 |
| AF-2 | 5 | Khoản chi là mua nguyên liệu (từ đợt 2) | Hệ thống gợi ý ghi phiếu nhập hàng (KHO-UC-001) gắn với khoản chi này | Kết thúc |

**Luồng ngoại lệ**
| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 3 | Số tiền không hợp lệ hoặc lớn hơn tiền mặt phải có | Báo lỗi, không lưu | Quay lại bước 2 |
| EF-2 | AF-1 | Quản trị không duyệt hoặc PIN sai | Không lưu khoản chi | Điều kiện sau khi thất bại |
| EF-3 | 5 | Ghi sai sau khi đã lưu | Không sửa dòng cũ; nhân viên ghi dòng điều chỉnh kèm lý do | Kết thúc |

### TT-UC-002 — Chốt ca và đối soát quỹ (đầy đủ)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-002 |
| Tác nhân phụ | ACT-001 (xác nhận khi lệch vượt mức) |
| Mục tiêu | Biết ca thu bao nhiêu theo từng nguồn, chi bao nhiêu, đếm thực bao nhiêu, lệch bao nhiêu và vì sao |
| Kích hoạt (Trigger) | Hết ca hoặc đóng cửa |
| Điều kiện trước (Precondition) | Có ca Đang mở; người chốt thuộc danh sách người chịu trách nhiệm ca hoặc có vai trò Quản trị |
| Điều kiện sau khi thành công | Ca ở trạng thái Đã chốt với tiền đầu ca, thu tiền mặt, thu chuyển khoản theo tài khoản nhận, chi, tiền phải có, đếm thực, lệch, lý do lệch, người chốt, giờ; có báo cáo ca |
| Điều kiện sau khi thất bại | Ca vẫn Đang mở; số đếm chưa lưu |
| Ưu tiên · Tần suất | Must · 1–2 lần mỗi ngày |
| Đợt | 1 |
| Trace | TT-BRD-004, TT-BRD-002 |

**Luồng chính**
| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-002 | Nhân viên chọn chốt ca | |
| 2 | Hệ thống | Hệ thống kiểm ca không còn đơn Chờ thanh toán hoặc Chưa thu | |
| 3 | Hệ thống | Hệ thống tính tiền mặt phải có (đầu ca + thu tiền mặt − chi − hoàn tiền) và tổng chuyển khoản theo từng tài khoản nhận | |
| 4 | ACT-002 | Nhân viên đếm tiền mặt và nhập số đếm thực | |
| 5 | Hệ thống | Hệ thống tính lệch = đếm thực − tiền mặt phải có | |
| 6 | ACT-002 | Nhân viên xác nhận chốt | |
| 7 | Hệ thống | Hệ thống ghi ca Đã chốt; ca đã chốt chỉ sửa bằng dòng điều chỉnh có lý do | |
| 8 | Hệ thống | Hệ thống lập báo cáo ca: số đơn, doanh thu theo món, theo hình thức, theo cách trả, khoản chi, lệch | |

**Luồng thay thế**
| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 5 | Lệch khác 0 | Hệ thống bắt nhập lý do; lệch vượt mức cho phép thì quản trị nhập mã PIN để xác nhận. Mức cho phép: TBD (câu 1) | Bước 6 |
| AF-2 | 2 | Còn đơn chưa thu | Hệ thống hiện danh sách; nhân viên thu tiền (DON-UC-001 từ bước 4) hoặc huỷ kèm lý do | Bước 2 |
| AF-3 | 3 | Có khoản chuyển khoản không thấy trên ứng dụng ngân hàng | Nhân viên đánh dấu khoản đó cần kiểm và ghi lý do; hệ thống đưa vào báo cáo ca để quản trị xem | Bước 4 |

**Luồng ngoại lệ**
| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 1 | Người đăng nhập không thuộc người chịu trách nhiệm ca và không phải Quản trị | Từ chối, ghi nhật ký | Điều kiện sau khi thất bại |
| EF-2 | 6 | Mất điện hoặc tắt máy trước khi xác nhận | Ca vẫn Đang mở, khi mở lại làm từ bước 1 | Điều kiện sau khi thất bại |
| EF-3 | AF-1 | Quản trị không có mặt để xác nhận | Hệ thống cho chốt với cờ "chờ quản trị xác nhận lệch"; quản trị xác nhận sau ở CA-UC-004 | Bước 7 |

### TT-UC-003 — Tự xác nhận chuyển khoản (rút gọn)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-004 |
| Tóm tắt | Khi tiền về tài khoản quán, dịch vụ báo biến động số dư gửi số tiền, nội dung, giờ. Hệ thống tìm đơn Chờ thanh toán có mã đơn trong nội dung và đúng số tiền, chuyển đơn sang Đã thu – Chờ pha (DON-UC-001 bước 8). Không khớp mã hoặc lệch số tiền thì hệ thống không tự đổi, đưa khoản tiền vào danh sách cần nhân viên kiểm. Mất internet hoặc dịch vụ không trả lời thì nhân viên xác nhận tay như DON-UC-001/AF-1 |
| Đợt | 3 |
| Trace | TT-BRD-003 |

### CA-UC-001 — Mở ca làm việc (đầy đủ)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-002 |
| Tác nhân phụ | Không có |
| Mục tiêu | Bắt đầu bán với người chịu trách nhiệm và tiền đầu ca đã được ghi |
| Kích hoạt (Trigger) | Đầu ngày hoặc đầu ca |
| Điều kiện trước (Precondition) | Máy quầy không có ca nào Đang mở; người mở có tài khoản ở trạng thái Hoạt động |
| Điều kiện sau khi thành công | Ca ở trạng thái Đang mở với giờ mở, người mở, một hoặc nhiều người chịu trách nhiệm, tiền mặt đầu ca |
| Điều kiện sau khi thất bại | Không có ca mở; không ghi được đơn |
| Ưu tiên · Tần suất | Must · 1–2 lần mỗi ngày |
| Đợt | 1 |
| Trace | CA-BRD-001, TT-BRD-004, CA-BRD-002 |

**Luồng chính**
| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-002 | Nhân viên nhập mã PIN | |
| 2 | Hệ thống | Hệ thống xác định tài khoản và kiểm tài khoản ở trạng thái Hoạt động | TBD (câu 1) |
| 3 | ACT-002 | Nhân viên chọn một hoặc nhiều người chịu trách nhiệm ca | |
| 4 | ACT-002 | Nhân viên đếm và nhập tiền mặt đầu ca | |
| 5 | Hệ thống | Hệ thống so tiền đầu ca với tiền đếm thực của ca chốt trước | |
| 6 | Hệ thống | Hệ thống ghi ca Đang mở và cho phép bán | |

**Luồng thay thế**
| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 5 | Tiền đầu ca khác tiền đếm thực của ca trước | Hệ thống bắt nhập lý do (ví dụ quản trị rút tiền về) | Bước 6 |
| AF-2 | 3 | Chỉ một người làm | Nhân viên giữ mặc định là chính mình | Bước 4 |

**Luồng ngoại lệ**
| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 2 | PIN sai | Báo sai, không mở ca; sai liên tiếp quá số lần cho phép thì khoá nhập PIN một thời gian (TBD, câu 1) | Điều kiện sau khi thất bại |
| EF-2 | 2 | Tài khoản Đã khoá | Từ chối, ghi nhật ký | Điều kiện sau khi thất bại |
| EF-3 | 1 | Còn ca trước Đang mở (quên chốt) | Báo ca chưa chốt; nhân viên chốt ca đó trước (TT-UC-002) | Điều kiện sau khi thất bại |

### CA-UC-002 — Đổi người chịu trách nhiệm (rút gọn)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-002 |
| Tóm tắt | Trong ca, khi có người vào hoặc ra, nhân viên nhập PIN rồi thêm hoặc bớt người trong danh sách chịu trách nhiệm; mỗi thao tác sau đó ghi người đang đăng nhập và danh sách mới. Danh sách không được để trống. Muốn thao tác dưới tên mình, người kia nhập PIN của mình (đổi người đăng nhập mà không đóng ca). Cách quy trách nhiệm khi lệch: TBD (câu 10) |
| Đợt | 1 |
| Trace | CA-BRD-002 |

### CA-UC-003 — Quản lý tài khoản nhân viên (đầy đủ)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tác nhân phụ | ACT-002 (tự đặt PIN) |
| Mục tiêu | Mỗi người dùng máy quầy có tài khoản riêng với vai trò đúng, người nghỉ không dùng được nữa |
| Kích hoạt (Trigger) | Có nhân viên mới, nhân viên nghỉ, quên PIN |
| Điều kiện trước (Precondition) | Đăng nhập vai trò Quản trị |
| Điều kiện sau khi thành công | Tài khoản ở trạng thái Hoạt động hoặc Đã khoá với vai trò Quản trị hoặc Nhân viên; có dòng nhật ký |
| Điều kiện sau khi thất bại | Danh sách tài khoản giữ nguyên |
| Ưu tiên · Tần suất | Must · vài lần mỗi năm |
| Đợt | 1 |
| Trace | CA-BRD-003, CA-BRD-001 |

**Luồng chính**
| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-001 | Quản trị chọn thêm tài khoản, nhập tên và vai trò | |
| 2 | Hệ thống | Hệ thống kiểm tên không trùng tài khoản đang Hoạt động | |
| 3 | ACT-002 | Nhân viên tự nhập mã PIN hai lần | |
| 4 | Hệ thống | Hệ thống kiểm PIN đúng độ dài, hai lần khớp, không trùng PIN tài khoản khác | TBD (câu 1) |
| 5 | Hệ thống | Hệ thống lưu tài khoản Hoạt động, ghi người tạo và giờ | |

**Luồng thay thế**
| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 1 | Quản trị khoá tài khoản người đã nghỉ | Hệ thống chuyển sang Đã khoá; lịch sử thao tác cũ giữ nguyên | Kết thúc |
| AF-2 | 1 | Nhân viên quên PIN | Quản trị chọn đặt lại PIN cho tài khoản đó | Bước 3 |

**Luồng ngoại lệ**
| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 1 | Người đăng nhập không có vai trò Quản trị | Từ chối, ghi nhật ký | Điều kiện sau khi thất bại |
| EF-2 | 4 | PIN không hợp lệ hoặc hai lần không khớp | Báo lỗi | Quay lại bước 3 |
| EF-3 | AF-1 | Khoá tài khoản Quản trị cuối cùng | Từ chối, phải còn ít nhất một Quản trị Hoạt động | Điều kiện sau khi thất bại |

### CA-UC-004 — Tra lịch sử thao tác (đầy đủ)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tác nhân phụ | Không có |
| Mục tiêu | Biết ai làm gì, lúc nào trên một đơn, một dòng kho, một ca |
| Kích hoạt (Trigger) | Quản trị thấy lệch tiền, lệch kho hoặc có khiếu nại |
| Điều kiện trước (Precondition) | Đăng nhập vai trò Quản trị |
| Điều kiện sau khi thành công | Quản trị thấy đủ các thao tác liên quan; dữ liệu không thay đổi |
| Điều kiện sau khi thất bại | Không hiện dữ liệu |
| Ưu tiên · Tần suất | Must · vài lần mỗi tuần |
| Đợt | 1 |
| Trace | CA-BRD-001, CA-BRD-003 |

**Luồng chính**
| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-001 | Quản trị nhập mã đơn, mã dòng kho hoặc chọn một ca | |
| 2 | Hệ thống | Hệ thống tìm bản ghi tương ứng | |
| 3 | Hệ thống | Hệ thống hiện các thao tác theo thời gian: người đăng nhập, người chịu trách nhiệm, giờ, giá trị trước và sau | |
| 4 | ACT-001 | Quản trị xem chi tiết từng thao tác | |

**Luồng thay thế**
| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 1 | Quản trị muốn xem theo người hoặc theo ngày | Quản trị chọn người và khoảng ngày; hệ thống lọc | Bước 3 |
| AF-2 | 4 | Ca chốt đang "chờ quản trị xác nhận lệch" (TT-UC-002/EF-3) | Quản trị nhập mã PIN xác nhận; hệ thống ghi người, giờ xác nhận | Kết thúc |

**Luồng ngoại lệ**
| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 2 | Không tìm thấy mã | Báo không có bản ghi | Quay lại bước 1 |
| EF-2 | 1 | Người đăng nhập không có vai trò Quản trị | Từ chối, ghi nhật ký | Điều kiện sau khi thất bại |

### KHO-UC-001 — Nhập hàng (đầy đủ)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tác nhân phụ | ACT-002 (khi được giao đi mua) |
| Mục tiêu | Ghi hàng mua về theo đơn vị mua và có ngay tồn theo đơn vị gốc |
| Kích hoạt (Trigger) | Hàng mua về quán |
| Điều kiện trước (Precondition) | Mặt hàng có trong danh mục với đơn vị gốc |
| Điều kiện sau khi thành công | Có phiếu nhập với từng dòng: mặt hàng, số lượng và đơn vị mua, lượng quy đổi, giá mua, người, giờ; tồn tính tăng đúng lượng quy đổi |
| Điều kiện sau khi thất bại | Tồn tính không đổi |
| Ưu tiên · Tần suất | Must · 1–2 lần mỗi ngày |
| Đợt | 2 |
| Trace | KHO-BRD-001 |

**Luồng chính**
| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-001 | Quản trị chọn nhập hàng, ghi ngày và nơi mua | |
| 2 | ACT-001 | Quản trị nhập từng mặt hàng: số lượng theo đơn vị mua (trái, kg, túi, lít, cái, ly, ống), tổng tiền; trái cây ghi thêm số trái và tổng kg | |
| 3 | Hệ thống | Hệ thống quy đổi về đơn vị gốc theo bảng quy đổi của mặt hàng | |
| 4 | Hệ thống | Hệ thống hiện lượng quy đổi và đơn giá để quản trị xem lại | |
| 5 | ACT-001 | Quản trị xác nhận | |
| 6 | Hệ thống | Hệ thống ghi phiếu nhập, chỉ ghi thêm; cập nhật giá mua gần nhất cho MENU-UC-003 | KHO-BR-001 |

**Luồng thay thế**
| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 3 | Mặt hàng chưa có quy đổi cho đơn vị mua này | Quản trị khai báo (ví dụ 1 túi = 500 g); hệ thống lưu vào bảng quy đổi | Bước 3 |
| AF-2 | 1 | Tiền mua lấy từ quỹ ca | Hệ thống gắn phiếu nhập với khoản chi (TT-UC-001) | Bước 2 |
| AF-3 | 2 | Nhập thêm ly thuỷ tinh hoặc đồ dùng lại | Hệ thống tăng số đồ sạch ở KHO-UC-006 thay vì tồn nguyên liệu | Bước 4 |

**Luồng ngoại lệ**
| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 2 | Số lượng hoặc tiền không phải số dương | Báo dòng sai | Quay lại bước 2 |
| EF-2 | 6 | Phát hiện nhập sai sau khi lưu | Không sửa dòng cũ; quản trị ghi dòng điều chỉnh kèm lý do | Kết thúc (KHO-BR-001) |

### KHO-UC-002 — Ghi mẻ bán thành phẩm (rút gọn)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-002 |
| Tóm tắt | Nhân viên ghi một mẻ trà ủ, cold brew hoặc syrup: công thức mẻ, thể tích ra thực tế, giờ làm. Hệ thống trừ nguyên liệu đã dùng, tăng tồn bán thành phẩm theo ml và đặt hạn dùng theo loại. Món bán dùng bán thành phẩm thì trừ theo ml. Hết hạn mà còn thì hệ thống nhắc, nhân viên ghi huỷ kèm lý do (KHO-UC-003). Ghi sai thì sửa bằng dòng điều chỉnh (KHO-BR-001) |
| Đợt | 2 |
| Trace | KHO-BRD-003 |

### KHO-UC-003 — Ghi hao hụt, làm lại, món 0 đồng (đầy đủ)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-002 |
| Tác nhân phụ | ACT-001 (duyệt khi vượt ngưỡng) |
| Mục tiêu | Mọi lượng nguyên liệu mất đi ngoài đơn bán đều có lý do và người chịu trách nhiệm |
| Kích hoạt (Trigger) | Đổ vỡ, hỏng, pha lại, mời khách, nhân viên dùng |
| Điều kiện trước (Precondition) | Có ca Đang mở |
| Điều kiện sau khi thành công | Có dòng trừ kho chỉ ghi thêm với loại, lý do, lượng, người, người chịu trách nhiệm, giờ, mã đơn liên quan (nếu có) |
| Điều kiện sau khi thất bại | Tồn tính không đổi |
| Ưu tiên · Tần suất | Must · 1–5 lần mỗi ngày |
| Đợt | 2 (câu 4) |
| Trace | KHO-BRD-004 |

**Luồng chính**
| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-002 | Nhân viên chọn loại: hao hụt hoặc đổ vỡ, làm lại món, món 0 đồng | |
| 2 | ACT-002 | Nhân viên chọn nguyên liệu hoặc món, số lượng, đơn liên quan (nếu làm lại) | |
| 3 | ACT-002 | Nhân viên chọn lý do trong danh sách, ghi thêm nếu cần | |
| 4 | Hệ thống | Hệ thống kiểm có lý do, tính lượng nguyên liệu bị trừ (theo công thức nếu là món) và giá trị | |
| 5 | Hệ thống | Hệ thống so giá trị với ngưỡng cần quản trị duyệt | TBD (câu 1) |
| 6 | Hệ thống | Hệ thống ghi dòng trừ kho, chỉ ghi thêm | KHO-BR-001 |

**Luồng thay thế**
| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 5 | Vượt ngưỡng cần duyệt | Quản trị nhập mã PIN để duyệt; hệ thống ghi người duyệt | Bước 6 |
| AF-2 | 1 | Vỡ ly thuỷ tinh hoặc đồ dùng lại | Ghi ở KHO-UC-006 | Kết thúc |

**Luồng ngoại lệ**
| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 4 | Thiếu lý do | Không cho lưu | Quay lại bước 3 |
| EF-2 | AF-1 | Quản trị không duyệt | Không ghi dòng trừ; nhân viên được báo phải trình bày với quản trị | Điều kiện sau khi thất bại |

### KHO-UC-004 — Đối soát tồn kho (đầy đủ)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tác nhân phụ | ACT-002 (đếm khi được giao) |
| Mục tiêu | Tồn tính khớp tồn thực; mọi chênh lệch vượt mức có lý do và dòng điều chỉnh |
| Kích hoạt (Trigger) | Cuối ngày cho mặt hàng đắt, dễ hỏng; cuối tuần cho mặt hàng còn lại (khảo sát mục 3) |
| Điều kiện trước (Precondition) | Không còn món Chờ pha; mặt hàng có mức lệch cho phép |
| Điều kiện sau khi thành công | Có biên bản đối soát ngày; mỗi mặt hàng lệch có dòng điều chỉnh; mặt hàng lệch vượt mức có lý do |
| Điều kiện sau khi thất bại | Tồn tính không đổi; chưa có biên bản |
| Ưu tiên · Tần suất | Must · 1 lần mỗi ngày |
| Đợt | 2 |
| Trace | KHO-BRD-005 |

**Luồng chính**
| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-001 | Quản trị chọn đối soát | |
| 2 | Hệ thống | Hệ thống lập danh sách mặt hàng cần đếm hôm nay | |
| 3 | ACT-001 | Quản trị nhập số đếm thực theo đơn vị gốc hoặc đơn vị mua | |
| 4 | Hệ thống | Hệ thống quy đổi và tính chênh lệch từng mặt hàng so với tồn tính | |
| 5 | Hệ thống | Hệ thống đánh dấu mặt hàng có chênh lệch vượt mức cho phép | KHO-BR-002 |
| 6 | ACT-001 | Quản trị nhập lý do cho từng mặt hàng được đánh dấu | KHO-BR-002 |
| 7 | ACT-001 | Quản trị xác nhận | |
| 8 | Hệ thống | Hệ thống ghi dòng điều chỉnh cho mọi mặt hàng lệch, không sửa dòng cũ, và lưu biên bản | KHO-BR-001 |

**Luồng thay thế**
| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 2 | Quản trị muốn đếm thêm mặt hàng ngoài danh sách | Quản trị thêm mặt hàng | Bước 3 |
| AF-2 | 5 | Không mặt hàng nào lệch | Hệ thống lưu biên bản không lệch | Kết thúc |
| AF-3 | 3 | Bán thành phẩm hết hạn khi đếm | Ghi huỷ theo KHO-UC-003 rồi đếm phần còn lại | Bước 3 |

**Luồng ngoại lệ**
| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 7 | Còn mặt hàng vượt mức chưa có lý do | Không cho xác nhận | Quay lại bước 6 |
| EF-2 | 1 | Còn món Chờ pha | Báo tồn tính chưa trừ hết; quản trị chờ pha xong | Điều kiện sau khi thất bại |

### KHO-UC-005 — Xem cảnh báo sắp hết (rút gọn)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tóm tắt | Quản trị đặt mức tối thiểu cho từng mặt hàng. Khi tồn tính xuống tới mức đó hoặc bán thành phẩm sắp hết hạn, hệ thống hiện cảnh báo trên máy quầy và đưa vào danh sách cần mua (mặt hàng, tồn, mức tối thiểu, lượng gợi ý). Mặt hàng chưa đặt mức thì không cảnh báo và được liệt kê là "chưa đặt mức" |
| Đợt | 2 |
| Trace | KHO-BRD-006 |

### KHO-UC-006 — Theo dõi đồ dùng lại (rút gọn)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-002 |
| Tóm tắt | Ly thuỷ tinh, thìa không trừ theo đơn. Nhân viên ghi số đồ chuyển từ chờ rửa sang sạch sau khi rửa, ghi vỡ kèm lý do; quản trị ghi nhập thêm (KHO-UC-001/AF-3). Hệ thống giữ số sạch, đang dùng hoặc chờ rửa, đã vỡ, đã nhập thêm cho từng loại. Ly, ống mang đi là hàng dùng một lần: trừ theo đơn như nguyên liệu, không thuộc UC này. Số đếm cuối ngày khác số tính thì xử lý như KHO-UC-004 |
| Đợt | 2 |
| Trace | KHO-BRD-007 |

### KH-UC-001 — Đăng ký khách tích điểm (rút gọn)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-002 |
| Tóm tắt | Nhân viên nói mục đích lưu tên, số điện thoại (chỉ để tích điểm) và hỏi khách (ACT-003) có đồng ý không. Khách đồng ý thì nhân viên nhập tên, số điện thoại; hệ thống ghi thời điểm, người ghi nhận đồng ý (KH-BR-001). Khách không đồng ý thì không lưu gì. Số điện thoại đã có thì hệ thống báo và dùng khách cũ |
| Đợt | 3 |
| Trace | KH-BRD-001 |

### KH-UC-002 — Tích và đổi điểm (rút gọn)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-002 |
| Tóm tắt | Khi đơn gắn với khách (DON-UC-001/AF-5) được thu tiền, hệ thống cộng số ly theo cấu hình hiện hành (KH-UC-003). Khi số ly đủ mức đổi, hệ thống báo; khách muốn đổi thì nhân viên chọn món thưởng, hệ thống ghi món 0 đồng lý do "đổi thưởng" và trừ số ly. Đơn bị huỷ thì số ly đã cộng bị trừ lại. Món đổi được và hạn dùng điểm: TBD (câu 9) |
| Đợt | 3 |
| Trace | KH-BRD-001, KH-BRD-002 |

### KH-UC-003 — Cấu hình số ly đổi thưởng (rút gọn)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tóm tắt | Quản trị đặt số ly cần tích để đổi một phần thưởng và (nếu có) nhóm món được tính. Hệ thống kiểm số ly là số nguyên dương, lưu cấu hình mới có ngày hiệu lực, giữ lịch sử cấu hình cũ; điểm đã tích không bị tính lại. Không cần sửa phần mềm khi đổi số ly |
| Đợt | 3 |
| Trace | KH-BRD-002 |

### KH-UC-004 — Xoá dữ liệu khách (rút gọn)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tóm tắt | Khách yêu cầu xoá. Quản trị tìm theo số điện thoại và xác nhận xoá; hệ thống xoá tên, số điện thoại và điểm, đơn cũ chỉ giữ dạng "khách đã xoá" để không lệch doanh thu, ghi nhật ký người xoá và giờ (KH-BR-001). Không tìm thấy thì báo không có dữ liệu |
| Đợt | 3 |
| Trace | KH-BRD-001 |

## 5. Câu hỏi mở
| # | Câu hỏi | Liên quan tới (UC / bước) | Hỏi ai (SH) | Hạn | Trả lời |
|---|---|---|---|---|---|
| 1 | DOC-04 (BA-03) cần đặt ID BR cho các quy tắc đang ghi TBD: độ dài PIN và số lần sai trước khi khoá; ngưỡng chi nhân viên được tự quyết; mức lệch quỹ cho phép; ngưỡng hao hụt, làm lại, món 0 đồng cần quản trị duyệt. Có ID thì cập nhật DOC-05 | CA-UC-001 bước 2, EF-1; CA-UC-003 bước 4; TT-UC-001 bước 3; TT-UC-002/AF-1; KHO-UC-003 bước 5 | Chủ quán; BA-03 | 2027-01-10 | |
| 2 | Ngoại lệ của "thu tiền trước khi pha": ai được cho khách trả sau, trong trường hợp nào (khách quen, nhóm đông)? | DON-UC-001/AF-4 | Chủ quán | 2027-01-10 | |
| 3 | Huỷ món đã thu tiền: nhân viên tự hoàn tiền mặt từ quỹ ca hay cần quản trị duyệt? | DON-UC-002/AF-3 | Chủ quán | 2027-01-10 | |
| 4 | Ghi làm lại, món 0 đồng có cần ngay đợt 1 (chỉ ghi lý do, chưa trừ kho) không, hay đợi đợt 2? | KHO-UC-003 | Chủ quán | 2027-01-10 | |
| 5 | Mã khuyến mãi làm ở đợt nào? DOC-03 mục 3.1 chưa ghi; đề xuất đợt 3 | MENU-UC-004 | Chủ quán | 2027-01-10 | |
| 6 | Trạng thái bàn (giờ vào, giờ ra) làm ngay đợt 1? Đề xuất đợt 1 vì chỉ gắn số bàn khi ghi đơn | DON-UC-003 | Chủ quán | 2027-01-10 | |
| 7 | Có cần một đơn trả bằng hai cách (một phần tiền mặt, một phần chuyển khoản) không? Hiện chưa có luồng | DON-UC-001 bước 4 | Chủ quán | 2027-01-10 | |
| 8 | "Báo cáo ngày" (DOC-03 mục 3.1, đợt 1) chưa có BRD riêng; tạm gộp vào báo cáo ca. Có cần thêm BRD qua CR không? | TT-UC-002 bước 8 | Chủ quán | 2027-01-10 | |
| 9 | Đổi thưởng được món nào; số ly đã tích có hết hạn không? | KH-UC-002 | Chủ quán | 2027-06-30 | |
| 10 | Ca có nhiều người chịu trách nhiệm: lệch quỹ, lệch kho tính cho cả nhóm hay cho người đăng nhập lúc thao tác? | CA-UC-002; TT-UC-002/AF-1 | Chủ quán | 2027-01-10 | |
| 11 | Đơn khách gửi qua QR bàn: khách chuyển khoản trên điện thoại trước, hay nhân viên thu tại bàn khi xác nhận? | DON-UC-004 | Chủ quán | 2027-06-30 | |
