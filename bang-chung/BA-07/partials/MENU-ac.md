## Danh mục AC — MENU
| ID | Tên kịch bản | Loại (đúng / sai / biên / ngoại lệ) | Ưu tiên (MoSCoW) | Trace (FR, BR, UC) | Duyệt |
|---|---|---|---|---|---|
| MENU-AC-001 | Hiện đủ thông tin hiện tại của món Cà phê sữa | đúng | Must | MENU-FR-001, MENU-BR-001, MENU-UC-001 | |
| MENU-AC-002 | Món chỉ bán tại quán hiện giá mang đi để trống | biên | Must | MENU-FR-001, MENU-BR-001, MENU-UC-001 | |
| MENU-AC-003 | Món Tạm ngừng, chưa có ảnh hiện đúng trạng thái | biên | Must | MENU-FR-001, MENU-UC-001 | |
| MENU-AC-004 | Nhận món mới có tên, nhóm, hai giá hợp lệ | đúng | Must | MENU-FR-002, MENU-BR-001, MENU-UC-001 | |
| MENU-AC-005 | Từ chối tên trùng món đang bán | sai | Must | MENU-FR-002, MENU-BR-001, MENU-UC-001 | |
| MENU-AC-006 | Từ chối giá âm | sai | Must | MENU-FR-002, MENU-BR-001, MENU-UC-001 | |
| MENU-AC-007 | Từ chối giá không phải số nguyên | sai | Must | MENU-FR-002, MENU-BR-001, MENU-UC-001 | |
| MENU-AC-008 | Từ chối khi cả hai giá đều để trống | sai | Must | MENU-FR-002, MENU-BR-001, MENU-UC-001 | |
| MENU-AC-009 | Nhận giá 0đ và chỉ một hình thức có giá | biên | Must | MENU-FR-002, MENU-BR-001, MENU-UC-001 | |
| MENU-AC-010 | Lưu món mới ở trạng thái Đang bán | đúng | Must | MENU-FR-003, MENU-BR-001, MENU-UC-001 | |
| MENU-AC-011 | Dòng món thêm trước giờ đổi giá giữ giá cũ | biên | Must | MENU-FR-003, MENU-BR-001, MENU-UC-001 | |
| MENU-AC-012 | Dòng món thêm sau giờ đổi giá lấy giá mới | biên | Must | MENU-FR-003, MENU-BR-001, MENU-UC-001 | |
| MENU-AC-013 | Mất điện giữa lúc lưu món không lưu phần nào | ngoại lệ | Must | MENU-FR-003, MENU-UC-001 | |
| MENU-AC-014 | Đổi cả hai giá ghi hai dòng nhật ký | đúng | Must | MENU-FR-004, CA-BR-001, MENU-UC-001 | |
| MENU-AC-015 | Chỉ đổi giá mang đi ghi đúng một dòng nhật ký | biên | Must | MENU-FR-004, CA-BR-001, MENU-UC-001 | |
| MENU-AC-016 | Lưu món không đổi giá thì không ghi dòng đổi giá | biên | Must | MENU-FR-004, CA-BR-001, MENU-UC-001 | |
| MENU-AC-017 | Đơn tại quán thêm được món chỉ có giá tại quán | đúng | Must | MENU-FR-005, MENU-BR-001, MENU-UC-001 | |
| MENU-AC-018 | Đơn mang đi không thêm được món chỉ có giá tại quán | sai | Must | MENU-FR-005, MENU-BR-001, MENU-UC-001 | |
| MENU-AC-019 | Quản trị tạm ngừng món, món không còn để chọn khi ghi đơn | đúng | Must | MENU-FR-006, CA-BR-003, MENU-UC-001 | |
| MENU-AC-020 | Nhân viên được cấp việc 1 tạm ngừng được món | biên | Must | MENU-FR-006, CA-BR-003, MENU-UC-001 | |
| MENU-AC-021 | Nhân viên không có quyền bị từ chối tạm ngừng | sai | Must | MENU-FR-006, CA-BR-003, MENU-UC-001 | |
| MENU-AC-022 | Hiện công thức đang dùng theo từng hình thức bán | đúng | Must | MENU-FR-008, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-023 | Món chưa có công thức hiện bảng trống để khai báo | ngoại lệ | Must | MENU-FR-008, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-024 | Chỉ hiện phiên bản công thức đang dùng, không hiện bản cũ | biên | Must | MENU-FR-008, MENU-BR-003, MENU-UC-002 | |
| MENU-AC-025 | Nhận công thức đủ dòng, đủ bước cho cả hai hình thức | đúng | Must | MENU-FR-009, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-026 | Từ chối lượng bằng 0 | biên | Must | MENU-FR-009, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-027 | Từ chối lượng âm | sai | Must | MENU-FR-009, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-028 | Nhận lượng thập phân nhỏ và số trái lẻ | biên | Must | MENU-FR-009, MENU-BR-002, KHO-BR-005, MENU-UC-002 | |
| MENU-AC-029 | Từ chối khi thiếu dòng nguyên liệu cho hình thức mang đi có giá | sai | Must | MENU-FR-009, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-030 | Hình thức không có giá không bắt buộc có dòng nguyên liệu | biên | Must | MENU-FR-009, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-031 | Từ chối công thức thiếu bước làm | sai | Must | MENU-FR-009, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-032 | Từ chối nguyên liệu không có trong danh mục | sai | Must | MENU-FR-009, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-033 | Lưu công thức tạo phiên bản mới, ghi người, giờ | đúng | Must | MENU-FR-010, MENU-BR-003, MENU-UC-002 | |
| MENU-AC-034 | Đơn bán trước giờ lưu giữ phiên bản cũ khi pha | biên | Must | MENU-FR-010, MENU-BR-003, MENU-UC-002 | |
| MENU-AC-035 | Đơn bán sau giờ lưu dùng phiên bản mới | đúng | Must | MENU-FR-010, MENU-BR-003, MENU-UC-002 | |
| MENU-AC-036 | Chỉ đổi giá cộng thêm của tuỳ chọn cũng tạo phiên bản mới | biên | Must | MENU-FR-010, MENU-BR-006, MENU-UC-002 | |
| MENU-AC-037 | Mất điện giữa lúc lưu công thức giữ phiên bản cũ | ngoại lệ | Must | MENU-FR-010, MENU-UC-002 | |
| MENU-AC-038 | Sau khi lưu công thức hiện danh sách món đang bán thiếu công thức | đúng | Must | MENU-FR-011, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-039 | Món chỉ thiếu công thức cho một hình thức có giá vẫn vào danh sách | biên | Must | MENU-FR-011, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-040 | Món Tạm ngừng không vào danh sách thiếu công thức | biên | Must | MENU-FR-011, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-041 | Không còn món thiếu công thức thì không hiện cảnh báo | biên | Must | MENU-FR-011, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-042 | Khai báo nguyên liệu mới có dấu topping | đúng | Must | MENU-FR-012, KHO-BR-003, DON-BR-008, MENU-UC-002 | |
| MENU-AC-043 | Nhân viên không có việc 6 bị từ chối khai báo nguyên liệu | sai | Must | MENU-FR-012, KHO-BR-003, MENU-UC-002 | |
| MENU-AC-044 | Từ chối tên nguyên liệu trùng | sai | Must | MENU-FR-012, KHO-BR-003, MENU-UC-002 | |
| MENU-AC-045 | Từ chối nguyên liệu chưa chọn đơn vị gốc | sai | Must | MENU-FR-012, KHO-BR-003, MENU-UC-002 | |
| MENU-AC-046 | Không đổi được đơn vị gốc của nguyên liệu đã có dòng kho | ngoại lệ | Must | MENU-FR-012, KHO-BR-003, MENU-UC-002 | |
| MENU-AC-047 | Đổi được đơn vị gốc của nguyên liệu chưa có dòng kho | biên | Must | MENU-FR-012, KHO-BR-003, MENU-UC-002 | |
| MENU-AC-048 | Món "không cần công thức" gắn mặt hàng kho, rời danh sách thiếu | đúng | Must | MENU-FR-013, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-049 | Bỏ dấu "không cần công thức" thì món trở lại danh sách thiếu | biên | Must | MENU-FR-013, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-050 | Đánh dấu "không cần công thức" mà chưa chọn mặt hàng kho | ngoại lệ | Must | MENU-FR-013, MENU-BR-002, MENU-UC-002 | |
| MENU-AC-051 | Khai báo nhóm chọn một có lựa chọn mặc định | đúng | Must | MENU-FR-014, MENU-BR-006, MENU-UC-002 | |
| MENU-AC-052 | Khai báo nhóm chọn nhiều có giá cộng thêm | đúng | Must | MENU-FR-014, MENU-BR-006, MENU-UC-002 | |
| MENU-AC-053 | Nhận lượng một chữ số thập phân và giá cộng thêm 0đ | biên | Must | MENU-FR-014, MENU-BR-006, MENU-UC-002 | |
| MENU-AC-054 | Từ chối lượng có hai chữ số thập phân | sai | Must | MENU-FR-014, MENU-BR-006, MENU-UC-002 | |
| MENU-AC-055 | Từ chối giá cộng thêm âm | sai | Must | MENU-FR-014, MENU-BR-006, MENU-UC-002 | |
| MENU-AC-056 | Từ chối giá cộng thêm không phải số nguyên | sai | Must | MENU-FR-014, MENU-BR-006, MENU-UC-002 | |
| MENU-AC-057 | Quản trị báo hết nguyên liệu, ghi người, giờ | đúng | Must | MENU-FR-015, MENU-BR-007, MENU-UC-005 | |
| MENU-AC-058 | Nhân viên chưa được cấp quyền nào vẫn báo hết món được | biên | Must | MENU-FR-015, MENU-BR-007, MENU-UC-005 | |
| MENU-AC-059 | Chặn thêm món đang báo hết vào đơn | đúng | Must | MENU-FR-016, MENU-BR-007, MENU-UC-005, DON-UC-001 | |
| MENU-AC-060 | Dòng món đã có trong đơn đang ghi trước lúc báo hết giữ nguyên | ngoại lệ | Must | MENU-FR-016, MENU-BR-007, MENU-UC-005 | |
| MENU-AC-061 | Đơn đã thu chờ pha trước lúc báo hết vẫn ở hàng chờ pha | ngoại lệ | Must | MENU-FR-016, MENU-BR-007, MENU-UC-005 | |
| MENU-AC-062 | Cảnh báo thiếu nguyên liệu, vẫn cho thêm món | đúng | Must | MENU-FR-017, MENU-BR-007, DON-BR-008, DON-UC-001 | |
| MENU-AC-063 | Món không dùng nguyên liệu đang hết không bị cảnh báo | biên | Must | MENU-FR-017, MENU-BR-007, DON-UC-001 | |
| MENU-AC-064 | Quản trị mở bán lại món, món thêm được vào đơn | đúng | Must | MENU-FR-018, MENU-BR-007, MENU-UC-005 | |
| MENU-AC-065 | Nhân viên được cấp việc 4 mở bán lại nguyên liệu | đúng | Must | MENU-FR-018, MENU-BR-007, CA-BR-003, MENU-UC-005 | |
| MENU-AC-066 | Nhân viên không có quyền mở bán lại bị từ chối | sai | Must | MENU-FR-018, MENU-BR-007, CA-BR-003, MENU-UC-005 | |

## Kịch bản — MENU

Dữ liệu chung (dữ liệu giả, quán HIÊN, ngày 08/12/2026):
- Người dùng: **Hiên** (vai trò Quản trị); **Lan** (nhân viên, chưa được cấp quyền nào); **Minh** (nhân viên, được cấp việc 1 "khai báo, sửa, tạm ngừng món", 2 "sửa giá", 3 "sửa công thức, tuỳ chọn gia giảm", 4 "mở bán lại", 6 "khai báo nguyên liệu" theo DOC-04 CA-BR-003).
- Ca: Ca 2 (13:00–18:00) ngày 08/12/2026 đang mở trên máy quầy, trừ khi kịch bản ghi khác.
- Món: Cà phê sữa (nhóm Cà phê, tại quán 25.000đ, mang đi 22.000đ, Đang bán); Bạc xỉu (nhóm Cà phê, 28.000đ / 25.000đ, Đang bán); Trà đào (nhóm Trà, 30.000đ / 28.000đ, Đang bán); Trà vải (nhóm Trà, 30.000đ / 28.000đ, Đang bán); Sinh tố bơ (nhóm Sinh tố, tại quán 35.000đ, mang đi để trống, Đang bán); Nước ép ổi (nhóm Nước ép, 30.000đ / 28.000đ, Đang bán); Cà phê trứng (nhóm Cà phê, 32.000đ / 30.000đ, Tạm ngừng); Nước suối Lavie (nhóm Đóng chai, 10.000đ / 10.000đ, Đang bán).
- Nguyên liệu trong danh mục: Cà phê bột (g), Sữa đặc (ml), Trà ủ (ml), Siro đào (ml), Đào ngâm (cái), Siro đường (ml), Ổi (trái, đổi ra g theo lô), Ly nhựa mang đi (cái), Ống hút (cái), Thạch dừa (g). Mặt hàng kho: Nước suối Lavie chai (cái).
- Mã đơn theo dạng ngày tạo + số thứ tự (DOC-04 DON-BR-003), ví dụ 081226-021.

### MENU-AC-001 — Hiện đủ thông tin hiện tại của món Cà phê sữa (MENU-FR-001)
```gherkin
Cho trước món "Cà phê sữa" thuộc nhóm "Cà phê", giá tại quán 25.000đ, giá mang đi 22.000đ, có 2 ảnh, trạng thái Đang bán
  Và Hiên đang đăng nhập vai trò Quản trị, ở màn Món và giá
Khi Hiên chọn món "Cà phê sữa"
Thì màn hiện Tên "Cà phê sữa", Nhóm món "Cà phê", Giá tại quán "25.000đ", Giá mang đi "22.000đ"
  Và hiện đủ 2 ảnh của món
  Và hiện trạng thái "Đang bán"
```

### MENU-AC-002 — Món chỉ bán tại quán hiện giá mang đi để trống (MENU-FR-001)
```gherkin
Cho trước món "Sinh tố bơ" nhóm "Sinh tố", giá tại quán 35.000đ, giá mang đi để trống, trạng thái Đang bán
Khi Hiên chọn món "Sinh tố bơ" ở màn Món và giá
Thì Giá tại quán hiện "35.000đ"
  Và ô Giá mang đi hiện trống, không hiện "0đ"
  Và trạng thái hiện "Đang bán"
```

### MENU-AC-003 — Món Tạm ngừng, chưa có ảnh hiện đúng trạng thái (MENU-FR-001)
```gherkin
Cho trước món "Cà phê trứng" nhóm "Cà phê", giá tại quán 32.000đ, giá mang đi 30.000đ, chưa có ảnh, trạng thái Tạm ngừng
Khi Hiên chọn món "Cà phê trứng" ở màn Món và giá
Thì màn hiện Tên, Nhóm món, hai giá đúng như đã lưu
  Và phần ảnh hiện trống, không hiện ảnh của món khác
  Và trạng thái hiện "Tạm ngừng"
```

### MENU-AC-004 — Nhận món mới có tên, nhóm, hai giá hợp lệ (MENU-FR-002)
```gherkin
Cho trước menu chưa có món nào tên "Cà phê muối"
  Và Hiên đang thêm món mới, đã nhập Tên "Cà phê muối", Nhóm món "Cà phê", Giá tại quán "29000", Giá mang đi "27000"
Khi Hiên xác nhận lưu
Thì không ô nào bị tô đỏ, không hiện thông báo lỗi
  Và menu có món "Cà phê muối" với giá tại quán 29.000đ, giá mang đi 27.000đ
```

### MENU-AC-005 — Từ chối tên trùng món đang bán (MENU-FR-002)
```gherkin
Cho trước món "Cà phê sữa" đang ở trạng thái Đang bán
  Và Hiên đang thêm món mới, nhập Tên "Cà phê sữa", Nhóm món "Cà phê", Giá tại quán "26000", Giá mang đi "23000"
Khi Hiên xác nhận lưu
Thì món mới không được lưu; menu vẫn chỉ có một món "Cà phê sữa" giá 25.000đ / 22.000đ
  Và ô Tên món tô đỏ
  Và hiện thông báo "Tên đã có hoặc giá không hợp lệ."
```

### MENU-AC-006 — Từ chối giá âm (MENU-FR-002)
```gherkin
Cho trước Hiên đang sửa món "Bạc xỉu" (giá tại quán 28.000đ, mang đi 25.000đ)
  Và Hiên nhập Giá mang đi "-5000"
Khi Hiên xác nhận lưu
Thì giá của "Bạc xỉu" giữ nguyên 28.000đ / 25.000đ
  Và ô Giá mang đi tô đỏ
  Và hiện thông báo "Tên đã có hoặc giá không hợp lệ."
```

### MENU-AC-007 — Từ chối giá không phải số nguyên (MENU-FR-002)
```gherkin
Cho trước Hiên đang sửa món "Trà đào" (giá tại quán 30.000đ, mang đi 28.000đ)
  Và Hiên nhập Giá tại quán "30500,5"
Khi Hiên xác nhận lưu
Thì giá của "Trà đào" giữ nguyên 30.000đ / 28.000đ
  Và ô Giá tại quán tô đỏ
  Và hiện thông báo "Tên đã có hoặc giá không hợp lệ."
```

### MENU-AC-008 — Từ chối khi cả hai giá đều để trống (MENU-FR-002)
```gherkin
Cho trước Hiên đang thêm món mới, nhập Tên "Trà gừng", Nhóm món "Trà", để trống Giá tại quán và Giá mang đi
Khi Hiên xác nhận lưu
Thì menu không có món "Trà gừng"
  Và hai ô giá tô đỏ
  Và hiện thông báo "Tên đã có hoặc giá không hợp lệ."
```

### MENU-AC-009 — Nhận giá 0đ và chỉ một hình thức có giá (MENU-FR-002)
```gherkin
Cho trước Hiên đang thêm món mới, nhập Tên "Trà đá", Nhóm món "Trà", Giá tại quán "0", để trống Giá mang đi
Khi Hiên xác nhận lưu
Thì không hiện thông báo lỗi
  Và menu có món "Trà đá" với giá tại quán 0đ, giá mang đi để trống
```

### MENU-AC-010 — Lưu món mới ở trạng thái Đang bán (MENU-FR-003)
```gherkin
Cho trước Hiên đã nhập món mới "Cà phê muối", nhóm "Cà phê", giá tại quán 29.000đ, giá mang đi 27.000đ, dữ liệu qua kiểm
Khi Hiên xác nhận lưu lúc 14:05 ngày 08/12/2026
Thì "Cà phê muối" có trạng thái "Đang bán" ở màn Món và giá
  Và ở màn Bán hàng, đơn tại quán chọn được "Cà phê muối" với giá 29.000đ
```

### MENU-AC-011 — Dòng món thêm trước giờ đổi giá giữ giá cũ (MENU-FR-003)
```gherkin
Cho trước Lan đang ghi đơn tại quán bàn 4, chưa thu tiền, đã thêm dòng "1 × Cà phê sữa" giá 25.000đ lúc 13:58
  Và đơn 071226-015 đã thu ngày 07/12/2026 có dòng "1 × Cà phê sữa" tại quán 25.000đ
Khi Hiên lưu giá tại quán mới của "Cà phê sữa" là 27.000đ lúc 14:00
Thì dòng "1 × Cà phê sữa" thêm lúc 13:58 trong đơn của Lan vẫn ghi 25.000đ
  Và đơn 071226-015 đã thu ngày 07/12/2026 có "Cà phê sữa" 25.000đ không đổi
```

### MENU-AC-012 — Dòng món thêm sau giờ đổi giá lấy giá mới (MENU-FR-003)
```gherkin
Cho trước giá tại quán của "Cà phê sữa" đã đổi từ 25.000đ thành 27.000đ lúc 14:00
  Và đơn tại quán bàn 4 của Lan (chưa thu) đã có dòng "1 × Cà phê sữa" 25.000đ thêm lúc 13:58
Khi Lan thêm dòng thứ hai "1 × Cà phê sữa" vào cùng đơn lúc 14:01
Thì dòng mới ghi giá 27.000đ
  Và dòng thêm lúc 13:58 vẫn ghi 25.000đ
  Và số phải trả của đơn là 52.000đ
```

### MENU-AC-013 — Mất điện giữa lúc lưu món không lưu phần nào (MENU-FR-003)
```gherkin
Cho trước "Bạc xỉu" có giá 28.000đ / 25.000đ
  Và Hiên đã nhập giá mới 30.000đ / 27.000đ và xác nhận lưu
Khi máy quầy mất điện trước khi việc lưu hoàn tất, rồi khởi động lại
Thì "Bạc xỉu" có giá 28.000đ / 25.000đ (không lưu một nửa, ví dụ 30.000đ / 25.000đ)
  Và không có dòng nhật ký đổi giá nào của "Bạc xỉu" sau giờ mất điện
```

### MENU-AC-014 — Đổi cả hai giá ghi hai dòng nhật ký (MENU-FR-004)
```gherkin
Cho trước "Trà đào" có giá tại quán 30.000đ, mang đi 28.000đ
Khi Hiên lưu giá mới 32.000đ / 30.000đ lúc 14:10 ngày 08/12/2026
Thì lịch sử thao tác (màn Lịch sử thao tác) có đúng 2 dòng đổi giá mới:
  | Món     | Hình thức | Giá cũ  | Giá mới | Người | Giờ                |
  | Trà đào | Tại quán  | 30.000đ | 32.000đ | Hiên  | 14:10 08/12/2026   |
  | Trà đào | Mang đi   | 28.000đ | 30.000đ | Hiên  | 14:10 08/12/2026   |
  # Cách tra (theo ca, đơn hay mã dòng kho) chưa rõ: câu hỏi 11
```

### MENU-AC-015 — Chỉ đổi giá mang đi ghi đúng một dòng nhật ký (MENU-FR-004)
```gherkin
Cho trước "Nước ép ổi" có giá tại quán 30.000đ, mang đi 28.000đ
Khi Minh (có việc 2 "sửa giá") lưu giá mang đi mới 26.000đ, giữ giá tại quán 30.000đ, lúc 15:20
Thì lịch sử thao tác có đúng 1 dòng đổi giá mới: "Nước ép ổi", Mang đi, 28.000đ → 26.000đ, Minh, 15:20 08/12/2026
  Và không có dòng đổi giá nào cho hình thức Tại quán của "Nước ép ổi"
```

### MENU-AC-016 — Lưu món không đổi giá thì không ghi dòng đổi giá (MENU-FR-004)
```gherkin
Cho trước "Bạc xỉu" có giá 28.000đ / 25.000đ và nhóm "Cà phê"
Khi Hiên đổi nhóm món của "Bạc xỉu" thành "Đặc biệt", giữ nguyên hai giá, và lưu lúc 15:30
Thì lịch sử thao tác không có dòng đổi giá nào của "Bạc xỉu" lúc 15:30
```

### MENU-AC-017 — Đơn tại quán thêm được món chỉ có giá tại quán (MENU-FR-005)
```gherkin
Cho trước "Sinh tố bơ" có giá tại quán 35.000đ, giá mang đi để trống, có công thức tại quán hợp lệ, không bị báo hết
  Và Lan đang ghi đơn hình thức "Tại quán", bàn 2
Khi Lan chọn "1 × Sinh tố bơ"
Thì đơn có dòng "1 × Sinh tố bơ" giá 35.000đ
```

### MENU-AC-018 — Đơn mang đi không thêm được món chỉ có giá tại quán (MENU-FR-005)
```gherkin
Cho trước "Sinh tố bơ" có giá tại quán 35.000đ, giá mang đi để trống
  Và Lan đang ghi đơn hình thức "Mang đi"
Khi Lan tìm "Sinh tố bơ" để thêm vào đơn
Thì "Sinh tố bơ" không chọn được cho đơn mang đi
  Và đơn không có dòng "Sinh tố bơ"
  # Ẩn món hay hiện mờ kèm thông báo: chưa rõ, câu hỏi 8
```

### MENU-AC-019 — Quản trị tạm ngừng món, món không còn để chọn khi ghi đơn (MENU-FR-006)
```gherkin
Cho trước "Trà vải" đang ở trạng thái Đang bán
Khi Hiên chọn tạm ngừng "Trà vải" lúc 16:00
Thì "Trà vải" có trạng thái "Tạm ngừng" ở màn Món và giá
  Và ở màn Bán hàng, "Trà vải" không hiện trong danh sách món để chọn
  Và đơn 081226-009 đã bán lúc 09:15 vẫn hiện dòng "1 × Trà vải" 30.000đ
```

### MENU-AC-020 — Nhân viên được cấp việc 1 tạm ngừng được món (MENU-FR-006)
```gherkin
Cho trước "Nước ép ổi" đang ở trạng thái Đang bán
  Và Minh đang đăng nhập, được cấp việc 1 "khai báo, sửa, tạm ngừng món"
Khi Minh chọn tạm ngừng "Nước ép ổi"
Thì "Nước ép ổi" có trạng thái "Tạm ngừng"
  Và ở màn Bán hàng, "Nước ép ổi" không hiện để chọn
```

### MENU-AC-021 — Nhân viên không có quyền bị từ chối tạm ngừng (MENU-FR-006)
```gherkin
Cho trước "Bạc xỉu" đang ở trạng thái Đang bán
  Và Lan đang đăng nhập, không được cấp việc 1
Khi Lan thử tạm ngừng "Bạc xỉu"
Thì "Bạc xỉu" vẫn ở trạng thái "Đang bán" và vẫn chọn được ở màn Bán hàng
  Và hiện thông báo "Bạn không có quyền làm việc này."
  Và lịch sử thao tác có dòng ghi lần thử tạm ngừng "Bạc xỉu" của Lan kèm giờ
  # Lệnh bị ẩn với Lan hay hiện rồi báo lỗi: câu hỏi 12
```

### MENU-AC-022 — Hiện công thức đang dùng theo từng hình thức bán (MENU-FR-008)
```gherkin
Cho trước "Trà đào" có công thức phiên bản 2 đang dùng:
  | Hình thức | Nguyên liệu      | Lượng    |
  | Tại quán  | Trà ủ            | 150 ml   |
  | Tại quán  | Siro đào         | 20 ml    |
  | Tại quán  | Đào ngâm         | 2 cái    |
  | Mang đi   | Trà ủ            | 150 ml   |
  | Mang đi   | Siro đào         | 20 ml    |
  | Mang đi   | Đào ngâm         | 2 cái    |
  | Mang đi   | Ly nhựa mang đi  | 1 cái    |
  | Mang đi   | Ống hút          | 1 cái    |
  Và bước làm "1. Rót trà ủ và siro đào. 2. Lắc với đá. 3. Thêm đào ngâm."
  Và nhóm tuỳ chọn "Đường" (chọn một), "Đá" (chọn một), "Topping" (chọn nhiều)
Khi Hiên mở công thức của "Trà đào"
Thì màn hiện bảng nguyên liệu tách riêng Tại quán (3 dòng) và Mang đi (5 dòng) đúng lượng như trên
  Và hiện đủ 3 bước làm
  Và hiện 3 nhóm tuỳ chọn "Đường", "Đá", "Topping" kèm kiểu chọn
```

### MENU-AC-023 — Món chưa có công thức hiện bảng trống để khai báo (MENU-FR-008)
```gherkin
Cho trước "Bạc xỉu" Đang bán, chưa có phiên bản công thức nào
Khi Hiên mở công thức của "Bạc xỉu"
Thì màn hiện bảng nguyên liệu trống cho Tại quán và Mang đi, ô bước làm trống
  Và không hiện công thức của món khác
```

### MENU-AC-024 — Chỉ hiện phiên bản công thức đang dùng, không hiện bản cũ (MENU-FR-008)
```gherkin
Cho trước "Cà phê sữa" có phiên bản 2 (Cà phê bột 18 g, Sữa đặc 20 ml) lưu ngày 01/12/2026
  Và phiên bản 3 (Cà phê bột 20 g, Sữa đặc 20 ml) lưu lúc 10:15 ngày 08/12/2026
Khi Hiên mở công thức của "Cà phê sữa" lúc 11:00 ngày 08/12/2026
Thì màn hiện "Cà phê bột 20 g", "Sữa đặc 20 ml" của phiên bản 3
  Và không hiện "Cà phê bột 18 g"
```

### MENU-AC-025 — Nhận công thức đủ dòng, đủ bước cho cả hai hình thức (MENU-FR-009)
```gherkin
Cho trước "Nước ép ổi" có giá tại quán 30.000đ, mang đi 28.000đ, chưa có công thức
  Và Hiên nhập: Tại quán "Ổi 2 trái, Siro đường 15 ml"; Mang đi "Ổi 2 trái, Siro đường 15 ml, Ly nhựa mang đi 1 cái, Ống hút 1 cái"; bước làm "1. Gọt ổi. 2. Ép lấy nước. 3. Thêm siro, lắc đá."
Khi Hiên xác nhận lưu
Thì không dòng nào bị tô đỏ, không hiện thông báo lỗi
  Và "Nước ép ổi" có công thức đang dùng đúng như đã nhập
```

### MENU-AC-026 — Từ chối lượng bằng 0 (MENU-FR-009)
```gherkin
Cho trước Hiên đang nhập công thức "Bạc xỉu", Tại quán có dòng "Cà phê bột 0 g" và dòng "Sữa đặc 30 ml"
  Và các dòng Mang đi, bước làm đều hợp lệ
Khi Hiên xác nhận lưu
Thì công thức không được lưu; "Bạc xỉu" vẫn chưa có công thức
  Và dòng "Cà phê bột 0 g" tô đỏ
  Và hiện thông báo "Lượng phải lớn hơn 0 và đủ cho từng hình thức bán."
  # DOC-06 mục 3 ghi chữ khác ("Số không hợp lệ."): câu hỏi 1
```

### MENU-AC-027 — Từ chối lượng âm (MENU-FR-009)
```gherkin
Cho trước "Cà phê sữa" có phiên bản 3 đang dùng
  Và Hiên sửa dòng Mang đi thành "Sữa đặc -20 ml", các dòng khác hợp lệ
Khi Hiên xác nhận lưu
Thì không tạo phiên bản 4; phiên bản 3 vẫn đang dùng
  Và dòng "Sữa đặc -20 ml" tô đỏ
  Và hiện thông báo "Lượng phải lớn hơn 0 và đủ cho từng hình thức bán."
```

### MENU-AC-028 — Nhận lượng thập phân nhỏ và số trái lẻ (MENU-FR-009)
```gherkin
Cho trước Hiên đang nhập công thức "Nước ép ổi" cho cả hai hình thức
  Và có dòng "Ổi 1,5 trái" và dòng "Muối 0,1 g" ở mỗi hình thức, bước làm đã nhập
Khi Hiên xác nhận lưu
Thì công thức được lưu với "Ổi 1,5 trái" và "Muối 0,1 g" đúng như nhập (không làm tròn)
  Và không hiện thông báo lỗi
  # Giả định "Muối" (g) có trong danh mục
```

### MENU-AC-029 — Từ chối khi thiếu dòng nguyên liệu cho hình thức mang đi có giá (MENU-FR-009)
```gherkin
Cho trước "Bạc xỉu" có giá tại quán 28.000đ và giá mang đi 25.000đ
  Và Hiên nhập công thức chỉ có dòng Tại quán "Cà phê bột 10 g, Sữa đặc 30 ml, Sữa tươi 60 ml", phần Mang đi không có dòng nào, bước làm đã nhập
Khi Hiên xác nhận lưu
Thì công thức không được lưu
  Và phần Mang đi được đánh dấu sai
  Và hiện thông báo "Lượng phải lớn hơn 0 và đủ cho từng hình thức bán."
```

### MENU-AC-030 — Hình thức không có giá không bắt buộc có dòng nguyên liệu (MENU-FR-009)
```gherkin
Cho trước "Sinh tố bơ" có giá tại quán 35.000đ, giá mang đi để trống
  Và Hiên nhập công thức Tại quán "Bơ 150 g, Sữa đặc 30 ml, Sữa tươi 50 ml", bước làm "1. Cho bơ, sữa vào máy. 2. Xay với đá.", phần Mang đi không có dòng
Khi Hiên xác nhận lưu
Thì công thức được lưu, không hiện thông báo lỗi
  Và "Sinh tố bơ" không nằm trong danh sách món thiếu công thức
  # Giả định "Bơ" (g), "Sữa tươi" (ml) có trong danh mục
```

### MENU-AC-031 — Từ chối công thức thiếu bước làm (MENU-FR-009)
```gherkin
Cho trước Hiên nhập công thức "Bạc xỉu" đủ dòng hợp lệ cho Tại quán và Mang đi
  Và ô bước làm để trống
Khi Hiên xác nhận lưu
Thì công thức không được lưu
  Và ô bước làm tô đỏ
  Và hiện thông báo "Thiếu bước làm."
  # Giả định: DOC-19 chưa có chữ cho trường hợp thiếu bước làm, câu hỏi 1
```

### MENU-AC-032 — Từ chối nguyên liệu không có trong danh mục (MENU-FR-009)
```gherkin
Cho trước danh mục nguyên liệu không có "Kem cheese"
  Và Hiên nhập công thức "Trà đào" có dòng Tại quán "Kem cheese 30 g", các dòng khác và bước làm hợp lệ
Khi Hiên xác nhận lưu
Thì công thức không được lưu; phiên bản đang dùng của "Trà đào" không đổi
  Và dòng "Kem cheese 30 g" tô đỏ
  Và hiện thông báo "Nguyên liệu chưa có trong danh mục."
  # Giả định chữ thông báo và cách nhập tên ngoài danh mục: câu hỏi 1
```

### MENU-AC-033 — Lưu công thức tạo phiên bản mới, ghi người, giờ (MENU-FR-010)
```gherkin
Cho trước "Cà phê sữa" có phiên bản 2 đang dùng (Cà phê bột 18 g, Sữa đặc 20 ml)
  Và Hiên đã sửa thành Cà phê bột 20 g, dữ liệu qua kiểm
Khi Hiên xác nhận lưu lúc 10:15 ngày 08/12/2026
Thì "Cà phê sữa" có phiên bản 3 đang dùng, ghi người "Hiên", giờ 10:15 08/12/2026
  Và phiên bản 2 vẫn được giữ, không bị xoá
```

### MENU-AC-034 — Đơn bán trước giờ lưu giữ phiên bản cũ khi pha (MENU-FR-010)
```gherkin
Cho trước đơn 081226-005 "2 × Cà phê sữa" tại quán bàn 4 được thu lúc 10:10, đang Chờ pha, gắn phiên bản 2 (Cà phê bột 18 g)
Khi Hiên lưu phiên bản 3 (Cà phê bột 20 g) của "Cà phê sữa" lúc 10:15
Thì phiếu pha của đơn 081226-005 ở hàng chờ pha vẫn hiện "Cà phê bột 18 g" của phiên bản 2
  Và đơn 081226-005 vẫn ghi phiên bản 2
```

### MENU-AC-035 — Đơn bán sau giờ lưu dùng phiên bản mới (MENU-FR-010)
```gherkin
Cho trước "Cà phê sữa" có phiên bản 3 (Cà phê bột 20 g) lưu lúc 10:15
Khi Lan thu đơn mới "1 × Cà phê sữa" mang đi lúc 10:20, hệ thống cấp mã 081226-006
Thì đơn 081226-006 gắn phiên bản 3
  Và phiếu pha của đơn hiện "Cà phê bột 20 g"
```

### MENU-AC-036 — Chỉ đổi giá cộng thêm của tuỳ chọn cũng tạo phiên bản mới (MENU-FR-010)
```gherkin
Cho trước "Trà đào" có phiên bản 2, nhóm "Topping" có lựa chọn "Thạch dừa" +30,0 g Thạch dừa, +5.000đ
  Và đơn 081226-011 đã thu lúc 11:00 có dòng "1 × Trà đào + Thạch dừa" 35.000đ
Khi Hiên đổi giá cộng thêm của "Thạch dừa" thành 6.000đ, giữ nguyên công thức, và lưu lúc 11:30
Thì "Trà đào" có phiên bản 3 đang dùng, ghi Hiên, 11:30
  Và dòng của đơn 081226-011 vẫn ghi "Thạch dừa +5.000đ", thành tiền 35.000đ
```

### MENU-AC-037 — Mất điện giữa lúc lưu công thức giữ phiên bản cũ (MENU-FR-010)
```gherkin
Cho trước "Cà phê sữa" có phiên bản 3 đang dùng
  Và Hiên đã sửa Sữa đặc thành 25 ml và xác nhận lưu
Khi máy quầy mất điện trước khi việc lưu hoàn tất, rồi khởi động lại
Thì "Cà phê sữa" vẫn dùng phiên bản 3 (Sữa đặc 20 ml)
  Và không có phiên bản 4 lưu dở
```

### MENU-AC-038 — Sau khi lưu công thức hiện danh sách món đang bán thiếu công thức (MENU-FR-011)
```gherkin
Cho trước các món Đang bán "Bạc xỉu" và "Sinh tố bơ" chưa có công thức, các món Đang bán khác đã có công thức hợp lệ
Khi Hiên lưu công thức mới của "Trà đào"
Thì hiện thông báo "Món đang bán chưa có công thức: Bạc xỉu, Sinh tố bơ."
```

### MENU-AC-039 — Món chỉ thiếu công thức cho một hình thức có giá vẫn vào danh sách (MENU-FR-011)
```gherkin
Cho trước "Trà vải" Đang bán, giá tại quán 30.000đ, mang đi 28.000đ, chỉ có công thức Tại quán, chưa có dòng Mang đi
  Và mọi món Đang bán khác đã có công thức hợp lệ
Khi Hiên lưu công thức mới của "Cà phê sữa"
Thì hiện thông báo "Món đang bán chưa có công thức: Trà vải."
```

### MENU-AC-040 — Món Tạm ngừng không vào danh sách thiếu công thức (MENU-FR-011)
```gherkin
Cho trước "Cà phê trứng" ở trạng thái Tạm ngừng, chưa có công thức
  Và "Bạc xỉu" Đang bán, chưa có công thức; mọi món Đang bán khác đã có công thức hợp lệ
Khi Hiên lưu công thức mới của "Trà đào"
Thì hiện thông báo "Món đang bán chưa có công thức: Bạc xỉu."
  Và danh sách không có "Cà phê trứng"
```

### MENU-AC-041 — Không còn món thiếu công thức thì không hiện cảnh báo (MENU-FR-011)
```gherkin
Cho trước "Bạc xỉu" là món Đang bán duy nhất chưa có công thức
Khi Hiên lưu công thức hợp lệ cho "Bạc xỉu"
Thì không hiện thông báo "Món đang bán chưa có công thức: …"
  # Giả định: không hiện gì thêm; có hiện câu báo "đủ công thức" hay không: câu hỏi 17
```

### MENU-AC-042 — Khai báo nguyên liệu mới có dấu topping (MENU-FR-012)
```gherkin
Cho trước danh mục chưa có nguyên liệu "Trân châu đen"
  Và Hiên đang nhập công thức "Trà đào", khai báo nguyên liệu mới: Tên "Trân châu đen", Đơn vị gốc "g", Nhóm nguyên liệu "Topping", Dấu topping "có"
Khi Hiên lưu nguyên liệu mới
Thì danh mục có "Trân châu đen" với đơn vị gốc g, nhóm "Topping", dấu topping "có"
  Và "Trân châu đen" chọn được làm dòng nguyên liệu trong công thức "Trà đào"
```

### MENU-AC-043 — Nhân viên không có việc 6 bị từ chối khai báo nguyên liệu (MENU-FR-012)
```gherkin
Cho trước Lan đang đăng nhập, không được cấp việc 6 "khai báo nguyên liệu"
  Và danh mục chưa có "Siro dâu"
Khi Lan thử khai báo nguyên liệu mới "Siro dâu", đơn vị gốc "ml", nhóm "Siro", dấu topping "không"
Thì danh mục không có "Siro dâu"
  Và hiện thông báo "Bạn không có quyền làm việc này."
  # Chữ lấy từ DOC-19 màn Món và giá; màn Công thức món chưa liệt kê thông báo này
```

### MENU-AC-044 — Từ chối tên nguyên liệu trùng (MENU-FR-012)
```gherkin
Cho trước danh mục đã có "Sữa đặc" (ml)
Khi Hiên khai báo nguyên liệu mới tên "Sữa đặc", đơn vị gốc "g", nhóm "Sữa", dấu topping "không"
Thì danh mục vẫn chỉ có một "Sữa đặc" với đơn vị ml
  Và ô Tên tô đỏ
  Và hiện thông báo "Tên đã có hoặc giá không hợp lệ."
  # Chữ theo DOC-06 mục 3 (nhắc "giá" dù nguyên liệu không có giá), DOC-19 chưa có: câu hỏi 5
```

### MENU-AC-045 — Từ chối nguyên liệu chưa chọn đơn vị gốc (MENU-FR-012)
```gherkin
Cho trước Hiên khai báo nguyên liệu mới Tên "Bột cacao", Nhóm "Bột", Dấu topping "không", chưa chọn đơn vị gốc
Khi Hiên lưu nguyên liệu mới
Thì danh mục không có "Bột cacao"
  Và ô Đơn vị gốc được đánh dấu sai
  # Giả định chữ thông báo: câu hỏi 5
```

### MENU-AC-046 — Không đổi được đơn vị gốc của nguyên liệu đã có dòng kho (MENU-FR-012)
```gherkin
Cho trước "Sữa đặc" có đơn vị gốc ml và đã có dòng nhập kho "Phiếu 06/12 · Đại lý sữa" (8 lon, 3.040 ml)
Khi Hiên mở "Sữa đặc" để đổi đơn vị gốc từ ml sang g
Thì ô Đơn vị gốc của "Sữa đặc" bị khoá, không chọn được "g"
  Và đơn vị gốc của "Sữa đặc" vẫn là ml
```

### MENU-AC-047 — Đổi được đơn vị gốc của nguyên liệu chưa có dòng kho (MENU-FR-012)
```gherkin
Cho trước "Trân châu đen" vừa khai báo với đơn vị gốc g, chưa có dòng kho nào (chưa nhập, chưa hao hụt, chưa đối soát)
Khi Hiên đổi đơn vị gốc của "Trân châu đen" từ g sang cái và lưu
Thì "Trân châu đen" có đơn vị gốc "cái"
  Và không hiện thông báo lỗi
```

### MENU-AC-048 — Món "không cần công thức" gắn mặt hàng kho, rời danh sách thiếu (MENU-FR-013)
```gherkin
Cho trước "Nước suối Lavie" Đang bán, chưa có công thức, đang nằm trong danh sách món thiếu công thức
  Và mặt hàng kho "Nước suối Lavie chai" (cái) có trong danh mục
Khi Hiên đánh dấu "Nước suối Lavie" là "không cần công thức", chọn mặt hàng kho "Nước suối Lavie chai", và lưu
Thì công thức của món hiện một dòng "Nước suối Lavie chai — 1 cái" cho mỗi hình thức có giá
  Và thông báo món thiếu công thức sau lần lưu này không có "Nước suối Lavie"
```

### MENU-AC-049 — Bỏ dấu "không cần công thức" thì món trở lại danh sách thiếu (MENU-FR-013)
```gherkin
Cho trước "Nước suối Lavie" đang đánh dấu "không cần công thức", gắn "Nước suối Lavie chai", ngoài ra không có công thức pha chế
  Và mọi món Đang bán khác đã có công thức hợp lệ
Khi Hiên bỏ dấu "không cần công thức" của "Nước suối Lavie" và lưu
Thì hiện thông báo "Món đang bán chưa có công thức: Nước suối Lavie."
```

### MENU-AC-050 — Đánh dấu "không cần công thức" mà chưa chọn mặt hàng kho (MENU-FR-013)
```gherkin
Cho trước "Nước suối Lavie" Đang bán, chưa có công thức
Khi Hiên đánh dấu "không cần công thức" nhưng không chọn mặt hàng kho, rồi lưu
Thì dấu "không cần công thức" không được lưu
  Và "Nước suối Lavie" vẫn nằm trong danh sách món thiếu công thức
  # Giả định: từ chối lưu; cách xử lý và chữ thông báo chưa có ở DOC-06, DOC-19: câu hỏi 13
```

### MENU-AC-051 — Khai báo nhóm chọn một có lựa chọn mặc định (MENU-FR-014)
```gherkin
Cho trước "Trà đào" có công thức phiên bản 2 đang dùng, chưa có nhóm "Đường"
  Và Hiên thêm nhóm "Đường", kiểu "chọn một", các lựa chọn:
  | Lựa chọn     | Thay đổi lượng        | Giá cộng thêm | Mặc định |
  | Bình thường  | (không)               | 0đ            | có       |
  | Ít           | Siro đường −10,0 ml   | 0đ            |          |
  | Không        | Siro đường −20,0 ml   | 0đ            |          |
Khi Hiên lưu phiên bản mới
Thì "Trà đào" có nhóm "Đường" kiểu chọn một với 3 lựa chọn đúng như trên, "Bình thường" là mặc định
  Và ở hộp Chọn cho món của "Trà đào", nhóm "Đường" chọn sẵn "Bình thường" và chỉ nhận một lựa chọn
```

### MENU-AC-052 — Khai báo nhóm chọn nhiều có giá cộng thêm (MENU-FR-014)
```gherkin
Cho trước "Trà đào" chưa có nhóm "Topping"
  Và Hiên thêm nhóm "Topping", kiểu "chọn nhiều", lựa chọn "Trân châu đen" (+30,0 g Trân châu đen, +5.000đ) và "Thạch dừa" (+30,0 g Thạch dừa, +5.000đ)
Khi Hiên lưu phiên bản mới
Thì "Trà đào" có nhóm "Topping" kiểu chọn nhiều với 2 lựa chọn đúng lượng và giá như trên
  Và ở hộp Chọn cho món của "Trà đào", nhóm "Topping" cho chọn cùng lúc cả hai lựa chọn, mỗi lựa chọn ghi "+5.000đ"
```

### MENU-AC-053 — Nhận lượng một chữ số thập phân và giá cộng thêm 0đ (MENU-FR-014)
```gherkin
Cho trước Hiên thêm vào nhóm "Topping" của "Trà đào" lựa chọn "Thêm đào" với thay đổi lượng "+2,5 cái Đào ngâm" và giá cộng thêm "0"
Khi Hiên lưu phiên bản mới
Thì lựa chọn "Thêm đào" được lưu với +2,5 cái Đào ngâm, giá cộng thêm 0đ
  Và không hiện thông báo lỗi
```

### MENU-AC-054 — Từ chối lượng có hai chữ số thập phân (MENU-FR-014)
```gherkin
Cho trước Hiên thêm vào nhóm "Đường" của "Cà phê sữa" lựa chọn "Ít" với thay đổi lượng "Sữa đặc −5,25 ml"
Khi Hiên lưu phiên bản mới
Thì không tạo phiên bản mới; phiên bản đang dùng của "Cà phê sữa" giữ nguyên
  Và ô lượng của lựa chọn "Ít" tô đỏ
  Và hiện thông báo "Số không hợp lệ."
  # Chữ theo DOC-06 mục 3; DOC-19 màn Công thức món chưa có: câu hỏi 6
```

### MENU-AC-055 — Từ chối giá cộng thêm âm (MENU-FR-014)
```gherkin
Cho trước Hiên thêm vào nhóm "Đá" của "Trà đào" lựa chọn "Không đá" với giá cộng thêm "-1000"
Khi Hiên lưu phiên bản mới
Thì không tạo phiên bản mới
  Và ô giá cộng thêm của "Không đá" tô đỏ
  Và hiện thông báo "Số không hợp lệ."
```

### MENU-AC-056 — Từ chối giá cộng thêm không phải số nguyên (MENU-FR-014)
```gherkin
Cho trước Hiên thêm vào nhóm "Topping" của "Trà đào" lựa chọn "Kem muối" (+20,0 g Kem muối) với giá cộng thêm "7500,5"
Khi Hiên lưu phiên bản mới
Thì không tạo phiên bản mới
  Và ô giá cộng thêm của "Kem muối" tô đỏ
  Và hiện thông báo "Số không hợp lệ."
  # Giả định "Kem muối" (g) có trong danh mục
```

### MENU-AC-057 — Quản trị báo hết nguyên liệu, ghi người, giờ (MENU-FR-015)
```gherkin
Cho trước nguyên liệu "Đào ngâm" không ở trạng thái hết
Khi Hiên báo hết "Đào ngâm" lúc 15:40 ngày 08/12/2026
Thì "Đào ngâm" có trạng thái "Hết" ở màn Báo hết, ghi người "Hiên", giờ 15:40 08/12/2026
  Và hiện thông báo "Đã báo hết."
```

### MENU-AC-058 — Nhân viên chưa được cấp quyền nào vẫn báo hết món được (MENU-FR-015)
```gherkin
Cho trước Lan đang đăng nhập, chưa được cấp quyền nào
  Và món "Trà vải" Đang bán, không ở trạng thái hết
Khi Lan báo hết "Trà vải" từ màn Bán hàng lúc 09:40
Thì "Trà vải" có trạng thái "Hết", ghi người "Lan", giờ 09:40 08/12/2026
  Và hiện thông báo "Đã báo hết."
  Và ở màn Bán hàng, "Trà vải" hiện nhãn "Hết"
  # DOC-19 màn Bán hàng ghi lệnh Báo hết chỉ "Người có quyền" thấy, trái CR-013: câu hỏi 4
```

### MENU-AC-059 — Chặn thêm món đang báo hết vào đơn (MENU-FR-016)
```gherkin
Cho trước "Trà vải" đang báo hết từ 09:40
  Và Lan đang ghi đơn mới tại quán bàn 6, chưa có dòng nào
Khi Lan chọn "1 × Trà vải" lúc 10:00
Thì đơn không có dòng "Trà vải"
  Và hiện thông báo "Món đang báo hết."
```

### MENU-AC-060 — Dòng món đã có trong đơn đang ghi trước lúc báo hết giữ nguyên (MENU-FR-016)
```gherkin
Cho trước Lan đang ghi đơn mang đi, chưa thu tiền, đã thêm dòng "2 × Trà vải" 56.000đ lúc 09:38
Khi Minh báo hết "Trà vải" lúc 09:40
Thì đơn đang ghi của Lan vẫn có dòng "2 × Trà vải" 56.000đ, không bị gỡ, không hiện "Món đang báo hết."
  Và số phải trả của đơn vẫn là 56.000đ
  # Tăng số lượng dòng này sau 09:40 có bị chặn không: câu hỏi 15
```

### MENU-AC-061 — Đơn đã thu chờ pha trước lúc báo hết vẫn ở hàng chờ pha (MENU-FR-016)
```gherkin
Cho trước đơn 081226-012 "1 × Trà vải" tại quán bàn 3, đã thu lúc 09:35, đang Chờ pha
Khi Lan báo hết "Trà vải" lúc 09:40
Thì đơn 081226-012 vẫn ở hàng chờ pha với dòng "1 × Trà vải"
  Và trạng thái đơn vẫn là "Đã thu – Chờ pha"
```

### MENU-AC-062 — Cảnh báo thiếu nguyên liệu, vẫn cho thêm món (MENU-FR-017)
```gherkin
Cho trước nguyên liệu "Đào ngâm" đang báo hết từ 15:40
  Và công thức "Trà đào" có dòng "Đào ngâm 2 cái"
  Và Lan đang ghi đơn tại quán bàn 5
Khi Lan chọn "1 × Trà đào" lúc 15:50
Thì hiện cảnh báo "Thiếu nguyên liệu. Hỏi khách trước khi bán."
  Và đơn có dòng "1 × Trà đào" 30.000đ
```

### MENU-AC-063 — Món không dùng nguyên liệu đang hết không bị cảnh báo (MENU-FR-017)
```gherkin
Cho trước nguyên liệu "Đào ngâm" đang báo hết
  Và công thức "Cà phê sữa" (Cà phê bột 20 g, Sữa đặc 20 ml) không có "Đào ngâm"
Khi Lan chọn "1 × Cà phê sữa" vào đơn tại quán bàn 5
Thì không hiện cảnh báo "Thiếu nguyên liệu. Hỏi khách trước khi bán."
  Và đơn có dòng "1 × Cà phê sữa" 25.000đ
```

### MENU-AC-064 — Quản trị mở bán lại món, món thêm được vào đơn (MENU-FR-018)
```gherkin
Cho trước "Trà vải" đang báo hết từ 09:40 (Lan báo)
Khi Hiên mở bán lại "Trà vải" lúc 14:30
Thì "Trà vải" không còn trạng thái "Hết"; lần mở bán lại ghi người "Hiên", giờ 14:30 08/12/2026
  Và lần báo hết của Lan lúc 09:40 vẫn còn trong lịch sử
  Và ở màn Bán hàng, "Trà vải" hiện để chọn, không còn nhãn "Hết"
  # Thông báo thành công khi mở bán lại chưa có ở DOC-19 (bản vẽ ghi "Đã mở bán lại."): câu hỏi 3
```

### MENU-AC-065 — Nhân viên được cấp việc 4 mở bán lại nguyên liệu (MENU-FR-018)
```gherkin
Cho trước nguyên liệu "Đào ngâm" đang báo hết từ 15:40
  Và Minh đang đăng nhập, được cấp việc 4 "mở bán lại"
Khi Minh mở bán lại "Đào ngâm" lúc 16:10
Thì "Đào ngâm" không còn trạng thái "Hết"; ghi người "Minh", giờ 16:10 08/12/2026
  Và danh sách đang hết ở màn Báo hết không còn "Đào ngâm"
```

### MENU-AC-066 — Nhân viên không có quyền mở bán lại bị từ chối (MENU-FR-018)
```gherkin
Cho trước "Trà vải" đang báo hết từ 09:40
  Và Lan đang đăng nhập, không được cấp việc 4 "mở bán lại"
Khi Lan thử mở bán lại "Trà vải"
Thì "Trà vải" vẫn ở trạng thái "Hết"
  Và hiện thông báo "Bạn không có quyền mở bán lại. Nhờ quản trị."
  Và lịch sử thao tác có dòng ghi lần thử mở bán lại "Trà vải" của Lan kèm giờ
  # DOC-06 mục 3 ghi chữ khác ("Bạn không có quyền làm việc này."); AC theo DOC-19: câu hỏi 2
```

## Bảng phủ — MENU
| FR | Ưu tiên | AC đúng | AC sai / biên / ngoại lệ | Đủ? |
|---|---|---|---|---|
| MENU-FR-001 | Must | MENU-AC-001 | MENU-AC-002, MENU-AC-003 | ✅ |
| MENU-FR-002 | Must | MENU-AC-004 | MENU-AC-005, MENU-AC-006, MENU-AC-007, MENU-AC-008, MENU-AC-009 | ✅ |
| MENU-FR-003 | Must | MENU-AC-010 | MENU-AC-011, MENU-AC-012, MENU-AC-013 | ✅ |
| MENU-FR-004 | Must | MENU-AC-014 | MENU-AC-015, MENU-AC-016 | ✅ |
| MENU-FR-005 | Must | MENU-AC-017 | MENU-AC-018 | ✅ |
| MENU-FR-006 | Must | MENU-AC-019 | MENU-AC-020, MENU-AC-021 | ✅ |
| MENU-FR-008 | Must | MENU-AC-022 | MENU-AC-023, MENU-AC-024 | ✅ |
| MENU-FR-009 | Must | MENU-AC-025 | MENU-AC-026, MENU-AC-027, MENU-AC-028, MENU-AC-029, MENU-AC-030, MENU-AC-031, MENU-AC-032 | ✅ |
| MENU-FR-010 | Must | MENU-AC-033, MENU-AC-035 | MENU-AC-034, MENU-AC-036, MENU-AC-037 | ✅ |
| MENU-FR-011 | Must | MENU-AC-038 | MENU-AC-039, MENU-AC-040, MENU-AC-041 | ✅ |
| MENU-FR-012 | Must | MENU-AC-042 | MENU-AC-043, MENU-AC-044, MENU-AC-045, MENU-AC-046, MENU-AC-047 | ✅ |
| MENU-FR-013 | Must | MENU-AC-048 | MENU-AC-049, MENU-AC-050 | ✅ |
| MENU-FR-014 | Must | MENU-AC-051, MENU-AC-052 | MENU-AC-053, MENU-AC-054, MENU-AC-055, MENU-AC-056 | ✅ |
| MENU-FR-015 | Must | MENU-AC-057 | MENU-AC-058 | ✅ |
| MENU-FR-016 | Must | MENU-AC-059 | MENU-AC-060, MENU-AC-061 | ✅ |
| MENU-FR-017 | Must | MENU-AC-062 | MENU-AC-063 | ✅ |
| MENU-FR-018 | Must | MENU-AC-064, MENU-AC-065 | MENU-AC-066 | ✅ |

## Câu hỏi mở — MENU
| # | Câu hỏi | Liên quan tới (AC / FR / BR) | Hỏi ai (SH) | Hạn | Trả lời |
|---|---|---|---|---|---|
| 1 | Chữ thông báo khi công thức sai: DOC-19 (màn Công thức món) ghi "Lượng phải lớn hơn 0 và đủ cho từng hình thức bán.", DOC-06 mục 3 ghi "Số không hợp lệ.". AC theo DOC-19. Ngoài ra chưa có chữ cho trường hợp thiếu bước làm và nguyên liệu không có trong danh mục; AC giả định "Thiếu bước làm." và "Nguyên liệu chưa có trong danh mục.". Nguyên liệu "không có trong danh mục" xảy ra thế nào nếu nguyên liệu được chọn từ danh sách (gõ tên mới)? Chốt chữ nào? | MENU-AC-026, 027, 029, 031, 032 · MENU-FR-009 · MENU-BR-002 | SH chủ quán (BA đề xuất chữ) | trước khi duyệt DOC-07 | |
| 2 | Chữ thông báo khi không có quyền mở bán lại: DOC-19 ghi "Bạn không có quyền mở bán lại. Nhờ quản trị.", DOC-06 mục 3 ghi "Bạn không có quyền làm việc này.". AC theo DOC-19. Sửa DOC-06 cho khớp? | MENU-AC-066 · MENU-FR-018 · MENU-BR-007 | SH chủ quán (BA đề xuất chữ) | trước khi duyệt DOC-07 | |
| 3 | Mở bán lại thành công có hiện thông báo không? DOC-19 mục 5 không có dòng này; bản vẽ prototype hiện "Đã mở bán lại.". | MENU-AC-064, 065 · MENU-FR-018 | SH chủ quán | trước khi duyệt DOC-07 | |
| 4 | DOC-19 màn Bán hàng (DON-SCR-001) ghi lệnh "Báo hết" chỉ "Người có quyền" thấy, trái CR-013 và màn Báo hết (MENU-SCR-003: mọi người đăng nhập). AC-058 kiểm theo CR-013 (Lan không có quyền vẫn báo hết từ màn Bán hàng). Sửa dòng đó ở DOC-19? | MENU-AC-058 · MENU-FR-015 · MENU-BR-007 | SH chủ quán | trước khi duyệt DOC-07 | |
| 5 | Khai báo nguyên liệu: DOC-06 dùng chữ "Tên đã có hoặc giá không hợp lệ." cho tên nguyên liệu trùng, dù nguyên liệu không có giá; DOC-19 màn Công thức món không có thông báo nào cho việc khai báo nguyên liệu. Cần chữ cho: tên trùng, chưa chọn đơn vị gốc, (nếu có) cố đổi đơn vị gốc đã khoá. | MENU-AC-044, 045, 046 · MENU-FR-012 · KHO-BR-003 | SH chủ quán (BA đề xuất chữ) | trước khi duyệt DOC-07 | |
| 6 | Tuỳ chọn gia giảm sai số (lượng hai chữ số thập phân, giá âm, giá lẻ): chữ "Số không hợp lệ." chỉ có ở DOC-06, DOC-19 chưa có. Giữ chữ này và thêm vào DOC-19? | MENU-AC-054, 055, 056 · MENU-FR-014 | SH chủ quán | trước khi duyệt DOC-07 | |
| 7 | "Có lựa chọn mặc định" bắt buộc với cả nhóm chọn nhiều (Topping) không, hay nhóm chọn nhiều mặc định là không chọn gì? Nhóm chọn một chưa đặt mặc định thì từ chối lưu hay tự lấy lựa chọn đầu? Chưa viết AC cho trường hợp này. | MENU-FR-014 · MENU-BR-006 | SH chủ quán | trước khi duyệt DOC-07 | |
| 8 | Đơn mang đi gặp món chỉ có giá tại quán: ẩn món khỏi danh sách hay hiện mờ kèm thông báo (chữ nào)? Đổi hình thức đơn từ Tại quán sang Mang đi khi đơn đã có dòng "Sinh tố bơ" (không có giá mang đi) thì xử lý thế nào? | MENU-AC-018 · MENU-FR-005 · MENU-BR-001 | SH chủ quán | trước khi duyệt DOC-07 | |
| 9 | Kiểm tên trùng có coi "cà phê sữa", "Cà phê  sữa" (khác hoa thường, thừa dấu cách) là trùng "Cà phê sữa" không? FR ghi "trùng một món đang bán": tên trùng món Tạm ngừng (ví dụ thêm mới "Cà phê trứng") có được lưu không, và khi mở bán lại món tạm ngừng thì có hai món cùng tên? Chưa viết AC. | MENU-AC-005 · MENU-FR-002 · MENU-BR-001 | SH chủ quán | trước khi duyệt DOC-07 | |
| 10 | Thêm giá cho hình thức đang để trống (ví dụ "Sinh tố bơ" mang đi trống → 33.000đ) hoặc xoá giá một hình thức: có ghi dòng nhật ký đổi giá không, giá cũ / giá mới ghi là "trống"? Thêm món mới có ghi dòng nhật ký giá không? | MENU-FR-004 · CA-BR-001 | SH chủ quán | trước khi duyệt DOC-07 | |
| 11 | Màn Lịch sử thao tác (CA-SCR-004) bắt buộc nhập một trong ba: mã đơn, mã dòng kho hoặc ca. Đổi giá món không gắn đơn, có thể làm lúc chưa mở ca: tra dòng nhật ký đổi giá bằng gì (thêm ô tìm theo món hoặc loại thao tác)? AC-014, 015 chỉ kiểm dòng nhật ký có ghi, chưa kiểm cách tra. | MENU-AC-014, 015, 016 · MENU-FR-004 | SH chủ quán | trước khi duyệt DOC-07 | |
| 12 | Nhân viên không có quyền tạm ngừng món (hoặc khai báo nguyên liệu): lệnh bị ẩn (DOC-19 cột "Ai được thấy") hay hiện rồi báo "Bạn không có quyền làm việc này." (DOC-06)? Dòng món đã có trong đơn đang ghi (chưa thu) khi món bị tạm ngừng thì giữ hay bỏ? | MENU-AC-021, 043 · MENU-FR-006, MENU-FR-012 · CA-BR-003 | SH chủ quán | trước khi duyệt DOC-07 | |
| 13 | Đánh dấu món "không cần công thức" mà chưa chọn mặt hàng kho: từ chối lưu (AC-050 giả định) hay cho lưu? Nếu từ chối thì chữ thông báo là gì? | MENU-AC-050 · MENU-FR-013 · MENU-BR-002 | SH chủ quán | trước khi duyệt DOC-07 | |
| 14 | Báo hết một món hoặc nguyên liệu đang ở trạng thái hết: ghi thêm một lần báo (người, giờ mới) hay báo "đã hết" và giữ lần đầu? Báo hết lúc mất internet có ghi trên máy quầy như đơn hàng không? Chưa viết AC. | MENU-FR-015 · MENU-BR-007 | SH chủ quán | trước khi duyệt DOC-07 | |
| 15 | Dòng món có sẵn trong đơn đang ghi trước lúc báo hết (AC-060): sau lúc báo hết, tăng số lượng dòng đó (2 → 3 ly Trà vải) có bị chặn như thêm món mới không? | MENU-AC-060 · MENU-FR-016 · MENU-BR-007 | SH chủ quán | trước khi duyệt DOC-07 | |
| 16 | Nguyên liệu đang hết chỉ nằm trong một lựa chọn tuỳ chọn (ví dụ "Trân châu đen" trong nhóm Topping), không nằm trong công thức gốc của "Trà đào": cảnh báo thiếu nguyên liệu khi chọn món, khi chọn lựa chọn đó, hay ẩn lựa chọn đó? Chưa viết AC. | MENU-FR-017 · MENU-BR-007, DON-BR-008 | SH chủ quán | trước khi duyệt DOC-07 | |
| 17 | Sau khi lưu công thức mà không còn món đang bán nào thiếu công thức: không hiện gì (AC-041 giả định) hay hiện câu báo "đủ công thức"? | MENU-AC-041 · MENU-FR-011 | SH chủ quán | trước khi duyệt DOC-07 | |
| 18 | DOC-06 mục 3 ghi MENU-FR-001 có trường hợp "Món không còn → báo 'Không có bản ghi.'", nhưng menu không có lệnh xoá món (chỉ Tạm ngừng). Trường hợp này xảy ra khi nào? Chưa viết AC. | MENU-FR-001 | SH chủ quán (BA làm rõ) | trước khi duyệt DOC-07 | |
