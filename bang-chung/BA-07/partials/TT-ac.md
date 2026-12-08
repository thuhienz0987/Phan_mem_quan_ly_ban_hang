# DOC-07 — phần module TT (thu tiền, ca, báo cáo) — bản nháp để ghép

> Đầu vào: `bang-chung/BA-07/partials/TT-fr.json` (26 FR Must), DOC-06 0.7, DOC-05 0.11, DOC-04 0.10, DOC-19 0.12.
> Thông báo trong "Thì" lấy đúng chữ ở DOC-19 (TT-SCR-001, 002, 003, 004, CA-SCR-002) và DOC-06 mục xử lý lỗi; chỗ DOC-19 chưa có chữ thì chỉ ghi kết quả quan sát được và đưa vào Câu hỏi mở.
> Cột `Duyệt` để trống: chờ người dùng duyệt.

## Danh mục AC — TT

| ID | Tên kịch bản | Loại (đúng / sai / biên / ngoại lệ) | Ưu tiên (MoSCoW) | Trace (FR, BR, UC) | Duyệt |
|---|---|---|---|---|---|
| TT-AC-001 | Ghi khoản chi đủ số tiền, người nhận, mục đích, ghi chú | đúng | Must | TT-FR-001, TT-UC-001, CA-BR-005 | |
| TT-AC-002 | Chưa chọn mục đích khi loại "khoản chi" bật bắt buộc lý do | sai | Must | TT-FR-001, TT-UC-001, CA-BR-005 | |
| TT-AC-003 | Chọn mục đích "Khác" mà chưa ghi chú | ngoại lệ | Must | TT-FR-001, TT-UC-001, CA-BR-005 | |
| TT-AC-004 | Số tiền nguyên dương, không lớn hơn tiền mặt phải có | đúng | Must | TT-FR-002, TT-UC-001, TT-BR-004 | |
| TT-AC-005 | Số tiền bằng đúng tiền mặt phải có | biên | Must | TT-FR-002, TT-UC-001, TT-BR-004 | |
| TT-AC-006 | Số tiền lớn hơn tiền mặt phải có 1đ | biên | Must | TT-FR-002, TT-UC-001, TT-BR-004 | |
| TT-AC-007 | Số tiền 0đ | sai | Must | TT-FR-002, TT-UC-001 | |
| TT-AC-008 | Số tiền âm | sai | Must | TT-FR-002, TT-UC-001 | |
| TT-AC-009 | Số tiền có phần lẻ | sai | Must | TT-FR-002, TT-UC-001 | |
| TT-AC-010 | Khoản lớn hơn ngưỡng tự chi đã đặt thì đòi duyệt | đúng | Must | TT-FR-003, TT-UC-001, TT-BR-005 | |
| TT-AC-011 | Khoản bằng ngưỡng 10.000.000đ không cần duyệt | biên | Must | TT-FR-003, TT-UC-001, TT-BR-005 | |
| TT-AC-012 | Khoản 10.000.001đ phải duyệt | biên | Must | TT-FR-003, TT-UC-001, TT-BR-005 | |
| TT-AC-013 | Ngưỡng tính theo từng khoản, không cộng dồn trong ca | ngoại lệ | Must | TT-FR-003, TT-UC-001, TT-BR-005 | |
| TT-AC-014 | Người có quyền duyệt chi duyệt đúng mật khẩu | đúng | Must | TT-FR-004, TT-UC-001, TT-BR-005, CA-BR-003 | |
| TT-AC-015 | Người duyệt sai mật khẩu | sai | Must | TT-FR-004, TT-UC-001, TT-BR-005 | |
| TT-AC-016 | Người duyệt không có quyền duyệt chi | sai | Must | TT-FR-004, TT-UC-001, CA-BR-003 | |
| TT-AC-017 | Người duyệt chọn không đồng ý | sai | Must | TT-FR-004, TT-UC-001, TT-BR-005 | |
| TT-AC-018 | Nhân viên tự duyệt khoản chi của chính mình | sai | Must | TT-FR-004, TT-UC-001, CA-BR-003 | |
| TT-AC-019 | Quản trị tự duyệt khoản chi của chính mình | ngoại lệ | Must | TT-FR-004, TT-UC-001, CA-BR-003 | |
| TT-AC-020 | Khoản chi ghi vào ca đang mở, tiền mặt phải có giảm đúng số | đúng | Must | TT-FR-005, TT-UC-001, CA-BR-004 | |
| TT-AC-021 | Không có ca Đang mở thì không ghi được khoản chi | sai | Must | TT-FR-005, TT-UC-001, CA-BR-004 | |
| TT-AC-022 | Mất điện lúc đang lưu: không có khoản chi nửa chừng | ngoại lệ | Must | TT-FR-005, TT-UC-001 | |
| TT-AC-023 | Sửa sai bằng dòng điều chỉnh trỏ về khoản cũ | đúng | Must | TT-FR-006, TT-UC-001, CA-BR-004 | |
| TT-AC-024 | Không cho sửa khoản chi đã lưu | sai | Must | TT-FR-006, TT-UC-001, CA-BR-004 | |
| TT-AC-025 | Quản trị cũng không xoá được khoản chi đã lưu | sai | Must | TT-FR-006, TT-UC-001, CA-BR-004 | |
| TT-AC-026 | Dòng điều chỉnh chưa có lý do | sai | Must | TT-FR-006, TT-UC-001, CA-BR-005 | |
| TT-AC-027 | Mới cài: ngưỡng tự chi mặc định 10.000.000đ | đúng | Must | TT-FR-008, TT-UC-001, TT-BR-005 | |
| TT-AC-028 | Quản trị đổi ngưỡng, ghi người, giờ, giá trị trước và sau | đúng | Must | TT-FR-008, TT-UC-001, TT-BR-005 | |
| TT-AC-029 | Ngưỡng 0đ được nhận | biên | Must | TT-FR-008, TT-UC-001, TT-BR-005 | |
| TT-AC-030 | Ngưỡng âm | sai | Must | TT-FR-008, TT-UC-001, TT-BR-005 | |
| TT-AC-031 | Ngưỡng có phần lẻ | sai | Must | TT-FR-008, TT-UC-001, TT-BR-005 | |
| TT-AC-032 | Nhân viên đổi ngưỡng tự chi | sai | Must | TT-FR-008, TT-UC-001, CA-BR-003 | |
| TT-AC-033 | Không còn đơn chưa thu thì qua bước kiểm đơn | đúng | Must | TT-FR-009, TT-UC-002, DON-BR-002 | |
| TT-AC-034 | Còn đơn Chờ thanh toán và đơn Chưa thu | sai | Must | TT-FR-009, TT-UC-002, DON-BR-002 | |
| TT-AC-035 | Lỗi tạm thời đã đóng hết thì không chặn | đúng | Must | TT-FR-010, TT-UC-002, DON-BR-005 | |
| TT-AC-036 | Còn lỗi tạm thời Chưa đóng | sai | Must | TT-FR-010, TT-UC-002, DON-BR-005 | |
| TT-AC-037 | Tiền mặt phải có = đầu ca + thu tiền mặt − khoản chi | đúng | Must | TT-FR-011, TT-UC-002, TT-BR-004 | |
| TT-AC-038 | Có trả lại chuyển dư và hoàn tiền huỷ đơn | ngoại lệ | Must | TT-FR-011, TT-UC-002, TT-BR-004, TT-BR-002 | |
| TT-AC-039 | Thu tiền mặt tính sau tiền thối | biên | Must | TT-FR-011, TT-UC-002, TT-BR-004 | |
| TT-AC-040 | Đơn trả kết hợp chỉ cộng phần tiền mặt | ngoại lệ | Must | TT-FR-011, TT-UC-002, TT-BR-004 | |
| TT-AC-041 | Tổng chuyển khoản đã xác nhận theo từng tài khoản nhận | đúng | Must | TT-FR-012, TT-UC-002, TT-BR-002 | |
| TT-AC-042 | Khoản Chờ thanh toán chưa xác nhận không được cộng | sai | Must | TT-FR-012, TT-UC-002, TT-BR-002 | |
| TT-AC-043 | Khoản chuyển dư cộng theo số tiền thực nhận | ngoại lệ | Must | TT-FR-012, TT-UC-002, TT-BR-002 | |
| TT-AC-044 | Đếm thiếu ra lệch âm | đúng | Must | TT-FR-013, TT-UC-002, TT-BR-004 | |
| TT-AC-045 | Đếm đúng tiền mặt phải có: lệch 0đ | biên | Must | TT-FR-013, TT-UC-002, TT-BR-004 | |
| TT-AC-046 | Tiền đếm 0đ | biên | Must | TT-FR-013, TT-UC-002, TT-BR-004 | |
| TT-AC-047 | Tiền đếm âm | sai | Must | TT-FR-013, TT-UC-002 | |
| TT-AC-048 | Lệch khác 0 đã có lý do thì chốt được | đúng | Must | TT-FR-014, TT-UC-002, TT-BR-004, CA-BR-005 | |
| TT-AC-049 | Lệch −10.000đ chưa chọn lý do | sai | Must | TT-FR-014, TT-UC-002, TT-BR-004 | |
| TT-AC-050 | Lệch dư 1.000đ vẫn bắt lý do (không có ngưỡng bỏ qua) | biên | Must | TT-FR-014, TT-UC-002, TT-BR-004 | |
| TT-AC-051 | Lệch 0đ không cần lý do | ngoại lệ | Must | TT-FR-014, TT-UC-002, TT-BR-004 | |
| TT-AC-052 | Đánh dấu chuyển khoản "cần kiểm" kèm lý do, vào báo cáo ca | đúng | Must | TT-FR-015, TT-UC-002, TT-BR-002 | |
| TT-AC-053 | Đánh dấu "cần kiểm" không có lý do | sai | Must | TT-FR-015, TT-UC-002, TT-BR-002 | |
| TT-AC-054 | Ghi ca Đã chốt đủ số liệu quỹ và bảng số lượng | đúng | Must | TT-FR-016, TT-UC-002, TT-BR-004, KHO-BR-019 | |
| TT-AC-055 | Ca lệch 0đ: bản ghi ca có lý do lệch trống | ngoại lệ | Must | TT-FR-016, TT-UC-002, TT-BR-004 | |
| TT-AC-056 | Ca không có đơn nào vẫn chốt được | biên | Must | TT-FR-016, TT-UC-002, TT-BR-004 | |
| TT-AC-057 | Sai sót của ca cũ ghi ở ca đang mở, trỏ về ca cũ | đúng | Must | TT-FR-017, TT-UC-002, CA-BR-004 | |
| TT-AC-058 | Ghi bản ghi mới vào ca đã chốt bị từ chối | sai | Must | TT-FR-017, TT-UC-002, CA-BR-004 | |
| TT-AC-059 | Báo cáo ca đủ các mục tiền và phần số lượng | đúng | Must | TT-FR-018, TT-UC-002, TT-BR-004, KHO-BR-019 | |
| TT-AC-060 | Món tặng: giá niêm yết vào tổng món tặng, doanh thu 0đ | biên | Must | TT-FR-018, TT-UC-002, DON-BR-006 | |
| TT-AC-061 | Quản trị xem báo cáo ca: không có giá vốn, lãi | ngoại lệ | Must | TT-FR-018, TT-UC-002, CA-BR-010 | |
| TT-AC-062 | Người chịu trách nhiệm ca chốt ca | đúng | Must | TT-FR-019, TT-UC-002, CA-BR-003 | |
| TT-AC-063 | Người chịu trách nhiệm cùng chốt ca | biên | Must | TT-FR-019, TT-UC-002, CA-BR-003 | |
| TT-AC-064 | Người có việc 16 chốt ca của người khác | ngoại lệ | Must | TT-FR-019, TT-UC-002, CA-BR-003 | |
| TT-AC-065 | Người không chịu trách nhiệm, không có việc 16 | sai | Must | TT-FR-019, TT-UC-002, CA-BR-003 | |
| TT-AC-066 | Mất điện trước khi xác nhận chốt: ca vẫn Đang mở, không có số đếm | đúng | Must | TT-FR-020, TT-UC-002 | |
| TT-AC-067 | Đóng hộp chốt ca giữa chừng | ngoại lệ | Must | TT-FR-020, TT-UC-002 | |
| TT-AC-068 | Mất điện ngay sau khi đã xác nhận chốt | biên | Must | TT-FR-020, TT-UC-002 | |
| TT-AC-069 | Quản trị thêm tài khoản nhận thứ 3 | đúng | Must | TT-FR-021, TT-UC-005, TT-BR-002 | |
| TT-AC-070 | Quản trị sửa tên chủ tài khoản | đúng | Must | TT-FR-021, TT-UC-005, TT-BR-002 | |
| TT-AC-071 | Mã VietQR dùng tài khoản nhận đã khai | đúng | Must | TT-FR-021, DON-UC-001, TT-BR-002 | |
| TT-AC-072 | Thêm tài khoản thứ 4 | biên | Must | TT-FR-021, TT-UC-005, TT-BR-002 | |
| TT-AC-073 | Thêm tài khoản trùng tài khoản đã có | sai | Must | TT-FR-021, TT-UC-005, TT-BR-002 | |
| TT-AC-074 | Để trống số tài khoản | sai | Must | TT-FR-021, TT-UC-005, TT-BR-002 | |
| TT-AC-075 | Nhân viên khai báo tài khoản nhận | sai | Must | TT-FR-021, TT-UC-005, CA-BR-007 | |
| TT-AC-076 | Bỏ tài khoản: khoản chuyển khoản cũ giữ tài khoản cũ | ngoại lệ | Must | TT-FR-021, TT-UC-005, TT-BR-002 | |
| TT-AC-077 | Quản trị xem báo cáo ngày gộp 2 ca đã chốt | đúng | Must | TT-FR-025, TT-UC-004, TT-BR-006, CA-BR-010 | |
| TT-AC-078 | Ca qua nửa đêm tính vào ngày mở ca | biên | Must | TT-FR-025, TT-UC-004, TT-BR-006 | |
| TT-AC-079 | Ngày không có ca | ngoại lệ | Must | TT-FR-025, TT-UC-004, TT-BR-006 | |
| TT-AC-080 | Ca còn Đang mở không cộng vào báo cáo ngày | ngoại lệ | Must | TT-FR-025, TT-UC-004, TT-BR-006 | |
| TT-AC-081 | Nhân viên không có việc 16 chỉ thấy số lượng đã bán và doanh thu | ngoại lệ | Must | TT-FR-025, TT-UC-004, TT-BR-006, CA-BR-003 | |
| TT-AC-082 | Chưa đăng nhập thì không xem được báo cáo ngày | sai | Must | TT-FR-025, TT-UC-004 | |
| TT-AC-083 | Bảng số lượng: bán ra theo món, đã dùng, còn lại | đúng | Must | TT-FR-026, TT-UC-002, KHO-BR-019, CA-BR-010 | |
| TT-AC-084 | Quản trị chốt ca: bảng số lượng vẫn không có số tiền | ngoại lệ | Must | TT-FR-026, TT-UC-002, CA-BR-010 | |
| TT-AC-085 | Nguyên liệu không dùng trong ca | biên | Must | TT-FR-026, TT-UC-002, KHO-BR-019 | |
| TT-AC-086 | Món đã huỷ không tính vào bán ra | biên | Must | TT-FR-026, TT-UC-002, KHO-BR-019 | |
| TT-AC-087 | Đếm theo đơn vị gốc, chênh trong mức cho phép | đúng | Must | TT-FR-027, TT-UC-002, KHO-BR-019, KHO-BR-015 | |
| TT-AC-088 | Đếm theo đơn vị mua, quy đổi, chênh vượt mức | đúng | Must | TT-FR-027, TT-UC-002, KHO-BR-019, KHO-BR-015 | |
| TT-AC-089 | Chênh bằng đúng mức cho phép | biên | Must | TT-FR-027, TT-UC-002, KHO-BR-015 | |
| TT-AC-090 | Chênh hơn mức cho phép 0,1 | biên | Must | TT-FR-027, TT-UC-002, KHO-BR-015 | |
| TT-AC-091 | Tồn tính 0: mức cho phép 0 | ngoại lệ | Must | TT-FR-027, TT-UC-002, KHO-BR-015 | |
| TT-AC-092 | Số đếm âm | sai | Must | TT-FR-027, TT-UC-002, KHO-BR-019 | |
| TT-AC-093 | Số đếm có 2 chữ số thập phân | sai | Must | TT-FR-027, TT-UC-002, KHO-BR-019 | |
| TT-AC-094 | Chênh vượt mức có lý do thì lưu số đếm | đúng | Must | TT-FR-028, TT-UC-002, KHO-BR-002 | |
| TT-AC-095 | Chênh vượt mức chưa có lý do | sai | Must | TT-FR-028, TT-UC-002, KHO-BR-002 | |
| TT-AC-096 | Chênh trong mức, bắt buộc lý do đang bật, chưa có lý do | ngoại lệ | Must | TT-FR-028, TT-UC-002, KHO-BR-019, CA-BR-005 | |
| TT-AC-097 | Chênh trong mức, bắt buộc lý do đã tắt | ngoại lệ | Must | TT-FR-028, TT-UC-002, CA-BR-005 | |
| TT-AC-098 | Chênh vượt mức khi bắt buộc lý do đã tắt vẫn bắt lý do | ngoại lệ | Must | TT-FR-028, TT-UC-002, KHO-BR-002, CA-BR-005 | |
| TT-AC-099 | Chênh 0 không cần lý do | biên | Must | TT-FR-028, TT-UC-002, KHO-BR-019 | |
| TT-AC-100 | Số đếm lưu "chờ xác nhận", tồn không đổi | đúng | Must | TT-FR-029, TT-UC-002, KHO-BR-019 | |
| TT-AC-101 | Còn nguyên liệu chưa đếm thì nhắc | ngoại lệ | Must | TT-FR-029, TT-UC-002, KHO-BR-019 | |
| TT-AC-102 | Vẫn chốt ca khi còn nguyên liệu chưa đếm | ngoại lệ | Must | TT-FR-029, TT-UC-002, KHO-BR-019 | |
| TT-AC-103 | Đếm đủ mọi nguyên liệu thì không nhắc | biên | Must | TT-FR-029, TT-UC-002, KHO-BR-019 | |
| TT-AC-104 | Không còn món Chờ pha thì cho đếm | đúng | Must | TT-FR-030, TT-UC-002, KHO-BR-019 | |
| TT-AC-105 | Còn 2 món Chờ pha: khoá ô số đếm | sai | Must | TT-FR-030, TT-UC-002, KHO-BR-019 | |
| TT-AC-106 | Còn món Chờ pha: không chốt được ca | sai | Must | TT-FR-030, TT-UC-002, KHO-BR-019 | |
| TT-AC-107 | Mở hàng chờ pha từ thông báo chặn | ngoại lệ | Must | TT-FR-030, TT-UC-002 | |
| TT-AC-108 | Còn 1 món Chờ pha sau khi pha xong 1 món | biên | Must | TT-FR-030, TT-UC-002, KHO-BR-019 | |

## Kịch bản — TT

Bắt buộc cho AC mức Must. Dữ liệu là dữ liệu giả.

**Dữ liệu dùng chung** (kịch bản ghi khác thì theo kịch bản):

- Tài khoản: `HIEN01` (Quản trị, chủ quán); `AN01` (Nhân viên, người chịu trách nhiệm ca chiều, không có quyền được cấp nào); `BINH01` (Nhân viên, được cấp việc 16 "xem báo cáo mọi ca, chốt ca mà mình không chịu trách nhiệm" và việc 17 "duyệt khoản chi vượt ngưỡng"); `CUONG01` (Nhân viên, chưa có quyền nào); `DUNG01` (Nhân viên, không có quyền được cấp nào).
- Ca sáng 08/12/2026: mở 06:30:10, chốt 12:58:40, người chịu trách nhiệm `BINH01`.
- Ca chiều 08/12/2026: mở 13:00:05, người chịu trách nhiệm `AN01`, tiền đầu ca 500.000đ. Trước khi chốt: thu tiền mặt (sau tiền thối) 820.000đ; một khoản chi 120.000đ "mua đá"; tiền mặt phải có 1.200.000đ. Chuyển khoản đã xác nhận: Vietcombank 0123456789 có 5 khoản, tổng 1.250.000đ; MB 9876543210 có 2 khoản, tổng 300.000đ.
- Tài khoản nhận: Vietcombank 0123456789 NGUYEN THI HIEN; MB 9876543210 NGUYEN THI HIEN.
- Ngưỡng tự chi: 10.000.000đ (mặc định).
- Danh sách lý do: loại "khoản chi": mua đá, mua trái cây, đồ dùng gấp, trả tiền giao hàng, Khác. Loại "lệch quỹ": thối nhầm, quên ghi khoản chi, Khác. Loại "chênh số đếm khi chốt ca" (mặc định bật bắt buộc): pha dư, rơi vãi khi xay, đổ, Khác. Mọi loại đang bật bắt buộc.
- Nguyên liệu ở bảng số lượng của ca chiều (16 nguyên liệu), trong đó: Sữa đặc (ml, nhóm sữa kem, 5% tồn tính); Sữa tươi (ml, 5% tồn tính); Cà phê hạt (g, đơn vị mua "túi" = 500 g, nhóm cà phê, 3% tồn tính); Cà phê bột (g, 3% tồn tính); Đường (g, 5% tồn tính); Ly nhựa 500 ml (cái, lượng cố định 2 cái); Ly thuỷ tinh (cái, lượng cố định 0 cái).

### TT-AC-001 — Ghi khoản chi đủ số tiền, người nhận, mục đích, ghi chú (TT-FR-001)
```gherkin
Cho trước ca chiều 08/12/2026 Đang mở, tiền mặt phải có 1.320.000đ
  Và AN01 đang đăng nhập
Khi AN01 ghi khoản chi 120.000đ, người nhận "Cô Hoa bán đá", mục đích "mua đá", ghi chú "2 bao"
Thì ca chiều có thêm khoản chi 120.000đ, người nhận "Cô Hoa bán đá", mục đích "mua đá", ghi chú "2 bao", người ghi AN01, giờ lấy từ đồng hồ máy
  Và hiện "Đã ghi khoản chi."
```

### TT-AC-002 — Chưa chọn mục đích khi loại "khoản chi" bật bắt buộc lý do (TT-FR-001, CA-BR-005)
```gherkin
Cho trước ca chiều Đang mở, tiền mặt phải có 1.320.000đ
  Và loại lý do "khoản chi" đang bật bắt buộc (mặc định khi mới cài)
Khi AN01 xác nhận khoản chi 120.000đ, người nhận "Cô Hoa bán đá", chưa chọn mục đích
Thì khoản chi không được lưu, tiền mặt phải có vẫn 1.320.000đ
  Và hiện "Chọn lý do."
```

### TT-AC-003 — Chọn mục đích "Khác" mà chưa ghi chú (TT-FR-001, CA-BR-005)
```gherkin
Cho trước ca chiều Đang mở, tiền mặt phải có 1.320.000đ
  Và AN01 đã nhập số tiền 35.000đ, người nhận "Anh Tư sửa vòi nước"
Khi AN01 chọn mục đích "Khác" và để trống ghi chú
Thì không xác nhận được khoản chi (nút xác nhận mờ)
  Và ca chiều không có khoản chi 35.000đ, tiền mặt phải có vẫn 1.320.000đ
```

### TT-AC-004 — Số tiền nguyên dương, không lớn hơn tiền mặt phải có (TT-FR-002)
```gherkin
Cho trước ca chiều Đang mở, tiền mặt phải có 1.320.000đ
Khi AN01 xác nhận khoản chi 150.000đ, người nhận "Chị Lan bán trái cây", mục đích "mua trái cây"
Thì khoản chi 150.000đ được lưu vào ca chiều
  Và tiền mặt phải có còn 1.170.000đ
  Và hiện "Đã ghi khoản chi."
```

### TT-AC-005 — Số tiền bằng đúng tiền mặt phải có (TT-FR-002, TT-BR-004)
```gherkin
Cho trước ca chiều Đang mở, tiền mặt phải có 1.320.000đ
  Và ngưỡng tự chi 10.000.000đ
Khi AN01 xác nhận khoản chi 1.320.000đ, người nhận "Đại lý sữa Hoà An", mục đích "trả tiền giao hàng"
Thì khoản chi 1.320.000đ được lưu vào ca chiều
  Và tiền mặt phải có còn 0đ
  Và hiện "Đã ghi khoản chi."
```

### TT-AC-006 — Số tiền lớn hơn tiền mặt phải có 1đ (TT-FR-002, TT-BR-004)
```gherkin
Cho trước ca chiều Đang mở, tiền mặt phải có 1.320.000đ
Khi AN01 xác nhận khoản chi 1.320.001đ, người nhận "Đại lý sữa Hoà An", mục đích "trả tiền giao hàng"
Thì khoản chi không được lưu, tiền mặt phải có vẫn 1.320.000đ
  Và hiện "Số tiền không hợp lệ hoặc lớn hơn tiền trong quỹ."
```

### TT-AC-007 — Số tiền 0đ (TT-FR-002)
```gherkin
Cho trước ca chiều Đang mở, tiền mặt phải có 1.320.000đ
Khi AN01 xác nhận khoản chi 0đ, người nhận "Cô Hoa bán đá", mục đích "mua đá"
Thì khoản chi không được lưu
  Và hiện "Số tiền không hợp lệ hoặc lớn hơn tiền trong quỹ."
```

### TT-AC-008 — Số tiền âm (TT-FR-002)
```gherkin
Cho trước ca chiều Đang mở, tiền mặt phải có 1.320.000đ
Khi AN01 xác nhận khoản chi −50.000đ, người nhận "Cô Hoa bán đá", mục đích "mua đá"
Thì khoản chi không được lưu, tiền mặt phải có vẫn 1.320.000đ
  Và hiện "Số tiền không hợp lệ hoặc lớn hơn tiền trong quỹ."
```

### TT-AC-009 — Số tiền có phần lẻ (TT-FR-002)
```gherkin
Cho trước ca chiều Đang mở, tiền mặt phải có 1.320.000đ
Khi AN01 xác nhận khoản chi 12.500,5đ, người nhận "Cô Hoa bán đá", mục đích "mua đá"
Thì khoản chi không được lưu, tiền mặt phải có vẫn 1.320.000đ
  Và hiện "Số tiền không hợp lệ hoặc lớn hơn tiền trong quỹ."
```

### TT-AC-010 — Khoản lớn hơn ngưỡng tự chi đã đặt thì đòi duyệt (TT-FR-003, TT-BR-005)
```gherkin
Cho trước quản trị đã đặt ngưỡng tự chi 2.000.000đ
  Và ca chiều Đang mở, tiền mặt phải có 3.000.000đ
Khi AN01 xác nhận khoản chi 2.500.000đ, người nhận "Nhà phân phối sữa Hoà An", mục đích "trả tiền giao hàng"
Thì hiện "Cần người có quyền nhập tài khoản và mật khẩu để duyệt."
  Và khoản chi chưa được lưu, tiền mặt phải có vẫn 3.000.000đ
```

### TT-AC-011 — Khoản bằng ngưỡng 10.000.000đ không cần duyệt (TT-FR-003, TT-BR-005)
```gherkin
Cho trước ngưỡng tự chi 10.000.000đ
  Và ca chiều Đang mở, tiền mặt phải có 12.000.000đ
Khi AN01 xác nhận khoản chi 10.000.000đ, người nhận "Xưởng rang Mang Yang", mục đích "trả tiền giao hàng"
Thì khoản chi 10.000.000đ được lưu, không đòi người duyệt, ô người duyệt để trống
  Và tiền mặt phải có còn 2.000.000đ
  Và hiện "Đã ghi khoản chi."
```

### TT-AC-012 — Khoản 10.000.001đ phải duyệt (TT-FR-003, TT-BR-005)
```gherkin
Cho trước ngưỡng tự chi 10.000.000đ
  Và ca chiều Đang mở, tiền mặt phải có 12.000.000đ
Khi AN01 xác nhận khoản chi 10.000.001đ, người nhận "Xưởng rang Mang Yang", mục đích "trả tiền giao hàng"
Thì hiện "Cần người có quyền nhập tài khoản và mật khẩu để duyệt."
  Và khoản chi chưa được lưu, tiền mặt phải có vẫn 12.000.000đ
```

### TT-AC-013 — Ngưỡng tính theo từng khoản, không cộng dồn trong ca (TT-FR-003, TT-BR-005)
```gherkin
Cho trước ngưỡng tự chi 2.000.000đ
  Và ca chiều đã có khoản chi 1.500.000đ lúc 14:00:12 do AN01 tự chi, tiền mặt phải có còn 1.500.000đ
Khi AN01 xác nhận thêm khoản chi 1.500.000đ, người nhận "Đại lý ly nhựa Phú Thịnh", mục đích "đồ dùng gấp"
Thì khoản chi 1.500.000đ được lưu, không đòi người duyệt (tổng hai khoản 3.000.000đ không được cộng để so ngưỡng)
  Và tiền mặt phải có còn 0đ
  Và hiện "Đã ghi khoản chi."
```

### TT-AC-014 — Người có quyền duyệt chi duyệt đúng mật khẩu (TT-FR-004)
```gherkin
Cho trước ngưỡng tự chi 2.000.000đ, ca chiều Đang mở, tiền mặt phải có 3.000.000đ
  Và AN01 đã nhập khoản chi 2.500.000đ "trả tiền giao hàng", hệ thống đang đòi duyệt
  Và BINH01 có việc 17 "duyệt khoản chi vượt ngưỡng"
Khi BINH01 duyệt khoản chi bằng tài khoản BINH01, mật khẩu đúng, chọn đồng ý
Thì khoản chi 2.500.000đ được lưu vào ca chiều với người ghi AN01, người duyệt BINH01, giờ duyệt lấy từ đồng hồ máy
  Và tiền mặt phải có còn 500.000đ
  Và hiện "Đã ghi khoản chi."
```

### TT-AC-015 — Người duyệt sai mật khẩu (TT-FR-004, TT-BR-005)
```gherkin
Cho trước AN01 đã nhập khoản chi 2.500.000đ vượt ngưỡng 2.000.000đ, hệ thống đang đòi duyệt
  Và tiền mặt phải có của ca chiều 3.000.000đ
Khi BINH01 duyệt bằng tài khoản BINH01 với mật khẩu sai
Thì khoản chi không được lưu, tiền mặt phải có vẫn 3.000.000đ
  Và hiện "Sai tên tài khoản hoặc mật khẩu."
```

### TT-AC-016 — Người duyệt không có quyền duyệt chi (TT-FR-004, CA-BR-003)
```gherkin
Cho trước AN01 đã nhập khoản chi 2.500.000đ vượt ngưỡng 2.000.000đ, hệ thống đang đòi duyệt
  Và CUONG01 không có việc 17
Khi CUONG01 duyệt bằng tài khoản CUONG01 với mật khẩu đúng
Thì khoản chi không được lưu, tiền mặt phải có vẫn 3.000.000đ
  Và hiện "Bạn không có quyền làm việc này."
```

### TT-AC-017 — Người duyệt chọn không đồng ý (TT-FR-004, TT-BR-005)
```gherkin
Cho trước AN01 đã nhập khoản chi 2.500.000đ vượt ngưỡng 2.000.000đ, hệ thống đang đòi duyệt
  Và tiền mặt phải có của ca chiều 3.000.000đ
Khi BINH01 nhập tài khoản BINH01, mật khẩu đúng và chọn không đồng ý
Thì khoản chi không được lưu
  Và ca chiều không có khoản chi 2.500.000đ, tiền mặt phải có vẫn 3.000.000đ
```

### TT-AC-018 — Nhân viên tự duyệt khoản chi của chính mình (TT-FR-004, CA-BR-003)
```gherkin
Cho trước BINH01 có việc 17 và đang đăng nhập ghi khoản chi
  Và BINH01 đã nhập khoản chi 2.500.000đ vượt ngưỡng 2.000.000đ, hệ thống đang đòi duyệt
Khi BINH01 duyệt khoản đó bằng chính tài khoản BINH01, mật khẩu đúng, chọn đồng ý
Thì hệ thống không nhận duyệt, khoản chi không được lưu
  Và tiền mặt phải có của ca chiều vẫn 3.000.000đ
```

### TT-AC-019 — Quản trị tự duyệt khoản chi của chính mình (TT-FR-004, CA-BR-003)
```gherkin
Cho trước HIEN01 (Quản trị) đang đăng nhập ở ca chiều, tiền mặt phải có 3.000.000đ
  Và HIEN01 đã nhập khoản chi 2.500.000đ vượt ngưỡng 2.000.000đ, hệ thống đang đòi duyệt
Khi HIEN01 duyệt khoản đó bằng chính tài khoản HIEN01, mật khẩu đúng, chọn đồng ý
Thì khoản chi 2.500.000đ được lưu với người ghi HIEN01, người duyệt HIEN01
  Và tiền mặt phải có còn 500.000đ
  Và hiện "Đã ghi khoản chi."
```

### TT-AC-020 — Khoản chi ghi vào ca đang mở, tiền mặt phải có giảm đúng số (TT-FR-005, CA-BR-004)
```gherkin
Cho trước ca chiều 08/12/2026 Đang mở (mở 13:00:05), tiền mặt phải có 1.320.000đ
Khi AN01 xác nhận khoản chi 120.000đ, người nhận "Cô Hoa bán đá", mục đích "mua đá"
Thì khoản chi thuộc ca chiều 08/12/2026, người ghi AN01, giờ lấy từ đồng hồ máy
  Và tiền mặt phải có của ca chiều còn 1.200.000đ
  Và hiện "Đã ghi khoản chi."
```

### TT-AC-021 — Không có ca Đang mở thì không ghi được khoản chi (TT-FR-005, CA-BR-004)
```gherkin
Cho trước ca sáng 08/12/2026 đã chốt lúc 12:58:40 và chưa có ca nào Đang mở trên máy quầy
Khi AN01 ghi khoản chi 50.000đ, mục đích "mua đá"
Thì khoản chi không được lưu
  Và hệ thống yêu cầu mở ca (nhập tiền đầu ca) trước
  Và ca sáng 08/12/2026 không có khoản chi mới
```

### TT-AC-022 — Mất điện lúc đang lưu: không có khoản chi nửa chừng (TT-FR-005)
```gherkin
Cho trước ca chiều Đang mở, tiền mặt phải có 1.320.000đ
  Và AN01 vừa xác nhận khoản chi 120.000đ, người nhận "Cô Hoa bán đá", mục đích "mua đá"
Khi máy quầy mất điện trong lúc đang ghi khoản chi
Thì khi bật lại máy, ca chiều hoặc có đủ khoản chi 120.000đ (số tiền, người nhận, mục đích, người ghi, giờ) và tiền mặt phải có 1.200.000đ, hoặc không có khoản đó và tiền mặt phải có 1.320.000đ
  Và không có khoản chi nào thiếu số tiền, người nhận hoặc mục đích
```

### TT-AC-023 — Sửa sai bằng dòng điều chỉnh trỏ về khoản cũ (TT-FR-006, CA-BR-004)
```gherkin
Cho trước ca chiều có khoản chi lúc 14:10:05 số tiền 150.000đ, mục đích "mua trái cây", người ghi AN01
  Và tiền mặt phải có 1.170.000đ; số đúng của khoản đó là 105.000đ
Khi AN01 ghi dòng điều chỉnh −45.000đ cho khoản lúc 14:10:05 với lý do "Khác", ghi chú "ghi nhầm số tiền"
Thì khoản lúc 14:10:05 vẫn ghi 150.000đ
  Và ca chiều có dòng điều chỉnh −45.000đ trỏ về khoản lúc 14:10:05, kèm lý do, ghi chú, người AN01, giờ
  Và tiền mặt phải có thành 1.215.000đ
```

### TT-AC-024 — Không cho sửa khoản chi đã lưu (TT-FR-006, CA-BR-004)
```gherkin
Cho trước ca chiều có khoản chi lúc 14:10:05 số tiền 150.000đ, tiền mặt phải có 1.170.000đ
Khi AN01 sửa số tiền của khoản lúc 14:10:05 thành 105.000đ
Thì hệ thống không cho sửa khoản đã lưu
  Và khoản lúc 14:10:05 vẫn 150.000đ, tiền mặt phải có vẫn 1.170.000đ
```

### TT-AC-025 — Quản trị cũng không xoá được khoản chi đã lưu (TT-FR-006, CA-BR-004)
```gherkin
Cho trước ca chiều có khoản chi lúc 14:10:05 số tiền 150.000đ
  Và HIEN01 (Quản trị) đang đăng nhập
Khi HIEN01 xoá khoản chi lúc 14:10:05
Thì hệ thống không cho xoá
  Và khoản lúc 14:10:05 vẫn còn trong ca chiều với số tiền 150.000đ
```

### TT-AC-026 — Dòng điều chỉnh chưa có lý do (TT-FR-006, CA-BR-005)
```gherkin
Cho trước ca chiều có khoản chi lúc 14:10:05 số tiền 150.000đ, tiền mặt phải có 1.170.000đ
Khi AN01 lưu dòng điều chỉnh −45.000đ cho khoản lúc 14:10:05 mà chưa chọn lý do
Thì dòng điều chỉnh không được lưu, tiền mặt phải có vẫn 1.170.000đ
  Và hiện "Chọn lý do."
```

### TT-AC-027 — Mới cài: ngưỡng tự chi mặc định 10.000.000đ (TT-FR-008, TT-BR-005)
```gherkin
Cho trước phần mềm vừa cài mới, chưa ai đổi ngưỡng tự chi
Khi HIEN01 mở cài đặt ngưỡng tự chi
Thì ngưỡng tự chi hiện 10.000.000đ, tính theo từng khoản
```

### TT-AC-028 — Quản trị đổi ngưỡng, ghi người, giờ, giá trị trước và sau (TT-FR-008, TT-BR-005)
```gherkin
Cho trước ngưỡng tự chi đang 10.000.000đ
Khi HIEN01 lưu ngưỡng tự chi 2.000.000đ
Thì ngưỡng tự chi thành 2.000.000đ
  Và lịch sử thao tác có dòng: người HIEN01, giờ lấy từ đồng hồ máy, giá trị trước 10.000.000đ, giá trị sau 2.000.000đ
```

### TT-AC-029 — Ngưỡng 0đ được nhận (TT-FR-008, TT-BR-005)
```gherkin
Cho trước ngưỡng tự chi đang 10.000.000đ
Khi HIEN01 lưu ngưỡng tự chi 0đ
Thì ngưỡng tự chi thành 0đ
  Và lịch sử thao tác ghi giá trị trước 10.000.000đ, giá trị sau 0đ
```

### TT-AC-030 — Ngưỡng âm (TT-FR-008)
```gherkin
Cho trước ngưỡng tự chi đang 10.000.000đ
Khi HIEN01 lưu ngưỡng tự chi −1đ
Thì ngưỡng không đổi, vẫn 10.000.000đ
  Và hiện "Giá trị phải là số không âm."
```

### TT-AC-031 — Ngưỡng có phần lẻ (TT-FR-008)
```gherkin
Cho trước ngưỡng tự chi đang 10.000.000đ
Khi HIEN01 lưu ngưỡng tự chi 1.500.000,5đ
Thì ngưỡng không đổi, vẫn 10.000.000đ
  Và hiện "Giá trị phải là số không âm."
```

### TT-AC-032 — Nhân viên đổi ngưỡng tự chi (TT-FR-008, CA-BR-003)
```gherkin
Cho trước ngưỡng tự chi đang 10.000.000đ
  Và AN01 (Nhân viên) đang đăng nhập
Khi AN01 lưu ngưỡng tự chi 20.000.000đ
Thì ngưỡng không đổi, vẫn 10.000.000đ
  Và hiện "Bạn không có quyền làm việc này."
```

### TT-AC-033 — Không còn đơn chưa thu thì qua bước kiểm đơn (TT-FR-009, DON-BR-002)
```gherkin
Cho trước ca chiều có 40 đơn đã thu và 1 đơn D-0044 Đã huỷ; không có đơn Chờ thanh toán hay Chưa thu
  Và không còn lỗi tạm thời Chưa đóng, không còn món Chờ pha
Khi AN01 chọn chốt ca
Thì không có thông báo đơn chưa thu
  Và hiện tiền mặt phải có 1.200.000đ và ô nhập tiền đếm thực
```

### TT-AC-034 — Còn đơn Chờ thanh toán và đơn Chưa thu (TT-FR-009, DON-BR-002)
```gherkin
Cho trước ca chiều còn đơn D-0031 Chờ thanh toán 55.000đ (chuyển khoản chưa xác nhận)
  Và đơn D-0035 trả sau ở trạng thái Chưa thu 40.000đ, món đã pha xong
Khi AN01 chọn chốt ca
Thì hiện "Còn đơn chưa thu, chưa chốt được."
  Và hiện danh sách 2 đơn: D-0031 Chờ thanh toán 55.000đ; D-0035 Chưa thu 40.000đ
  Và ca chiều vẫn Đang mở
```

### TT-AC-035 — Lỗi tạm thời đã đóng hết thì không chặn (TT-FR-010, DON-BR-005)
```gherkin
Cho trước ca chiều có 1 lỗi tạm thời ghi lúc 15:10:02 "đã thu quên làm" của đơn D-0029, đã đóng lúc 15:25:40 với cách xử lý "làm bù"
  Và không còn đơn chưa thu, không còn món Chờ pha
Khi AN01 chọn chốt ca
Thì không có thông báo lỗi tạm thời
  Và hiện tiền mặt phải có 1.200.000đ và ô nhập tiền đếm thực
```

### TT-AC-036 — Còn lỗi tạm thời Chưa đóng (TT-FR-010, DON-BR-005)
```gherkin
Cho trước ca chiều có lỗi tạm thời ghi lúc 16:20:15 "đã làm quên ghi đơn" ở trạng thái Chưa đóng
Khi AN01 chọn chốt ca
Thì hiện "Còn lỗi tạm thời chưa đóng."
  Và hiện danh sách 1 lỗi: 16:20:15, "đã làm quên ghi đơn", người ghi AN01
  Và ca chiều vẫn Đang mở
```

### TT-AC-037 — Tiền mặt phải có = đầu ca + thu tiền mặt − khoản chi (TT-FR-011, TT-BR-004)
```gherkin
Cho trước ca chiều: tiền đầu ca 500.000đ, thu tiền mặt (sau tiền thối) 820.000đ, một khoản chi 120.000đ
  Và không có trả lại chuyển dư, không có hoàn tiền
Khi AN01 chọn chốt ca
Thì tiền mặt phải có hiện 1.200.000đ
```

### TT-AC-038 — Có trả lại chuyển dư và hoàn tiền huỷ đơn (TT-FR-011, TT-BR-004)
```gherkin
Cho trước ca chiều: tiền đầu ca 500.000đ, thu tiền mặt 820.000đ, khoản chi 120.000đ
  Và đơn D-0038 phải trả 55.000đ, tiền về 60.000đ, đã trả lại khách 5.000đ tiền mặt với ghi chú "chuyển dư"
  Và đơn D-0040 đã thu tiền mặt 29.000đ rồi huỷ, đã hoàn khách 29.000đ tiền mặt
Khi AN01 chọn chốt ca
Thì tiền mặt phải có hiện 1.166.000đ (500.000 + 820.000 − 120.000 − 5.000 − 29.000)
```

### TT-AC-039 — Thu tiền mặt tính sau tiền thối (TT-FR-011, TT-BR-004)
```gherkin
Cho trước ca có tiền đầu ca 500.000đ, không có khoản chi
  Và chỉ có đơn D-0001 phải trả 47.000đ, khách đưa 100.000đ tiền mặt, tiền thối 53.000đ
Khi AN01 chọn chốt ca
Thì tiền mặt phải có hiện 547.000đ (không phải 600.000đ)
```

### TT-AC-040 — Đơn trả kết hợp chỉ cộng phần tiền mặt (TT-FR-011, TT-BR-004)
```gherkin
Cho trước ca có tiền đầu ca 500.000đ, không có khoản chi
  Và chỉ có đơn D-0002 phải trả 47.000đ, khách trả 40.000đ tiền mặt và 7.000đ chuyển khoản đã xác nhận
Khi AN01 chọn chốt ca
Thì tiền mặt phải có hiện 540.000đ
```

### TT-AC-041 — Tổng chuyển khoản đã xác nhận theo từng tài khoản nhận (TT-FR-012, TT-BR-002)
```gherkin
Cho trước ca chiều có 5 khoản chuyển khoản đã xác nhận vào Vietcombank 0123456789: 250.000đ, 300.000đ, 200.000đ, 350.000đ, 150.000đ
  Và 2 khoản đã xác nhận vào MB 9876543210: 120.000đ, 180.000đ
Khi AN01 chọn chốt ca
Thì tổng chuyển khoản hiện: Vietcombank 0123456789 1.250.000đ; MB 9876543210 300.000đ
```

### TT-AC-042 — Khoản Chờ thanh toán chưa xác nhận không được cộng (TT-FR-012, TT-BR-002)
```gherkin
Cho trước ca chiều có 5 khoản đã xác nhận vào Vietcombank tổng 1.250.000đ
  Và đơn D-0031 có khoản chuyển khoản 55.000đ vào Vietcombank đang Chờ thanh toán, chưa ai xác nhận
Khi hệ thống tính tổng chuyển khoản của ca chiều ở bước chốt ca
Thì tổng Vietcombank hiện 1.250.000đ, không gồm 55.000đ của D-0031
```

### TT-AC-043 — Khoản chuyển dư cộng theo số tiền thực nhận (TT-FR-012, TT-BR-002)
```gherkin
Cho trước ca chiều có 5 khoản đã xác nhận vào Vietcombank tổng 1.250.000đ
  Và đơn D-0038 phải trả 55.000đ, AN01 đã xác nhận thực nhận 60.000đ vào Vietcombank và trả lại khách 5.000đ tiền mặt
Khi AN01 chọn chốt ca
Thì tổng Vietcombank hiện 1.310.000đ (gồm 60.000đ thực nhận của D-0038)
  Và khoản trả lại 5.000đ không trừ vào tổng chuyển khoản
```

### TT-AC-044 — Đếm thiếu ra lệch âm (TT-FR-013, TT-BR-004)
```gherkin
Cho trước ca chiều ở bước chốt ca, tiền mặt phải có 1.200.000đ
Khi AN01 nhập tiền đếm thực 1.190.000đ
Thì lệch quỹ hiện −10.000đ
```

### TT-AC-045 — Đếm đúng tiền mặt phải có: lệch 0đ (TT-FR-013, TT-BR-004)
```gherkin
Cho trước ca chiều ở bước chốt ca, tiền mặt phải có 1.200.000đ
Khi AN01 nhập tiền đếm thực 1.200.000đ
Thì lệch quỹ hiện 0đ
```

### TT-AC-046 — Tiền đếm 0đ (TT-FR-013, TT-BR-004)
```gherkin
Cho trước ca chiều ở bước chốt ca, tiền mặt phải có 1.200.000đ
Khi AN01 nhập tiền đếm thực 0đ
Thì hệ thống nhận số đếm 0đ
  Và lệch quỹ hiện −1.200.000đ
```

### TT-AC-047 — Tiền đếm âm (TT-FR-013)
```gherkin
Cho trước ca chiều ở bước chốt ca, tiền mặt phải có 1.200.000đ
Khi AN01 nhập tiền đếm thực −50.000đ
Thì hệ thống không nhận số đếm, không tính lệch
  Và hiện "Số không hợp lệ."
```

### TT-AC-048 — Lệch khác 0 đã có lý do thì chốt được (TT-FR-014, TT-BR-004)
```gherkin
Cho trước ca chiều ở bước chốt ca: tiền mặt phải có 1.200.000đ, tiền đếm thực 1.190.000đ, lệch −10.000đ
  Và AN01 đã chọn lý do lệch "thối nhầm"
  Và mọi nguyên liệu đã đếm, không còn món Chờ pha
Khi AN01 xác nhận chốt ca
Thì ca chiều thành Đã chốt với lệch −10.000đ, lý do lệch "thối nhầm"
```

### TT-AC-049 — Lệch −10.000đ chưa chọn lý do (TT-FR-014, TT-BR-004)
```gherkin
Cho trước ca chiều ở bước chốt ca: tiền mặt phải có 1.200.000đ, tiền đếm thực 1.190.000đ
  Và chưa chọn lý do lệch
Khi AN01 xác nhận chốt ca
Thì ca chiều vẫn Đang mở
  Và hiện "Lệch −10.000đ. Chọn lý do."
```

### TT-AC-050 — Lệch dư 1.000đ vẫn bắt lý do (không có ngưỡng bỏ qua) (TT-FR-014, TT-BR-004)
```gherkin
Cho trước ca chiều ở bước chốt ca: tiền mặt phải có 1.200.000đ, tiền đếm thực 1.201.000đ
  Và chưa chọn lý do lệch
Khi AN01 xác nhận chốt ca
Thì ca chiều vẫn Đang mở
  Và hiện "Lệch +1.000đ. Chọn lý do."
```

### TT-AC-051 — Lệch 0đ không cần lý do (TT-FR-014, TT-BR-004)
```gherkin
Cho trước ca chiều ở bước chốt ca: tiền mặt phải có 1.200.000đ, tiền đếm thực 1.200.000đ
  Và chưa chọn lý do lệch; mọi nguyên liệu đã đếm, không còn món Chờ pha
Khi AN01 xác nhận chốt ca
Thì ca chiều thành Đã chốt, không có thông báo đòi lý do lệch
```

### TT-AC-052 — Đánh dấu chuyển khoản "cần kiểm" kèm lý do, vào báo cáo ca (TT-FR-015, TT-BR-002)
```gherkin
Cho trước ca chiều có khoản chuyển khoản của đơn D-0027 số tiền 55.000đ vào Vietcombank 0123456789, AN01 xác nhận lúc 15:42:08
  Và ở bước chốt ca AN01 không thấy khoản này trên ứng dụng ngân hàng
Khi AN01 đánh dấu khoản của D-0027 là "cần kiểm" với lý do "không thấy trên ứng dụng ngân hàng"
Thì khoản của D-0027 mang dấu "cần kiểm" kèm lý do, người đánh dấu AN01, giờ
  Và phần xem trước báo cáo ca chiều có mục "khoản chuyển khoản cần kiểm": D-0027, 55.000đ, Vietcombank 0123456789, lý do "không thấy trên ứng dụng ngân hàng"
```

### TT-AC-053 — Đánh dấu "cần kiểm" không có lý do (TT-FR-015, TT-BR-002)
```gherkin
Cho trước ca chiều có khoản chuyển khoản của đơn D-0027 số tiền 55.000đ đã xác nhận
Khi AN01 đánh dấu khoản của D-0027 là "cần kiểm" mà không ghi lý do
Thì khoản của D-0027 không mang dấu "cần kiểm"
  Và mục "khoản chuyển khoản cần kiểm" của báo cáo ca chiều không có D-0027
```

### TT-AC-054 — Ghi ca Đã chốt đủ số liệu quỹ và bảng số lượng (TT-FR-016, TT-BR-004, KHO-BR-019)
```gherkin
Cho trước ca chiều ở bước chốt ca: tiền đầu ca 500.000đ, thu tiền mặt 820.000đ, chuyển khoản Vietcombank 1.250.000đ và MB 300.000đ, khoản chi 120.000đ
  Và tiền đếm thực 1.190.000đ, lý do lệch "thối nhầm"
  Và bảng số lượng đã lưu số đếm của 16 nguyên liệu, trong đó Sữa đặc đếm 800 ml, chênh −40 ml, lý do "pha dư"
Khi AN01 xác nhận chốt ca lúc 18:02:15
Thì ca chiều ở trạng thái Đã chốt với: tiền đầu ca 500.000đ; thu tiền mặt 820.000đ; thu chuyển khoản Vietcombank 0123456789 1.250.000đ, MB 9876543210 300.000đ; chi 120.000đ; tiền mặt phải có 1.200.000đ; tiền đếm 1.190.000đ; lệch −10.000đ; lý do lệch "thối nhầm"; người chốt AN01; giờ 18:02:15
  Và ca chiều có bảng số lượng gồm số đếm, chênh, lý do của 16 nguyên liệu, trong đó Sữa đặc 800 ml, −40 ml, "pha dư"
```

### TT-AC-055 — Ca lệch 0đ: bản ghi ca có lý do lệch trống (TT-FR-016, TT-BR-004)
```gherkin
Cho trước ca chiều ở bước chốt ca: tiền mặt phải có 1.200.000đ, tiền đếm thực 1.200.000đ
Khi AN01 xác nhận chốt ca lúc 18:05:00
Thì bản ghi ca chiều Đã chốt có tiền mặt phải có 1.200.000đ, tiền đếm 1.200.000đ, lệch 0đ, lý do lệch để trống, người chốt AN01, giờ 18:05:00
```

### TT-AC-056 — Ca không có đơn nào vẫn chốt được (TT-FR-016, TT-BR-004)
```gherkin
Cho trước ca chiều 10/12/2026 mở 13:00:00 bởi AN01, tiền đầu ca 500.000đ
  Và ca không có đơn, khoản chi hay chuyển khoản nào
  Và AN01 đã nhập tiền đếm thực 500.000đ
Khi AN01 xác nhận chốt ca
Thì ca chiều 10/12/2026 Đã chốt với thu tiền mặt 0đ, thu chuyển khoản 0đ, chi 0đ, tiền mặt phải có 500.000đ, tiền đếm 500.000đ, lệch 0đ
  Và bảng số lượng có phần bán ra theo món trống
```

### TT-AC-057 — Sai sót của ca cũ ghi ở ca đang mở, trỏ về ca cũ (TT-FR-017, CA-BR-004)
```gherkin
Cho trước ca sáng 08/12/2026 Đã chốt lúc 12:58:40 với khoản chi tổng 200.000đ
  Và ca chiều Đang mở, tiền mặt phải có 1.320.000đ
  Và lúc 13:20:30 AN01 phát hiện ca sáng quên ghi khoản chi 50.000đ trả tiền giao hàng
Khi AN01 ghi khoản chi 50.000đ, mục đích "trả tiền giao hàng", ghi chú trỏ về ca sáng 08/12/2026
Thì khoản chi 50.000đ thuộc ca chiều, có ghi chú trỏ về ca sáng 08/12/2026
  Và tiền mặt phải có ca chiều còn 1.270.000đ
  Và ca sáng vẫn có khoản chi tổng 200.000đ, báo cáo ca sáng không đổi
```

### TT-AC-058 — Ghi bản ghi mới vào ca đã chốt bị từ chối (TT-FR-017, CA-BR-004)
```gherkin
Cho trước ca sáng 08/12/2026 Đã chốt lúc 12:58:40 với khoản chi tổng 200.000đ và 35 đơn
Khi có một khoản chi 50.000đ được gửi ghi vào ca sáng 08/12/2026
Thì hệ thống từ chối ghi khoản đó vào ca sáng
  Và ca sáng vẫn có khoản chi tổng 200.000đ và 35 đơn
```

### TT-AC-059 — Báo cáo ca đủ các mục tiền và phần số lượng (TT-FR-018, TT-BR-004, KHO-BR-019)
```gherkin
Cho trước ca chiều 08/12/2026 đã chốt lúc 18:02:15 với 40 đơn đã thu, doanh thu 2.370.000đ
  Và tại quán 1.570.000đ, mang đi 800.000đ; tiền mặt 820.000đ, chuyển khoản 1.550.000đ
  Và 1 dòng tặng Cà phê đen giá niêm yết 20.000đ; khoản chi 120.000đ "mua đá"; lệch −10.000đ "thối nhầm"; khoản D-0027 55.000đ "cần kiểm"
  Và bảng số lượng: Cà phê sữa đá bán 12 ly; Sữa đặc đã dùng 360 ml, còn lại 840 ml, đếm 800 ml, chênh −40 ml, lý do "pha dư"
Khi HIEN01 xem báo cáo ca chiều 08/12/2026
Thì báo cáo hiện: số đơn 40; doanh thu 2.370.000đ theo món (Cà phê sữa đá 12 ly 300.000đ …), theo hình thức (tại quán 1.570.000đ, mang đi 800.000đ), theo cách trả (tiền mặt 820.000đ, chuyển khoản 1.550.000đ); tổng giá niêm yết món tặng 20.000đ; khoản chi 120.000đ; lệch quỹ −10.000đ; khoản chuyển khoản cần kiểm D-0027 55.000đ
  Và phần số lượng hiện Cà phê sữa đá bán ra 12 ly; Sữa đặc đã dùng 360 ml, còn lại 840 ml, đếm 800 ml, chênh −40 ml, lý do "pha dư"
```

### TT-AC-060 — Món tặng: giá niêm yết vào tổng món tặng, doanh thu 0đ (TT-FR-018, DON-BR-006)
```gherkin
Cho trước ca chiều đã chốt có 5 dòng Cà phê đen bán giá 20.000đ và 1 dòng tặng Cà phê đen (giá niêm yết 20.000đ, thành tiền 0đ, loại tặng "khách quen")
Khi HIEN01 xem báo cáo ca chiều
Thì doanh thu theo món của Cà phê đen là 100.000đ (không cộng 20.000đ của dòng tặng)
  Và tổng giá niêm yết món tặng là 20.000đ
  Và phần số lượng ghi Cà phê đen bán ra 6 ly (gồm 1 ly tặng)
```

### TT-AC-061 — Quản trị xem báo cáo ca: không có giá vốn, lãi (TT-FR-018, CA-BR-010)
```gherkin
Cho trước ca chiều 08/12/2026 đã chốt
  Và HIEN01 là Quản trị (xem được tiền vốn ở màn khác)
Khi HIEN01 xem báo cáo ca chiều 08/12/2026
Thì báo cáo ca không có giá vốn món, lãi gộp, tiền nguyên liệu, chênh quy ra tiền
  Và phần số lượng chỉ có lượng (ly, ml, g, cái)
```

### TT-AC-062 — Người chịu trách nhiệm ca chốt ca (TT-FR-019, CA-BR-003)
```gherkin
Cho trước ca chiều Đang mở, người chịu trách nhiệm AN01
  Và AN01 đang đăng nhập, không có việc 16
Khi AN01 chọn chốt ca chiều
Thì hệ thống cho vào bước chốt ca, hiện tiền mặt phải có 1.200.000đ
```

### TT-AC-063 — Người chịu trách nhiệm cùng chốt ca (TT-FR-019, CA-BR-003)
```gherkin
Cho trước ca chiều Đang mở, người chịu trách nhiệm AN01 và DUNG01 (chịu trách nhiệm cùng)
  Và DUNG01 đang đăng nhập, không có việc 16
Khi DUNG01 chọn chốt ca chiều
Thì hệ thống cho vào bước chốt ca, hiện tiền mặt phải có 1.200.000đ
```

### TT-AC-064 — Người có việc 16 chốt ca của người khác (TT-FR-019, CA-BR-003)
```gherkin
Cho trước ca chiều Đang mở, người chịu trách nhiệm AN01
  Và BINH01 có việc 16, không chịu trách nhiệm ca chiều, đã làm xong các bước chốt (tiền đếm 1.190.000đ, lý do "thối nhầm")
Khi BINH01 xác nhận chốt ca chiều
Thì ca chiều thành Đã chốt với người chốt BINH01
  Và lịch sử thao tác ghi BINH01 chốt ca chiều bằng quyền việc 16, kèm giờ
```

### TT-AC-065 — Người không chịu trách nhiệm, không có việc 16 (TT-FR-019, CA-BR-003)
```gherkin
Cho trước ca chiều Đang mở, người chịu trách nhiệm AN01
  Và CUONG01 đang đăng nhập, không chịu trách nhiệm ca chiều, không có việc 16
Khi CUONG01 chọn chốt ca chiều
Thì hệ thống từ chối, ca chiều vẫn Đang mở
  Và hiện "Bạn không có quyền làm việc này."
  Và lịch sử thao tác có dòng CUONG01 chốt ca chiều bị từ chối, kèm giờ
```

### TT-AC-066 — Mất điện trước khi xác nhận chốt: ca vẫn Đang mở, không có số đếm (TT-FR-020)
```gherkin
Cho trước AN01 đang chốt ca chiều: đã nhập tiền đếm thực 1.190.000đ, đã nhập số đếm Sữa đặc 800 ml, chưa xác nhận chốt
Khi máy quầy mất điện trước lúc AN01 xác nhận chốt
Thì khi bật lại máy và đăng nhập, ca chiều vẫn Đang mở
  Và ca chiều không có số đếm Sữa đặc 800 ml, không có tiền đếm thực 1.190.000đ được lưu
  Và AN01 làm lại việc chốt ca từ đầu
```

### TT-AC-067 — Đóng hộp chốt ca giữa chừng (TT-FR-020)
```gherkin
Cho trước AN01 đang chốt ca chiều: đã nhập tiền đếm thực 1.190.000đ, đã nhập số đếm Sữa đặc 800 ml, chưa xác nhận chốt
Khi AN01 đóng hộp chốt ca mà không xác nhận
Thì ca chiều vẫn Đang mở
  Và khi mở lại hộp chốt ca, ô tiền đếm thực trống, Sữa đặc chưa có số đếm
```

### TT-AC-068 — Mất điện ngay sau khi đã xác nhận chốt (TT-FR-020)
```gherkin
Cho trước AN01 đã xác nhận chốt ca chiều lúc 18:02:15 và hệ thống đã ghi ca Đã chốt
Khi máy quầy mất điện lúc 18:02:30
Thì khi bật lại máy, ca chiều vẫn Đã chốt với tiền đếm 1.190.000đ, lệch −10.000đ, lý do "thối nhầm"
  Và số đếm Sữa đặc 800 ml của ca chiều vẫn lưu ở trạng thái "chờ xác nhận"
```

### TT-AC-069 — Quản trị thêm tài khoản nhận thứ 3 (TT-FR-021, TT-BR-002)
```gherkin
Cho trước danh sách tài khoản nhận có 2 tài khoản: Vietcombank 0123456789, MB 9876543210
  Và HIEN01 (Quản trị) đang đăng nhập
Khi HIEN01 lưu tài khoản mới: ngân hàng "Agribank", số tài khoản 5100205123456, tên chủ "NGUYEN THI HIEN"
Thì danh sách tài khoản nhận có 3 tài khoản
  Và hiện "Đã lưu tài khoản nhận."
  Và lịch sử thao tác ghi HIEN01, giờ, nội dung trước (2 tài khoản) và sau (3 tài khoản)
  Và danh sách chọn tài khoản khi xác nhận tiền về có Agribank 5100205123456
```

### TT-AC-070 — Quản trị sửa tên chủ tài khoản (TT-FR-021, TT-BR-002)
```gherkin
Cho trước tài khoản nhận MB 9876543210 tên chủ "NGUYEN THI HIEN"
Khi HIEN01 sửa tên chủ tài khoản MB 9876543210 thành "QUAN HIEN MANG YANG" và lưu
Thì tài khoản MB 9876543210 có tên chủ "QUAN HIEN MANG YANG"
  Và hiện "Đã lưu tài khoản nhận."
  Và lịch sử thao tác ghi HIEN01, giờ, trước "NGUYEN THI HIEN", sau "QUAN HIEN MANG YANG"
```

### TT-AC-071 — Mã VietQR dùng tài khoản nhận đã khai (TT-FR-021, TT-BR-002)
```gherkin
Cho trước danh sách tài khoản nhận có Vietcombank 0123456789 NGUYEN THI HIEN và MB 9876543210
  Và Vietcombank 0123456789 là tài khoản được chọn để tạo mã
  Và đơn D-0050 phải trả 39.000đ
Khi AN01 chọn cách trả chuyển khoản cho đơn D-0050
Thì mã VietQR hiện có ngân hàng Vietcombank, số tài khoản 0123456789, số tiền 39.000đ, mã đơn D-0050 trong nội dung
  Và đơn D-0050 ở trạng thái Chờ thanh toán
```

### TT-AC-072 — Thêm tài khoản thứ 4 (TT-FR-021, TT-BR-002)
```gherkin
Cho trước danh sách tài khoản nhận đã có 3 tài khoản: Vietcombank 0123456789, MB 9876543210, Agribank 5100205123456
Khi HIEN01 lưu tài khoản mới: "Techcombank", 19034567890123, "NGUYEN THI HIEN"
Thì danh sách vẫn 3 tài khoản, không có Techcombank
  Và hiện "Đã đủ 3 tài khoản. Hãy bỏ một tài khoản trước."
```

### TT-AC-073 — Thêm tài khoản trùng tài khoản đã có (TT-FR-021, TT-BR-002)
```gherkin
Cho trước danh sách tài khoản nhận có Vietcombank 0123456789 và MB 9876543210
Khi HIEN01 lưu tài khoản mới: "Vietcombank", 0123456789, "QUAN HIEN"
Thì danh sách vẫn 2 tài khoản
  Và hiện "Ô trống hoặc tài khoản đã có."
```

### TT-AC-074 — Để trống số tài khoản (TT-FR-021, TT-BR-002)
```gherkin
Cho trước danh sách tài khoản nhận có 2 tài khoản
Khi HIEN01 lưu tài khoản mới: ngân hàng "Agribank", số tài khoản để trống, tên chủ "NGUYEN THI HIEN"
Thì danh sách vẫn 2 tài khoản
  Và hiện "Ô trống hoặc tài khoản đã có."
```

### TT-AC-075 — Nhân viên khai báo tài khoản nhận (TT-FR-021, CA-BR-007)
```gherkin
Cho trước danh sách tài khoản nhận có 2 tài khoản
  Và AN01 (Nhân viên) đang đăng nhập
Khi AN01 lưu tài khoản mới: "Agribank", 5100205123456, "NGUYEN VAN AN"
Thì hệ thống từ chối, danh sách vẫn 2 tài khoản
  Và hiện "Bạn không có quyền làm việc này."
  Và lịch sử thao tác có dòng AN01 khai tài khoản nhận bị từ chối, kèm giờ
```

### TT-AC-076 — Bỏ tài khoản: khoản chuyển khoản cũ giữ tài khoản cũ (TT-FR-021, TT-BR-002)
```gherkin
Cho trước danh sách tài khoản nhận có Vietcombank 0123456789 và MB 9876543210
  Và đơn D-0020 có khoản chuyển khoản 30.000đ đã xác nhận vào MB 9876543210 lúc 10:15:00
Khi HIEN01 bỏ tài khoản MB 9876543210
Thì MB 9876543210 không còn trong danh sách chọn khi xác nhận tiền về và không dùng để tạo mã VietQR
  Và khoản chuyển khoản của D-0020 vẫn ghi tài khoản nhận MB 9876543210
```

### TT-AC-077 — Quản trị xem báo cáo ngày gộp 2 ca đã chốt (TT-FR-025, TT-BR-006, CA-BR-010)
```gherkin
Cho trước ngày 08/12/2026 có 2 ca đã chốt
  Và ca sáng: 35 đơn, doanh thu 1.630.000đ (tại quán 1.130.000đ, mang đi 500.000đ; tiền mặt 980.000đ, chuyển khoản 650.000đ), Cà phê sữa đá 20 ly 500.000đ, món tặng 25.000đ, khoản chi 200.000đ, lệch 0đ, không có khoản cần kiểm
  Và ca chiều: 40 đơn, doanh thu 2.370.000đ (tại quán 1.570.000đ, mang đi 800.000đ; tiền mặt 820.000đ, chuyển khoản 1.550.000đ), Cà phê sữa đá 12 ly 300.000đ, món tặng 20.000đ, khoản chi 120.000đ, lệch −10.000đ, khoản cần kiểm D-0027 55.000đ
Khi HIEN01 chọn ngày 08/12/2026 ở báo cáo ngày
Thì báo cáo ngày hiện: số đơn 75; doanh thu 4.000.000đ; Cà phê sữa đá 32 ly 800.000đ; tại quán 2.700.000đ, mang đi 1.300.000đ; tiền mặt 1.800.000đ, chuyển khoản 2.200.000đ; tổng giá niêm yết món tặng 45.000đ; khoản chi 320.000đ; lệch quỹ −10.000đ; khoản chuyển khoản cần kiểm D-0027 55.000đ
  Và báo cáo không có giá vốn, lãi gộp
```

### TT-AC-078 — Ca qua nửa đêm tính vào ngày mở ca (TT-FR-025, TT-BR-006)
```gherkin
Cho trước ca tối mở 07/12/2026 18:00:00, chốt 08/12/2026 00:30:00, có 10 đơn, doanh thu 450.000đ
  Và ngày 08/12/2026 có ca sáng và ca chiều đã chốt như TT-AC-077
Khi HIEN01 chọn ngày 08/12/2026 ở báo cáo ngày
Thì báo cáo ngày 08/12/2026 có số đơn 75, doanh thu 4.000.000đ, không gồm 10 đơn 450.000đ của ca tối
  Và ca tối được cộng vào báo cáo ngày 07/12/2026
```

### TT-AC-079 — Ngày không có ca (TT-FR-025, TT-BR-006)
```gherkin
Cho trước ngày 09/12/2026 quán nghỉ, không có ca nào mở trong ngày
Khi HIEN01 chọn ngày 09/12/2026 ở báo cáo ngày
Thì báo cáo không có số liệu nào
  Và hiện "Không có ca (quán nghỉ)."
```

### TT-AC-080 — Ca còn Đang mở không cộng vào báo cáo ngày (TT-FR-025, TT-BR-006)
```gherkin
Cho trước ngày 08/12/2026 có ca sáng và ca chiều đã chốt như TT-AC-077
  Và ca tối 08/12/2026 mở 18:00:12 còn Đang mở, đã có 8 đơn đã thu, doanh thu 320.000đ
Khi HIEN01 chọn ngày 08/12/2026 ở báo cáo ngày
Thì báo cáo ngày có số đơn 75, doanh thu 4.000.000đ (không cộng ca tối)
  Và hiện "Ca chưa chốt, không cộng vào báo cáo."
```

### TT-AC-081 — Nhân viên không có việc 16 chỉ thấy số lượng đã bán và doanh thu (TT-FR-025, TT-BR-006, CA-BR-003)
```gherkin
Cho trước ngày 08/12/2026 có ca sáng và ca chiều đã chốt như TT-AC-077
  Và AN01 đang đăng nhập, không có việc 16
Khi AN01 chọn ngày 08/12/2026 ở báo cáo ngày
Thì báo cáo hiện số lượng đã bán theo món (Cà phê sữa đá 32 ly …) và doanh thu 4.000.000đ theo món, theo hình thức (tại quán 2.700.000đ, mang đi 1.300.000đ), theo cách trả (tiền mặt 1.800.000đ, chuyển khoản 2.200.000đ)
  Và báo cáo không hiện số đơn, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm
  Và hiện "Bạn chỉ xem số lượng đã bán và doanh thu. Khoản chi, lệch quỹ, chuyển khoản cần kiểm cần quyền xem báo cáo mọi ca (việc 16)."
```

### TT-AC-082 — Chưa đăng nhập thì không xem được báo cáo ngày (TT-FR-025)
```gherkin
Cho trước máy quầy chưa có ai đăng nhập
Khi có người mở báo cáo ngày 08/12/2026
Thì không hiện số liệu báo cáo nào
  Và hệ thống yêu cầu đăng nhập
```

### TT-AC-083 — Bảng số lượng: bán ra theo món, đã dùng, còn lại (TT-FR-026, KHO-BR-019, CA-BR-010)
```gherkin
Cho trước ca chiều không còn món Chờ pha
  Và dòng món đã xong trong ca: Cà phê sữa đá 12 ly; Cà phê đen 6 ly, trong đó 1 dòng tặng
  Và Sữa đặc trong ca: dùng theo công thức 300 ml (12 ly × 25 ml), ngoài công thức 30 ml, ly làm lại 30 ml; tồn tính lúc đếm 840 ml
Khi AN01 mở bảng số lượng ở bước chốt ca
Thì phần bán ra hiện Cà phê sữa đá 12 ly; Cà phê đen 6 ly (gồm 1 ly tặng)
  Và dòng Sữa đặc hiện đã dùng 360 ml (theo công thức 300 ml, ngoài công thức 30 ml, làm lại 30 ml), còn lại theo hệ thống 840 ml
  Và bảng không có số tiền nào
```

### TT-AC-084 — Quản trị chốt ca: bảng số lượng vẫn không có số tiền (TT-FR-026, CA-BR-010)
```gherkin
Cho trước HIEN01 (Quản trị, xem được tiền vốn ở màn khác) đang chốt ca chiều
  Và Sữa đặc đã dùng 360 ml, còn lại 840 ml
Khi HIEN01 mở bảng số lượng ở bước chốt ca
Thì dòng Sữa đặc chỉ hiện lượng (360 ml, 840 ml)
  Và bảng không có giá vốn, tiền nguyên liệu hay chênh quy ra tiền
```

### TT-AC-085 — Nguyên liệu không dùng trong ca (TT-FR-026, KHO-BR-019)
```gherkin
Cho trước ca chiều không có dòng dùng nào của Ly thuỷ tinh, tồn tính Ly thuỷ tinh 24 cái
Khi AN01 mở bảng số lượng ở bước chốt ca
Thì dòng Ly thuỷ tinh hiện đã dùng 0 cái, còn lại theo hệ thống 24 cái
```

### TT-AC-086 — Món đã huỷ không tính vào bán ra (TT-FR-026, KHO-BR-019)
```gherkin
Cho trước ca chiều có 8 dòng Trà đào đã xong
  Và đơn D-0044 có 1 dòng Trà đào đã huỷ trước khi pha, lý do "khách đổi ý"
Khi AN01 mở bảng số lượng ở bước chốt ca
Thì phần bán ra hiện Trà đào 8 ly
```

### TT-AC-087 — Đếm theo đơn vị gốc, chênh trong mức cho phép (TT-FR-027, KHO-BR-019, KHO-BR-015)
```gherkin
Cho trước Sữa đặc còn lại theo hệ thống 840 ml, mức cho phép 5% tồn tính = 42 ml
Khi AN01 nhập số đếm Sữa đặc 800 ml
Thì chênh hiện −40 ml
  Và Sữa đặc không bị đánh dấu chênh vượt mức
```

### TT-AC-088 — Đếm theo đơn vị mua, quy đổi, chênh vượt mức (TT-FR-027, KHO-BR-019, KHO-BR-015)
```gherkin
Cho trước Cà phê hạt còn lại theo hệ thống 780 g, đơn vị mua "túi" = 500 g, mức cho phép 3% tồn tính = 23,4 g
Khi AN01 nhập số đếm Cà phê hạt 1,5 túi
Thì số đếm được quy đổi thành 750 g
  Và chênh hiện −30 g
  Và Cà phê hạt bị đánh dấu chênh vượt mức
```

### TT-AC-089 — Chênh bằng đúng mức cho phép (TT-FR-027, KHO-BR-015)
```gherkin
Cho trước Sữa tươi còn lại theo hệ thống 2.400 ml, mức cho phép 5% tồn tính = 120 ml
Khi AN01 nhập số đếm Sữa tươi 2.280 ml
Thì chênh hiện −120 ml
  Và Sữa tươi không bị đánh dấu chênh vượt mức
```

### TT-AC-090 — Chênh hơn mức cho phép 0,1 (TT-FR-027, KHO-BR-015)
```gherkin
Cho trước Sữa tươi còn lại theo hệ thống 2.400 ml, mức cho phép 120 ml
Khi AN01 nhập số đếm Sữa tươi 2.279,9 ml
Thì chênh hiện −120,1 ml
  Và Sữa tươi bị đánh dấu chênh vượt mức
```

### TT-AC-091 — Tồn tính 0: mức cho phép 0 (TT-FR-027, KHO-BR-015)
```gherkin
Cho trước Cà phê bột còn lại theo hệ thống 0 g, kiểu mức 3% tồn tính
Khi AN01 nhập số đếm Cà phê bột 12,5 g
Thì chênh hiện +12,5 g
  Và Cà phê bột bị đánh dấu chênh vượt mức (mức cho phép 0 g)
```

### TT-AC-092 — Số đếm âm (TT-FR-027, KHO-BR-019)
```gherkin
Cho trước Sữa đặc còn lại theo hệ thống 840 ml
Khi AN01 nhập số đếm Sữa đặc −5 ml
Thì hệ thống không nhận số đếm, không tính chênh
  Và hiện "Số không hợp lệ."
```

### TT-AC-093 — Số đếm có 2 chữ số thập phân (TT-FR-027, KHO-BR-019)
```gherkin
Cho trước Sữa đặc còn lại theo hệ thống 840 ml
Khi AN01 nhập số đếm Sữa đặc 800,25 ml
Thì hệ thống không nhận số đếm, không tính chênh
  Và hiện "Số không hợp lệ."
```

### TT-AC-094 — Chênh vượt mức có lý do thì lưu số đếm (TT-FR-028, KHO-BR-002)
```gherkin
Cho trước Cà phê hạt đếm 750 g, chênh −30 g, đánh dấu vượt mức (mức 23,4 g)
  Và AN01 đã chọn lý do "rơi vãi khi xay"
Khi AN01 lưu số đếm Cà phê hạt
Thì số đếm Cà phê hạt được lưu: 750 g, chênh −30 g, lý do "rơi vãi khi xay", người đếm AN01, giờ đếm
```

### TT-AC-095 — Chênh vượt mức chưa có lý do (TT-FR-028, KHO-BR-002)
```gherkin
Cho trước Cà phê hạt đếm 750 g, chênh −30 g, đánh dấu vượt mức
  Và chưa chọn lý do
Khi AN01 lưu số đếm Cà phê hạt
Thì số đếm Cà phê hạt không được lưu, Cà phê hạt tính là chưa đếm
  Và hiện "Chọn lý do."
```

### TT-AC-096 — Chênh trong mức, bắt buộc lý do đang bật, chưa có lý do (TT-FR-028, KHO-BR-019, CA-BR-005)
```gherkin
Cho trước loại lý do "chênh số đếm khi chốt ca" đang bật bắt buộc (mặc định)
  Và Sữa đặc đếm 800 ml, chênh −40 ml, trong mức cho phép 42 ml; chưa chọn lý do
Khi AN01 lưu số đếm Sữa đặc
Thì số đếm Sữa đặc không được lưu, Sữa đặc tính là chưa đếm
  Và hiện "Chọn lý do."
```

### TT-AC-097 — Chênh trong mức, bắt buộc lý do đã tắt (TT-FR-028, CA-BR-005)
```gherkin
Cho trước HIEN01 đã tắt bắt buộc lý do của loại "chênh số đếm khi chốt ca"
  Và Sữa đặc đếm 800 ml, chênh −40 ml, trong mức cho phép 42 ml; chưa chọn lý do
Khi AN01 lưu số đếm Sữa đặc
Thì số đếm Sữa đặc được lưu: 800 ml, chênh −40 ml, lý do để trống, người đếm AN01, giờ đếm
```

### TT-AC-098 — Chênh vượt mức khi bắt buộc lý do đã tắt vẫn bắt lý do (TT-FR-028, KHO-BR-002, CA-BR-005)
```gherkin
Cho trước HIEN01 đã tắt bắt buộc lý do của loại "chênh số đếm khi chốt ca"
  Và Cà phê hạt đếm 750 g, chênh −30 g, đánh dấu vượt mức; chưa chọn lý do
Khi AN01 lưu số đếm Cà phê hạt
Thì số đếm Cà phê hạt không được lưu
  Và hiện "Chọn lý do."
```

### TT-AC-099 — Chênh 0 không cần lý do (TT-FR-028, KHO-BR-019)
```gherkin
Cho trước Đường còn lại theo hệ thống 1.500 g
  Và AN01 nhập số đếm Đường 1.500 g, chênh 0 g; chưa chọn lý do
Khi AN01 lưu số đếm Đường
Thì số đếm Đường được lưu: 1.500 g, chênh 0 g, lý do để trống
  Và không có thông báo "Chọn lý do."
```

### TT-AC-100 — Số đếm lưu "chờ xác nhận", tồn không đổi (TT-FR-029, KHO-BR-019)
```gherkin
Cho trước AN01 đã lưu số đếm của cả 16 nguyên liệu lúc 17:52:10, trong đó Sữa đặc 800 ml, chênh −40 ml, lý do "pha dư"
  Và tồn tính Sữa đặc 840 ml
Khi AN01 xác nhận chốt ca
Thì ca chiều có số đếm Sữa đặc 800 ml, chênh −40 ml, lý do "pha dư", người đếm AN01, giờ đếm 17:52:10, ở trạng thái "chờ xác nhận"
  Và tồn tính Sữa đặc vẫn 840 ml
  Và kho không có dòng điều chỉnh mới cho Sữa đặc
```

### TT-AC-101 — Còn nguyên liệu chưa đếm thì nhắc (TT-FR-029, KHO-BR-019)
```gherkin
Cho trước AN01 đã lưu số đếm 15 trên 16 nguyên liệu; Ly nhựa 500 ml chưa đếm
  Và phần quỹ đã đủ (tiền đếm 1.190.000đ, lý do "thối nhầm")
Khi AN01 xác nhận chốt ca
Thì hiện "Còn 1 nguyên liệu chưa đếm: Ly nhựa 500 ml. Chưa đếm thì không có số đếm và tồn không đổi. Đếm tiếp hoặc vẫn chốt ca."
  Và ca chiều vẫn Đang mở cho tới khi AN01 chọn đếm tiếp hoặc vẫn chốt ca
```

### TT-AC-102 — Vẫn chốt ca khi còn nguyên liệu chưa đếm (TT-FR-029, KHO-BR-019)
```gherkin
Cho trước lời nhắc "Còn 1 nguyên liệu chưa đếm: Ly nhựa 500 ml. …" đang hiện
  Và tồn tính Ly nhựa 500 ml là 320 cái
Khi AN01 chọn vẫn chốt ca
Thì ca chiều thành Đã chốt
  Và ca chiều không có số đếm Ly nhựa 500 ml; tồn tính Ly nhựa 500 ml vẫn 320 cái
```

### TT-AC-103 — Đếm đủ mọi nguyên liệu thì không nhắc (TT-FR-029, KHO-BR-019)
```gherkin
Cho trước AN01 đã lưu số đếm của cả 16 trên 16 nguyên liệu
  Và phần quỹ đã đủ (tiền đếm 1.190.000đ, lý do "thối nhầm")
Khi AN01 xác nhận chốt ca
Thì không có lời nhắc nguyên liệu chưa đếm
  Và ca chiều thành Đã chốt
```

### TT-AC-104 — Không còn món Chờ pha thì cho đếm (TT-FR-030, KHO-BR-019)
```gherkin
Cho trước hàng chờ pha của ca chiều không còn món nào
Khi AN01 mở bảng số lượng ở bước chốt ca
Thì không có thông báo món đang chờ pha
  Và ô số đếm của 16 nguyên liệu nhập được
```

### TT-AC-105 — Còn 2 món Chờ pha: khoá ô số đếm (TT-FR-030, KHO-BR-019)
```gherkin
Cho trước ca chiều còn 2 ly Cà phê sữa đá của đơn D-0061 ở trạng thái Chờ pha
Khi AN01 mở bảng số lượng ở bước chốt ca
Thì hiện "Còn 2 món đang chờ pha. Pha xong hoặc huỷ món trước khi đếm và chốt ca."
  Và ô số đếm của mọi nguyên liệu bị khoá, không nhập được
```

### TT-AC-106 — Còn món Chờ pha: không chốt được ca (TT-FR-030, KHO-BR-019)
```gherkin
Cho trước ca chiều còn 2 ly Cà phê sữa đá của đơn D-0061 ở trạng thái Chờ pha
  Và AN01 đã nhập tiền đếm thực 1.190.000đ, chọn lý do lệch "thối nhầm"
Khi AN01 xác nhận chốt ca
Thì ca chiều vẫn Đang mở
  Và hiện "Còn 2 món đang chờ pha. Pha xong hoặc huỷ món trước khi đếm và chốt ca."
```

### TT-AC-107 — Mở hàng chờ pha từ thông báo chặn (TT-FR-030)
```gherkin
Cho trước thông báo "Còn 2 món đang chờ pha. …" đang hiện ở bước chốt ca
Khi AN01 chọn mở hàng chờ pha từ thông báo
Thì hàng chờ pha hiện 2 ly Cà phê sữa đá của đơn D-0061
  Và mỗi món có thể đánh dấu pha xong hoặc huỷ kèm lý do
```

### TT-AC-108 — Còn 1 món Chờ pha sau khi pha xong 1 món (TT-FR-030, KHO-BR-019)
```gherkin
Cho trước đơn D-0061 có 2 ly Cà phê sữa đá Chờ pha, 1 ly vừa được đánh dấu pha xong
Khi AN01 mở lại bảng số lượng ở bước chốt ca
Thì hiện "Còn 1 món đang chờ pha. Pha xong hoặc huỷ món trước khi đếm và chốt ca."
  Và ô số đếm của mọi nguyên liệu vẫn bị khoá
```

## Bảng phủ — TT

| FR | Ưu tiên | AC đúng | AC sai / biên / ngoại lệ | Đủ? |
|---|---|---|---|---|
| TT-FR-001 | Must | TT-AC-001 | TT-AC-002, TT-AC-003 | ✅ |
| TT-FR-002 | Must | TT-AC-004 | TT-AC-005, TT-AC-006, TT-AC-007, TT-AC-008, TT-AC-009 | ✅ |
| TT-FR-003 | Must | TT-AC-010 | TT-AC-011, TT-AC-012, TT-AC-013 | ✅ |
| TT-FR-004 | Must | TT-AC-014 | TT-AC-015, TT-AC-016, TT-AC-017, TT-AC-018, TT-AC-019 | ✅ |
| TT-FR-005 | Must | TT-AC-020 | TT-AC-021, TT-AC-022 | ✅ |
| TT-FR-006 | Must | TT-AC-023 | TT-AC-024, TT-AC-025, TT-AC-026 | ✅ |
| TT-FR-008 | Must | TT-AC-027, TT-AC-028 | TT-AC-029, TT-AC-030, TT-AC-031, TT-AC-032 | ✅ |
| TT-FR-009 | Must | TT-AC-033 | TT-AC-034 | ✅ |
| TT-FR-010 | Must | TT-AC-035 | TT-AC-036 | ✅ |
| TT-FR-011 | Must | TT-AC-037 | TT-AC-038, TT-AC-039, TT-AC-040 | ✅ |
| TT-FR-012 | Must | TT-AC-041 | TT-AC-042, TT-AC-043 | ✅ |
| TT-FR-013 | Must | TT-AC-044 | TT-AC-045, TT-AC-046, TT-AC-047 | ✅ |
| TT-FR-014 | Must | TT-AC-048 | TT-AC-049, TT-AC-050, TT-AC-051 | ✅ |
| TT-FR-015 | Must | TT-AC-052 | TT-AC-053 | ✅ |
| TT-FR-016 | Must | TT-AC-054 | TT-AC-055, TT-AC-056 | ✅ |
| TT-FR-017 | Must | TT-AC-057 | TT-AC-058 | ✅ |
| TT-FR-018 | Must | TT-AC-059 | TT-AC-060, TT-AC-061 | ✅ |
| TT-FR-019 | Must | TT-AC-062 | TT-AC-063, TT-AC-064, TT-AC-065 | ✅ |
| TT-FR-020 | Must | TT-AC-066 | TT-AC-067, TT-AC-068 | ✅ |
| TT-FR-021 | Must | TT-AC-069, TT-AC-070, TT-AC-071 | TT-AC-072, TT-AC-073, TT-AC-074, TT-AC-075, TT-AC-076 | ✅ |
| TT-FR-025 | Must | TT-AC-077 | TT-AC-078, TT-AC-079, TT-AC-080, TT-AC-081, TT-AC-082 | ✅ |
| TT-FR-026 | Must | TT-AC-083 | TT-AC-084, TT-AC-085, TT-AC-086 | ✅ |
| TT-FR-027 | Must | TT-AC-087, TT-AC-088 | TT-AC-089, TT-AC-090, TT-AC-091, TT-AC-092, TT-AC-093 | ✅ |
| TT-FR-028 | Must | TT-AC-094 | TT-AC-095, TT-AC-096, TT-AC-097, TT-AC-098, TT-AC-099 | ✅ |
| TT-FR-029 | Must | TT-AC-100 | TT-AC-101, TT-AC-102, TT-AC-103 | ✅ |
| TT-FR-030 | Must | TT-AC-104 | TT-AC-105, TT-AC-106, TT-AC-107, TT-AC-108 | ✅ |

Kiểm biên theo mốc số của BR: ngưỡng tự chi "lớn hơn ngưỡng" (TT-BR-005): TT-AC-011 (10.000.000đ) và TT-AC-012 (10.000.001đ). Không lớn hơn tiền mặt phải có: TT-AC-005 và TT-AC-006. Lệch khác 0 (TT-BR-004): TT-AC-050, TT-AC-051. Mức cho phép "lớn hơn, không gồm mốc" (KHO-BR-002, KHO-BR-015): TT-AC-089 và TT-AC-090. Tối đa 3 tài khoản (TT-BR-002): TT-AC-069 (thứ 3) và TT-AC-072 (thứ 4).

## Câu hỏi mở — TT

| # | Câu hỏi | Liên quan tới (AC / FR / BR) | Hỏi ai (SH) | Hạn | Trả lời | Duyệt |
|---|---|---|---|---|---|---|
| 1 | Ở TT-SCR-001, "Mục đích" ghi bắt buộc "Có" nhưng giới hạn "Theo cài đặt". Khi quản trị tắt bắt buộc lý do của loại "khoản chi" (loại này không nằm trong các loại luôn bắt buộc ở CA-BR-005), có được lưu khoản chi không có mục đích không? Để trống "Người nhận" thì báo chữ gì? | TT-AC-002, TT-AC-003; TT-FR-001; CA-BR-005 | Chủ quán | 2026-12-15 | | |
| 2 | DOC-19 chưa có chữ thông báo khi người duyệt chọn không đồng ý, và khi nhân viên tự duyệt khoản chi của chính mình. Đề xuất: "Khoản chi chưa được duyệt, không lưu." và "Không tự duyệt khoản chi của mình." | TT-AC-017, TT-AC-018; TT-FR-004 | Chủ quán | 2026-12-15 | | |
| 3 | Dòng điều chỉnh khoản chi chọn lý do theo loại nào ở CA-BR-005 (loại "khoản chi" hay loại riêng)? Điều chỉnh làm tăng khoản chi (ví dụ +45.000đ) có phải kiểm tiền mặt phải có và ngưỡng tự chi như khoản mới không? | TT-AC-023, TT-AC-026; TT-FR-006 | Chủ quán | 2026-12-15 | | |
| 4 | Ghi khoản chi khi chưa có ca Đang mở: chữ thông báo là gì? (DOC-19 chỉ ghi "yêu cầu mở ca".) | TT-AC-021; TT-FR-005; CA-BR-004 | Chủ quán | 2026-12-15 | | |
| 5 | Chuyển khoản dư (về 60.000đ cho đơn 55.000đ): AC viết tổng chuyển khoản theo tài khoản cộng số thực nhận 60.000đ, khoản trả lại 5.000đ tính ở chi tiền mặt. Xác nhận cách này? Báo cáo ca "doanh thu theo cách trả" ghi chuyển khoản 55.000đ hay 60.000đ? | TT-AC-043; TT-FR-012; TT-BR-002, TT-BR-004 | Chủ quán | 2026-12-15 | | |
| 6 | Thông báo "Lệch (số tiền). Chọn lý do." ghi dấu thế nào: "Lệch −10.000đ", "Lệch +1.000đ" (AC đang viết vậy), hay "Thiếu 10.000đ" / "Dư 1.000đ"? | TT-AC-049, TT-AC-050; TT-FR-014 | Chủ quán | 2026-12-15 | | |
| 7 | Lý do "cần kiểm" của khoản chuyển khoản chọn theo danh sách (loại nào) hay ghi tự do? Thiếu lý do thì báo chữ gì? Khoản "cần kiểm" vẫn được cộng vào tổng chuyển khoản theo tài khoản và doanh thu của ca không? | TT-AC-052, TT-AC-053; TT-FR-015 | Chủ quán | 2026-12-15 | | |
| 8 | TT-UC-002 bước 5e "lưu số đếm" trước bước xác nhận chốt, còn TT-FR-020 ghi "không lưu số đếm khi chốt bị ngắt trước lúc xác nhận". AC viết theo TT-FR-020: mất điện hoặc đóng hộp chốt ca thì số đếm đã nhập mất, phải đếm lại. Chủ quán có muốn giữ số đếm đã nhập để khỏi đếm lại không? | TT-AC-066, TT-AC-067, TT-AC-100; TT-FR-020, TT-FR-029 | Chủ quán | 2026-12-15 | | |
| 9 | "Trùng tài khoản" là trùng cả ngân hàng và số tài khoản, hay chỉ trùng số tài khoản? Khi có 2–3 tài khoản nhận, ai chọn tài khoản dùng tạo mã VietQR cho một đơn (mặc định một tài khoản, hay nhân viên chọn mỗi lần)? "Bỏ tài khoản" vẫn là đề xuất của DOC-05: chủ quán có duyệt không? | TT-AC-071, TT-AC-073, TT-AC-076; TT-FR-021; TT-BR-002 | Chủ quán | 2026-12-15 | | |
| 10 | Lệch quỹ ở báo cáo ngày là tổng đại số các ca (ca dư +10.000đ và ca thiếu −10.000đ ra 0đ) hay liệt kê lệch từng ca? | TT-AC-077; TT-FR-025; TT-BR-006 | Chủ quán | 2026-12-15 | | |
| 11 | Nhân viên không có việc 16: TT-FR-025 và TT-SCR-003 ẩn cả số đơn và tổng giá niêm yết món tặng, còn TT-UC-004/AF-3 chỉ nêu ẩn khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm. AC viết theo FR (ẩn cả số đơn và món tặng). Xác nhận? | TT-AC-081; TT-FR-025; TT-BR-006 | Chủ quán | 2026-12-15 | | |
| 12 | "Số đơn" ở báo cáo ca và báo cáo ngày có tính đơn Đã huỷ không? AC đang tính chỉ đơn đã thu. | TT-AC-059, TT-AC-077; TT-FR-018, TT-FR-025 | Chủ quán | 2026-12-15 | | |
| 13 | Đặt ngưỡng tự chi không có trong 17 việc của CA-BR-003, nên AC viết chỉ quản trị đặt được (nhân viên bị từ chối). Xác nhận? | TT-AC-032; TT-FR-008; CA-BR-003 | Chủ quán | 2026-12-15 | | |
| 14 | Ly làm lại (DON-BR-007) không tính vào "bán ra theo món", chỉ tính vào "đã dùng" của nguyên liệu. AC đang viết vậy. Xác nhận? | TT-AC-083; TT-FR-026; KHO-BR-019 | Chủ quán | 2026-12-15 | | |
