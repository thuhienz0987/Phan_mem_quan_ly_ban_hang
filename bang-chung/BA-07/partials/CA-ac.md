# Phần DOC-07 — Module CA (tài khoản, phân quyền, cấu hình)

> Bản nháp của BA-07, chờ ghép vào `tai-lieu/DOC-07-acceptance-criteria.md`. Đầu vào: `partials/CA-fr.json` (32 FR Must, DOC-06 0.8), DOC-04 0.10 (CA-BR-001 … CA-BR-010), DOC-05 (CA-UC-001, 003 … 006), DOC-19 0.11 (CA-SCR-001 … 006). Mọi ô `Duyệt` để trống.

## Danh mục AC — CA

| ID | Tên kịch bản | Loại | Ưu tiên | Trace (FR, BR, UC) | Duyệt |
|---|---|---|---|---|---|
| CA-AC-001 | Đăng nhập đúng, tên gõ chữ thường tự viết hoa | đúng | Must | CA-FR-001, CA-BR-008, CA-UC-001 | |
| CA-AC-002 | Nút con mắt xem và ẩn mật khẩu | đúng | Must | CA-FR-001, CA-BR-008, CA-UC-001 | |
| CA-AC-003 | Mật khẩu để trống thì không đăng nhập | sai | Must | CA-FR-001, CA-BR-008, CA-UC-001 | |
| CA-AC-004 | Sai mật khẩu: báo chung, không nói sai phần nào | đúng | Must | CA-FR-002, CA-BR-008, CA-UC-001 | |
| CA-AC-005 | Tên tài khoản không tồn tại: cùng thông báo như sai mật khẩu | sai | Must | CA-FR-002, CA-BR-008, CA-UC-001 | |
| CA-AC-006 | Sai lần thứ 5 liên tiếp: khoá 15 phút | đúng | Must | CA-FR-003, CA-BR-008, CA-UC-001 | |
| CA-AC-007 | Sai 4 lần liên tiếp: chưa khoá | biên | Must | CA-FR-003, CA-BR-008, CA-UC-001 | |
| CA-AC-008 | Đăng nhập đúng xen giữa: đếm lần sai lại từ đầu | biên | Must | CA-FR-003, CA-BR-008, CA-UC-001 | |
| CA-AC-009 | Còn 1 giây chưa đủ 15 phút: vẫn khoá | biên | Must | CA-FR-003, CA-BR-008, CA-UC-001 | |
| CA-AC-010 | Đủ 15 phút: tự mở khoá | ngoại lệ | Must | CA-FR-003, CA-BR-008, CA-UC-001 | |
| CA-AC-011 | Tài khoản Đã khoá đăng nhập: từ chối, ghi nhật ký | đúng | Must | CA-FR-004, CA-BR-001, CA-UC-001 | |
| CA-AC-012 | Tài khoản Hoạt động: đăng nhập được, không ghi lần thử bị từ chối | sai | Must | CA-FR-004, CA-BR-001, CA-UC-001 | |
| CA-AC-013 | Máy quầy còn ca Đang mở: không mở ca mới | đúng | Must | CA-FR-005, CA-BR-004, CA-UC-001 | |
| CA-AC-014 | Ca trước đã chốt: mở ca mới được | sai | Must | CA-FR-005, CA-BR-004, CA-UC-001 | |
| CA-AC-015 | Giữ mặc định người chịu trách nhiệm là người đăng nhập | đúng | Must | CA-FR-006, CA-BR-002, CA-UC-001 | |
| CA-AC-016 | Chọn hai người chịu trách nhiệm ca | đúng | Must | CA-FR-006, CA-BR-002, CA-UC-001 | |
| CA-AC-017 | Tiền đầu ca 0đ được nhận | biên | Must | CA-FR-006, CA-UC-001 | |
| CA-AC-018 | Tiền đầu ca âm bị từ chối | sai | Must | CA-FR-006, CA-UC-001 | |
| CA-AC-019 | Tiền đầu ca có phần lẻ bị từ chối | sai | Must | CA-FR-006, CA-UC-001 | |
| CA-AC-020 | Bỏ hết người chịu trách nhiệm: không mở ca | sai | Must | CA-FR-006, CA-BR-002, CA-UC-001 | |
| CA-AC-021 | Tiền đầu ca bằng tiền đếm ca trước: không hỏi lý do | đúng | Must | CA-FR-007, CA-BR-005, CA-UC-001 | |
| CA-AC-022 | Tiền đầu ca khác ca trước, chưa chọn lý do: không mở ca | sai | Must | CA-FR-007, CA-BR-005, CA-UC-001 | |
| CA-AC-023 | Lệch 1đ vẫn bắt lý do | biên | Must | CA-FR-007, CA-BR-005, CA-UC-001 | |
| CA-AC-024 | Tiền đầu ca khác ca trước, đã chọn lý do: mở ca | ngoại lệ | Must | CA-FR-007, CA-BR-005, CA-UC-001 | |
| CA-AC-025 | Mở ca ghi đủ thông tin và vào màn bán hàng | đúng | Must | CA-FR-008, CA-BR-001, CA-UC-001 | |
| CA-AC-026 | Người mở khác người chịu trách nhiệm: ghi riêng từng người | ngoại lệ | Must | CA-FR-008, CA-BR-001, CA-UC-001 | |
| CA-AC-027 | Tự đổi mật khẩu đúng | đúng | Must | CA-FR-009, CA-BR-009, CA-UC-001 | |
| CA-AC-028 | Mật khẩu cũ sai: không đổi | sai | Must | CA-FR-009, CA-BR-009, CA-UC-001 | |
| CA-AC-029 | Mật khẩu mới 5 hoặc 51 ký tự: không đổi | biên | Must | CA-FR-009, CA-BR-008, CA-UC-001 | |
| CA-AC-030 | Mật khẩu mới 6 hoặc 50 ký tự: đổi được | biên | Must | CA-FR-009, CA-BR-008, CA-UC-001 | |
| CA-AC-031 | Mật khẩu mới hai lần không khớp: không đổi | sai | Must | CA-FR-009, CA-BR-008, CA-UC-001 | |
| CA-AC-032 | Lần đăng nhập đầu không bị bắt đổi mật khẩu | ngoại lệ | Must | CA-FR-009, CA-BR-009, CA-UC-001 | |
| CA-AC-033 | Chưa mở ca: chặn ghi đơn | đúng | Must | CA-FR-010, CA-BR-004, DON-UC-001 | |
| CA-AC-034 | Chưa mở ca: chặn thu tiền | đúng | Must | CA-FR-010, CA-BR-004, TT-UC-001 | |
| CA-AC-035 | Chưa mở ca: chặn ghi khoản chi | đúng | Must | CA-FR-010, CA-BR-004, TT-UC-001 | |
| CA-AC-036 | Ca vừa chốt, chưa mở ca mới: chặn ghi đơn | biên | Must | CA-FR-010, CA-BR-004, DON-UC-001 | |
| CA-AC-037 | Có ca Đang mở: ghi đơn vào đúng ca đó | sai | Must | CA-FR-010, CA-BR-004, DON-UC-001 | |
| CA-AC-038 | Tạo tài khoản nhân viên hợp lệ | đúng | Must | CA-FR-014, CA-BR-008, CA-UC-003 | |
| CA-AC-039 | Tên tài khoản 4 và 20 ký tự được nhận | biên | Must | CA-FR-014, CA-BR-008, CA-UC-003 | |
| CA-AC-040 | Tên tài khoản sai quy tắc bị từ chối | sai | Must | CA-FR-014, CA-BR-008, CA-UC-003 | |
| CA-AC-041 | Tên tài khoản trùng (khác chữ hoa thường) bị từ chối | sai | Must | CA-FR-014, CA-BR-008, CA-UC-003 | |
| CA-AC-042 | Chưa chọn vai trò: không tạo | sai | Must | CA-FR-014, CA-UC-003 | |
| CA-AC-043 | Mật khẩu hợp lệ, hai lần khớp khi tạo tài khoản | đúng | Must | CA-FR-015, CA-BR-008, CA-UC-003 | |
| CA-AC-044 | Mật khẩu 6 và 50 ký tự được nhận | biên | Must | CA-FR-015, CA-BR-008, CA-UC-003 | |
| CA-AC-045 | Mật khẩu 5 và 51 ký tự bị từ chối | biên | Must | CA-FR-015, CA-BR-008, CA-UC-003 | |
| CA-AC-046 | Mật khẩu hai lần không khớp bị từ chối | sai | Must | CA-FR-015, CA-BR-008, CA-UC-003 | |
| CA-AC-047 | Đặt lại mật khẩu 5 ký tự bị từ chối | biên | Must | CA-FR-015, CA-BR-008, CA-UC-003 | |
| CA-AC-048 | Tài khoản mới: Hoạt động, chưa có quyền, ghi người tạo và giờ | đúng | Must | CA-FR-016, CA-BR-006, CA-UC-003 | |
| CA-AC-049 | Tài khoản nhân viên mới làm việc của quản trị: bị từ chối | ngoại lệ | Must | CA-FR-016, CA-BR-006, CA-UC-003 | |
| CA-AC-050 | Khoá tài khoản nhân viên nghỉ | đúng | Must | CA-FR-017, CA-BR-006, CA-UC-003 | |
| CA-AC-051 | Sau khi khoá, lịch sử thao tác cũ vẫn tra được | ngoại lệ | Must | CA-FR-017, CA-BR-001, CA-UC-003 | |
| CA-AC-052 | Sau khi khoá, quyền đã cấp không dùng được | ngoại lệ | Must | CA-FR-017, CA-BR-006, CA-UC-003 | |
| CA-AC-053 | Khoá Quản trị Hoạt động cuối cùng: từ chối | đúng | Must | CA-FR-018, CA-BR-003, CA-UC-003 | |
| CA-AC-054 | Còn hai Quản trị Hoạt động: khoá một người được | sai | Must | CA-FR-018, CA-BR-003, CA-UC-003 | |
| CA-AC-055 | Quản trị kia đã khoá: không tính, vẫn từ chối | biên | Must | CA-FR-018, CA-BR-003, CA-UC-003 | |
| CA-AC-056 | Quản trị đặt lại mật khẩu nhân viên | đúng | Must | CA-FR-019, CA-BR-008, CA-UC-003 | |
| CA-AC-057 | Sau khi đặt lại, mật khẩu cũ không dùng được | ngoại lệ | Must | CA-FR-019, CA-BR-008, CA-UC-003 | |
| CA-AC-058 | Đặt lại mà hai lần không khớp: mật khẩu giữ nguyên | sai | Must | CA-FR-019, CA-BR-008, CA-UC-003 | |
| CA-AC-059 | Quản trị mở khoá sớm: nhân viên đăng nhập lại ngay | đúng | Must | CA-FR-020, CA-BR-008, CA-UC-003 | |
| CA-AC-060 | Mở khoá sớm không áp cho tài khoản Đã khoá | ngoại lệ | Must | CA-FR-020, CA-BR-008, CA-UC-003 | |
| CA-AC-061 | Tìm theo mã đơn | đúng | Must | CA-FR-021, CA-BR-001, CA-UC-004 | |
| CA-AC-062 | Tìm theo mã dòng kho | đúng | Must | CA-FR-021, CA-BR-001, CA-UC-004 | |
| CA-AC-063 | Tìm theo ca được chọn | đúng | Must | CA-FR-021, CA-BR-001, CA-UC-004 | |
| CA-AC-064 | Mã không có: báo không có bản ghi | sai | Must | CA-FR-021, CA-UC-004 | |
| CA-AC-065 | Thao tác của đơn hiện theo thời gian, đủ cột | đúng | Must | CA-FR-022, CA-BR-001, CA-UC-004 | |
| CA-AC-066 | Thao tác dùng quyền được cấp: hiện tên quyền, giá trị trước và sau | ngoại lệ | Must | CA-FR-022, CA-BR-001, CA-UC-004 | |
| CA-AC-067 | Chịu trách nhiệm cùng: tách người đăng nhập và người chịu trách nhiệm | ngoại lệ | Must | CA-FR-022, CA-BR-002, CA-UC-004 | |
| CA-AC-068 | Lọc theo người và khoảng ngày | đúng | Must | CA-FR-023, CA-BR-001, CA-UC-004 | |
| CA-AC-069 | Lọc không ra dòng nào: báo không có bản ghi | sai | Must | CA-FR-023, CA-UC-004 | |
| CA-AC-070 | Mốc ngày cuối của khoảng lọc | biên | Must | CA-FR-023, CA-UC-004 | |
| CA-AC-071 | Ghi khoản chi sinh dòng nhật ký đủ trường | đúng | Must | CA-FR-024, CA-BR-001, CA-UC-004 | |
| CA-AC-072 | Mất mạng: giờ nhật ký là giờ máy lúc thao tác | ngoại lệ | Must | CA-FR-024, CA-BR-001 | |
| CA-AC-073 | Không ghi được nhật ký: không lưu thao tác | ngoại lệ | Must | CA-FR-024, CA-BR-001 | |
| CA-AC-074 | Chọn loại thao tác: hiện danh sách lý do và cài đặt bắt buộc | đúng | Must | CA-FR-025, CA-BR-005, CA-UC-005 | |
| CA-AC-075 | Mới cài: mọi loại đang bật bắt buộc | biên | Must | CA-FR-025, CA-BR-005, CA-UC-005 | |
| CA-AC-076 | Thêm lý do vào một loại | đúng | Must | CA-FR-026, CA-BR-005, CA-UC-005 | |
| CA-AC-077 | Sửa tên lý do | đúng | Must | CA-FR-026, CA-BR-005, CA-UC-005 | |
| CA-AC-078 | Tắt bắt buộc lý do "trả sau": cho trả sau không cần lý do | đúng | Must | CA-FR-026, CA-BR-005, CA-UC-005 | |
| CA-AC-079 | Lý do đã ngừng dùng không còn để chọn | ngoại lệ | Must | CA-FR-026, CA-BR-005, CA-UC-005 | |
| CA-AC-080 | Tên lý do mới không trùng được lưu | đúng | Must | CA-FR-027, CA-BR-005, CA-UC-005 | |
| CA-AC-081 | Trùng tên với lý do của loại khác: được lưu | biên | Must | CA-FR-027, CA-BR-005, CA-UC-005 | |
| CA-AC-082 | Tên lý do trống bị từ chối | sai | Must | CA-FR-027, CA-BR-005, CA-UC-005 | |
| CA-AC-083 | Tên lý do trùng trong cùng loại bị từ chối | sai | Must | CA-FR-027, CA-BR-005, CA-UC-005 | |
| CA-AC-084 | Tắt bắt buộc lý do lệch quỹ: từ chối | đúng | Must | CA-FR-028, TT-BR-004, CA-UC-005 | |
| CA-AC-085 | Tắt bắt buộc 4 loại luôn bắt buộc còn lại: từ chối | đúng | Must | CA-FR-028, CA-BR-005, KHO-BR-002, CA-UC-005 | |
| CA-AC-086 | Tắt bắt buộc loại không khoá ("tặng"): được | sai | Must | CA-FR-028, CA-BR-005, CA-UC-005 | |
| CA-AC-087 | Lưu đổi tên lý do ghi người, giờ, trước và sau | đúng | Must | CA-FR-029, CA-BR-005, CA-UC-005 | |
| CA-AC-088 | Dòng đã ghi giữ tên lý do cũ sau khi đổi tên | ngoại lệ | Must | CA-FR-029, CA-BR-005, CA-UC-005 | |
| CA-AC-089 | Huỷ món chọn lý do trong danh sách | đúng | Must | CA-FR-030, CA-BR-005 | |
| CA-AC-090 | Huỷ món chưa chọn lý do: không ghi | sai | Must | CA-FR-030, CA-BR-005 | |
| CA-AC-091 | Chọn "Khác" không ghi chú: không ghi | ngoại lệ | Must | CA-FR-030, CA-BR-005 | |
| CA-AC-092 | Chọn "Khác" có ghi chú: ghi được | đúng | Must | CA-FR-030, CA-BR-005 | |
| CA-AC-093 | Dòng điều chỉnh kho chưa chọn lý do: không ghi | sai | Must | CA-FR-030, CA-BR-005, KHO-UC-003 | |
| CA-AC-094 | Hiện 17 quyền và trạng thái của một nhân viên | đúng | Must | CA-FR-031, CA-BR-003, CA-UC-006 | |
| CA-AC-095 | Danh sách quyền không có việc riêng quản trị và báo hết | sai | Must | CA-FR-031, CA-BR-007, CA-UC-006 | |
| CA-AC-096 | Nhân viên mới: cả 17 quyền đang tắt, gồm việc 14 | biên | Must | CA-FR-031, CA-BR-006, CA-UC-006 | |
| CA-AC-097 | Bật việc 14: hiện cảnh báo thấy tiền vốn | ngoại lệ | Must | CA-FR-031, CA-BR-010, CA-UC-006 | |
| CA-AC-098 | Cấp quyền: ghi dòng cấp và có hiệu lực ngay sau khi lưu | đúng | Must | CA-FR-032, CA-BR-006, CA-UC-006 | |
| CA-AC-099 | Thu hồi quyền người đang đăng nhập: thao tác sau bị từ chối, việc cũ giữ nguyên | ngoại lệ | Must | CA-FR-032, CA-BR-006, CA-UC-006 | |
| CA-AC-100 | Quyền không tự hết hạn | biên | Must | CA-FR-032, CA-BR-006, CA-UC-006 | |
| CA-AC-101 | Nhân viên không có việc 2 sửa giá: từ chối, ghi nhật ký | đúng | Must | CA-FR-033, CA-BR-003, MENU-UC-001 | |
| CA-AC-102 | Nhân viên có việc 2 sửa giá: được | sai | Must | CA-FR-033, CA-BR-003, MENU-UC-001 | |
| CA-AC-103 | Quản trị không cần cấp quyền vẫn sửa giá được | ngoại lệ | Must | CA-FR-033, CA-BR-003, MENU-UC-001 | |
| CA-AC-104 | Chịu trách nhiệm cùng không mượn quyền người kia | ngoại lệ | Must | CA-FR-033, CA-BR-006, MENU-UC-001 | |
| CA-AC-105 | Không có việc 15 xem lịch sử thao tác: từ chối | đúng | Must | CA-FR-033, CA-BR-003, CA-UC-004 | |
| CA-AC-106 | Không có việc 10 cấu hình lý do: từ chối | đúng | Must | CA-FR-033, CA-BR-003, CA-UC-005 | |
| CA-AC-107 | Nhân viên có đủ 17 quyền cấp quyền: từ chối | đúng | Must | CA-FR-034, CA-BR-007, CA-UC-006 | |
| CA-AC-108 | Nhân viên làm các việc riêng quản trị còn lại: từ chối | đúng | Must | CA-FR-034, CA-BR-007, CA-UC-003 | |
| CA-AC-109 | Có việc 11 xem danh sách nhưng không đánh dấu "đã xem" | ngoại lệ | Must | CA-FR-034, CA-BR-007 | |
| CA-AC-110 | Quản trị sửa mẫu phiếu in được | sai | Must | CA-FR-034, CA-BR-007, DON-UC-006 | |
| CA-AC-111 | Nhân viên tự đổi mật khẩu mình không bị chặn | ngoại lệ | Must | CA-FR-034, CA-BR-009 | |
| CA-AC-112 | Nhập hàng không có việc 14: thấy số lượng và tổng tiền, không thấy đơn giá | đúng | Must | CA-FR-036, CA-BR-010, KHO-UC-001 | |
| CA-AC-113 | Đối soát không có việc 14: thấy chênh lượng, không thấy chênh tiền | đúng | Must | CA-FR-036, CA-BR-010, KHO-UC-004 | |
| CA-AC-114 | Danh sách dùng ngoài công thức không có việc 14: chỉ lượng và số ly | đúng | Must | CA-FR-036, CA-BR-010, KHO-UC-003 | |
| CA-AC-115 | Nhân viên có việc 14 thấy tiền vốn ở mọi màn | ngoại lệ | Must | CA-FR-036, CA-BR-010, CA-UC-006 | |
| CA-AC-116 | Quản trị thấy giá vốn và lãi gộp món | ngoại lệ | Must | CA-FR-036, CA-BR-010, MENU-UC-003 | |
| CA-AC-117 | Việc 14 bị thu hồi: thao tác sau không còn thấy tiền vốn | biên | Must | CA-FR-036, CA-BR-010, CA-BR-006 | |
| CA-AC-118 | Không có việc 14 vẫn thấy giá bán, tiền đơn, tiền mặt dự kiến | ngoại lệ | Must | CA-FR-036, CA-BR-010 | |

## Kịch bản — CA

Dữ liệu dùng chung (dữ liệu giả, mật khẩu giả):
- Máy quầy 1, ngày làm việc 08/12/2026, giờ lấy từ đồng hồ máy.
- QUANLY: vai trò Quản trị, tên hiển thị "Hiên", mật khẩu `hien2026`; là Quản trị Hoạt động duy nhất trừ khi kịch bản ghi khác.
- AN01: Nhân viên "An", mật khẩu `an123456`, Hoạt động. BINH01: Nhân viên "Bình", mật khẩu `binh2026`, Hoạt động. CUONG01: Nhân viên "Cường", Đã khoá (đã nghỉ).
- Quyền đang cấp: không có, trừ khi kịch bản ghi khác. Số việc theo DOC-04 CA-BR-003 (việc 2 sửa giá, việc 8 nhập hàng, việc 9 đối soát, việc 10 cấu hình danh sách lý do, việc 11 xem danh sách dùng ngoài công thức, việc 14 xem tiền vốn, việc 15 xem lịch sử thao tác).
- Món "Cà phê sữa" giá bán 25.000đ.

### CA-AC-001 — Đăng nhập đúng, tên gõ chữ thường tự viết hoa (CA-FR-001, CA-BR-008)
```gherkin
Cho trước tài khoản AN01 ở trạng thái Hoạt động, mật khẩu "an123456"
  Và máy quầy 1 không có ca Đang mở
Khi An đăng nhập, gõ tên "an01" và mật khẩu "an123456"
Thì ô tên tài khoản hiện "AN01" ngay khi gõ
  Và đăng nhập thành công, màn Mở ca (CA-SCR-001) chuyển sang phần chọn người chịu trách nhiệm và tiền đầu ca
```

### CA-AC-002 — Nút con mắt xem và ẩn mật khẩu (CA-FR-001, CA-BR-008)
```gherkin
Cho trước An đã gõ mật khẩu "an123456" vào ô mật khẩu, ô đang ẩn ký tự
Khi An chọn nút con mắt của ô mật khẩu
Thì ô mật khẩu hiện rõ "an123456"
  Và chọn nút con mắt lần nữa thì ô trở lại ẩn ký tự
```

### CA-AC-003 — Mật khẩu để trống thì không đăng nhập (CA-FR-001, CA-BR-008)
```gherkin
Cho trước tài khoản AN01 ở trạng thái Hoạt động
Khi An đăng nhập với tên "AN01" và ô mật khẩu để trống
Thì không đăng nhập được, vẫn ở màn Mở ca phần đăng nhập
  Và không có ca nào được mở
```

### CA-AC-004 — Sai mật khẩu: báo chung, không nói sai phần nào (CA-FR-002, CA-BR-008)
```gherkin
Cho trước tài khoản AN01 Hoạt động, mật khẩu "an123456", chưa có lần sai nào
Khi An đăng nhập với tên "AN01" và mật khẩu "an000000"
Thì hệ thống từ chối đăng nhập
  Và hiện "Sai tên tài khoản hoặc mật khẩu."
  Và số lần sai liên tiếp của AN01 là 1
```

### CA-AC-005 — Tên tài khoản không tồn tại: cùng thông báo như sai mật khẩu (CA-FR-002, CA-BR-008)
```gherkin
Cho trước không có tài khoản nào tên "AN99"
Khi một người đăng nhập với tên "AN99" và mật khẩu "an123456"
Thì hệ thống từ chối đăng nhập
  Và hiện đúng chữ "Sai tên tài khoản hoặc mật khẩu.", giống hệt CA-AC-004, không có chữ nào cho biết tên không tồn tại
```

### CA-AC-006 — Sai lần thứ 5 liên tiếp: khoá 15 phút (CA-FR-003, CA-BR-008)
```gherkin
Cho trước AN01 đã đăng nhập sai mật khẩu 4 lần liên tiếp, lần thứ 4 lúc 08:59:30
Khi An đăng nhập sai mật khẩu lần thứ 5 lúc 09:00:00
Thì hiện "Sai 5 lần. Tài khoản bị khoá 15 phút."
  Và AN01 bị khoá đăng nhập tới 09:15:00
  Và trạng thái tài khoản AN01 vẫn là Hoạt động (không chuyển Đã khoá)
```

### CA-AC-007 — Sai 4 lần liên tiếp: chưa khoá (CA-FR-003, CA-BR-008)
```gherkin
Cho trước AN01 đã đăng nhập sai mật khẩu 3 lần liên tiếp
Khi An đăng nhập sai mật khẩu lần thứ 4
Thì hiện "Sai tên tài khoản hoặc mật khẩu."
  Và AN01 chưa bị khoá: lần đăng nhập tiếp theo với mật khẩu "an123456" thành công
```

### CA-AC-008 — Đăng nhập đúng xen giữa: đếm lần sai lại từ đầu (CA-FR-003, CA-BR-008)
```gherkin
Cho trước AN01 đã sai mật khẩu 4 lần liên tiếp, sau đó đăng nhập đúng một lần rồi đăng xuất
Khi An đăng nhập sai mật khẩu một lần nữa
Thì hiện "Sai tên tài khoản hoặc mật khẩu."
  Và AN01 không bị khoá, số lần sai liên tiếp là 1
```

### CA-AC-009 — Còn 1 giây chưa đủ 15 phút: vẫn khoá (CA-FR-003, CA-BR-008)
```gherkin
Cho trước AN01 bị khoá đăng nhập lúc 09:00:00 do sai 5 lần liên tiếp
Khi An đăng nhập với mật khẩu đúng "an123456" lúc 09:14:59
Thì không đăng nhập được
  Và AN01 vẫn bị khoá tới 09:15:00
```

### CA-AC-010 — Đủ 15 phút: tự mở khoá (CA-FR-003, CA-BR-008)
```gherkin
Cho trước AN01 bị khoá đăng nhập lúc 09:00:00 do sai 5 lần liên tiếp, quản trị không mở khoá sớm
Khi An đăng nhập với mật khẩu đúng "an123456" lúc 09:15:00
Thì đăng nhập thành công, không cần quản trị thao tác gì
```

### CA-AC-011 — Tài khoản Đã khoá đăng nhập: từ chối, ghi nhật ký (CA-FR-004, CA-BR-001)
```gherkin
Cho trước tài khoản CUONG01 ở trạng thái Đã khoá, mật khẩu cũ "cuong123"
Khi Cường đăng nhập với tên "CUONG01" và mật khẩu "cuong123" lúc 07:05:12 ở máy quầy 1
Thì hệ thống từ chối đăng nhập
  Và hiện "Tài khoản đã khoá, không đăng nhập được."
  Và lịch sử thao tác có dòng: CUONG01, 08/12/2026 07:05:12, máy quầy 1, đăng nhập bị từ chối vì tài khoản Đã khoá
```

### CA-AC-012 — Tài khoản Hoạt động: đăng nhập được, không ghi lần thử bị từ chối (CA-FR-004, CA-BR-001)
```gherkin
Cho trước tài khoản AN01 ở trạng thái Hoạt động
Khi An đăng nhập với tên "AN01" và mật khẩu "an123456" lúc 07:06:00
Thì đăng nhập thành công
  Và lịch sử thao tác không có dòng "đăng nhập bị từ chối" nào của AN01 lúc 07:06:00
```

### CA-AC-013 — Máy quầy còn ca Đang mở: không mở ca mới (CA-FR-005, CA-BR-004)
```gherkin
Cho trước máy quầy 1 có ca mở lúc 06:30 ngày 08/12/2026 bởi AN01, đang ở trạng thái Đang mở
  Và BINH01 đã đăng nhập ở máy quầy 1 lúc 13:10
Khi Bình mở ca với tiền đầu ca 800.000đ
Thì hệ thống không mở ca mới
  Và hiện "Còn ca trước chưa chốt. Hãy chốt ca đó trước."
  Và máy quầy 1 vẫn chỉ có ca mở lúc 06:30 ở trạng thái Đang mở
```

### CA-AC-014 — Ca trước đã chốt: mở ca mới được (CA-FR-005, CA-BR-004)
```gherkin
Cho trước ca mở 06:30 của máy quầy 1 đã chốt lúc 13:00 với tiền đếm thực 800.000đ
  Và máy quầy 1 không còn ca nào Đang mở
Khi Bình mở ca lúc 13:10 với tiền đầu ca 800.000đ
Thì ca mới ở trạng thái Đang mở, giờ mở 13:10
  Và không hiện "Còn ca trước chưa chốt. Hãy chốt ca đó trước."
```

### CA-AC-015 — Giữ mặc định người chịu trách nhiệm là người đăng nhập (CA-FR-006, CA-BR-002)
```gherkin
Cho trước An đã đăng nhập AN01, máy quầy 1 không có ca Đang mở, ca chốt trước có tiền đếm thực 500.000đ
  Và ô "Người chịu trách nhiệm ca" đang chọn sẵn "An"
Khi An mở ca với tiền đầu ca 500.000đ, không đổi người chịu trách nhiệm
Thì ca mới ghi người chịu trách nhiệm là An
```

### CA-AC-016 — Chọn hai người chịu trách nhiệm ca (CA-FR-006, CA-BR-002)
```gherkin
Cho trước An đã đăng nhập AN01, máy quầy 1 không có ca Đang mở, ca chốt trước có tiền đếm thực 500.000đ
  Và An đã chọn "An" và "Bình" ở ô "Người chịu trách nhiệm ca"
Khi An mở ca với tiền đầu ca 500.000đ
Thì ca mới ghi hai người chịu trách nhiệm: An, Bình
```

### CA-AC-017 — Tiền đầu ca 0đ được nhận (CA-FR-006)
```gherkin
Cho trước An đã đăng nhập AN01, ca chốt trước có tiền đếm thực 0đ
Khi An mở ca với tiền đầu ca 0đ
Thì ca mới ở trạng thái Đang mở với tiền mặt đầu ca 0đ
  Và không hiện "Giá trị phải là số không âm."
```

### CA-AC-018 — Tiền đầu ca âm bị từ chối (CA-FR-006)
```gherkin
Cho trước An đã đăng nhập AN01, máy quầy 1 không có ca Đang mở
Khi An mở ca với tiền đầu ca -10.000đ
Thì hệ thống không mở ca
  Và hiện "Giá trị phải là số không âm."
```

### CA-AC-019 — Tiền đầu ca có phần lẻ bị từ chối (CA-FR-006)
```gherkin
Cho trước An đã đăng nhập AN01, máy quầy 1 không có ca Đang mở
Khi An mở ca với tiền đầu ca 500.000,5đ
Thì hệ thống không mở ca
  Và hiện "Giá trị phải là số không âm."
```

### CA-AC-020 — Bỏ hết người chịu trách nhiệm: không mở ca (CA-FR-006, CA-BR-002)
```gherkin
Cho trước An đã đăng nhập AN01 và đã bỏ chọn mọi người ở ô "Người chịu trách nhiệm ca"
Khi An mở ca với tiền đầu ca 500.000đ
Thì hệ thống không mở ca
  Và máy quầy 1 vẫn không có ca Đang mở
```

### CA-AC-021 — Tiền đầu ca bằng tiền đếm ca trước: không hỏi lý do (CA-FR-007, CA-BR-005)
```gherkin
Cho trước ca chốt trước của máy quầy 1 có tiền đếm thực 1.200.000đ
Khi An mở ca với tiền đầu ca 1.200.000đ
Thì không hiện ô chọn lý do lệch tiền đầu ca
  Và ca mới ở trạng thái Đang mở, không có lý do lệch
```

### CA-AC-022 — Tiền đầu ca khác ca trước, chưa chọn lý do: không mở ca (CA-FR-007, CA-BR-005)
```gherkin
Cho trước ca chốt trước của máy quầy 1 có tiền đếm thực 1.200.000đ
  Và loại "tiền đầu ca khác tiền đếm ca trước" đang bật bắt buộc lý do
Khi An mở ca với tiền đầu ca 1.000.000đ và không chọn lý do
Thì hiện "Tiền đầu ca khác tiền đếm của ca trước. Chọn lý do."
  Và hệ thống không mở ca, hiện "Chọn lý do."
```

### CA-AC-023 — Lệch 1đ vẫn bắt lý do (CA-FR-007, CA-BR-005)
```gherkin
Cho trước ca chốt trước của máy quầy 1 có tiền đếm thực 1.200.000đ
  Và loại "tiền đầu ca khác tiền đếm ca trước" đang bật bắt buộc lý do
Khi An nhập tiền đầu ca 1.199.999đ
Thì hiện "Tiền đầu ca khác tiền đếm của ca trước. Chọn lý do."
  Và ô chọn lý do lệch tiền đầu ca hiện ra, chưa chọn thì chưa mở ca được
```

### CA-AC-024 — Tiền đầu ca khác ca trước, đã chọn lý do: mở ca (CA-FR-007, CA-BR-005)
```gherkin
Cho trước ca chốt trước của máy quầy 1 có tiền đếm thực 1.200.000đ
  Và An đã nhập tiền đầu ca 1.000.000đ và chọn lý do "quản trị rút tiền về"
Khi An mở ca
Thì ca mới ở trạng thái Đang mở với tiền đầu ca 1.000.000đ
  Và ca ghi lý do lệch tiền đầu ca "quản trị rút tiền về"
```

### CA-AC-025 — Mở ca ghi đủ thông tin và vào màn bán hàng (CA-FR-008, CA-BR-001)
```gherkin
Cho trước An đã đăng nhập AN01 ở máy quầy 1, chọn người chịu trách nhiệm An và Bình, tiền đầu ca 500.000đ bằng tiền đếm ca trước
Khi An mở ca, đồng hồ máy lúc 06:30:15 ngày 08/12/2026
Thì ca được ghi: trạng thái Đang mở, giờ mở 08/12/2026 06:30:15, người mở AN01, người chịu trách nhiệm An và Bình, tiền đầu ca 500.000đ, máy quầy 1
  Và màn Bán hàng (DON-SCR-001) mở ra
```

### CA-AC-026 — Người mở khác người chịu trách nhiệm: ghi riêng từng người (CA-FR-008, CA-BR-001)
```gherkin
Cho trước An đăng nhập AN01 ở máy quầy 1 và chỉ chọn "Bình" ở ô "Người chịu trách nhiệm ca"
Khi An mở ca với tiền đầu ca 500.000đ lúc 06:31:00
Thì ca ghi người mở là AN01
  Và ca ghi người chịu trách nhiệm là Bình
```

### CA-AC-027 — Tự đổi mật khẩu đúng (CA-FR-009, CA-BR-009)
```gherkin
Cho trước An đã đăng nhập AN01 với mật khẩu "an123456" và đang ở màn Bán hàng
Khi An đổi mật khẩu với mật khẩu cũ "an123456", mật khẩu mới "an654321", nhập lại "an654321"
Thì hiện "Đã đổi mật khẩu."
  Và mật khẩu của AN01 là "an654321" cho lần đăng nhập sau
  Và màn trở về Bán hàng (DON-SCR-001)
```

### CA-AC-028 — Mật khẩu cũ sai: không đổi (CA-FR-009, CA-BR-009)
```gherkin
Cho trước An đã đăng nhập AN01 với mật khẩu "an123456"
Khi An đổi mật khẩu với mật khẩu cũ "an111111", mật khẩu mới "an654321", nhập lại "an654321"
Thì hiện "Mật khẩu cũ không đúng."
  Và mật khẩu của AN01 vẫn là "an123456"
```

### CA-AC-029 — Mật khẩu mới 5 hoặc 51 ký tự: không đổi (CA-FR-009, CA-BR-008)
```gherkin
Cho trước An đã đăng nhập AN01 với mật khẩu "an123456"
Khi An đổi mật khẩu với mật khẩu cũ "an123456" và mật khẩu mới <mật khẩu mới> nhập hai lần giống nhau
Thì mật khẩu không được đổi, mật khẩu của AN01 vẫn là "an123456"
  Và không hiện "Đã đổi mật khẩu."

Ví dụ:
  | mật khẩu mới | số ký tự |
  | an123 | 5 |
  | 51 ký tự: "a" lặp 51 lần | 51 |
```

### CA-AC-030 — Mật khẩu mới 6 hoặc 50 ký tự: đổi được (CA-FR-009, CA-BR-008)
```gherkin
Cho trước An đã đăng nhập AN01 với mật khẩu "an123456"
Khi An đổi mật khẩu với mật khẩu cũ "an123456" và mật khẩu mới <mật khẩu mới> nhập hai lần giống nhau
Thì hiện "Đã đổi mật khẩu."
  Và mật khẩu của AN01 là <mật khẩu mới>

Ví dụ:
  | mật khẩu mới | số ký tự |
  | an1234 | 6 |
  | 50 ký tự: "a" lặp 50 lần | 50 |
```

### CA-AC-031 — Mật khẩu mới hai lần không khớp: không đổi (CA-FR-009, CA-BR-008)
```gherkin
Cho trước An đã đăng nhập AN01 với mật khẩu "an123456"
Khi An đổi mật khẩu với mật khẩu cũ "an123456", mật khẩu mới "an654321", nhập lại "an654322"
Thì mật khẩu không được đổi, mật khẩu của AN01 vẫn là "an123456"
  Và không hiện "Đã đổi mật khẩu."
```

### CA-AC-032 — Lần đăng nhập đầu không bị bắt đổi mật khẩu (CA-FR-009, CA-BR-009)
```gherkin
Cho trước QUANLY vừa tạo tài khoản LAN01 với mật khẩu "lan12345", LAN01 chưa đăng nhập lần nào
Khi Lan đăng nhập lần đầu với tên "LAN01" và mật khẩu "lan12345"
Thì đăng nhập thành công và vào thẳng phần mở ca
  Và không hiện hộp Đổi mật khẩu (CA-SCR-006), không có yêu cầu phải đổi mật khẩu
```

### CA-AC-033 — Chưa mở ca: chặn ghi đơn (CA-FR-010, CA-BR-004)
```gherkin
Cho trước An đã đăng nhập AN01 và máy quầy 1 không có ca Đang mở
Khi An ghi đơn 1 "Cà phê sữa" tại quán bàn 3
Thì đơn không được ghi
  Và hiện "Chưa mở ca. Hãy mở ca trước khi bán."
```

### CA-AC-034 — Chưa mở ca: chặn thu tiền (CA-FR-010, CA-BR-004)
```gherkin
Cho trước máy quầy 1 không có ca Đang mở
  Và đơn D-0040 25.000đ của ca đã chốt đang ở dạng cho trả sau
Khi An thu 25.000đ tiền mặt cho đơn D-0040
Thì khoản thu không được ghi, đơn D-0040 vẫn chưa thu
  Và hiện "Chưa mở ca. Hãy mở ca trước khi bán."
```

### CA-AC-035 — Chưa mở ca: chặn ghi khoản chi (CA-FR-010, CA-BR-004)
```gherkin
Cho trước máy quầy 1 không có ca Đang mở
Khi An ghi khoản chi 50.000đ tiền mặt "mua đá"
Thì khoản chi không được ghi
  Và hiện "Chưa mở ca. Hãy mở ca trước khi bán."
```

### CA-AC-036 — Ca vừa chốt, chưa mở ca mới: chặn ghi đơn (CA-FR-010, CA-BR-004)
```gherkin
Cho trước ca sáng của máy quầy 1 chốt lúc 13:00:00, chưa có ca mới
Khi An ghi đơn 1 "Cà phê sữa" mang đi lúc 13:00:30
Thì đơn không được ghi và không thuộc ca sáng đã chốt
  Và hiện "Chưa mở ca. Hãy mở ca trước khi bán."
```

### CA-AC-037 — Có ca Đang mở: ghi đơn vào đúng ca đó (CA-FR-010, CA-BR-004)
```gherkin
Cho trước máy quầy 1 có ca chiều mở lúc 13:10 ở trạng thái Đang mở
Khi An ghi đơn 1 "Cà phê sữa" mang đi lúc 13:15
Thì đơn được ghi và thuộc ca chiều mở lúc 13:10
  Và không hiện "Chưa mở ca. Hãy mở ca trước khi bán."
```

### CA-AC-038 — Tạo tài khoản nhân viên hợp lệ (CA-FR-014, CA-BR-008)
```gherkin
Cho trước QUANLY đã đăng nhập, chưa có tài khoản "LAN01"
Khi QUANLY tạo tài khoản với tên "lan01", tên hiển thị "Lan", vai trò Nhân viên, mật khẩu "lan12345" nhập hai lần
Thì danh sách tài khoản có thêm "LAN01", tên hiển thị "Lan", vai trò Nhân viên
```

### CA-AC-039 — Tên tài khoản 4 và 20 ký tự được nhận (CA-FR-014, CA-BR-008)
```gherkin
Cho trước QUANLY đã đăng nhập, chưa có tài khoản trùng tên
Khi QUANLY tạo tài khoản Nhân viên với tên <tên gõ vào> và mật khẩu "matkhau1" nhập hai lần
Thì tài khoản được lưu với tên <tên lưu>

Ví dụ:
  | tên gõ vào | số ký tự | tên lưu |
  | binh | 4 | BINH |
  | nhanviencaphehien001 | 20 | NHANVIENCAPHEHIEN001 |
```

### CA-AC-040 — Tên tài khoản sai quy tắc bị từ chối (CA-FR-014, CA-BR-008)
```gherkin
Cho trước QUANLY đã đăng nhập
Khi QUANLY tạo tài khoản Nhân viên với tên <tên gõ vào> và mật khẩu "matkhau1" nhập hai lần
Thì tài khoản không được lưu
  Và hiện "Tên 4–20 chữ không dấu hoặc số; mật khẩu 6–50 ký tự và hai lần phải khớp."

Ví dụ:
  | tên gõ vào | lý do sai |
  | anh | 3 ký tự |
  | nhanviencaphehien0012 | 21 ký tự |
  | lân01 | có dấu |
  | lan 01 | có khoảng trắng |
  | lan_01 | có ký tự không phải chữ, số |
```

### CA-AC-041 — Tên tài khoản trùng (khác chữ hoa thường) bị từ chối (CA-FR-014, CA-BR-008)
```gherkin
Cho trước đã có tài khoản "LAN01"
Khi QUANLY tạo tài khoản Nhân viên với tên "Lan01" và mật khẩu "matkhau1" nhập hai lần
Thì tài khoản không được lưu, danh sách vẫn chỉ có một "LAN01"
  Và ô tên tài khoản được tô đỏ
```

### CA-AC-042 — Chưa chọn vai trò: không tạo (CA-FR-014)
```gherkin
Cho trước QUANLY đã đăng nhập, chưa có tài khoản "DUNG01"
Khi QUANLY tạo tài khoản với tên "dung01", tên hiển thị "Dũng", mật khẩu "dung1234" nhập hai lần và không chọn vai trò
Thì tài khoản "DUNG01" không được lưu
```

### CA-AC-043 — Mật khẩu hợp lệ, hai lần khớp khi tạo tài khoản (CA-FR-015, CA-BR-008)
```gherkin
Cho trước QUANLY đã đăng nhập, chưa có tài khoản "LAN01"
Khi QUANLY tạo tài khoản "lan01" vai trò Nhân viên với mật khẩu "lan12345", nhập lại "lan12345"
Thì tài khoản LAN01 được lưu
  Và LAN01 đăng nhập được bằng mật khẩu "lan12345"
```

### CA-AC-044 — Mật khẩu 6 và 50 ký tự được nhận (CA-FR-015, CA-BR-008)
```gherkin
Cho trước QUANLY đã đăng nhập, chưa có tài khoản "LAN01"
Khi QUANLY tạo tài khoản "lan01" vai trò Nhân viên với mật khẩu <mật khẩu> nhập hai lần
Thì tài khoản LAN01 được lưu

Ví dụ:
  | mật khẩu | số ký tự |
  | lan123 | 6 |
  | 50 ký tự: "b" lặp 50 lần | 50 |
```

### CA-AC-045 — Mật khẩu 5 và 51 ký tự bị từ chối (CA-FR-015, CA-BR-008)
```gherkin
Cho trước QUANLY đã đăng nhập, chưa có tài khoản "LAN01"
Khi QUANLY tạo tài khoản "lan01" vai trò Nhân viên với mật khẩu <mật khẩu> nhập hai lần
Thì tài khoản LAN01 không được lưu
  Và hiện "Tên 4–20 chữ không dấu hoặc số; mật khẩu 6–50 ký tự và hai lần phải khớp."

Ví dụ:
  | mật khẩu | số ký tự |
  | lan12 | 5 |
  | 51 ký tự: "b" lặp 51 lần | 51 |
```

### CA-AC-046 — Mật khẩu hai lần không khớp bị từ chối (CA-FR-015, CA-BR-008)
```gherkin
Cho trước QUANLY đã đăng nhập, chưa có tài khoản "LAN01"
Khi QUANLY tạo tài khoản "lan01" vai trò Nhân viên với mật khẩu "lan12345", nhập lại "lan12346"
Thì tài khoản LAN01 không được lưu
  Và hiện "Tên 4–20 chữ không dấu hoặc số; mật khẩu 6–50 ký tự và hai lần phải khớp."
```

### CA-AC-047 — Đặt lại mật khẩu 5 ký tự bị từ chối (CA-FR-015, CA-BR-008)
```gherkin
Cho trước AN01 có mật khẩu "an123456"
Khi QUANLY đặt lại mật khẩu cho AN01 là "an999", nhập lại "an999"
Thì mật khẩu không được đặt lại, AN01 vẫn đăng nhập bằng "an123456"
  Và hiện "Tên 4–20 chữ không dấu hoặc số; mật khẩu 6–50 ký tự và hai lần phải khớp."
```

### CA-AC-048 — Tài khoản mới: Hoạt động, chưa có quyền, ghi người tạo và giờ (CA-FR-016, CA-BR-006)
```gherkin
Cho trước QUANLY đã đăng nhập ở máy quầy 1, chưa có tài khoản "LAN01"
Khi QUANLY tạo tài khoản "lan01", tên hiển thị "Lan", vai trò Nhân viên, mật khẩu "lan12345" lúc 09:30:12 ngày 08/12/2026
Thì LAN01 ở trạng thái Hoạt động
  Và màn Quyền của nhân viên (CA-SCR-003) của Lan hiện cả 17 quyền đang tắt
  Và lịch sử thao tác có dòng: QUANLY, 08/12/2026 09:30:12, máy quầy 1, tạo tài khoản LAN01
```

### CA-AC-049 — Tài khoản nhân viên mới làm việc của quản trị: bị từ chối (CA-FR-016, CA-BR-006)
```gherkin
Cho trước LAN01 vừa được tạo, chưa được cấp quyền nào, đã đăng nhập và mở ca
Khi Lan sửa giá món "Cà phê sữa" từ 25.000đ thành 28.000đ
Thì giá "Cà phê sữa" vẫn là 25.000đ
  Và hiện "Bạn không có quyền làm việc này."
```

### CA-AC-050 — Khoá tài khoản nhân viên nghỉ (CA-FR-017, CA-BR-006)
```gherkin
Cho trước BINH01 Hoạt động, đang được cấp việc 8 và việc 15
Khi QUANLY khoá tài khoản BINH01 lúc 17:00:05
Thì BINH01 ở trạng thái Đã khoá
  Và lịch sử thao tác có dòng: QUANLY, 08/12/2026 17:00:05, khoá tài khoản BINH01, trước Hoạt động, sau Đã khoá
```

### CA-AC-051 — Sau khi khoá, lịch sử thao tác cũ vẫn tra được (CA-FR-017, CA-BR-001)
```gherkin
Cho trước BINH01 đã đánh dấu đơn D-0040 pha xong lúc 08:19:40 ngày 08/12/2026
  Và QUANLY đã khoá BINH01 lúc 17:00:05
Khi QUANLY tra lịch sử thao tác của đơn D-0040
Thì vẫn có dòng: BINH01, 08:19:40, đánh dấu pha xong
  Và số dòng của D-0040 bằng số dòng trước khi khoá BINH01
```

### CA-AC-052 — Sau khi khoá, quyền đã cấp không dùng được (CA-FR-017, CA-BR-006)
```gherkin
Cho trước BINH01 được cấp việc 8 "nhập hàng" trước khi bị khoá
  Và QUANLY đã khoá BINH01
Khi Bình đăng nhập "BINH01" với mật khẩu "binh2026" để ghi phiếu nhập
Thì hệ thống từ chối đăng nhập, hiện "Tài khoản đã khoá, không đăng nhập được."
  Và không có phiếu nhập nào do BINH01 ghi sau giờ khoá
```

### CA-AC-053 — Khoá Quản trị Hoạt động cuối cùng: từ chối (CA-FR-018, CA-BR-003)
```gherkin
Cho trước QUANLY là tài khoản Quản trị Hoạt động duy nhất
Khi QUANLY khoá tài khoản QUANLY
Thì QUANLY vẫn ở trạng thái Hoạt động
  Và hiện "Phải còn ít nhất một Quản trị."
```

### CA-AC-054 — Còn hai Quản trị Hoạt động: khoá một người được (CA-FR-018, CA-BR-003)
```gherkin
Cho trước có hai tài khoản Quản trị Hoạt động: QUANLY và CHUQUAN
Khi QUANLY khoá tài khoản CHUQUAN
Thì CHUQUAN ở trạng thái Đã khoá
  Và không hiện "Phải còn ít nhất một Quản trị."
```

### CA-AC-055 — Quản trị kia đã khoá: không tính, vẫn từ chối (CA-FR-018, CA-BR-003)
```gherkin
Cho trước có hai tài khoản vai trò Quản trị: QUANLY Hoạt động, CHUQUAN Đã khoá
Khi QUANLY khoá tài khoản QUANLY
Thì QUANLY vẫn ở trạng thái Hoạt động
  Và hiện "Phải còn ít nhất một Quản trị."
```

### CA-AC-056 — Quản trị đặt lại mật khẩu nhân viên (CA-FR-019, CA-BR-008)
```gherkin
Cho trước AN01 quên mật khẩu, mật khẩu hiện tại "an123456"
Khi QUANLY đặt lại mật khẩu cho AN01 là "an777777", nhập lại "an777777", lúc 10:00:05
Thì AN01 đăng nhập được bằng "an777777"
  Và lịch sử thao tác có dòng: QUANLY, 08/12/2026 10:00:05, đặt lại mật khẩu AN01
```

### CA-AC-057 — Sau khi đặt lại, mật khẩu cũ không dùng được (CA-FR-019, CA-BR-008)
```gherkin
Cho trước QUANLY đã đặt lại mật khẩu AN01 từ "an123456" thành "an777777"
Khi An đăng nhập với tên "AN01" và mật khẩu "an123456"
Thì hệ thống từ chối đăng nhập
  Và hiện "Sai tên tài khoản hoặc mật khẩu."
```

### CA-AC-058 — Đặt lại mà hai lần không khớp: mật khẩu giữ nguyên (CA-FR-019, CA-BR-008)
```gherkin
Cho trước AN01 có mật khẩu "an123456"
Khi QUANLY đặt lại mật khẩu cho AN01 là "an777777", nhập lại "an777778"
Thì mật khẩu không được đặt lại, AN01 vẫn đăng nhập bằng "an123456"
  Và hiện "Tên 4–20 chữ không dấu hoặc số; mật khẩu 6–50 ký tự và hai lần phải khớp."
```

### CA-AC-059 — Quản trị mở khoá sớm: nhân viên đăng nhập lại ngay (CA-FR-020, CA-BR-008)
```gherkin
Cho trước AN01 bị khoá đăng nhập lúc 09:00:00 do sai 5 lần liên tiếp
  Và QUANLY đã mở khoá AN01 lúc 09:03:00
Khi An đăng nhập với mật khẩu "an123456" lúc 09:04:00
Thì đăng nhập thành công (trước mốc 09:15:00)
```

### CA-AC-060 — Mở khoá sớm không áp cho tài khoản Đã khoá (CA-FR-020, CA-BR-008)
```gherkin
Cho trước CUONG01 ở trạng thái Đã khoá do quản trị khoá khi nghỉ việc, không bị khoá tạm do sai mật khẩu
Khi QUANLY mở khoá sớm cho CUONG01
Thì CUONG01 vẫn ở trạng thái Đã khoá
  Và Cường đăng nhập vẫn bị từ chối với "Tài khoản đã khoá, không đăng nhập được."
```

### CA-AC-061 — Tìm theo mã đơn (CA-FR-021, CA-BR-001)
```gherkin
Cho trước có đơn D-0040 tạo lúc 08:15:02 ngày 08/12/2026
  Và QUANLY đang ở màn Lịch sử thao tác (CA-SCR-004)
Khi QUANLY tìm theo mã đơn "D-0040"
Thì màn hiện bản ghi của đơn D-0040 với các thao tác của đơn đó
  Và không hiện thao tác của đơn khác
```

### CA-AC-062 — Tìm theo mã dòng kho (CA-FR-021, CA-BR-001)
```gherkin
Cho trước có dòng kho mã "NK-0012" (dòng nhập 2 túi cà phê, mã giả) ghi lúc 07:40:00 ngày 08/12/2026
Khi QUANLY tìm theo mã dòng kho "NK-0012"
Thì màn hiện bản ghi của dòng kho NK-0012 với các thao tác của dòng đó
```

### CA-AC-063 — Tìm theo ca được chọn (CA-FR-021, CA-BR-001)
```gherkin
Cho trước máy quầy 1 có ca mở 06:30:15, chốt 13:00:00 ngày 08/12/2026
Khi QUANLY chọn ca "08/12/2026 06:30 – 13:00, máy quầy 1" để tìm
Thì màn hiện các thao tác thuộc ca đó, từ mở ca lúc 06:30:15 tới chốt ca lúc 13:00:00
```

### CA-AC-064 — Mã không có: báo không có bản ghi (CA-FR-021)
```gherkin
Cho trước không có đơn nào mã "D-9999"
Khi QUANLY tìm theo mã đơn "D-9999"
Thì không hiện thao tác nào
  Và hiện "Không có bản ghi."
```

### CA-AC-065 — Thao tác của đơn hiện theo thời gian, đủ cột (CA-FR-022, CA-BR-001)
```gherkin
Cho trước đơn D-0040 có ba thao tác ở máy quầy 1: AN01 tạo đơn lúc 08:15:02; BINH01 đánh dấu pha xong lúc 08:19:40; AN01 thu 25.000đ tiền mặt lúc 08:25:10
Khi QUANLY tìm theo mã đơn "D-0040"
Thì màn hiện 3 dòng theo thứ tự 08:15:02, 08:19:40, 08:25:10
  Và mỗi dòng có đủ: người đăng nhập, người chịu trách nhiệm, giờ (tới giây), máy, quyền đã dùng, giá trị trước và sau
```

### CA-AC-066 — Thao tác dùng quyền được cấp: hiện tên quyền, giá trị trước và sau (CA-FR-022, CA-BR-001)
```gherkin
Cho trước BINH01 được cấp việc 2 "sửa giá" và đã sửa giá "Cà phê sữa" từ 25.000đ thành 28.000đ lúc 11:02:30
Khi QUANLY tra lịch sử thao tác của món "Cà phê sữa" trong ngày 08/12/2026
Thì dòng lúc 11:02:30 ghi người đăng nhập BINH01, quyền đã dùng "việc 2 – sửa giá"
  Và giá trị trước 25.000đ, giá trị sau 28.000đ
```

### CA-AC-067 — Chịu trách nhiệm cùng: tách người đăng nhập và người chịu trách nhiệm (CA-FR-022, CA-BR-002)
```gherkin
Cho trước AN01 đang đăng nhập, ca đang có An và Bình, An chọn "chịu trách nhiệm cùng" khi tạo đơn D-0041 lúc 09:10:00
Khi QUANLY tìm theo mã đơn "D-0041"
Thì dòng tạo đơn lúc 09:10:00 ghi người đăng nhập AN01
  Và người chịu trách nhiệm ghi An, Bình
```

### CA-AC-068 — Lọc theo người và khoảng ngày (CA-FR-023, CA-BR-001)
```gherkin
Cho trước AN01 có 12 thao tác trong ngày 03/12/2026 và 9 thao tác ngày 10/11/2026; BINH01 có 7 thao tác ngày 03/12/2026
Khi QUANLY lọc lịch sử thao tác theo người AN01, từ ngày 01/12/2026 tới 07/12/2026
Thì màn hiện đúng 12 thao tác của AN01 ngày 03/12/2026
  Và không hiện thao tác nào của BINH01 hay của AN01 ngày 10/11/2026
```

### CA-AC-069 — Lọc không ra dòng nào: báo không có bản ghi (CA-FR-023)
```gherkin
Cho trước LAN01 được tạo ngày 08/12/2026, chưa có thao tác nào trước ngày đó
Khi QUANLY lọc lịch sử thao tác theo người LAN01, từ ngày 01/12/2026 tới 07/12/2026
Thì không hiện thao tác nào
  Và hiện "Không có bản ghi."
```

### CA-AC-070 — Mốc ngày cuối của khoảng lọc (CA-FR-023)
```gherkin
Cho trước AN01 có một thao tác lúc 07/12/2026 23:59:59 và một thao tác lúc 08/12/2026 00:00:00
Khi QUANLY lọc lịch sử thao tác theo người AN01, từ ngày 01/12/2026 tới 07/12/2026
Thì có thao tác lúc 07/12/2026 23:59:59
  Và không có thao tác lúc 08/12/2026 00:00:00
```

### CA-AC-071 — Ghi khoản chi sinh dòng nhật ký đủ trường (CA-FR-024, CA-BR-001)
```gherkin
Cho trước AN01 đang đăng nhập ở máy quầy 1, ca Đang mở có người chịu trách nhiệm An
Khi An ghi khoản chi 50.000đ tiền mặt "mua đá", đồng hồ máy lúc 10:20:05 ngày 08/12/2026
Thì nhật ký có thêm một dòng: người đăng nhập AN01, người chịu trách nhiệm An, thời điểm 08/12/2026 10:20:05, máy quầy 1, quyền đã dùng (không có), giá trị trước (trống), giá trị sau "khoản chi 50.000đ, mua đá"
  Và giờ trên dòng nhật ký lấy từ đồng hồ máy, không có ô nào để người dùng nhập giờ
```

### CA-AC-072 — Mất mạng: giờ nhật ký là giờ máy lúc thao tác (CA-FR-024, CA-BR-001)
```gherkin
Cho trước máy quầy 1 mất mạng từ 10:15:00 tới 10:45:00
  Và An đã ghi khoản chi 50.000đ "mua đá" lúc 10:20:05 trong lúc mất mạng
Khi máy quầy 1 có mạng lại và đồng bộ lúc 10:45:30
Thì dòng nhật ký của khoản chi ghi thời điểm 08/12/2026 10:20:05
  Và không ghi 10:45:30 làm thời điểm thao tác
```

### CA-AC-073 — Không ghi được nhật ký: không lưu thao tác (CA-FR-024, CA-BR-001)
```gherkin
Cho trước nơi lưu nhật ký của máy quầy 1 không ghi được (giả lập lỗi khi kiểm thử)
Khi An ghi khoản chi 50.000đ "mua đá"
Thì khoản chi không được lưu, ca không có khoản chi 50.000đ "mua đá"
  Và không có dòng nhật ký nào cho khoản chi đó
```

### CA-AC-074 — Chọn loại thao tác: hiện danh sách lý do và cài đặt bắt buộc (CA-FR-025, CA-BR-005)
```gherkin
Cho trước loại "huỷ đơn hoặc huỷ món" có hai lý do đang dùng "khách đổi ý", "pha sai" và đang bật bắt buộc
  Và QUANLY đang ở màn Danh sách lý do (CA-SCR-005)
Khi QUANLY chọn loại thao tác "huỷ đơn hoặc huỷ món"
Thì màn hiện hai lý do "khách đổi ý", "pha sai"
  Và ô "Bắt buộc lý do" đang bật
```

### CA-AC-075 — Mới cài: mọi loại đang bật bắt buộc (CA-FR-025, CA-BR-005)
```gherkin
Cho trước phần mềm vừa cài mới, chưa ai đổi cài đặt lý do
Khi QUANLY chọn lần lượt từng <loại thao tác> ở màn Danh sách lý do
Thì ô "Bắt buộc lý do" của loại đó đang bật

Ví dụ:
  | loại thao tác |
  | huỷ đơn hoặc huỷ món |
  | tặng |
  | làm lại |
  | trả sau |
  | thay, bỏ nguyên liệu |
  | dùng ngoài công thức |
  | huỷ bán thành phẩm |
  | dòng điều chỉnh kho |
  | chênh lệch đối soát vượt mức |
  | chênh số đếm khi chốt ca |
  | mở lại nhóm khách đã đánh dấu về |
  | lỗi tạm thời |
  | khoản chi |
  | lệch quỹ |
  | tiền đầu ca khác tiền đếm ca trước |
```

### CA-AC-076 — Thêm lý do vào một loại (CA-FR-026, CA-BR-005)
```gherkin
Cho trước loại "huỷ đơn hoặc huỷ món" có lý do "khách đổi ý", "pha sai"
Khi QUANLY thêm lý do "khách chờ lâu" vào loại "huỷ đơn hoặc huỷ món" và lưu
Thì loại "huỷ đơn hoặc huỷ món" có ba lý do đang dùng: "khách đổi ý", "pha sai", "khách chờ lâu"
```

### CA-AC-077 — Sửa tên lý do (CA-FR-026, CA-BR-005)
```gherkin
Cho trước loại "huỷ đơn hoặc huỷ món" có lý do "pha sai"
Khi QUANLY sửa tên lý do "pha sai" thành "pha sai công thức" và lưu
Thì danh sách của loại có "pha sai công thức", không còn "pha sai"
```

### CA-AC-078 — Tắt bắt buộc lý do "trả sau": cho trả sau không cần lý do (CA-FR-026, CA-BR-005)
```gherkin
Cho trước QUANLY đã tắt "Bắt buộc lý do" của loại "trả sau" và lưu lúc 14:00:00
Khi An cho đơn D-0042 30.000đ trả sau lúc 14:05:00, không chọn lý do
Thì đơn D-0042 được ghi trả sau với lý do để trống
  Và không hiện "Chọn lý do."
```

### CA-AC-079 — Lý do đã ngừng dùng không còn để chọn (CA-FR-026, CA-BR-005)
```gherkin
Cho trước QUANLY đã ngừng dùng lý do "khách chờ lâu" của loại "huỷ đơn hoặc huỷ món" lúc 15:00:00
Khi An huỷ đơn D-0043 lúc 15:10:00
Thì ô chọn lý do hiện "khách đổi ý", "pha sai công thức", "Khác"
  Và ô chọn lý do không có "khách chờ lâu"
```

### CA-AC-080 — Tên lý do mới không trùng được lưu (CA-FR-027, CA-BR-005)
```gherkin
Cho trước loại "tặng" có lý do "khách quen", chưa có "sinh nhật khách"
Khi QUANLY thêm lý do "sinh nhật khách" vào loại "tặng" và lưu
Thì loại "tặng" có lý do "sinh nhật khách"
  Và không hiện "Tên lý do trống hoặc đã có."
```

### CA-AC-081 — Trùng tên với lý do của loại khác: được lưu (CA-FR-027, CA-BR-005)
```gherkin
Cho trước loại "huỷ đơn hoặc huỷ món" có lý do "khách đổi ý"; loại "tặng" chưa có lý do "khách đổi ý"
Khi QUANLY thêm lý do "khách đổi ý" vào loại "tặng" và lưu
Thì loại "tặng" có lý do "khách đổi ý"
  Và không hiện "Tên lý do trống hoặc đã có."
```

### CA-AC-082 — Tên lý do trống bị từ chối (CA-FR-027, CA-BR-005)
```gherkin
Cho trước loại "tặng" có lý do "khách quen"
Khi QUANLY thêm một lý do có tên để trống vào loại "tặng" và lưu
Thì danh sách loại "tặng" giữ nguyên
  Và hiện "Tên lý do trống hoặc đã có."
```

### CA-AC-083 — Tên lý do trùng trong cùng loại bị từ chối (CA-FR-027, CA-BR-005)
```gherkin
Cho trước loại "tặng" có lý do "khách quen"
Khi QUANLY thêm lý do "khách quen" vào loại "tặng" và lưu
Thì loại "tặng" vẫn chỉ có một lý do "khách quen"
  Và hiện "Tên lý do trống hoặc đã có."
```

### CA-AC-084 — Tắt bắt buộc lý do lệch quỹ: từ chối (CA-FR-028, TT-BR-004)
```gherkin
Cho trước loại "lệch quỹ" đang bật bắt buộc lý do
Khi QUANLY tắt "Bắt buộc lý do" của loại "lệch quỹ"
Thì loại "lệch quỹ" vẫn bật bắt buộc lý do
  Và hiện "Loại này luôn bắt buộc lý do."
```

### CA-AC-085 — Tắt bắt buộc 4 loại luôn bắt buộc còn lại: từ chối (CA-FR-028, CA-BR-005, KHO-BR-002)
```gherkin
Cho trước loại <loại thao tác> đang bật bắt buộc lý do
Khi QUANLY tắt "Bắt buộc lý do" của loại <loại thao tác>
Thì loại đó vẫn bật bắt buộc lý do
  Và hiện "Loại này luôn bắt buộc lý do."

Ví dụ:
  | loại thao tác |
  | huỷ đơn hoặc huỷ món |
  | dòng điều chỉnh kho |
  | chênh lệch đối soát vượt mức |
  | làm lại |
```

### CA-AC-086 — Tắt bắt buộc loại không khoá ("tặng"): được (CA-FR-028, CA-BR-005)
```gherkin
Cho trước loại "tặng" đang bật bắt buộc lý do
Khi QUANLY tắt "Bắt buộc lý do" của loại "tặng" và lưu
Thì loại "tặng" ở trạng thái tắt bắt buộc lý do
  Và không hiện "Loại này luôn bắt buộc lý do."
```

### CA-AC-087 — Lưu đổi tên lý do ghi người, giờ, trước và sau (CA-FR-029, CA-BR-005)
```gherkin
Cho trước loại "huỷ đơn hoặc huỷ món" có lý do "pha sai"
Khi QUANLY đổi tên "pha sai" thành "pha sai công thức" và lưu lúc 10:00:00 ngày 08/12/2026
Thì lịch sử thao tác có dòng: QUANLY, 08/12/2026 10:00:00, danh sách lý do loại "huỷ đơn hoặc huỷ món", giá trị trước "pha sai", giá trị sau "pha sai công thức"
```

### CA-AC-088 — Dòng đã ghi giữ tên lý do cũ sau khi đổi tên (CA-FR-029, CA-BR-005)
```gherkin
Cho trước đơn D-0039 bị huỷ lúc 09:30:00 với lý do "pha sai"
  Và QUANLY đã đổi tên "pha sai" thành "pha sai công thức" lúc 10:00:00
Khi QUANLY xem đơn D-0039
Thì lý do huỷ của D-0039 vẫn hiện "pha sai"
  Và lần huỷ mới sau 10:00:00 chỉ có "pha sai công thức" trong ô chọn lý do
```

### CA-AC-089 — Huỷ món chọn lý do trong danh sách (CA-FR-030, CA-BR-005)
```gherkin
Cho trước đơn D-0045 có món "Bạc xỉu" chưa pha; loại "huỷ đơn hoặc huỷ món" đang bật bắt buộc với lý do "khách đổi ý"
Khi An huỷ món "Bạc xỉu" của D-0045 với lý do "khách đổi ý"
Thì món "Bạc xỉu" của D-0045 ở trạng thái Đã huỷ
  Và dòng huỷ ghi lý do "khách đổi ý"
```

### CA-AC-090 — Huỷ món chưa chọn lý do: không ghi (CA-FR-030, CA-BR-005)
```gherkin
Cho trước đơn D-0045 có món "Bạc xỉu" chưa pha; loại "huỷ đơn hoặc huỷ món" đang bật bắt buộc
Khi An xác nhận huỷ món "Bạc xỉu" mà không chọn lý do
Thì món "Bạc xỉu" không bị huỷ
  Và nút xác nhận mờ, hiện "Chọn lý do."
```

### CA-AC-091 — Chọn "Khác" không ghi chú: không ghi (CA-FR-030, CA-BR-005)
```gherkin
Cho trước đơn D-0045 có món "Bạc xỉu" chưa pha; loại "huỷ đơn hoặc huỷ món" đang bật bắt buộc
Khi An huỷ món "Bạc xỉu" với lý do "Khác" và để trống ô ghi chú
Thì món "Bạc xỉu" không bị huỷ
  Và nút xác nhận mờ
```

### CA-AC-092 — Chọn "Khác" có ghi chú: ghi được (CA-FR-030, CA-BR-005)
```gherkin
Cho trước đơn D-0045 có món "Bạc xỉu" chưa pha; loại "huỷ đơn hoặc huỷ món" đang bật bắt buộc
Khi An huỷ món "Bạc xỉu" với lý do "Khác" và ghi chú "khách gọi nhầm bàn"
Thì món "Bạc xỉu" ở trạng thái Đã huỷ
  Và dòng huỷ ghi lý do "Khác", ghi chú "khách gọi nhầm bàn"
```

### CA-AC-093 — Dòng điều chỉnh kho chưa chọn lý do: không ghi (CA-FR-030, CA-BR-005, KHO-UC-003)
```gherkin
Cho trước loại "dòng điều chỉnh kho" luôn bắt buộc lý do
Khi An ghi dòng điều chỉnh kho −20 g "cà phê hạt" mà không chọn lý do
Thì dòng điều chỉnh không được ghi, tồn "cà phê hạt" giữ nguyên
  Và hiện "Chọn lý do."
```

### CA-AC-094 — Hiện 17 quyền và trạng thái của một nhân viên (CA-FR-031, CA-BR-003)
```gherkin
Cho trước BINH01 đang được cấp việc 8 "nhập hàng" và việc 9 "đối soát"
Khi QUANLY mở quyền của Bình (CA-SCR-003)
Thì màn hiện đúng 17 quyền, đánh số 1 tới 17 theo DOC-04 CA-BR-003
  Và việc 8 và việc 9 đang bật, 15 việc còn lại đang tắt
  Và việc 4 có tên "mở bán lại", việc 14 có tên "xem tiền vốn" và nằm trong khung riêng có chú thích
```

### CA-AC-095 — Danh sách quyền không có việc riêng quản trị và báo hết (CA-FR-031, CA-BR-007)
```gherkin
Cho trước BINH01 Hoạt động
Khi QUANLY mở quyền của Bình (CA-SCR-003)
Thì danh sách không có các mục: cấp, thu hồi quyền; tạo, khoá tài khoản, đặt lại mật khẩu, đổi vai trò; xoá dữ liệu khách; đánh dấu "đã xem"; khai tài khoản nhận chuyển khoản; sửa mẫu phiếu in
  Và danh sách không có mục "báo hết"
```

### CA-AC-096 — Nhân viên mới: cả 17 quyền đang tắt, gồm việc 14 (CA-FR-031, CA-BR-006)
```gherkin
Cho trước QUANLY vừa tạo LAN01 vai trò Nhân viên
Khi QUANLY mở quyền của Lan (CA-SCR-003)
Thì cả 17 quyền đang tắt
  Và việc 14 "xem tiền vốn" đang tắt
```

### CA-AC-097 — Bật việc 14: hiện cảnh báo thấy tiền vốn (CA-FR-031, CA-BR-010)
```gherkin
Cho trước QUANLY đang mở quyền của Bình, việc 14 đang tắt
Khi QUANLY bật việc 14 "xem tiền vốn" cho Bình
Thì hiện cảnh báo "Nhân viên Bình sẽ thấy giá nhập, giá vốn, lãi gộp và mọi số tiền vốn ở mọi màn."
```

### CA-AC-098 — Cấp quyền: ghi dòng cấp và có hiệu lực ngay sau khi lưu (CA-FR-032, CA-BR-006)
```gherkin
Cho trước AN01 chưa có việc 8 "nhập hàng"
Khi QUANLY bật việc 8 cho An và lưu quyền lúc 09:00:00 ngày 08/12/2026
Thì hiện "Đã lưu quyền."
  Và có dòng ghi: nhân viên AN01, quyền việc 8 "nhập hàng", cấp, người làm QUANLY, 08/12/2026 09:00:00
  Và lần An ghi phiếu nhập kế tiếp sau 09:00:00 không bị từ chối vì thiếu quyền
```

### CA-AC-099 — Thu hồi quyền người đang đăng nhập: thao tác sau bị từ chối, việc cũ giữ nguyên (CA-FR-032, CA-BR-006, CA-UC-006)
```gherkin
Cho trước AN01 có việc 8, đang đăng nhập từ 08:00 và đã ghi phiếu nhập 2 túi cà phê lúc 09:30
  Và QUANLY đã thu hồi việc 8 của An, lưu lúc 10:00:00
Khi An ghi phiếu nhập 1 hộp sữa đặc lúc 10:01:00, chưa đăng xuất
Thì phiếu nhập không được ghi, hiện "Bạn không có quyền làm việc này."
  Và phiếu nhập 2 túi cà phê lúc 09:30 vẫn còn nguyên
  Và có dòng ghi: AN01, việc 8, thu hồi, QUANLY, 08/12/2026 10:00:00
```

### CA-AC-100 — Quyền không tự hết hạn (CA-FR-032, CA-BR-006)
```gherkin
Cho trước QUANLY cấp việc 8 cho An lúc 09:00:00 ngày 08/11/2026 và không thu hồi
Khi An ghi phiếu nhập 2 túi cà phê lúc 09:00:00 ngày 08/12/2026
Thì phiếu nhập được ghi
  Và việc 8 của An vẫn đang bật ở màn Quyền của nhân viên
```

### CA-AC-101 — Nhân viên không có việc 2 sửa giá: từ chối, ghi nhật ký (CA-FR-033, CA-BR-003)
```gherkin
Cho trước BINH01 vai trò Nhân viên, không có việc 2 "sửa giá"; giá "Cà phê sữa" 25.000đ
Khi Bình sửa giá "Cà phê sữa" thành 28.000đ lúc 11:00:00
Thì giá "Cà phê sữa" vẫn là 25.000đ
  Và hiện "Bạn không có quyền làm việc này."
  Và lịch sử thao tác có dòng: BINH01, 08/12/2026 11:00:00, thử sửa giá "Cà phê sữa", bị từ chối
```

### CA-AC-102 — Nhân viên có việc 2 sửa giá: được (CA-FR-033, CA-BR-003)
```gherkin
Cho trước AN01 vai trò Nhân viên, đang có việc 2 "sửa giá"; giá "Cà phê sữa" 25.000đ
Khi An sửa giá "Cà phê sữa" thành 28.000đ
Thì giá "Cà phê sữa" là 28.000đ cho đơn sau
  Và không hiện "Bạn không có quyền làm việc này."
```

### CA-AC-103 — Quản trị không cần cấp quyền vẫn sửa giá được (CA-FR-033, CA-BR-003)
```gherkin
Cho trước QUANLY vai trò Quản trị, không có dòng cấp quyền nào cho QUANLY
Khi QUANLY sửa giá "Cà phê sữa" từ 25.000đ thành 28.000đ
Thì giá "Cà phê sữa" là 28.000đ
  Và không hiện "Bạn không có quyền làm việc này."
```

### CA-AC-104 — Chịu trách nhiệm cùng không mượn quyền người kia (CA-FR-033, CA-BR-006)
```gherkin
Cho trước AN01 đang đăng nhập, không có việc 2; BINH01 có việc 2
  Và ca đang để An và Bình "chịu trách nhiệm cùng"
Khi An sửa giá "Cà phê sữa" thành 28.000đ
Thì giá "Cà phê sữa" vẫn là 25.000đ
  Và hiện "Bạn không có quyền làm việc này."
```

### CA-AC-105 — Không có việc 15 xem lịch sử thao tác: từ chối (CA-FR-033, CA-BR-003, CA-UC-004)
```gherkin
Cho trước AN01 vai trò Nhân viên, không có việc 15 "xem lịch sử thao tác"
Khi An tìm lịch sử thao tác của đơn D-0040 lúc 11:20:00
Thì không hiện thao tác nào của D-0040
  Và hiện "Bạn không có quyền làm việc này."
  Và lịch sử thao tác có dòng: AN01, 08/12/2026 11:20:00, thử xem lịch sử thao tác, bị từ chối
```

### CA-AC-106 — Không có việc 10 cấu hình lý do: từ chối (CA-FR-033, CA-BR-003, CA-UC-005)
```gherkin
Cho trước AN01 vai trò Nhân viên, không có việc 10 "cấu hình danh sách lý do"
Khi An thêm lý do "hết ly" vào loại "huỷ đơn hoặc huỷ món" lúc 11:25:00
Thì danh sách lý do giữ nguyên
  Và hiện "Bạn không có quyền làm việc này."
  Và lịch sử thao tác có dòng: AN01, 08/12/2026 11:25:00, thử cấu hình danh sách lý do, bị từ chối
```

### CA-AC-107 — Nhân viên có đủ 17 quyền cấp quyền: từ chối (CA-FR-034, CA-BR-007)
```gherkin
Cho trước AN01 vai trò Nhân viên, đang có đủ 17 quyền; BINH01 không có việc 8
Khi An cấp việc 8 cho Bình lúc 11:30:00
Thì Bình vẫn không có việc 8
  Và hiện "Chỉ Quản trị được cấp quyền."
  Và lịch sử thao tác có dòng: AN01, 08/12/2026 11:30:00, thử cấp quyền, bị từ chối
```

### CA-AC-108 — Nhân viên làm các việc riêng quản trị còn lại: từ chối (CA-FR-034, CA-BR-007)
```gherkin
Cho trước AN01 vai trò Nhân viên, đang có đủ 17 quyền
Khi An <việc riêng quản trị>
Thì việc đó không được thực hiện, dữ liệu giữ nguyên
  Và hiện "Chỉ Quản trị được cấp quyền."
  Và lịch sử thao tác có dòng của AN01 ghi lần thử bị từ chối

Ví dụ:
  | việc riêng quản trị |
  | tạo tài khoản "DUNG01" |
  | khoá tài khoản BINH01 |
  | đặt lại mật khẩu của BINH01 |
  | đổi vai trò của AN01 thành Quản trị |
  | xoá dữ liệu khách "Chị Hoa – 0900000001" (dữ liệu giả) |
  | khai tài khoản nhận chuyển khoản thứ hai |
  | sửa mẫu phiếu in hoá đơn |
```

### CA-AC-109 — Có việc 11 xem danh sách nhưng không đánh dấu "đã xem" (CA-FR-034, CA-BR-007)
```gherkin
Cho trước AN01 vai trò Nhân viên, có việc 11; danh sách dùng ngoài công thức ngày 08/12/2026 có 3 dòng chưa xem
Khi An đánh dấu "đã xem" cho 3 dòng đó
Thì 3 dòng vẫn ở trạng thái chưa xem
  Và hiện "Chỉ Quản trị được cấp quyền."
```

### CA-AC-110 — Quản trị sửa mẫu phiếu in được (CA-FR-034, CA-BR-007)
```gherkin
Cho trước QUANLY vai trò Quản trị; mẫu hoá đơn có dòng cuối "Cảm ơn quý khách"
Khi QUANLY sửa dòng cuối mẫu hoá đơn thành "Hẹn gặp lại ở HIÊN" và lưu
Thì mẫu hoá đơn có dòng cuối "Hẹn gặp lại ở HIÊN"
  Và không hiện "Chỉ Quản trị được cấp quyền."
```

### CA-AC-111 — Nhân viên tự đổi mật khẩu mình không bị chặn (CA-FR-034, CA-BR-009)
```gherkin
Cho trước AN01 vai trò Nhân viên, không có quyền nào, mật khẩu "an123456"
Khi An tự đổi mật khẩu của mình thành "an654321" (mật khẩu cũ đúng, nhập lại khớp)
Thì hiện "Đã đổi mật khẩu."
  Và không hiện "Chỉ Quản trị được cấp quyền."
```

### CA-AC-112 — Nhập hàng không có việc 14: thấy số lượng và tổng tiền, không thấy đơn giá (CA-FR-036, CA-BR-010, KHO-UC-001)
```gherkin
Cho trước AN01 có việc 8 và việc 9, không có việc 14
Khi An ghi phiếu nhập 2 túi cà phê (500 g mỗi túi), tổng tiền đã trả 360.000đ
Thì dòng nhập hiện số lượng 2 túi và tổng tiền 360.000đ
  Và màn không hiện đơn giá 180.000đ/túi, không hiện 360đ/g, không có cột hay dòng xem trước đơn giá theo đơn vị gốc
```

### CA-AC-113 — Đối soát không có việc 14: thấy chênh lượng, không thấy chênh tiền (CA-FR-036, CA-BR-010, KHO-UC-004)
```gherkin
Cho trước AN01 có việc 9, không có việc 14; cà phê hạt tồn sổ 515 g, đơn giá lô đang dùng 360đ/g
Khi An đối soát cà phê hạt với số đếm thực 500 g
Thì màn hiện chênh −15 g
  Và màn không hiện −5.400đ, không có cột "Chênh quy ra tiền"
```

### CA-AC-114 — Danh sách dùng ngoài công thức không có việc 14: chỉ lượng và số ly (CA-FR-036, CA-BR-010, KHO-UC-003)
```gherkin
Cho trước AN01 có việc 11, không có việc 14; ngày 08/12/2026 có 2 ly tặng "Cà phê sữa" và 1 ly làm lại
Khi An xem danh sách dùng ngoài công thức ngày 08/12/2026
Thì danh sách hiện lượng nguyên liệu và số ly (3 ly)
  Và không có cột, dòng tổng nào hiện tiền nguyên liệu
```

### CA-AC-115 — Nhân viên có việc 14 thấy tiền vốn ở mọi màn (CA-FR-036, CA-BR-010, CA-UC-006)
```gherkin
Cho trước BINH01 có việc 9 và việc 14; cà phê hạt tồn sổ 515 g, đơn giá lô đang dùng 360đ/g
Khi Bình đối soát cà phê hạt với số đếm thực 500 g
Thì màn hiện chênh −15 g
  Và cột "Chênh quy ra tiền" hiện −5.400đ
```

### CA-AC-116 — Quản trị thấy giá vốn và lãi gộp món (CA-FR-036, CA-BR-010, MENU-UC-003)
```gherkin
Cho trước QUANLY vai trò Quản trị; "Cà phê sữa" giá bán 25.000đ, giá vốn tính ra 9.000đ
Khi QUANLY xem giá vốn món "Cà phê sữa"
Thì màn hiện giá vốn 9.000đ và lãi gộp 16.000đ
```

### CA-AC-117 — Việc 14 bị thu hồi: thao tác sau không còn thấy tiền vốn (CA-FR-036, CA-BR-010, CA-BR-006)
```gherkin
Cho trước BINH01 có việc 14 tới khi QUANLY thu hồi và lưu lúc 10:00:00
  Và hôm nay có dòng hao hụt 30 ml sữa tươi
Khi Bình mở bảng "Đã ghi trong ca" ở màn Hao hụt, dùng thêm (KHO-SCR-002) lúc 10:01:00
Thì bảng hiện lượng 30 ml sữa tươi
  Và bảng không có cột "Giá trị"
```

### CA-AC-118 — Không có việc 14 vẫn thấy giá bán, tiền đơn, tiền mặt dự kiến (CA-FR-036, CA-BR-010)
```gherkin
Cho trước AN01 vai trò Nhân viên, không có việc 14; ca đang mở có tiền mặt dự kiến 1.200.000đ
Khi An ghi đơn 2 "Cà phê sữa" tại quán bàn 3
Thì màn Bán hàng hiện giá 25.000đ mỗi ly và tiền đơn 50.000đ
  Và màn Tổng quan quán (DON-SCR-006) vẫn hiện tiền mặt dự kiến cho An
```

## Bảng phủ — CA

| FR | Ưu tiên | AC đúng | AC sai / biên / ngoại lệ | Đủ? | Duyệt |
|---|---|---|---|---|---|
| CA-FR-001 | Must | CA-AC-001, CA-AC-002 | CA-AC-003 | ✅ | |
| CA-FR-002 | Must | CA-AC-004 | CA-AC-005 | ✅ | |
| CA-FR-003 | Must | CA-AC-006 | CA-AC-007, CA-AC-008, CA-AC-009, CA-AC-010 | ✅ | |
| CA-FR-004 | Must | CA-AC-011 | CA-AC-012 | ✅ | |
| CA-FR-005 | Must | CA-AC-013 | CA-AC-014 | ✅ | |
| CA-FR-006 | Must | CA-AC-015, CA-AC-016 | CA-AC-017, CA-AC-018, CA-AC-019, CA-AC-020 | ✅ | |
| CA-FR-007 | Must | CA-AC-021 | CA-AC-022, CA-AC-023, CA-AC-024 | ✅ | |
| CA-FR-008 | Must | CA-AC-025 | CA-AC-026 | ✅ | |
| CA-FR-009 | Must | CA-AC-027 | CA-AC-028, CA-AC-029, CA-AC-030, CA-AC-031, CA-AC-032 | ✅ | |
| CA-FR-010 | Must | CA-AC-033, CA-AC-034, CA-AC-035 | CA-AC-036, CA-AC-037 | ✅ | |
| CA-FR-014 | Must | CA-AC-038 | CA-AC-039, CA-AC-040, CA-AC-041, CA-AC-042 | ✅ | |
| CA-FR-015 | Must | CA-AC-043 | CA-AC-044, CA-AC-045, CA-AC-046, CA-AC-047 | ✅ | |
| CA-FR-016 | Must | CA-AC-048 | CA-AC-049 | ✅ | |
| CA-FR-017 | Must | CA-AC-050 | CA-AC-051, CA-AC-052 | ✅ | |
| CA-FR-018 | Must | CA-AC-053 | CA-AC-054, CA-AC-055 | ✅ | |
| CA-FR-019 | Must | CA-AC-056 | CA-AC-057, CA-AC-058 | ✅ | |
| CA-FR-020 | Must | CA-AC-059 | CA-AC-060 | ✅ | |
| CA-FR-021 | Must | CA-AC-061, CA-AC-062, CA-AC-063 | CA-AC-064 | ✅ | |
| CA-FR-022 | Must | CA-AC-065 | CA-AC-066, CA-AC-067 | ✅ | |
| CA-FR-023 | Must | CA-AC-068 | CA-AC-069, CA-AC-070 | ✅ | |
| CA-FR-024 | Must | CA-AC-071 | CA-AC-072, CA-AC-073 | ✅ | |
| CA-FR-025 | Must | CA-AC-074 | CA-AC-075 | ✅ | |
| CA-FR-026 | Must | CA-AC-076, CA-AC-077, CA-AC-078 | CA-AC-079 | ✅ | |
| CA-FR-027 | Must | CA-AC-080 | CA-AC-081, CA-AC-082, CA-AC-083 | ✅ | |
| CA-FR-028 | Must | CA-AC-084, CA-AC-085 | CA-AC-086 | ✅ | |
| CA-FR-029 | Must | CA-AC-087 | CA-AC-088 | ✅ | |
| CA-FR-030 | Must | CA-AC-089, CA-AC-092 | CA-AC-090, CA-AC-091, CA-AC-093 | ✅ | |
| CA-FR-031 | Must | CA-AC-094 | CA-AC-095, CA-AC-096, CA-AC-097 | ✅ | |
| CA-FR-032 | Must | CA-AC-098 | CA-AC-099, CA-AC-100 | ✅ | |
| CA-FR-033 | Must | CA-AC-101, CA-AC-105, CA-AC-106 | CA-AC-102, CA-AC-103, CA-AC-104 | ✅ | |
| CA-FR-034 | Must | CA-AC-107, CA-AC-108 | CA-AC-109, CA-AC-110, CA-AC-111 | ✅ | |
| CA-FR-036 | Must | CA-AC-112, CA-AC-113, CA-AC-114 | CA-AC-115, CA-AC-116, CA-AC-117, CA-AC-118 | ✅ | |

32/32 FR Must có AC đúng và AC sai / biên / ngoại lệ. Cách gắn nhãn: với FR mô tả việc từ chối (CA-FR-002 … 005, 010, 018, 028, 033, 034), "đúng" là kịch bản điều kiện từ chối xảy ra và hệ thống từ chối đúng; "sai" là kịch bản điều kiện không xảy ra nên hệ thống phải cho làm.

## Câu hỏi mở — CA

| # | Câu hỏi | Liên quan tới (AC / FR / BR) | Hỏi ai (SH) | Hạn | Trả lời | Duyệt |
|---|---|---|---|---|---|---|
| 1 | CA-FR-025 ghi "13 loại ở DOC-04 CA-BR-005", nhưng CA-BR-005 bản 0.10 liệt kê 15 loại (thêm "chênh số đếm khi chốt ca" theo CR-026 và "mở lại nhóm khách đã đánh dấu về" theo DOC-05 câu 37). CA-AC-075 đang dùng 15 loại. Đề xuất: sửa chữ CA-FR-025 thành 15 loại qua CR. | CA-AC-075, CA-FR-025, CA-BR-005 | BA, SH chủ quán | trước DEV-01 | | |
| 2 | Trong 15 phút bị khoá tạm, người dùng nhập đúng mật khẩu thì hiện chữ gì? DOC-19 chỉ có chữ cho lần sai thứ 5. Lần thử trong lúc khoá có kéo dài thời gian khoá không? Đề xuất: hiện "Tài khoản đang bị khoá tạm. Thử lại sau HH:MM." và không kéo dài. | CA-AC-009, CA-FR-003, CA-BR-008 | SH chủ quán | trước DEV-01 | | |
| 3 | Sau khi tự mở (hết 15 phút), quản trị mở khoá sớm, hoặc quản trị đặt lại mật khẩu, số lần sai liên tiếp có về 0 không? Đặt lại mật khẩu có tự gỡ khoá tạm không? Đề xuất: cả ba trường hợp đều về 0; đặt lại mật khẩu gỡ luôn khoá tạm. | CA-AC-010, CA-AC-059, CA-FR-003, CA-FR-019, CA-FR-020 | SH chủ quán | trước DEV-01 | | |
| 4 | Đăng nhập để trống mật khẩu, hoặc mở ca khi danh sách người chịu trách nhiệm trống: DOC-19 chưa có chữ thông báo. Đề xuất: nút xác nhận mờ, không hiện thông báo (giống ô lý do), và không tính là một lần sai mật khẩu. | CA-AC-003, CA-AC-020, CA-FR-001, CA-FR-006 | BA | trước DEV-01 | | |
| 5 | Ca đầu tiên sau khi cài (chưa có ca chốt trước) thì so tiền đầu ca với gì? Đề xuất: bỏ qua bước so, không hỏi lý do. | CA-FR-007, CA-UC-001 bước 5 | SH chủ quán | trước DEV-01 | | |
| 6 | CA-FR-007 ghi "bắt chọn lý do khi hai số khác nhau", nhưng loại "tiền đầu ca khác tiền đếm ca trước" không thuộc loại luôn bắt buộc ở CA-BR-005, nên quản trị tắt được. Khi đã tắt thì vẫn hiện cảnh báo và cho để trống lý do? Đề xuất: theo cài đặt của CA-BR-005; cảnh báo vẫn hiện. CA-AC-022, 023 giả định loại này đang bật. | CA-AC-022, CA-AC-023, CA-FR-007, CA-BR-005 | SH chủ quán | trước DEV-01 | | |
| 7 | Hộp Đổi mật khẩu (CA-SCR-006): mật khẩu mới sai độ dài hoặc nhập lại không khớp thì hiện chữ gì? DOC-19 chỉ có "Mật khẩu cũ không đúng.". Mật khẩu mới trùng mật khẩu cũ có được không? Đề xuất: hiện "Mật khẩu 6–50 ký tự và hai lần phải khớp."; cho trùng. | CA-AC-029, CA-AC-031, CA-FR-009 | BA, SH chủ quán | trước DEV-01 | | |
| 8 | Tên tài khoản trùng: DOC-19 chỉ có chữ chung "Tên 4–20 chữ không dấu hoặc số; …", không nói trùng; DOC-06 chỉ ghi "ô tô đỏ". Đề xuất thêm chữ "Tên tài khoản đã có." vào DOC-19 qua CR. | CA-AC-041, CA-FR-014 | BA | trước DEV-01 | | |
| 9 | Khoá một tài khoản đang đăng nhập hoặc đang là người chịu trách nhiệm của ca Đang mở thì sao? Đề xuất: người đó bị từ chối từ thao tác kế tiếp; ca vẫn mở để người khác chốt. | CA-FR-017, CA-BR-006 | SH chủ quán | trước DEV-01 | | |
| 10 | Nhân viên đã nghỉ (Đã khoá) quay lại làm: quản trị có mở lại tài khoản Đã khoá được không, và quyền cũ có tự trở lại không? FR chưa có việc này. Đề xuất: có thao tác mở lại; quyền không tự trở lại, quản trị cấp lại. | CA-AC-052, CA-AC-060, CA-FR-017, CA-FR-020 | SH chủ quán | trước DEV-01 | | |
| 11 | Đổi vai trò của Quản trị Hoạt động cuối cùng sang Nhân viên có bị chặn như khoá không? CA-FR-018 chỉ nói khoá. Đề xuất: chặn, cùng chữ "Phải còn ít nhất một Quản trị." | CA-FR-018, CA-BR-003 | SH chủ quán | trước DEV-01 | | |
| 12 | Lọc lịch sử theo khoảng ngày có gồm cả ngày đầu và ngày cuối (tới 23:59:59) không? CA-AC-070 giả định gồm. | CA-AC-070, CA-FR-023 | BA | trước DEV-01 | | |
| 13 | DOC-06 dùng một chữ "Chỉ Quản trị được cấp quyền." cho cả 6 việc riêng quản trị, nhưng chữ này chỉ hợp với việc cấp quyền. Đề xuất: giữ chữ đó cho cấp, thu hồi quyền; các việc còn lại dùng "Chỉ Quản trị làm được việc này." (sửa DOC-06, DOC-19 qua CR). CA-AC-108, 109 đang theo DOC-06. | CA-AC-108, CA-AC-109, CA-FR-034, CA-BR-007 | BA | trước DEV-01 | | |
| 14 | Kiểm trùng tên lý do có phân biệt chữ hoa thường và khoảng trắng đầu cuối không ("Khách quen " với "khách quen")? Tên chỉ có khoảng trắng có coi là trống? Đề xuất: không phân biệt hoa thường, bỏ khoảng trắng đầu cuối; chỉ khoảng trắng là trống. | CA-AC-082, CA-AC-083, CA-FR-027 | BA | trước DEV-01 | | |
| 15 | Lý do "Khác" là mục cố định luôn có (DOC-19: "thêm ô Khác") hay là một lý do trong danh sách, quản trị ngừng dùng được? Đề xuất: luôn có, không sửa, không ngừng được. | CA-AC-079, CA-AC-091, CA-FR-026, CA-FR-030 | SH chủ quán | trước DEV-01 | | |
| 16 | KHO-BR-019 (câu 46a) bắt lý do khi chênh số đếm khác 0, nhưng loại "chênh số đếm khi chốt ca" chưa thuộc loại luôn bắt buộc ở CA-BR-005 nên vẫn tắt được. Có thêm loại này vào danh sách luôn bắt buộc không? Đề xuất: thêm qua CR. | CA-AC-085, CA-FR-028, CA-BR-005, KHO-BR-019 | SH chủ quán | trước DEV-01 | | |
| 17 | Khi không ghi được nhật ký (NFR-A04) thì thao tác không lưu: hiện chữ gì cho người dùng? Đề xuất: "Chưa lưu được. Thử lại." | CA-AC-073, CA-FR-024 | BA | trước DEV-01 | | |
| 18 | Mã dòng kho có dạng gì? CA-AC-062 dùng mã giả "NK-0012". | CA-AC-062, CA-FR-021 | BA (DOC-06 KHO) | trước DEV-01 | | |
| 19 | Câu chữ cảnh báo bật việc 14 ở CA-SCR-003 đang là đề xuất (DOC-19). CA-AC-097 dùng nguyên chữ đó; chủ quán chốt chữ? | CA-AC-097, CA-FR-031, CA-BR-010 | SH chủ quán | trước DEV-01 | | |
| 20 | Mật khẩu có phân biệt chữ hoa, chữ thường không ("an123456" với "AN123456")? Đề xuất: có. | CA-FR-001, CA-FR-002, CA-BR-008 | SH chủ quán | trước DEV-01 | | |
