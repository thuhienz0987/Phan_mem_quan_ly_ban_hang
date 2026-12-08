# DOC-07 — Tiêu chí chấp nhận: phần mềm quản lý bán hàng quán HIÊN

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.3 | 2026-12-08 | Draft | BA-07 | mvp |

> Ghi chú phiên bản: chủ quán duyệt toàn bộ DOC-07 trong chat 2026-12-08 (651 AC, 5 ý chính, 118 câu hỏi mở đều `ok`). Giữ số bản 0.1; chưa đặt baseline 1.0.
> Ghi chú (2026-12-08, sau duyệt): chủ quán quyết sửa trong chat 2026-12-08 ("quyết sửa doc 6 và 19") để DOC-06 và DOC-19 (bản lúc đó) khớp DOC-07; chỉ cập nhật dòng "Dựa trên", không đổi AC. Ghi chú "DOC-06 mục 3 ghi chữ khác" trong một số kịch bản là lịch sử trước bản sửa đó (`bang-chung/BA-06/18-sua-doc06-doc19.md`).
> Bản 0.3 (2026-12-08, chủ quán quyết trong chat 2026-12-08 qua hộp hỏi): câu 18 mục 7 trả lời "Bỏ trường hợp (chủ quán quyết 2026-12-08)" (MENU-FR-001 bỏ "Món không còn" ở DOC-06 0.10); không đổi AC. Cập nhật dòng "Dựa trên" (DOC-06 0.10, DOC-05 0.12, DOC-19 0.14). TT-AC-081 đã khớp DOC-05 0.12. Mục `ok` giữ `ok`. Bằng chứng `bang-chung/BA-06/19-quyet-2-diem.md`.
> Bản 0.2 (2026-12-08, chủ quán nói trong chat 2026-12-08: "Sửa DOC-07"): chữ từ chối theo DOC-06 0.9 mục 3.3 và DOC-19 0.13 mục 5. Chỉ cấp, thu hồi quyền giữ "Chỉ Quản trị được cấp quyền." (CA-AC-107); các việc riêng quản trị đổi sang "Chỉ Quản trị làm được việc này." ở CA-AC-108, CA-AC-109 (đánh dấu "đã xem"), CA-AC-110, CA-AC-111 (chữ không được hiện) và DON-AC-140 (DON-FR-054). Các AC này giữ `ok` (chữ chỉ khớp tài liệu đã duyệt). Xoá các dòng ghi chú "DOC-06 mục 3 ghi chữ khác" đã khớp (câu 1, 2, 4, 5, 6). Chứng cứ: `bang-chung/BA-07/09-sua-doc07.md`.

> Nguyên tắc: `quy-tac/BA/DOC-07-acceptance-criteria.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.

## Duyệt ý chính

> `ok` ở một ý chính bao luôn mọi mục con và dòng ID trong phạm vi đó. `ok` giữ qua mọi phiên bản; chỉ đổi thành `hỏi lại` khi thay đổi sau ảnh hưởng tới phạm vi đó.

| #   | Ý chính                                                                                                    | Phạm vi (mục / ID) | Duyệt |
| --- | ---------------------------------------------------------------------------------------------------------- | ------------------ | ----- |
| 1   | Danh mục và kịch bản chấp nhận chức năng: 623 AC, mỗi FR Must (174) có AC đúng và AC sai / biên / ngoại lệ | Mục 2, 3           | ok    |
| 2   | Tiêu chí phi chức năng: 28 AC-NFR cho 16 NFR của DOC-06 mục 5                                              | Mục 4              | ok    |
| 3   | Bảng phủ FR → AC                                                                                           | Mục 5              | ok    |
| 4   | Định nghĩa hoàn thành (DoD)                                                                                | Mục 6              | ok    |
| 5   | Câu hỏi mở cần chủ quán trả lời (118 câu)                                                                  | Mục 7              | ok    |

## 1. Mục đích & phạm vi

- Module / đợt phát hành: MENU, DON, TT, CA, KHO — FR mức Must của đợt 1 và đợt 2 theo DOC-06; NFR mục 5 DOC-06.
- Dựa trên: DOC-06 phiên bản 0.10, DOC-04 phiên bản 0.10, DOC-05 phiên bản 0.12, DOC-19 phiên bản 0.14.
- Mỗi FR Must có ít nhất một AC loại đúng và một AC loại sai / biên / ngoại lệ. Dữ liệu trong kịch bản là dữ liệu giả.

## 2. Danh mục tiêu chí chấp nhận

| ID          | Tên kịch bản                                                                         | Loại (đúng / sai / biên / ngoại lệ) | Ưu tiên (MoSCoW) | Trace (FR, BR, UC)                                   | Duyệt |
| ----------- | ------------------------------------------------------------------------------------ | ----------------------------------- | ---------------- | ---------------------------------------------------- | ----- |
| MENU-AC-001 | Hiện đủ thông tin hiện tại của món Cà phê sữa                                        | đúng                                | Must             | MENU-FR-001, MENU-BR-001, MENU-UC-001                | ok    |
| MENU-AC-002 | Món chỉ bán tại quán hiện giá mang đi để trống                                       | biên                                | Must             | MENU-FR-001, MENU-BR-001, MENU-UC-001                | ok    |
| MENU-AC-003 | Món Tạm ngừng, chưa có ảnh hiện đúng trạng thái                                      | biên                                | Must             | MENU-FR-001, MENU-UC-001                             | ok    |
| MENU-AC-004 | Nhận món mới có tên, nhóm, hai giá hợp lệ                                            | đúng                                | Must             | MENU-FR-002, MENU-BR-001, MENU-UC-001                | ok    |
| MENU-AC-005 | Từ chối tên trùng món đang bán                                                       | sai                                 | Must             | MENU-FR-002, MENU-BR-001, MENU-UC-001                | ok    |
| MENU-AC-006 | Từ chối giá âm                                                                       | sai                                 | Must             | MENU-FR-002, MENU-BR-001, MENU-UC-001                | ok    |
| MENU-AC-007 | Từ chối giá không phải số nguyên                                                     | sai                                 | Must             | MENU-FR-002, MENU-BR-001, MENU-UC-001                | ok    |
| MENU-AC-008 | Từ chối khi cả hai giá đều để trống                                                  | sai                                 | Must             | MENU-FR-002, MENU-BR-001, MENU-UC-001                | ok    |
| MENU-AC-009 | Nhận giá 0đ và chỉ một hình thức có giá                                              | biên                                | Must             | MENU-FR-002, MENU-BR-001, MENU-UC-001                | ok    |
| MENU-AC-010 | Lưu món mới ở trạng thái Đang bán                                                    | đúng                                | Must             | MENU-FR-003, MENU-BR-001, MENU-UC-001                | ok    |
| MENU-AC-011 | Dòng món thêm trước giờ đổi giá giữ giá cũ                                           | biên                                | Must             | MENU-FR-003, MENU-BR-001, MENU-UC-001                | ok    |
| MENU-AC-012 | Dòng món thêm sau giờ đổi giá lấy giá mới                                            | biên                                | Must             | MENU-FR-003, MENU-BR-001, MENU-UC-001                | ok    |
| MENU-AC-013 | Mất điện giữa lúc lưu món không lưu phần nào                                         | ngoại lệ                            | Must             | MENU-FR-003, MENU-UC-001                             | ok    |
| MENU-AC-014 | Đổi cả hai giá ghi hai dòng nhật ký                                                  | đúng                                | Must             | MENU-FR-004, CA-BR-001, MENU-UC-001                  | ok    |
| MENU-AC-015 | Chỉ đổi giá mang đi ghi đúng một dòng nhật ký                                        | biên                                | Must             | MENU-FR-004, CA-BR-001, MENU-UC-001                  | ok    |
| MENU-AC-016 | Lưu món không đổi giá thì không ghi dòng đổi giá                                     | biên                                | Must             | MENU-FR-004, CA-BR-001, MENU-UC-001                  | ok    |
| MENU-AC-017 | Đơn tại quán thêm được món chỉ có giá tại quán                                       | đúng                                | Must             | MENU-FR-005, MENU-BR-001, MENU-UC-001                | ok    |
| MENU-AC-018 | Đơn mang đi không thêm được món chỉ có giá tại quán                                  | sai                                 | Must             | MENU-FR-005, MENU-BR-001, MENU-UC-001                | ok    |
| MENU-AC-019 | Quản trị tạm ngừng món, món không còn để chọn khi ghi đơn                            | đúng                                | Must             | MENU-FR-006, CA-BR-003, MENU-UC-001                  | ok    |
| MENU-AC-020 | Nhân viên được cấp việc 1 tạm ngừng được món                                         | biên                                | Must             | MENU-FR-006, CA-BR-003, MENU-UC-001                  | ok    |
| MENU-AC-021 | Nhân viên không có quyền bị từ chối tạm ngừng                                        | sai                                 | Must             | MENU-FR-006, CA-BR-003, MENU-UC-001                  | ok    |
| MENU-AC-022 | Hiện công thức đang dùng theo từng hình thức bán                                     | đúng                                | Must             | MENU-FR-008, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-023 | Món chưa có công thức hiện bảng trống để khai báo                                    | ngoại lệ                            | Must             | MENU-FR-008, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-024 | Chỉ hiện phiên bản công thức đang dùng, không hiện bản cũ                            | biên                                | Must             | MENU-FR-008, MENU-BR-003, MENU-UC-002                | ok    |
| MENU-AC-025 | Nhận công thức đủ dòng, đủ bước cho cả hai hình thức                                 | đúng                                | Must             | MENU-FR-009, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-026 | Từ chối lượng bằng 0                                                                 | biên                                | Must             | MENU-FR-009, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-027 | Từ chối lượng âm                                                                     | sai                                 | Must             | MENU-FR-009, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-028 | Nhận lượng thập phân nhỏ và số trái lẻ                                               | biên                                | Must             | MENU-FR-009, MENU-BR-002, KHO-BR-005, MENU-UC-002    | ok    |
| MENU-AC-029 | Từ chối khi thiếu dòng nguyên liệu cho hình thức mang đi có giá                      | sai                                 | Must             | MENU-FR-009, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-030 | Hình thức không có giá không bắt buộc có dòng nguyên liệu                            | biên                                | Must             | MENU-FR-009, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-031 | Từ chối công thức thiếu bước làm                                                     | sai                                 | Must             | MENU-FR-009, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-032 | Từ chối nguyên liệu không có trong danh mục                                          | sai                                 | Must             | MENU-FR-009, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-033 | Lưu công thức tạo phiên bản mới, ghi người, giờ                                      | đúng                                | Must             | MENU-FR-010, MENU-BR-003, MENU-UC-002                | ok    |
| MENU-AC-034 | Đơn bán trước giờ lưu giữ phiên bản cũ khi pha                                       | biên                                | Must             | MENU-FR-010, MENU-BR-003, MENU-UC-002                | ok    |
| MENU-AC-035 | Đơn bán sau giờ lưu dùng phiên bản mới                                               | đúng                                | Must             | MENU-FR-010, MENU-BR-003, MENU-UC-002                | ok    |
| MENU-AC-036 | Chỉ đổi giá cộng thêm của tuỳ chọn cũng tạo phiên bản mới                            | biên                                | Must             | MENU-FR-010, MENU-BR-006, MENU-UC-002                | ok    |
| MENU-AC-037 | Mất điện giữa lúc lưu công thức giữ phiên bản cũ                                     | ngoại lệ                            | Must             | MENU-FR-010, MENU-UC-002                             | ok    |
| MENU-AC-038 | Sau khi lưu công thức hiện danh sách món đang bán thiếu công thức                    | đúng                                | Must             | MENU-FR-011, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-039 | Món chỉ thiếu công thức cho một hình thức có giá vẫn vào danh sách                   | biên                                | Must             | MENU-FR-011, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-040 | Món Tạm ngừng không vào danh sách thiếu công thức                                    | biên                                | Must             | MENU-FR-011, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-041 | Không còn món thiếu công thức thì không hiện cảnh báo                                | biên                                | Must             | MENU-FR-011, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-042 | Khai báo nguyên liệu mới có dấu topping                                              | đúng                                | Must             | MENU-FR-012, KHO-BR-003, DON-BR-008, MENU-UC-002     | ok    |
| MENU-AC-043 | Nhân viên không có việc 6 bị từ chối khai báo nguyên liệu                            | sai                                 | Must             | MENU-FR-012, KHO-BR-003, MENU-UC-002                 | ok    |
| MENU-AC-044 | Từ chối tên nguyên liệu trùng                                                        | sai                                 | Must             | MENU-FR-012, KHO-BR-003, MENU-UC-002                 | ok    |
| MENU-AC-045 | Từ chối nguyên liệu chưa chọn đơn vị gốc                                             | sai                                 | Must             | MENU-FR-012, KHO-BR-003, MENU-UC-002                 | ok    |
| MENU-AC-046 | Không đổi được đơn vị gốc của nguyên liệu đã có dòng kho                             | ngoại lệ                            | Must             | MENU-FR-012, KHO-BR-003, MENU-UC-002                 | ok    |
| MENU-AC-047 | Đổi được đơn vị gốc của nguyên liệu chưa có dòng kho                                 | biên                                | Must             | MENU-FR-012, KHO-BR-003, MENU-UC-002                 | ok    |
| MENU-AC-048 | Món "không cần công thức" gắn mặt hàng kho, rời danh sách thiếu                      | đúng                                | Must             | MENU-FR-013, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-049 | Bỏ dấu "không cần công thức" thì món trở lại danh sách thiếu                         | biên                                | Must             | MENU-FR-013, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-050 | Đánh dấu "không cần công thức" mà chưa chọn mặt hàng kho                             | ngoại lệ                            | Must             | MENU-FR-013, MENU-BR-002, MENU-UC-002                | ok    |
| MENU-AC-051 | Khai báo nhóm chọn một có lựa chọn mặc định                                          | đúng                                | Must             | MENU-FR-014, MENU-BR-006, MENU-UC-002                | ok    |
| MENU-AC-052 | Khai báo nhóm chọn nhiều có giá cộng thêm                                            | đúng                                | Must             | MENU-FR-014, MENU-BR-006, MENU-UC-002                | ok    |
| MENU-AC-053 | Nhận lượng một chữ số thập phân và giá cộng thêm 0đ                                  | biên                                | Must             | MENU-FR-014, MENU-BR-006, MENU-UC-002                | ok    |
| MENU-AC-054 | Từ chối lượng có hai chữ số thập phân                                                | sai                                 | Must             | MENU-FR-014, MENU-BR-006, MENU-UC-002                | ok    |
| MENU-AC-055 | Từ chối giá cộng thêm âm                                                             | sai                                 | Must             | MENU-FR-014, MENU-BR-006, MENU-UC-002                | ok    |
| MENU-AC-056 | Từ chối giá cộng thêm không phải số nguyên                                           | sai                                 | Must             | MENU-FR-014, MENU-BR-006, MENU-UC-002                | ok    |
| MENU-AC-057 | Quản trị báo hết nguyên liệu, ghi người, giờ                                         | đúng                                | Must             | MENU-FR-015, MENU-BR-007, MENU-UC-005                | ok    |
| MENU-AC-058 | Nhân viên chưa được cấp quyền nào vẫn báo hết món được                               | biên                                | Must             | MENU-FR-015, MENU-BR-007, MENU-UC-005                | ok    |
| MENU-AC-059 | Chặn thêm món đang báo hết vào đơn                                                   | đúng                                | Must             | MENU-FR-016, MENU-BR-007, MENU-UC-005, DON-UC-001    | ok    |
| MENU-AC-060 | Dòng món đã có trong đơn đang ghi trước lúc báo hết giữ nguyên                       | ngoại lệ                            | Must             | MENU-FR-016, MENU-BR-007, MENU-UC-005                | ok    |
| MENU-AC-061 | Đơn đã thu chờ pha trước lúc báo hết vẫn ở hàng chờ pha                              | ngoại lệ                            | Must             | MENU-FR-016, MENU-BR-007, MENU-UC-005                | ok    |
| MENU-AC-062 | Cảnh báo thiếu nguyên liệu, vẫn cho thêm món                                         | đúng                                | Must             | MENU-FR-017, MENU-BR-007, DON-BR-008, DON-UC-001     | ok    |
| MENU-AC-063 | Món không dùng nguyên liệu đang hết không bị cảnh báo                                | biên                                | Must             | MENU-FR-017, MENU-BR-007, DON-UC-001                 | ok    |
| MENU-AC-064 | Quản trị mở bán lại món, món thêm được vào đơn                                       | đúng                                | Must             | MENU-FR-018, MENU-BR-007, MENU-UC-005                | ok    |
| MENU-AC-065 | Nhân viên được cấp việc 4 mở bán lại nguyên liệu                                     | đúng                                | Must             | MENU-FR-018, MENU-BR-007, CA-BR-003, MENU-UC-005     | ok    |
| MENU-AC-066 | Nhân viên không có quyền mở bán lại bị từ chối                                       | sai                                 | Must             | MENU-FR-018, MENU-BR-007, CA-BR-003, MENU-UC-005     | ok    |
| DON-AC-001  | Đơn tại quán chọn một bàn trống thì sang được bước thu tiền                          | đúng                                | Must             | DON-FR-001, DON-UC-001#1, DON-BR-010                 | ok    |
| DON-AC-002  | Nhóm đông ghép bàn 7 và 8                                                            | đúng                                | Must             | DON-FR-001, DON-UC-001#1, DON-BR-010                 | ok    |
| DON-AC-003  | Đơn tại quán chưa chọn bàn thì không sang bước thu tiền                              | sai                                 | Must             | DON-FR-001, DON-UC-001#1                             | ok    |
| DON-AC-004  | Bàn có hai nhóm đang ngồi mà chưa chọn nhóm thì không sang bước thu tiền             | ngoại lệ                            | Must             | DON-FR-001, DON-UC-001#AF-10, DON-BR-010             | ok    |
| DON-AC-005  | Đơn mang đi không cần chọn bàn                                                       | biên                                | Must             | DON-FR-001, DON-BR-010                               | ok    |
| DON-AC-006  | Ghi dòng món có số lượng, lựa chọn gia giảm và ghi chú                               | đúng                                | Must             | DON-FR-002, DON-UC-001#2, MENU-BR-006                | ok    |
| DON-AC-007  | Không chọn tuỳ chọn thì dùng lựa chọn mặc định, số lượng 1                           | biên                                | Must             | DON-FR-002, MENU-BR-006                              | ok    |
| DON-AC-008  | Số lượng 0 bị từ chối                                                                | sai                                 | Must             | DON-FR-002, DON-UC-001#2                             | ok    |
| DON-AC-009  | Số lượng không nguyên (1,5) bị từ chối                                               | sai                                 | Must             | DON-FR-002, DON-UC-001#2                             | ok    |
| DON-AC-010  | Tính thành tiền dòng và số phải trả theo giá tại quán và giá topping                 | đúng                                | Must             | DON-FR-003, DON-UC-001#3, MENU-BR-001, MENU-BR-006   | ok    |
| DON-AC-011  | Cùng món nhưng mang đi thì tính theo giá mang đi                                     | đúng                                | Must             | DON-FR-003, MENU-BR-001                              | ok    |
| DON-AC-012  | Giá đổi giữa lúc ghi đơn: mỗi dòng giữ giá tại giờ thêm                              | biên                                | Must             | DON-FR-003, MENU-BR-001                              | ok    |
| DON-AC-013  | Tiền thối = tiền khách đưa − số phải trả                                             | đúng                                | Must             | DON-FR-004, DON-UC-001#6, TT-BR-001                  | ok    |
| DON-AC-014  | Khách đưa đúng số phải trả thì tiền thối 0đ                                          | biên                                | Must             | DON-FR-004, TT-BR-001                                | ok    |
| DON-AC-015  | Tiền thối tính trên phần còn phải trả sau phần chuyển khoản đã nhận                  | biên                                | Must             | DON-FR-004, TT-BR-001, TT-BR-003                     | ok    |
| DON-AC-016  | Tiền mặt đưa đủ thì cho xác nhận thu                                                 | đúng                                | Must             | DON-FR-005, DON-UC-001#6, TT-BR-001                  | ok    |
| DON-AC-017  | Tiền mặt đưa thiếu, không có phần chuyển khoản thì chặn xác nhận                     | sai                                 | Must             | DON-FR-005, DON-UC-001#EF-2, TT-BR-001               | ok    |
| DON-AC-018  | Đưa thiếu 1.000đ cũng bị chặn                                                        | biên                                | Must             | DON-FR-005, DON-UC-001#EF-2, TT-BR-001               | ok    |
| DON-AC-019  | Trả kết hợp: tiền mặt nhỏ hơn số phải trả không bị chặn                              | ngoại lệ                            | Must             | DON-FR-005, DON-UC-001#AF-8, TT-BR-001               | ok    |
| DON-AC-020  | Mã đơn kế tiếp tăng số thứ tự trong ngày trên máy                                    | đúng                                | Must             | DON-FR-006, DON-UC-001#8, DON-BR-003                 | ok    |
| DON-AC-021  | Sang ngày mới số thứ tự đặt lại 001                                                  | biên                                | Must             | DON-FR-006, DON-BR-003                               | ok    |
| DON-AC-022  | Mã của đơn đã huỷ không dùng lại                                                     | ngoại lệ                            | Must             | DON-FR-006, DON-BR-003                               | ok    |
| DON-AC-023  | Mã cấp lúc ghi lần đầu, không đổi khi đơn được thu sau đó                            | biên                                | Must             | DON-FR-006, DON-UC-001#AF-1, DON-BR-003              | ok    |
| DON-AC-024  | Thu đủ thì lưu đơn Đã thu – Chờ pha với đủ thông tin                                 | đúng                                | Must             | DON-FR-007, DON-UC-001#8, DON-BR-002, CA-BR-001      | ok    |
| DON-AC-025  | Mất điện giữa lúc lưu thì không có nửa đơn                                           | sai                                 | Must             | DON-FR-007, DON-UC-001#8                             | ok    |
| DON-AC-026  | Không có ca Đang mở thì không ghi được đơn                                           | sai                                 | Must             | DON-FR-007, DON-UC-001#EF-1, CA-BR-004               | ok    |
| DON-AC-027  | Đơn vừa thu đủ thì các món vào hàng chờ pha                                          | đúng                                | Must             | DON-FR-008, DON-UC-001#9, DON-BR-002                 | ok    |
| DON-AC-028  | Quay lại từ hộp thu tiền thì không món nào vào hàng chờ                              | sai                                 | Must             | DON-FR-008, DON-BR-002                               | ok    |
| DON-AC-029  | Chọn chuyển khoản thì hiện VietQR có số tiền và mã đơn                               | đúng                                | Must             | DON-FR-009, DON-UC-001#AF-1, TT-BR-002               | ok    |
| DON-AC-030  | Trả kết hợp: VietQR chỉ có phần còn phải trả                                         | biên                                | Must             | DON-FR-009, DON-UC-001#AF-8, TT-BR-002               | ok    |
| DON-AC-031  | Chưa khai tài khoản nhận thì không hiện VietQR                                       | sai                                 | Must             | DON-FR-009, TT-BR-002                                | ok    |
| DON-AC-032  | Đơn chờ chuyển khoản ở Chờ thanh toán, ngoài hàng chờ pha                            | đúng                                | Must             | DON-FR-010, DON-UC-001#AF-1, DON-BR-002              | ok    |
| DON-AC-033  | Đơn Chờ thanh toán đổi sang tiền mặt                                                 | ngoại lệ                            | Must             | DON-FR-010, DON-UC-001#EF-3                          | ok    |
| DON-AC-034  | Đơn Chờ thanh toán bị huỷ                                                            | ngoại lệ                            | Must             | DON-FR-010, DON-UC-001#EF-3                          | ok    |
| DON-AC-035  | Xác nhận tiền về thì ghi khoản chuyển khoản đủ thông tin                             | đúng                                | Must             | DON-FR-011, DON-UC-001#AF-1, TT-BR-002               | ok    |
| DON-AC-036  | Chưa chọn tài khoản nhận thì không ghi khoản chuyển khoản                            | sai                                 | Must             | DON-FR-011, TT-BR-002                                | ok    |
| DON-AC-037  | Chuyển dư thì ghi khoản trả lại tiền mặt, tính là chi của ca                         | đúng                                | Must             | DON-FR-012, DON-UC-001#AF-1, TT-BR-002, TT-BR-004    | ok    |
| DON-AC-038  | Chuyển đúng số thì không có khoản trả lại                                            | biên                                | Must             | DON-FR-012, TT-BR-002                                | ok    |
| DON-AC-039  | Chuyển thiếu thì đơn chưa đã trả và báo số còn thiếu                                 | đúng                                | Must             | DON-FR-013, DON-UC-001#AF-1, TT-BR-003               | ok    |
| DON-AC-040  | Thu thêm phần thiếu bằng tiền mặt thì đơn đã trả                                     | đúng                                | Must             | DON-FR-013, TT-BR-002, TT-BR-003                     | ok    |
| DON-AC-041  | Thu thêm phần thiếu bằng chuyển khoản                                                | ngoại lệ                            | Must             | DON-FR-013, TT-BR-002                                | ok    |
| DON-AC-042  | Trả kết hợp đủ tổng thì đơn đã trả                                                   | đúng                                | Must             | DON-FR-014, DON-UC-001#AF-8, TT-BR-001, TT-BR-003    | ok    |
| DON-AC-043  | Trả kết hợp chưa đủ tổng thì đơn chưa đã trả                                         | sai                                 | Must             | DON-FR-014, TT-BR-003                                | ok    |
| DON-AC-044  | Mất internet vẫn ghi đơn, cấp mã, thu tiền, vào hàng chờ                             | đúng                                | Must             | DON-FR-015, DON-UC-001#AF-2, DON-BR-003              | ok    |
| DON-AC-045  | Mất internet vẫn xác nhận tay chuyển khoản                                           | ngoại lệ                            | Must             | DON-FR-015, DON-UC-001#AF-2                          | ok    |
| DON-AC-046  | Có internet lại thì đồng bộ mọi bản ghi chờ                                          | đúng                                | Must             | DON-FR-016, DON-UC-001#AF-2, DON-BR-003              | ok    |
| DON-AC-047  | Gửi lỗi một bản ghi thì giữ chờ đồng bộ, thử lại sau                                 | ngoại lệ                            | Must             | DON-FR-016, DON-UC-001#AF-2                          | ok    |
| DON-AC-048  | Gửi lại bản ghi đã tới nơi thì không nhân đôi                                        | biên                                | Must             | DON-FR-016, DON-BR-003                               | ok    |
| DON-AC-049  | Đánh dấu trả sau có lý do thì đơn Chưa thu – Chờ pha, món vào hàng chờ               | đúng                                | Must             | DON-FR-017, DON-UC-001#AF-4, DON-BR-002, CA-BR-005   | ok    |
| DON-AC-050  | Trả sau chưa chọn lý do khi bắt buộc đang bật                                        | sai                                 | Must             | DON-FR-017, CA-BR-005                                | ok    |
| DON-AC-051  | Quản trị đã tắt bắt buộc lý do trả sau thì được để trống                             | ngoại lệ                            | Must             | DON-FR-017, CA-BR-005                                | ok    |
| DON-AC-052  | Mở đơn từ danh sách chờ thu để thu tiếp từ bước chọn cách trả                        | đúng                                | Must             | DON-FR-018, DON-UC-001#AF-4, DON-BR-002              | ok    |
| DON-AC-053  | Thu xong đơn trả sau thì đơn rời danh sách chờ thu                                   | đúng                                | Must             | DON-FR-018, DON-BR-002, TT-BR-003                    | ok    |
| DON-AC-054  | Danh sách chờ thu không có đơn đã thu và đơn đã huỷ                                  | biên                                | Must             | DON-FR-018, DON-BR-002                               | ok    |
| DON-AC-055  | Dòng tặng ghi giá niêm yết gồm topping, giảm bằng giá đó, 0đ                         | đúng                                | Must             | DON-FR-019, DON-UC-001#AF-6, DON-BR-006              | ok    |
| DON-AC-056  | Dòng tặng chưa chọn loại tặng                                                        | sai                                 | Must             | DON-FR-019, DON-BR-006, CA-BR-005                    | ok    |
| DON-AC-057  | Tặng khi khách chưa có bill: bill mới 0đ đã trả ngay                                 | đúng                                | Must             | DON-FR-020, DON-UC-001#AF-6, DON-BR-006, TT-BR-003   | ok    |
| DON-AC-058  | Bill mới có dòng tặng và một dòng thường thì phải qua bước thu                       | biên                                | Must             | DON-FR-020, TT-BR-003                                | ok    |
| DON-AC-059  | Thêm dòng tặng vào bill đã thu: trạng thái và số phải trả không đổi                  | đúng                                | Must             | DON-FR-021, DON-UC-001#AF-6, DON-BR-002, DON-BR-006  | ok    |
| DON-AC-060  | Thêm dòng tặng vào bill đã thu mà chưa chọn loại tặng                                | sai                                 | Must             | DON-FR-021, DON-BR-006                               | ok    |
| DON-AC-061  | Chọn món có nguyên liệu đã báo hết thì cảnh báo hỏi khách                            | đúng                                | Must             | DON-FR-022, DON-UC-001#AF-7, DON-BR-008              | ok    |
| DON-AC-062  | Khách đồng ý bỏ nguyên liệu: ghi trên dòng, giá giữ nguyên                           | đúng                                | Must             | DON-FR-022, DON-UC-001#AF-7, DON-BR-008              | ok    |
| DON-AC-063  | Ghi bỏ nguyên liệu mà chưa chọn lý do                                                | sai                                 | Must             | DON-FR-022, DON-BR-008, CA-BR-005                    | ok    |
| DON-AC-064  | Khách không đồng ý thì không bán món đó                                              | ngoại lệ                            | Must             | DON-FR-022, DON-UC-001#AF-7, DON-BR-008              | ok    |
| DON-AC-065  | Phát hiện thiếu lúc pha: ghi trên dòng món ở hàng chờ                                | ngoại lệ                            | Must             | DON-FR-022, DON-UC-002#AF-4, DON-BR-008              | ok    |
| DON-AC-066  | Nhân viên tự chọn topping thay và lượng thay                                         | đúng                                | Must             | DON-FR-023, DON-UC-001#AF-7, DON-BR-008              | ok    |
| DON-AC-067  | Nguyên liệu không có dấu topping thì không cho thay                                  | sai                                 | Must             | DON-FR-023, DON-BR-008                               | ok    |
| DON-AC-068  | Hệ thống không tự gợi ý nguyên liệu thay                                             | ngoại lệ                            | Must             | DON-FR-023, DON-BR-008                               | ok    |
| DON-AC-069  | Huỷ đơn chưa thu có lý do                                                            | đúng                                | Must             | DON-FR-024, DON-UC-001#EF-4, DON-BR-003              | ok    |
| DON-AC-070  | Huỷ đơn chưa chọn lý do                                                              | sai                                 | Must             | DON-FR-024, DON-BR-003, CA-BR-005                    | ok    |
| DON-AC-071  | Đơn đã huỷ vẫn tra cứu được, không bị xoá                                            | biên                                | Must             | DON-FR-024, DON-BR-003                               | ok    |
| DON-AC-072  | Huỷ một món đã thu thì hoàn tiền mặt đúng thành tiền dòng                            | đúng                                | Must             | DON-FR-025, DON-UC-002#AF-3, DON-BR-003, TT-BR-004   | ok    |
| DON-AC-073  | Huỷ cả đơn đã trả thì hoàn toàn bộ số đã thu                                         | ngoại lệ                            | Must             | DON-FR-025, DON-BR-003                               | ok    |
| DON-AC-074  | Tiền mặt trong quỹ không đủ để hoàn                                                  | sai                                 | Must             | DON-FR-025, TT-BR-004                                | ok    |
| DON-AC-075  | Tiền mặt trong quỹ vừa bằng số hoàn                                                  | biên                                | Must             | DON-FR-025, TT-BR-004                                | ok    |
| DON-AC-076  | Huỷ món của đơn trả sau chưa thu thì không có khoản hoàn                             | biên                                | Must             | DON-FR-025, DON-BR-002                               | ok    |
| DON-AC-077  | Món có pha chế chưa có công thức cho hình thức đã chọn bị chặn                       | sai                                 | Must             | DON-FR-026, DON-UC-001#EF-5, MENU-BR-002             | ok    |
| DON-AC-078  | Món có công thức cho hình thức đã chọn thì thêm được                                 | đúng                                | Must             | DON-FR-026, MENU-BR-002                              | ok    |
| DON-AC-079  | Món không pha chế (nước suối) thêm được                                              | ngoại lệ                            | Must             | DON-FR-026, MENU-BR-002                              | ok    |
| DON-AC-080  | Hàng chờ theo giờ vào, có bàn hoặc mang đi, ghi chú, số phút chờ                     | đúng                                | Must             | DON-FR-027, DON-UC-002#1                             | ok    |
| DON-AC-081  | Món vừa vào hàng chờ hiện 0 phút, nằm cuối                                           | biên                                | Must             | DON-FR-027, DON-UC-002#1                             | ok    |
| DON-AC-082  | Món của đơn Chờ thanh toán không cho pha                                             | sai                                 | Must             | DON-FR-028, DON-UC-002#EF-1, DON-BR-002              | ok    |
| DON-AC-083  | Món của đơn Đã thu – Chờ pha được pha                                                | đúng                                | Must             | DON-FR-028, DON-UC-002#3, DON-BR-002                 | ok    |
| DON-AC-084  | Món của đơn trả sau được pha                                                         | ngoại lệ                            | Must             | DON-FR-028, DON-BR-002                               | ok    |
| DON-AC-085  | Ly làm lại được pha ngay                                                             | ngoại lệ                            | Must             | DON-FR-028, DON-BR-002, DON-BR-007                   | ok    |
| DON-AC-086  | Dòng tặng của bill 0đ được pha                                                       | ngoại lệ                            | Must             | DON-FR-028, DON-BR-002, DON-BR-006                   | ok    |
| DON-AC-087  | Công thức thực cộng lựa chọn gia giảm và topping                                     | đúng                                | Must             | DON-FR-029, DON-UC-002#4, MENU-BR-006, KHO-BR-006    | ok    |
| DON-AC-088  | Công thức đổi sau lúc bán: hiện phiên bản lúc bán                                    | biên                                | Must             | DON-FR-029, KHO-BR-006                               | ok    |
| DON-AC-089  | Lượng sau gia giảm nhỏ hơn 0 thì hiện 0                                              | ngoại lệ                            | Must             | DON-FR-029, MENU-BR-006                              | ok    |
| DON-AC-090  | Dòng có bỏ và thay nguyên liệu: công thức thực theo phần thay, bỏ                    | ngoại lệ                            | Must             | DON-FR-029, DON-BR-008, KHO-BR-006                   | ok    |
| DON-AC-091  | Đánh dấu xong ghi giờ xong và người pha                                              | đúng                                | Must             | DON-FR-030, DON-UC-002#6, CA-BR-001                  | ok    |
| DON-AC-092  | Người pha là người đánh dấu, giờ do hệ thống lấy                                     | biên                                | Must             | DON-FR-030, CA-BR-001                                | ok    |
| DON-AC-093  | Còn món chưa xong thì đơn giữ Chờ pha                                                | đúng                                | Must             | DON-FR-031, DON-UC-002#AF-1                          | ok    |
| DON-AC-094  | Mọi món xong thì đơn Hoàn tất                                                        | đúng                                | Must             | DON-FR-031, DON-UC-002#7                             | ok    |
| DON-AC-095  | Món đã huỷ không tính khi xét Hoàn tất                                               | ngoại lệ                            | Must             | DON-FR-031, DON-UC-002#7                             | ok    |
| DON-AC-096  | Đơn Hoàn tất thêm dòng tặng thì mở lại, dòng tặng vào hàng chờ                       | đúng                                | Must             | DON-FR-032, DON-UC-002#7, DON-BR-006                 | ok    |
| DON-AC-097  | Ly làm lại không mở lại đơn Hoàn tất                                                 | ngoại lệ                            | Must             | DON-FR-032, DON-UC-002#7, DON-BR-007                 | ok    |
| DON-AC-098  | Ghi bản ghi làm lại gắn đơn gốc, bill không đổi                                      | đúng                                | Must             | DON-FR-033, DON-UC-002#AF-2, DON-BR-007              | ok    |
| DON-AC-099  | Làm lại chưa chọn lý do                                                              | sai                                 | Must             | DON-FR-033, DON-BR-007, CA-BR-005                    | ok    |
| DON-AC-100  | Ly làm lại vào hàng chờ pha                                                          | đúng                                | Must             | DON-FR-034, DON-UC-002#AF-2, DON-BR-007              | ok    |
| DON-AC-101  | Đơn gốc thuộc ca đã chốt: làm lại ghi ở ca đang mở, vẫn vào hàng chờ                 | ngoại lệ                            | Must             | DON-FR-034, DON-BR-007, CA-BR-004                    | ok    |
| DON-AC-102  | Huỷ một món chưa pha có lý do                                                        | đúng                                | Must             | DON-FR-035, DON-UC-002#AF-3, DON-BR-003              | ok    |
| DON-AC-103  | Huỷ món chưa chọn lý do                                                              | sai                                 | Must             | DON-FR-035, CA-BR-005                                | ok    |
| DON-AC-104  | Ghi lỗi tạm thời "đã thu quên làm" có đơn liên quan                                  | đúng                                | Must             | DON-FR-036, DON-UC-002#AF-5                          | ok    |
| DON-AC-105  | Ghi lỗi tạm thời "đã làm quên ghi đơn" không có đơn                                  | ngoại lệ                            | Must             | DON-FR-036, DON-UC-002#AF-5                          | ok    |
| DON-AC-106  | Ghi lỗi tạm thời chưa chọn lý do                                                     | sai                                 | Must             | DON-FR-036, CA-BR-005                                | ok    |
| DON-AC-107  | Đóng lỗi tạm thời kèm cách xử lý                                                     | đúng                                | Must             | DON-FR-037, DON-UC-002#AF-5                          | ok    |
| DON-AC-108  | Đóng lỗi chưa chọn cách xử lý                                                        | sai                                 | Must             | DON-FR-037, DON-UC-002#AF-5                          | ok    |
| DON-AC-109  | Còn lỗi tạm thời chưa đóng thì không chốt được ca                                    | ngoại lệ                            | Must             | DON-FR-037, TT-UC-002#EF-3                           | ok    |
| DON-AC-110  | Món có pha chế không có công thức vào hàng chờ thì báo quản trị                      | đúng                                | Must             | DON-FR-038, DON-UC-002#EF-3, MENU-BR-002             | ok    |
| DON-AC-111  | Món không pha chế vào hàng chờ thì không báo                                         | biên                                | Must             | DON-FR-038, MENU-BR-002                              | ok    |
| DON-AC-112  | Ghi công thức tạm cho riêng dòng món thiếu công thức                                 | đúng                                | Must             | DON-FR-039, DON-UC-002#EF-3, MENU-BR-002, KHO-BR-008 | ok    |
| DON-AC-113  | Công thức tạm có lượng 0 bị từ chối                                                  | sai                                 | Must             | DON-FR-039, MENU-BR-002                              | ok    |
| DON-AC-114  | Công thức tạm không thành công thức của món                                          | ngoại lệ                            | Must             | DON-FR-039, MENU-BR-002                              | ok    |
| DON-AC-115  | Ghi đơn tại quán cho bàn trống: tạo nhóm mới, giờ vào = giờ ghi đơn, bàn Có khách    | đúng                                | Must             | DON-FR-040, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-116  | Đơn mang đi không tạo nhóm, không đổi trạng thái bàn nào                             | ngoại lệ                            | Must             | DON-FR-040, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-117  | Chưa có ca Đang mở: không ghi được đơn, bàn giữ Trống                                | sai                                 | Must             | DON-FR-040, DON-UC-003                               | ok    |
| DON-AC-118  | Mất điện giữa lúc lưu đơn cho bàn trống: không có nhóm hay bàn lưu dở                | ngoại lệ                            | Must             | DON-FR-040, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-119  | Đánh dấu nhóm duy nhất của bàn đã về: ghi giờ ra, người, giờ thao tác; bàn Trống     | đúng                                | Must             | DON-FR-041, DON-BR-010, CA-BR-001, DON-UC-003        | ok    |
| DON-AC-120  | Mất internet vẫn đánh dấu nhóm về, giờ ra lấy theo đồng hồ máy quầy                  | ngoại lệ                            | Must             | DON-FR-041, CA-BR-001, DON-UC-003                    | ok    |
| DON-AC-121  | Bàn có 2 nhóm, chưa chọn nhóm nào: không ghi giờ ra cho nhóm nào                     | sai                                 | Must             | DON-FR-041, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-122  | Hiện 12 bàn; bàn 2 nhóm hiện giờ vào sớm nhất, thời gian ngồi, số nhóm               | đúng                                | Must             | DON-FR-042, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-123  | Nhóm vào sớm nhất về: thời gian ngồi tính lại từ nhóm còn ngồi                       | biên                                | Must             | DON-FR-042, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-124  | Hoá đơn in cho khách không có giờ vào, giờ ra, thời gian ngồi                        | sai                                 | Must             | DON-FR-042, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-125  | In hoá đơn đơn đã trả theo mẫu đang dùng, đủ các dòng của mẫu                        | đúng                                | Must             | DON-FR-051, DON-BR-009, DON-UC-001                   | ok    |
| DON-AC-126  | Mất internet vẫn in được hoá đơn                                                     | ngoại lệ                            | Must             | DON-FR-051, DON-BR-009, DON-UC-001                   | ok    |
| DON-AC-127  | Máy in không trả lời: báo không in được, đơn vẫn lưu, trạng thái không đổi           | ngoại lệ                            | Must             | DON-FR-051, DON-BR-009, DON-UC-001                   | ok    |
| DON-AC-128  | Xác nhận đã thu không tự in hoá đơn                                                  | sai                                 | Must             | DON-FR-051, DON-BR-009, DON-UC-001                   | ok    |
| DON-AC-129  | In phiếu pha của món chờ pha, đơn tại quán                                           | đúng                                | Must             | DON-FR-052, DON-BR-009, MENU-BR-006, DON-UC-002      | ok    |
| DON-AC-130  | Phiếu pha của đơn mang đi ghi "Mang đi" thay số bàn                                  | biên                                | Must             | DON-FR-052, DON-BR-009, DON-UC-002                   | ok    |
| DON-AC-131  | Máy in không trả lời khi in phiếu pha: món vẫn ở hàng chờ                            | ngoại lệ                            | Must             | DON-FR-052, DON-BR-009, DON-UC-002                   | ok    |
| DON-AC-132  | Món vào hàng chờ pha không tự in phiếu pha                                           | sai                                 | Must             | DON-FR-052, DON-BR-009, DON-UC-002                   | ok    |
| DON-AC-133  | Mới cài có sẵn mẫu hoá đơn với các dòng mặc định, khổ 80 mm                          | đúng                                | Must             | DON-FR-053, DON-BR-009, DON-UC-006                   | ok    |
| DON-AC-134  | Mới cài có sẵn mẫu phiếu pha với các dòng mặc định, khổ 80 mm                        | đúng                                | Must             | DON-FR-053, DON-BR-009, DON-UC-006                   | ok    |
| DON-AC-135  | Chưa ai sửa mẫu: in dùng mẫu mặc định, nhật ký sửa mẫu chưa có dòng nào              | biên                                | Must             | DON-FR-053, DON-BR-009, DON-UC-006                   | ok    |
| DON-AC-136  | Quản trị sửa lời cảm ơn và lưu: ghi người, giờ, trước và sau                         | đúng                                | Must             | DON-FR-054, DON-BR-009, CA-BR-001, DON-UC-006        | ok    |
| DON-AC-137  | Đã sửa trên xem trước nhưng chưa lưu: phiếu in lúc đó vẫn theo mẫu cũ                | biên                                | Must             | DON-FR-054, DON-BR-009, DON-UC-006                   | ok    |
| DON-AC-138  | Phiếu in sau giờ lưu dùng mẫu mới                                                    | đúng                                | Must             | DON-FR-054, DON-BR-009, DON-UC-006                   | ok    |
| DON-AC-139  | Quản trị bỏ không lưu: mẫu cũ giữ nguyên, không có dòng nhật ký sửa                  | ngoại lệ                            | Must             | DON-FR-054, DON-BR-009, DON-UC-006                   | ok    |
| DON-AC-140  | Nhân viên không phải Quản trị sửa mẫu: bị từ chối, ghi nhật ký                       | sai                                 | Must             | DON-FR-054, CA-BR-007, DON-UC-006                    | ok    |
| DON-AC-141  | Mất điện trước khi lưu mẫu xong: mẫu cũ giữ nguyên, không lưu nửa chừng              | ngoại lệ                            | Must             | DON-FR-054, DON-BR-009, DON-UC-006                   | ok    |
| DON-AC-142  | Bàn có khách, chọn gọi thêm cho nhóm đang ngồi: đơn gắn nhóm đó, giờ vào không đổi   | đúng                                | Must             | DON-FR-056, DON-BR-010, DON-UC-001                   | ok    |
| DON-AC-143  | Bàn có khách, chọn nhóm mới ngồi chung: tạo nhóm mới với giờ vào riêng               | đúng                                | Must             | DON-FR-056, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-144  | Bàn chỉ có một nhóm: chọn sẵn "gọi thêm" cho nhóm đó                                 | biên                                | Must             | DON-FR-056, DON-BR-010, DON-UC-001                   | ok    |
| DON-AC-145  | Bàn có 2 nhóm, chưa chọn nhóm: cảnh báo, không sang bước thu tiền                    | sai                                 | Must             | DON-FR-056, DON-BR-010, DON-UC-001                   | ok    |
| DON-AC-146  | Hai nhóm cùng bàn giữ riêng đơn, giờ vào, giờ ra                                     | đúng                                | Must             | DON-FR-057, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-147  | Một nhóm về không đổi giờ vào, giờ ra, đơn của nhóm còn ngồi                         | biên                                | Must             | DON-FR-057, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-148  | Ghép bàn 7 và 8: một nhóm gắn cả hai bàn, cả hai Có khách, đơn ghi "Bàn 7, 8"        | đúng                                | Must             | DON-FR-058, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-149  | Phiếu pha của nhóm ghép bàn ghi đủ hai số bàn                                        | đúng                                | Must             | DON-FR-058, DON-BR-009, DON-UC-003                   | ok    |
| DON-AC-150  | Ghép bàn khi một bàn đã có nhóm khác, chọn nhóm mới: bàn đó có 2 nhóm                | biên                                | Must             | DON-FR-058, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-151  | Một nhóm về, bàn còn nhóm khác: bàn vẫn Có khách                                     | biên                                | Must             | DON-FR-059, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-152  | Nhóm cuối cùng của bàn về: bàn chuyển Trống                                          | đúng                                | Must             | DON-FR-059, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-153  | Nhóm ghép bàn về, không còn nhóm khác: cả hai bàn chuyển Trống                       | đúng                                | Must             | DON-FR-059, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-154  | Nhóm ghép bàn về, một bàn còn nhóm khác: bàn đó giữ Có khách                         | ngoại lệ                            | Must             | DON-FR-059, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-155  | Tổng quan: tiền của bàn = tổng các đơn của nhóm còn ngồi, tách phần chưa thu         | đúng                                | Must             | DON-FR-060, DON-BR-010, DON-UC-007                   | ok    |
| DON-AC-156  | Đơn đã huỷ và đơn của nhóm đã về không tính vào tiền của bàn                         | biên                                | Must             | DON-FR-060, DON-BR-010, DON-UC-007                   | ok    |
| DON-AC-157  | Nhóm ghép bàn: tiền hiện ở mọi bàn của nhóm kèm chữ "ghép với bàn …"                 | ngoại lệ                            | Must             | DON-FR-060, DON-BR-010, DON-UC-007                   | ok    |
| DON-AC-158  | Tổng quan đếm số đơn còn món chờ pha và số món chờ pha                               | đúng                                | Must             | DON-FR-061, DON-UC-007                               | ok    |
| DON-AC-159  | Đơn Chờ thanh toán và đơn Hoàn tất không tính vào số chờ pha                         | biên                                | Must             | DON-FR-061, DON-BR-002, DON-UC-007                   | ok    |
| DON-AC-160  | Hàng chờ pha trống: hiện 0 đơn, 0 món                                                | biên                                | Must             | DON-FR-061, DON-UC-007                               | ok    |
| DON-AC-161  | Tổng quan hiện số đơn chưa thu và tổng tiền còn phải thu của ca đang mở              | đúng                                | Must             | DON-FR-062, DON-BR-002, DON-UC-007                   | ok    |
| DON-AC-162  | Đơn kết hợp đã nhận một phần tiền mặt: chỉ tính phần còn phải thu                    | biên                                | Must             | DON-FR-062, DON-BR-002, DON-UC-007                   | ok    |
| DON-AC-163  | Ca không còn đơn chưa thu: hiện 0 đơn, 0đ; đơn Đã thu, Đã huỷ không tính             | sai                                 | Must             | DON-FR-062, DON-BR-002, DON-UC-007                   | ok    |
| DON-AC-164  | Tổng quan hiện ca đang mở và tiền mặt dự kiến = đầu ca + thu tiền mặt − chi tiền mặt | đúng                                | Must             | DON-FR-063, TT-BR-004, DON-UC-007                    | ok    |
| DON-AC-165  | Nhân viên không phải Quản trị vẫn xem được tiền mặt dự kiến                          | đúng                                | Must             | DON-FR-063, TT-BR-004, DON-UC-007                    | ok    |
| DON-AC-166  | Chưa có ca Đang mở: ghi "Chưa mở ca", ẩn đơn chưa thu và tiền mặt dự kiến            | ngoại lệ                            | Must             | DON-FR-063, DON-UC-007                               | ok    |
| DON-AC-167  | Tổng quan hiện món và nguyên liệu đang báo hết                                       | đúng                                | Must             | DON-FR-064, MENU-BR-007, DON-UC-007                  | ok    |
| DON-AC-168  | Món đã mở bán lại không còn trong danh sách đang hết                                 | biên                                | Must             | DON-FR-064, MENU-BR-007, DON-UC-007                  | ok    |
| DON-AC-169  | Đợt 1 chưa có cảnh báo sắp hết: ô nguyên liệu sắp hết để trống                       | ngoại lệ                            | Must             | DON-FR-065, KHO-BR-013, DON-UC-007                   | ok    |
| DON-AC-170  | Nguyên liệu có tồn dưới mức tối thiểu hiện trong ô sắp hết                           | đúng                                | Must             | DON-FR-065, KHO-BR-013, DON-UC-007                   | ok    |
| DON-AC-171  | Tồn bằng mức tối thiểu thì hiện; tồn trên mức thì không                              | biên                                | Must             | DON-FR-065, KHO-BR-013, DON-UC-007                   | ok    |
| DON-AC-172  | Pha xong một món: số chờ pha trên Tổng quan tự giảm, không phải mở lại màn           | đúng                                | Must             | DON-FR-066, DON-UC-007                               | ok    |
| DON-AC-173  | Màn Tổng quan không cho sửa dữ liệu                                                  | sai                                 | Must             | DON-FR-066, DON-UC-007                               | ok    |
| DON-AC-174  | Bấm bàn có khách: hiện các nhóm, đơn, tiền của bàn và nhóm đã về                     | đúng                                | Must             | DON-FR-067, DON-BR-010, DON-UC-007                   | ok    |
| DON-AC-175  | Ghi đơn cho bàn từ Tổng quan: mở Bán hàng với bàn chọn sẵn                           | đúng                                | Must             | DON-FR-067, DON-UC-007                               | ok    |
| DON-AC-176  | Mở Chờ pha từ Tổng quan: mở hàng chờ pha                                             | đúng                                | Must             | DON-FR-067, DON-UC-007                               | ok    |
| DON-AC-177  | Bấm bàn trống: báo bàn trống, không có nhóm, vẫn ghi đơn cho bàn được                | biên                                | Must             | DON-FR-067, DON-BR-010, DON-UC-007                   | ok    |
| DON-AC-178  | Ô chọn bàn ở Bán hàng: bàn có khách tô màu, ghi số phút; bàn trống không             | đúng                                | Must             | DON-FR-068, DON-BR-010, DON-UC-001                   | ok    |
| DON-AC-179  | Bàn có 2 nhóm: số phút tính từ giờ vào sớm nhất                                      | biên                                | Must             | DON-FR-068, DON-BR-010, DON-UC-001                   | ok    |
| DON-AC-180  | Nhóm cuối về: ô bàn hết tô màu, không còn số phút                                    | biên                                | Must             | DON-FR-068, DON-BR-010, DON-UC-001                   | ok    |
| DON-AC-181  | Nhóm còn đơn trả sau: chặn đánh dấu về, báo đúng chữ                                 | ngoại lệ                            | Must             | DON-FR-069, DON-BR-002, DON-UC-003                   | ok    |
| DON-AC-182  | Nhóm còn đơn Chờ thanh toán: chặn đánh dấu về                                        | ngoại lệ                            | Must             | DON-FR-069, DON-BR-002, DON-UC-003                   | ok    |
| DON-AC-183  | Thu xong đơn còn lại thì đánh dấu nhóm về được                                       | đúng                                | Must             | DON-FR-069, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-184  | Đơn chưa thu của nhóm khác cùng bàn không chặn nhóm đã thu đủ                        | biên                                | Must             | DON-FR-069, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-185  | Nhân viên chưa được cấp quyền mở lại nhóm về nhầm, có lý do                          | đúng                                | Must             | DON-FR-070, DON-BR-010, CA-BR-005, DON-UC-003        | ok    |
| DON-AC-186  | Mở lại nhóm khi chưa chọn lý do (bắt buộc lý do đang bật): không cho                 | sai                                 | Must             | DON-FR-070, CA-BR-005, DON-UC-003                    | ok    |
| DON-AC-187  | Mở lại nhóm ghép bàn: mọi bàn của nhóm về Có khách                                   | ngoại lệ                            | Must             | DON-FR-070, DON-BR-010, DON-UC-003                   | ok    |
| DON-AC-188  | Quản trị đã tắt bắt buộc lý do cho loại mở lại nhóm: mở lại không cần lý do          | ngoại lệ                            | Must             | DON-FR-070, CA-BR-005, DON-UC-003                    | ok    |
| TT-AC-001   | Ghi khoản chi đủ số tiền, người nhận, mục đích, ghi chú                              | đúng                                | Must             | TT-FR-001, TT-UC-001, CA-BR-005                      | ok    |
| TT-AC-002   | Chưa chọn mục đích khi loại "khoản chi" bật bắt buộc lý do                           | sai                                 | Must             | TT-FR-001, TT-UC-001, CA-BR-005                      | ok    |
| TT-AC-003   | Chọn mục đích "Khác" mà chưa ghi chú                                                 | ngoại lệ                            | Must             | TT-FR-001, TT-UC-001, CA-BR-005                      | ok    |
| TT-AC-004   | Số tiền nguyên dương, không lớn hơn tiền mặt phải có                                 | đúng                                | Must             | TT-FR-002, TT-UC-001, TT-BR-004                      | ok    |
| TT-AC-005   | Số tiền bằng đúng tiền mặt phải có                                                   | biên                                | Must             | TT-FR-002, TT-UC-001, TT-BR-004                      | ok    |
| TT-AC-006   | Số tiền lớn hơn tiền mặt phải có 1đ                                                  | biên                                | Must             | TT-FR-002, TT-UC-001, TT-BR-004                      | ok    |
| TT-AC-007   | Số tiền 0đ                                                                           | sai                                 | Must             | TT-FR-002, TT-UC-001                                 | ok    |
| TT-AC-008   | Số tiền âm                                                                           | sai                                 | Must             | TT-FR-002, TT-UC-001                                 | ok    |
| TT-AC-009   | Số tiền có phần lẻ                                                                   | sai                                 | Must             | TT-FR-002, TT-UC-001                                 | ok    |
| TT-AC-010   | Khoản lớn hơn ngưỡng tự chi đã đặt thì đòi duyệt                                     | đúng                                | Must             | TT-FR-003, TT-UC-001, TT-BR-005                      | ok    |
| TT-AC-011   | Khoản bằng ngưỡng 10.000.000đ không cần duyệt                                        | biên                                | Must             | TT-FR-003, TT-UC-001, TT-BR-005                      | ok    |
| TT-AC-012   | Khoản 10.000.001đ phải duyệt                                                         | biên                                | Must             | TT-FR-003, TT-UC-001, TT-BR-005                      | ok    |
| TT-AC-013   | Ngưỡng tính theo từng khoản, không cộng dồn trong ca                                 | ngoại lệ                            | Must             | TT-FR-003, TT-UC-001, TT-BR-005                      | ok    |
| TT-AC-014   | Người có quyền duyệt chi duyệt đúng mật khẩu                                         | đúng                                | Must             | TT-FR-004, TT-UC-001, TT-BR-005, CA-BR-003           | ok    |
| TT-AC-015   | Người duyệt sai mật khẩu                                                             | sai                                 | Must             | TT-FR-004, TT-UC-001, TT-BR-005                      | ok    |
| TT-AC-016   | Người duyệt không có quyền duyệt chi                                                 | sai                                 | Must             | TT-FR-004, TT-UC-001, CA-BR-003                      | ok    |
| TT-AC-017   | Người duyệt chọn không đồng ý                                                        | sai                                 | Must             | TT-FR-004, TT-UC-001, TT-BR-005                      | ok    |
| TT-AC-018   | Nhân viên tự duyệt khoản chi của chính mình                                          | sai                                 | Must             | TT-FR-004, TT-UC-001, CA-BR-003                      | ok    |
| TT-AC-019   | Quản trị tự duyệt khoản chi của chính mình                                           | ngoại lệ                            | Must             | TT-FR-004, TT-UC-001, CA-BR-003                      | ok    |
| TT-AC-020   | Khoản chi ghi vào ca đang mở, tiền mặt phải có giảm đúng số                          | đúng                                | Must             | TT-FR-005, TT-UC-001, CA-BR-004                      | ok    |
| TT-AC-021   | Không có ca Đang mở thì không ghi được khoản chi                                     | sai                                 | Must             | TT-FR-005, TT-UC-001, CA-BR-004                      | ok    |
| TT-AC-022   | Mất điện lúc đang lưu: không có khoản chi nửa chừng                                  | ngoại lệ                            | Must             | TT-FR-005, TT-UC-001                                 | ok    |
| TT-AC-023   | Sửa sai bằng dòng điều chỉnh trỏ về khoản cũ                                         | đúng                                | Must             | TT-FR-006, TT-UC-001, CA-BR-004                      | ok    |
| TT-AC-024   | Không cho sửa khoản chi đã lưu                                                       | sai                                 | Must             | TT-FR-006, TT-UC-001, CA-BR-004                      | ok    |
| TT-AC-025   | Quản trị cũng không xoá được khoản chi đã lưu                                        | sai                                 | Must             | TT-FR-006, TT-UC-001, CA-BR-004                      | ok    |
| TT-AC-026   | Dòng điều chỉnh chưa có lý do                                                        | sai                                 | Must             | TT-FR-006, TT-UC-001, CA-BR-005                      | ok    |
| TT-AC-027   | Mới cài: ngưỡng tự chi mặc định 10.000.000đ                                          | đúng                                | Must             | TT-FR-008, TT-UC-001, TT-BR-005                      | ok    |
| TT-AC-028   | Quản trị đổi ngưỡng, ghi người, giờ, giá trị trước và sau                            | đúng                                | Must             | TT-FR-008, TT-UC-001, TT-BR-005                      | ok    |
| TT-AC-029   | Ngưỡng 0đ được nhận                                                                  | biên                                | Must             | TT-FR-008, TT-UC-001, TT-BR-005                      | ok    |
| TT-AC-030   | Ngưỡng âm                                                                            | sai                                 | Must             | TT-FR-008, TT-UC-001, TT-BR-005                      | ok    |
| TT-AC-031   | Ngưỡng có phần lẻ                                                                    | sai                                 | Must             | TT-FR-008, TT-UC-001, TT-BR-005                      | ok    |
| TT-AC-032   | Nhân viên đổi ngưỡng tự chi                                                          | sai                                 | Must             | TT-FR-008, TT-UC-001, CA-BR-003                      | ok    |
| TT-AC-033   | Không còn đơn chưa thu thì qua bước kiểm đơn                                         | đúng                                | Must             | TT-FR-009, TT-UC-002, DON-BR-002                     | ok    |
| TT-AC-034   | Còn đơn Chờ thanh toán và đơn Chưa thu                                               | sai                                 | Must             | TT-FR-009, TT-UC-002, DON-BR-002                     | ok    |
| TT-AC-035   | Lỗi tạm thời đã đóng hết thì không chặn                                              | đúng                                | Must             | TT-FR-010, TT-UC-002, DON-BR-005                     | ok    |
| TT-AC-036   | Còn lỗi tạm thời Chưa đóng                                                           | sai                                 | Must             | TT-FR-010, TT-UC-002, DON-BR-005                     | ok    |
| TT-AC-037   | Tiền mặt phải có = đầu ca + thu tiền mặt − khoản chi                                 | đúng                                | Must             | TT-FR-011, TT-UC-002, TT-BR-004                      | ok    |
| TT-AC-038   | Có trả lại chuyển dư và hoàn tiền huỷ đơn                                            | ngoại lệ                            | Must             | TT-FR-011, TT-UC-002, TT-BR-004, TT-BR-002           | ok    |
| TT-AC-039   | Thu tiền mặt tính sau tiền thối                                                      | biên                                | Must             | TT-FR-011, TT-UC-002, TT-BR-004                      | ok    |
| TT-AC-040   | Đơn trả kết hợp chỉ cộng phần tiền mặt                                               | ngoại lệ                            | Must             | TT-FR-011, TT-UC-002, TT-BR-004                      | ok    |
| TT-AC-041   | Tổng chuyển khoản đã xác nhận theo từng tài khoản nhận                               | đúng                                | Must             | TT-FR-012, TT-UC-002, TT-BR-002                      | ok    |
| TT-AC-042   | Khoản Chờ thanh toán chưa xác nhận không được cộng                                   | sai                                 | Must             | TT-FR-012, TT-UC-002, TT-BR-002                      | ok    |
| TT-AC-043   | Khoản chuyển dư cộng theo số tiền thực nhận                                          | ngoại lệ                            | Must             | TT-FR-012, TT-UC-002, TT-BR-002                      | ok    |
| TT-AC-044   | Đếm thiếu ra lệch âm                                                                 | đúng                                | Must             | TT-FR-013, TT-UC-002, TT-BR-004                      | ok    |
| TT-AC-045   | Đếm đúng tiền mặt phải có: lệch 0đ                                                   | biên                                | Must             | TT-FR-013, TT-UC-002, TT-BR-004                      | ok    |
| TT-AC-046   | Tiền đếm 0đ                                                                          | biên                                | Must             | TT-FR-013, TT-UC-002, TT-BR-004                      | ok    |
| TT-AC-047   | Tiền đếm âm                                                                          | sai                                 | Must             | TT-FR-013, TT-UC-002                                 | ok    |
| TT-AC-048   | Lệch khác 0 đã có lý do thì chốt được                                                | đúng                                | Must             | TT-FR-014, TT-UC-002, TT-BR-004, CA-BR-005           | ok    |
| TT-AC-049   | Lệch −10.000đ chưa chọn lý do                                                        | sai                                 | Must             | TT-FR-014, TT-UC-002, TT-BR-004                      | ok    |
| TT-AC-050   | Lệch dư 1.000đ vẫn bắt lý do (không có ngưỡng bỏ qua)                                | biên                                | Must             | TT-FR-014, TT-UC-002, TT-BR-004                      | ok    |
| TT-AC-051   | Lệch 0đ không cần lý do                                                              | ngoại lệ                            | Must             | TT-FR-014, TT-UC-002, TT-BR-004                      | ok    |
| TT-AC-052   | Đánh dấu chuyển khoản "cần kiểm" kèm lý do, vào báo cáo ca                           | đúng                                | Must             | TT-FR-015, TT-UC-002, TT-BR-002                      | ok    |
| TT-AC-053   | Đánh dấu "cần kiểm" không có lý do                                                   | sai                                 | Must             | TT-FR-015, TT-UC-002, TT-BR-002                      | ok    |
| TT-AC-054   | Ghi ca Đã chốt đủ số liệu quỹ và bảng số lượng                                       | đúng                                | Must             | TT-FR-016, TT-UC-002, TT-BR-004, KHO-BR-019          | ok    |
| TT-AC-055   | Ca lệch 0đ: bản ghi ca có lý do lệch trống                                           | ngoại lệ                            | Must             | TT-FR-016, TT-UC-002, TT-BR-004                      | ok    |
| TT-AC-056   | Ca không có đơn nào vẫn chốt được                                                    | biên                                | Must             | TT-FR-016, TT-UC-002, TT-BR-004                      | ok    |
| TT-AC-057   | Sai sót của ca cũ ghi ở ca đang mở, trỏ về ca cũ                                     | đúng                                | Must             | TT-FR-017, TT-UC-002, CA-BR-004                      | ok    |
| TT-AC-058   | Ghi bản ghi mới vào ca đã chốt bị từ chối                                            | sai                                 | Must             | TT-FR-017, TT-UC-002, CA-BR-004                      | ok    |
| TT-AC-059   | Báo cáo ca đủ các mục tiền và phần số lượng                                          | đúng                                | Must             | TT-FR-018, TT-UC-002, TT-BR-004, KHO-BR-019          | ok    |
| TT-AC-060   | Món tặng: giá niêm yết vào tổng món tặng, doanh thu 0đ                               | biên                                | Must             | TT-FR-018, TT-UC-002, DON-BR-006                     | ok    |
| TT-AC-061   | Quản trị xem báo cáo ca: không có giá vốn, lãi                                       | ngoại lệ                            | Must             | TT-FR-018, TT-UC-002, CA-BR-010                      | ok    |
| TT-AC-062   | Người chịu trách nhiệm ca chốt ca                                                    | đúng                                | Must             | TT-FR-019, TT-UC-002, CA-BR-003                      | ok    |
| TT-AC-063   | Người chịu trách nhiệm cùng chốt ca                                                  | biên                                | Must             | TT-FR-019, TT-UC-002, CA-BR-003                      | ok    |
| TT-AC-064   | Người có việc 16 chốt ca của người khác                                              | ngoại lệ                            | Must             | TT-FR-019, TT-UC-002, CA-BR-003                      | ok    |
| TT-AC-065   | Người không chịu trách nhiệm, không có việc 16                                       | sai                                 | Must             | TT-FR-019, TT-UC-002, CA-BR-003                      | ok    |
| TT-AC-066   | Mất điện trước khi xác nhận chốt: ca vẫn Đang mở, không có số đếm                    | đúng                                | Must             | TT-FR-020, TT-UC-002                                 | ok    |
| TT-AC-067   | Đóng hộp chốt ca giữa chừng                                                          | ngoại lệ                            | Must             | TT-FR-020, TT-UC-002                                 | ok    |
| TT-AC-068   | Mất điện ngay sau khi đã xác nhận chốt                                               | biên                                | Must             | TT-FR-020, TT-UC-002                                 | ok    |
| TT-AC-069   | Quản trị thêm tài khoản nhận thứ 3                                                   | đúng                                | Must             | TT-FR-021, TT-UC-005, TT-BR-002                      | ok    |
| TT-AC-070   | Quản trị sửa tên chủ tài khoản                                                       | đúng                                | Must             | TT-FR-021, TT-UC-005, TT-BR-002                      | ok    |
| TT-AC-071   | Mã VietQR dùng tài khoản nhận đã khai                                                | đúng                                | Must             | TT-FR-021, DON-UC-001, TT-BR-002                     | ok    |
| TT-AC-072   | Thêm tài khoản thứ 4                                                                 | biên                                | Must             | TT-FR-021, TT-UC-005, TT-BR-002                      | ok    |
| TT-AC-073   | Thêm tài khoản trùng tài khoản đã có                                                 | sai                                 | Must             | TT-FR-021, TT-UC-005, TT-BR-002                      | ok    |
| TT-AC-074   | Để trống số tài khoản                                                                | sai                                 | Must             | TT-FR-021, TT-UC-005, TT-BR-002                      | ok    |
| TT-AC-075   | Nhân viên khai báo tài khoản nhận                                                    | sai                                 | Must             | TT-FR-021, TT-UC-005, CA-BR-007                      | ok    |
| TT-AC-076   | Bỏ tài khoản: khoản chuyển khoản cũ giữ tài khoản cũ                                 | ngoại lệ                            | Must             | TT-FR-021, TT-UC-005, TT-BR-002                      | ok    |
| TT-AC-077   | Quản trị xem báo cáo ngày gộp 2 ca đã chốt                                           | đúng                                | Must             | TT-FR-025, TT-UC-004, TT-BR-006, CA-BR-010           | ok    |
| TT-AC-078   | Ca qua nửa đêm tính vào ngày mở ca                                                   | biên                                | Must             | TT-FR-025, TT-UC-004, TT-BR-006                      | ok    |
| TT-AC-079   | Ngày không có ca                                                                     | ngoại lệ                            | Must             | TT-FR-025, TT-UC-004, TT-BR-006                      | ok    |
| TT-AC-080   | Ca còn Đang mở không cộng vào báo cáo ngày                                           | ngoại lệ                            | Must             | TT-FR-025, TT-UC-004, TT-BR-006                      | ok    |
| TT-AC-081   | Nhân viên không có việc 16 chỉ thấy số lượng đã bán và doanh thu                     | ngoại lệ                            | Must             | TT-FR-025, TT-UC-004, TT-BR-006, CA-BR-003           | ok    |
| TT-AC-082   | Chưa đăng nhập thì không xem được báo cáo ngày                                       | sai                                 | Must             | TT-FR-025, TT-UC-004                                 | ok    |
| TT-AC-083   | Bảng số lượng: bán ra theo món, đã dùng, còn lại                                     | đúng                                | Must             | TT-FR-026, TT-UC-002, KHO-BR-019, CA-BR-010          | ok    |
| TT-AC-084   | Quản trị chốt ca: bảng số lượng vẫn không có số tiền                                 | ngoại lệ                            | Must             | TT-FR-026, TT-UC-002, CA-BR-010                      | ok    |
| TT-AC-085   | Nguyên liệu không dùng trong ca                                                      | biên                                | Must             | TT-FR-026, TT-UC-002, KHO-BR-019                     | ok    |
| TT-AC-086   | Món đã huỷ không tính vào bán ra                                                     | biên                                | Must             | TT-FR-026, TT-UC-002, KHO-BR-019                     | ok    |
| TT-AC-087   | Đếm theo đơn vị gốc, chênh trong mức cho phép                                        | đúng                                | Must             | TT-FR-027, TT-UC-002, KHO-BR-019, KHO-BR-015         | ok    |
| TT-AC-088   | Đếm theo đơn vị mua, quy đổi, chênh vượt mức                                         | đúng                                | Must             | TT-FR-027, TT-UC-002, KHO-BR-019, KHO-BR-015         | ok    |
| TT-AC-089   | Chênh bằng đúng mức cho phép                                                         | biên                                | Must             | TT-FR-027, TT-UC-002, KHO-BR-015                     | ok    |
| TT-AC-090   | Chênh hơn mức cho phép 0,1                                                           | biên                                | Must             | TT-FR-027, TT-UC-002, KHO-BR-015                     | ok    |
| TT-AC-091   | Tồn tính 0: mức cho phép 0                                                           | ngoại lệ                            | Must             | TT-FR-027, TT-UC-002, KHO-BR-015                     | ok    |
| TT-AC-092   | Số đếm âm                                                                            | sai                                 | Must             | TT-FR-027, TT-UC-002, KHO-BR-019                     | ok    |
| TT-AC-093   | Số đếm có 2 chữ số thập phân                                                         | sai                                 | Must             | TT-FR-027, TT-UC-002, KHO-BR-019                     | ok    |
| TT-AC-094   | Chênh vượt mức có lý do thì lưu số đếm                                               | đúng                                | Must             | TT-FR-028, TT-UC-002, KHO-BR-002                     | ok    |
| TT-AC-095   | Chênh vượt mức chưa có lý do                                                         | sai                                 | Must             | TT-FR-028, TT-UC-002, KHO-BR-002                     | ok    |
| TT-AC-096   | Chênh trong mức, bắt buộc lý do đang bật, chưa có lý do                              | ngoại lệ                            | Must             | TT-FR-028, TT-UC-002, KHO-BR-019, CA-BR-005          | ok    |
| TT-AC-097   | Chênh trong mức, bắt buộc lý do đã tắt                                               | ngoại lệ                            | Must             | TT-FR-028, TT-UC-002, CA-BR-005                      | ok    |
| TT-AC-098   | Chênh vượt mức khi bắt buộc lý do đã tắt vẫn bắt lý do                               | ngoại lệ                            | Must             | TT-FR-028, TT-UC-002, KHO-BR-002, CA-BR-005          | ok    |
| TT-AC-099   | Chênh 0 không cần lý do                                                              | biên                                | Must             | TT-FR-028, TT-UC-002, KHO-BR-019                     | ok    |
| TT-AC-100   | Số đếm lưu "chờ xác nhận", tồn không đổi                                             | đúng                                | Must             | TT-FR-029, TT-UC-002, KHO-BR-019                     | ok    |
| TT-AC-101   | Còn nguyên liệu chưa đếm thì nhắc                                                    | ngoại lệ                            | Must             | TT-FR-029, TT-UC-002, KHO-BR-019                     | ok    |
| TT-AC-102   | Vẫn chốt ca khi còn nguyên liệu chưa đếm                                             | ngoại lệ                            | Must             | TT-FR-029, TT-UC-002, KHO-BR-019                     | ok    |
| TT-AC-103   | Đếm đủ mọi nguyên liệu thì không nhắc                                                | biên                                | Must             | TT-FR-029, TT-UC-002, KHO-BR-019                     | ok    |
| TT-AC-104   | Không còn món Chờ pha thì cho đếm                                                    | đúng                                | Must             | TT-FR-030, TT-UC-002, KHO-BR-019                     | ok    |
| TT-AC-105   | Còn 2 món Chờ pha: khoá ô số đếm                                                     | sai                                 | Must             | TT-FR-030, TT-UC-002, KHO-BR-019                     | ok    |
| TT-AC-106   | Còn món Chờ pha: không chốt được ca                                                  | sai                                 | Must             | TT-FR-030, TT-UC-002, KHO-BR-019                     | ok    |
| TT-AC-107   | Mở hàng chờ pha từ thông báo chặn                                                    | ngoại lệ                            | Must             | TT-FR-030, TT-UC-002                                 | ok    |
| TT-AC-108   | Còn 1 món Chờ pha sau khi pha xong 1 món                                             | biên                                | Must             | TT-FR-030, TT-UC-002, KHO-BR-019                     | ok    |
| CA-AC-001   | Đăng nhập đúng, tên gõ chữ thường tự viết hoa                                        | đúng                                | Must             | CA-FR-001, CA-BR-008, CA-UC-001                      | ok    |
| CA-AC-002   | Nút con mắt xem và ẩn mật khẩu                                                       | đúng                                | Must             | CA-FR-001, CA-BR-008, CA-UC-001                      | ok    |
| CA-AC-003   | Mật khẩu để trống thì không đăng nhập                                                | sai                                 | Must             | CA-FR-001, CA-BR-008, CA-UC-001                      | ok    |
| CA-AC-004   | Sai mật khẩu: báo chung, không nói sai phần nào                                      | đúng                                | Must             | CA-FR-002, CA-BR-008, CA-UC-001                      | ok    |
| CA-AC-005   | Tên tài khoản không tồn tại: cùng thông báo như sai mật khẩu                         | sai                                 | Must             | CA-FR-002, CA-BR-008, CA-UC-001                      | ok    |
| CA-AC-006   | Sai lần thứ 5 liên tiếp: khoá 15 phút                                                | đúng                                | Must             | CA-FR-003, CA-BR-008, CA-UC-001                      | ok    |
| CA-AC-007   | Sai 4 lần liên tiếp: chưa khoá                                                       | biên                                | Must             | CA-FR-003, CA-BR-008, CA-UC-001                      | ok    |
| CA-AC-008   | Đăng nhập đúng xen giữa: đếm lần sai lại từ đầu                                      | biên                                | Must             | CA-FR-003, CA-BR-008, CA-UC-001                      | ok    |
| CA-AC-009   | Còn 1 giây chưa đủ 15 phút: vẫn khoá                                                 | biên                                | Must             | CA-FR-003, CA-BR-008, CA-UC-001                      | ok    |
| CA-AC-010   | Đủ 15 phút: tự mở khoá                                                               | ngoại lệ                            | Must             | CA-FR-003, CA-BR-008, CA-UC-001                      | ok    |
| CA-AC-011   | Tài khoản Đã khoá đăng nhập: từ chối, ghi nhật ký                                    | đúng                                | Must             | CA-FR-004, CA-BR-001, CA-UC-001                      | ok    |
| CA-AC-012   | Tài khoản Hoạt động: đăng nhập được, không ghi lần thử bị từ chối                    | sai                                 | Must             | CA-FR-004, CA-BR-001, CA-UC-001                      | ok    |
| CA-AC-013   | Máy quầy còn ca Đang mở: không mở ca mới                                             | đúng                                | Must             | CA-FR-005, CA-BR-004, CA-UC-001                      | ok    |
| CA-AC-014   | Ca trước đã chốt: mở ca mới được                                                     | sai                                 | Must             | CA-FR-005, CA-BR-004, CA-UC-001                      | ok    |
| CA-AC-015   | Giữ mặc định người chịu trách nhiệm là người đăng nhập                               | đúng                                | Must             | CA-FR-006, CA-BR-002, CA-UC-001                      | ok    |
| CA-AC-016   | Chọn hai người chịu trách nhiệm ca                                                   | đúng                                | Must             | CA-FR-006, CA-BR-002, CA-UC-001                      | ok    |
| CA-AC-017   | Tiền đầu ca 0đ được nhận                                                             | biên                                | Must             | CA-FR-006, CA-UC-001                                 | ok    |
| CA-AC-018   | Tiền đầu ca âm bị từ chối                                                            | sai                                 | Must             | CA-FR-006, CA-UC-001                                 | ok    |
| CA-AC-019   | Tiền đầu ca có phần lẻ bị từ chối                                                    | sai                                 | Must             | CA-FR-006, CA-UC-001                                 | ok    |
| CA-AC-020   | Bỏ hết người chịu trách nhiệm: không mở ca                                           | sai                                 | Must             | CA-FR-006, CA-BR-002, CA-UC-001                      | ok    |
| CA-AC-021   | Tiền đầu ca bằng tiền đếm ca trước: không hỏi lý do                                  | đúng                                | Must             | CA-FR-007, CA-BR-005, CA-UC-001                      | ok    |
| CA-AC-022   | Tiền đầu ca khác ca trước, chưa chọn lý do: không mở ca                              | sai                                 | Must             | CA-FR-007, CA-BR-005, CA-UC-001                      | ok    |
| CA-AC-023   | Lệch 1đ vẫn bắt lý do                                                                | biên                                | Must             | CA-FR-007, CA-BR-005, CA-UC-001                      | ok    |
| CA-AC-024   | Tiền đầu ca khác ca trước, đã chọn lý do: mở ca                                      | ngoại lệ                            | Must             | CA-FR-007, CA-BR-005, CA-UC-001                      | ok    |
| CA-AC-025   | Mở ca ghi đủ thông tin và vào màn bán hàng                                           | đúng                                | Must             | CA-FR-008, CA-BR-001, CA-UC-001                      | ok    |
| CA-AC-026   | Người mở khác người chịu trách nhiệm: ghi riêng từng người                           | ngoại lệ                            | Must             | CA-FR-008, CA-BR-001, CA-UC-001                      | ok    |
| CA-AC-027   | Tự đổi mật khẩu đúng                                                                 | đúng                                | Must             | CA-FR-009, CA-BR-009, CA-UC-001                      | ok    |
| CA-AC-028   | Mật khẩu cũ sai: không đổi                                                           | sai                                 | Must             | CA-FR-009, CA-BR-009, CA-UC-001                      | ok    |
| CA-AC-029   | Mật khẩu mới 5 hoặc 51 ký tự: không đổi                                              | biên                                | Must             | CA-FR-009, CA-BR-008, CA-UC-001                      | ok    |
| CA-AC-030   | Mật khẩu mới 6 hoặc 50 ký tự: đổi được                                               | biên                                | Must             | CA-FR-009, CA-BR-008, CA-UC-001                      | ok    |
| CA-AC-031   | Mật khẩu mới hai lần không khớp: không đổi                                           | sai                                 | Must             | CA-FR-009, CA-BR-008, CA-UC-001                      | ok    |
| CA-AC-032   | Lần đăng nhập đầu không bị bắt đổi mật khẩu                                          | ngoại lệ                            | Must             | CA-FR-009, CA-BR-009, CA-UC-001                      | ok    |
| CA-AC-033   | Chưa mở ca: chặn ghi đơn                                                             | đúng                                | Must             | CA-FR-010, CA-BR-004, DON-UC-001                     | ok    |
| CA-AC-034   | Chưa mở ca: chặn thu tiền                                                            | đúng                                | Must             | CA-FR-010, CA-BR-004, TT-UC-001                      | ok    |
| CA-AC-035   | Chưa mở ca: chặn ghi khoản chi                                                       | đúng                                | Must             | CA-FR-010, CA-BR-004, TT-UC-001                      | ok    |
| CA-AC-036   | Ca vừa chốt, chưa mở ca mới: chặn ghi đơn                                            | biên                                | Must             | CA-FR-010, CA-BR-004, DON-UC-001                     | ok    |
| CA-AC-037   | Có ca Đang mở: ghi đơn vào đúng ca đó                                                | sai                                 | Must             | CA-FR-010, CA-BR-004, DON-UC-001                     | ok    |
| CA-AC-038   | Tạo tài khoản nhân viên hợp lệ                                                       | đúng                                | Must             | CA-FR-014, CA-BR-008, CA-UC-003                      | ok    |
| CA-AC-039   | Tên tài khoản 4 và 20 ký tự được nhận                                                | biên                                | Must             | CA-FR-014, CA-BR-008, CA-UC-003                      | ok    |
| CA-AC-040   | Tên tài khoản sai quy tắc bị từ chối                                                 | sai                                 | Must             | CA-FR-014, CA-BR-008, CA-UC-003                      | ok    |
| CA-AC-041   | Tên tài khoản trùng (khác chữ hoa thường) bị từ chối                                 | sai                                 | Must             | CA-FR-014, CA-BR-008, CA-UC-003                      | ok    |
| CA-AC-042   | Chưa chọn vai trò: không tạo                                                         | sai                                 | Must             | CA-FR-014, CA-UC-003                                 | ok    |
| CA-AC-043   | Mật khẩu hợp lệ, hai lần khớp khi tạo tài khoản                                      | đúng                                | Must             | CA-FR-015, CA-BR-008, CA-UC-003                      | ok    |
| CA-AC-044   | Mật khẩu 6 và 50 ký tự được nhận                                                     | biên                                | Must             | CA-FR-015, CA-BR-008, CA-UC-003                      | ok    |
| CA-AC-045   | Mật khẩu 5 và 51 ký tự bị từ chối                                                    | biên                                | Must             | CA-FR-015, CA-BR-008, CA-UC-003                      | ok    |
| CA-AC-046   | Mật khẩu hai lần không khớp bị từ chối                                               | sai                                 | Must             | CA-FR-015, CA-BR-008, CA-UC-003                      | ok    |
| CA-AC-047   | Đặt lại mật khẩu 5 ký tự bị từ chối                                                  | biên                                | Must             | CA-FR-015, CA-BR-008, CA-UC-003                      | ok    |
| CA-AC-048   | Tài khoản mới: Hoạt động, chưa có quyền, ghi người tạo và giờ                        | đúng                                | Must             | CA-FR-016, CA-BR-006, CA-UC-003                      | ok    |
| CA-AC-049   | Tài khoản nhân viên mới làm việc của quản trị: bị từ chối                            | ngoại lệ                            | Must             | CA-FR-016, CA-BR-006, CA-UC-003                      | ok    |
| CA-AC-050   | Khoá tài khoản nhân viên nghỉ                                                        | đúng                                | Must             | CA-FR-017, CA-BR-006, CA-UC-003                      | ok    |
| CA-AC-051   | Sau khi khoá, lịch sử thao tác cũ vẫn tra được                                       | ngoại lệ                            | Must             | CA-FR-017, CA-BR-001, CA-UC-003                      | ok    |
| CA-AC-052   | Sau khi khoá, quyền đã cấp không dùng được                                           | ngoại lệ                            | Must             | CA-FR-017, CA-BR-006, CA-UC-003                      | ok    |
| CA-AC-053   | Khoá Quản trị Hoạt động cuối cùng: từ chối                                           | đúng                                | Must             | CA-FR-018, CA-BR-003, CA-UC-003                      | ok    |
| CA-AC-054   | Còn hai Quản trị Hoạt động: khoá một người được                                      | sai                                 | Must             | CA-FR-018, CA-BR-003, CA-UC-003                      | ok    |
| CA-AC-055   | Quản trị kia đã khoá: không tính, vẫn từ chối                                        | biên                                | Must             | CA-FR-018, CA-BR-003, CA-UC-003                      | ok    |
| CA-AC-056   | Quản trị đặt lại mật khẩu nhân viên                                                  | đúng                                | Must             | CA-FR-019, CA-BR-008, CA-UC-003                      | ok    |
| CA-AC-057   | Sau khi đặt lại, mật khẩu cũ không dùng được                                         | ngoại lệ                            | Must             | CA-FR-019, CA-BR-008, CA-UC-003                      | ok    |
| CA-AC-058   | Đặt lại mà hai lần không khớp: mật khẩu giữ nguyên                                   | sai                                 | Must             | CA-FR-019, CA-BR-008, CA-UC-003                      | ok    |
| CA-AC-059   | Quản trị mở khoá sớm: nhân viên đăng nhập lại ngay                                   | đúng                                | Must             | CA-FR-020, CA-BR-008, CA-UC-003                      | ok    |
| CA-AC-060   | Mở khoá sớm không áp cho tài khoản Đã khoá                                           | ngoại lệ                            | Must             | CA-FR-020, CA-BR-008, CA-UC-003                      | ok    |
| CA-AC-061   | Tìm theo mã đơn                                                                      | đúng                                | Must             | CA-FR-021, CA-BR-001, CA-UC-004                      | ok    |
| CA-AC-062   | Tìm theo mã dòng kho                                                                 | đúng                                | Must             | CA-FR-021, CA-BR-001, CA-UC-004                      | ok    |
| CA-AC-063   | Tìm theo ca được chọn                                                                | đúng                                | Must             | CA-FR-021, CA-BR-001, CA-UC-004                      | ok    |
| CA-AC-064   | Mã không có: báo không có bản ghi                                                    | sai                                 | Must             | CA-FR-021, CA-UC-004                                 | ok    |
| CA-AC-065   | Thao tác của đơn hiện theo thời gian, đủ cột                                         | đúng                                | Must             | CA-FR-022, CA-BR-001, CA-UC-004                      | ok    |
| CA-AC-066   | Thao tác dùng quyền được cấp: hiện tên quyền, giá trị trước và sau                   | ngoại lệ                            | Must             | CA-FR-022, CA-BR-001, CA-UC-004                      | ok    |
| CA-AC-067   | Chịu trách nhiệm cùng: tách người đăng nhập và người chịu trách nhiệm                | ngoại lệ                            | Must             | CA-FR-022, CA-BR-002, CA-UC-004                      | ok    |
| CA-AC-068   | Lọc theo người và khoảng ngày                                                        | đúng                                | Must             | CA-FR-023, CA-BR-001, CA-UC-004                      | ok    |
| CA-AC-069   | Lọc không ra dòng nào: báo không có bản ghi                                          | sai                                 | Must             | CA-FR-023, CA-UC-004                                 | ok    |
| CA-AC-070   | Mốc ngày cuối của khoảng lọc                                                         | biên                                | Must             | CA-FR-023, CA-UC-004                                 | ok    |
| CA-AC-071   | Ghi khoản chi sinh dòng nhật ký đủ trường                                            | đúng                                | Must             | CA-FR-024, CA-BR-001, CA-UC-004                      | ok    |
| CA-AC-072   | Mất mạng: giờ nhật ký là giờ máy lúc thao tác                                        | ngoại lệ                            | Must             | CA-FR-024, CA-BR-001                                 | ok    |
| CA-AC-073   | Không ghi được nhật ký: không lưu thao tác                                           | ngoại lệ                            | Must             | CA-FR-024, CA-BR-001                                 | ok    |
| CA-AC-074   | Chọn loại thao tác: hiện danh sách lý do và cài đặt bắt buộc                         | đúng                                | Must             | CA-FR-025, CA-BR-005, CA-UC-005                      | ok    |
| CA-AC-075   | Mới cài: mọi loại đang bật bắt buộc                                                  | biên                                | Must             | CA-FR-025, CA-BR-005, CA-UC-005                      | ok    |
| CA-AC-076   | Thêm lý do vào một loại                                                              | đúng                                | Must             | CA-FR-026, CA-BR-005, CA-UC-005                      | ok    |
| CA-AC-077   | Sửa tên lý do                                                                        | đúng                                | Must             | CA-FR-026, CA-BR-005, CA-UC-005                      | ok    |
| CA-AC-078   | Tắt bắt buộc lý do "trả sau": cho trả sau không cần lý do                            | đúng                                | Must             | CA-FR-026, CA-BR-005, CA-UC-005                      | ok    |
| CA-AC-079   | Lý do đã ngừng dùng không còn để chọn                                                | ngoại lệ                            | Must             | CA-FR-026, CA-BR-005, CA-UC-005                      | ok    |
| CA-AC-080   | Tên lý do mới không trùng được lưu                                                   | đúng                                | Must             | CA-FR-027, CA-BR-005, CA-UC-005                      | ok    |
| CA-AC-081   | Trùng tên với lý do của loại khác: được lưu                                          | biên                                | Must             | CA-FR-027, CA-BR-005, CA-UC-005                      | ok    |
| CA-AC-082   | Tên lý do trống bị từ chối                                                           | sai                                 | Must             | CA-FR-027, CA-BR-005, CA-UC-005                      | ok    |
| CA-AC-083   | Tên lý do trùng trong cùng loại bị từ chối                                           | sai                                 | Must             | CA-FR-027, CA-BR-005, CA-UC-005                      | ok    |
| CA-AC-084   | Tắt bắt buộc lý do lệch quỹ: từ chối                                                 | đúng                                | Must             | CA-FR-028, TT-BR-004, CA-UC-005                      | ok    |
| CA-AC-085   | Tắt bắt buộc 4 loại luôn bắt buộc còn lại: từ chối                                   | đúng                                | Must             | CA-FR-028, CA-BR-005, KHO-BR-002, CA-UC-005          | ok    |
| CA-AC-086   | Tắt bắt buộc loại không khoá ("tặng"): được                                          | sai                                 | Must             | CA-FR-028, CA-BR-005, CA-UC-005                      | ok    |
| CA-AC-087   | Lưu đổi tên lý do ghi người, giờ, trước và sau                                       | đúng                                | Must             | CA-FR-029, CA-BR-005, CA-UC-005                      | ok    |
| CA-AC-088   | Dòng đã ghi giữ tên lý do cũ sau khi đổi tên                                         | ngoại lệ                            | Must             | CA-FR-029, CA-BR-005, CA-UC-005                      | ok    |
| CA-AC-089   | Huỷ món chọn lý do trong danh sách                                                   | đúng                                | Must             | CA-FR-030, CA-BR-005                                 | ok    |
| CA-AC-090   | Huỷ món chưa chọn lý do: không ghi                                                   | sai                                 | Must             | CA-FR-030, CA-BR-005                                 | ok    |
| CA-AC-091   | Chọn "Khác" không ghi chú: không ghi                                                 | ngoại lệ                            | Must             | CA-FR-030, CA-BR-005                                 | ok    |
| CA-AC-092   | Chọn "Khác" có ghi chú: ghi được                                                     | đúng                                | Must             | CA-FR-030, CA-BR-005                                 | ok    |
| CA-AC-093   | Dòng điều chỉnh kho chưa chọn lý do: không ghi                                       | sai                                 | Must             | CA-FR-030, CA-BR-005, KHO-UC-003                     | ok    |
| CA-AC-094   | Hiện 17 quyền và trạng thái của một nhân viên                                        | đúng                                | Must             | CA-FR-031, CA-BR-003, CA-UC-006                      | ok    |
| CA-AC-095   | Danh sách quyền không có việc riêng quản trị và báo hết                              | sai                                 | Must             | CA-FR-031, CA-BR-007, CA-UC-006                      | ok    |
| CA-AC-096   | Nhân viên mới: cả 17 quyền đang tắt, gồm việc 14                                     | biên                                | Must             | CA-FR-031, CA-BR-006, CA-UC-006                      | ok    |
| CA-AC-097   | Bật việc 14: hiện cảnh báo thấy tiền vốn                                             | ngoại lệ                            | Must             | CA-FR-031, CA-BR-010, CA-UC-006                      | ok    |
| CA-AC-098   | Cấp quyền: ghi dòng cấp và có hiệu lực ngay sau khi lưu                              | đúng                                | Must             | CA-FR-032, CA-BR-006, CA-UC-006                      | ok    |
| CA-AC-099   | Thu hồi quyền người đang đăng nhập: thao tác sau bị từ chối, việc cũ giữ nguyên      | ngoại lệ                            | Must             | CA-FR-032, CA-BR-006, CA-UC-006                      | ok    |
| CA-AC-100   | Quyền không tự hết hạn                                                               | biên                                | Must             | CA-FR-032, CA-BR-006, CA-UC-006                      | ok    |
| CA-AC-101   | Nhân viên không có việc 2 sửa giá: từ chối, ghi nhật ký                              | đúng                                | Must             | CA-FR-033, CA-BR-003, MENU-UC-001                    | ok    |
| CA-AC-102   | Nhân viên có việc 2 sửa giá: được                                                    | sai                                 | Must             | CA-FR-033, CA-BR-003, MENU-UC-001                    | ok    |
| CA-AC-103   | Quản trị không cần cấp quyền vẫn sửa giá được                                        | ngoại lệ                            | Must             | CA-FR-033, CA-BR-003, MENU-UC-001                    | ok    |
| CA-AC-104   | Chịu trách nhiệm cùng không mượn quyền người kia                                     | ngoại lệ                            | Must             | CA-FR-033, CA-BR-006, MENU-UC-001                    | ok    |
| CA-AC-105   | Không có việc 15 xem lịch sử thao tác: từ chối                                       | đúng                                | Must             | CA-FR-033, CA-BR-003, CA-UC-004                      | ok    |
| CA-AC-106   | Không có việc 10 cấu hình lý do: từ chối                                             | đúng                                | Must             | CA-FR-033, CA-BR-003, CA-UC-005                      | ok    |
| CA-AC-107   | Nhân viên có đủ 17 quyền cấp quyền: từ chối                                          | đúng                                | Must             | CA-FR-034, CA-BR-007, CA-UC-006                      | ok    |
| CA-AC-108   | Nhân viên làm các việc riêng quản trị còn lại: từ chối                               | đúng                                | Must             | CA-FR-034, CA-BR-007, CA-UC-003                      | ok    |
| CA-AC-109   | Có việc 11 xem danh sách nhưng không đánh dấu "đã xem"                               | ngoại lệ                            | Must             | CA-FR-034, CA-BR-007                                 | ok    |
| CA-AC-110   | Quản trị sửa mẫu phiếu in được                                                       | sai                                 | Must             | CA-FR-034, CA-BR-007, DON-UC-006                     | ok    |
| CA-AC-111   | Nhân viên tự đổi mật khẩu mình không bị chặn                                         | ngoại lệ                            | Must             | CA-FR-034, CA-BR-009                                 | ok    |
| CA-AC-112   | Nhập hàng không có việc 14: thấy số lượng và tổng tiền, không thấy đơn giá           | đúng                                | Must             | CA-FR-036, CA-BR-010, KHO-UC-001                     | ok    |
| CA-AC-113   | Đối soát không có việc 14: thấy chênh lượng, không thấy chênh tiền                   | đúng                                | Must             | CA-FR-036, CA-BR-010, KHO-UC-004                     | ok    |
| CA-AC-114   | Danh sách dùng ngoài công thức không có việc 14: chỉ lượng và số ly                  | đúng                                | Must             | CA-FR-036, CA-BR-010, KHO-UC-003                     | ok    |
| CA-AC-115   | Nhân viên có việc 14 thấy tiền vốn ở mọi màn                                         | ngoại lệ                            | Must             | CA-FR-036, CA-BR-010, CA-UC-006                      | ok    |
| CA-AC-116   | Quản trị thấy giá vốn và lãi gộp món                                                 | ngoại lệ                            | Must             | CA-FR-036, CA-BR-010, MENU-UC-003                    | ok    |
| CA-AC-117   | Việc 14 bị thu hồi: thao tác sau không còn thấy tiền vốn                             | biên                                | Must             | CA-FR-036, CA-BR-010, CA-BR-006                      | ok    |
| CA-AC-118   | Không có việc 14 vẫn thấy giá bán, tiền đơn, tiền mặt dự kiến                        | ngoại lệ                            | Must             | CA-FR-036, CA-BR-010                                 | ok    |
| KHO-AC-001  | Ghi dòng nhập hàng thường vào phiếu                                                  | đúng                                | Must             | KHO-FR-001, KHO-UC-001                               | ok    |
| KHO-AC-002  | Ghi dòng trái cây có đếm trái và cân                                                 | đúng                                | Must             | KHO-FR-001, KHO-BR-005, KHO-UC-001                   | ok    |
| KHO-AC-003  | Trái cây mua theo kg không đếm: để trống số trái                                     | ngoại lệ                            | Must             | KHO-FR-001, KHO-BR-005, KHO-UC-001                   | ok    |
| KHO-AC-004  | Dòng trái cây thiếu tổng khối lượng cân bị từ chối                                   | sai                                 | Must             | KHO-FR-001, KHO-BR-005, KHO-UC-001                   | ok    |
| KHO-AC-005  | Người không có việc 8 không ghi được phiếu nhập                                      | sai                                 | Must             | KHO-FR-001, CA-BR-003, KHO-UC-001                    | ok    |
| KHO-AC-006  | Số lượng và tiền dương được nhận                                                     | đúng                                | Must             | KHO-FR-002, KHO-BR-004, KHO-UC-001                   | ok    |
| KHO-AC-007  | Số lượng bằng 0 bị từ chối                                                           | biên                                | Must             | KHO-FR-002, KHO-BR-004, KHO-UC-001                   | ok    |
| KHO-AC-008  | Tổng tiền bằng 0đ bị từ chối                                                         | biên                                | Must             | KHO-FR-002, KHO-BR-004, KHO-UC-001                   | ok    |
| KHO-AC-009  | Số lượng âm bị từ chối                                                               | sai                                 | Must             | KHO-FR-002, KHO-BR-004, KHO-UC-001                   | ok    |
| KHO-AC-010  | Quy đổi túi cà phê ra g                                                              | đúng                                | Must             | KHO-FR-003, KHO-BR-004, KHO-UC-001                   | ok    |
| KHO-AC-011  | Quy đổi số lượng mua có số lẻ                                                        | biên                                | Must             | KHO-FR-003, KHO-BR-004, KHO-UC-001                   | ok    |
| KHO-AC-012  | Trái cây: lượng gốc là khối lượng cân, không theo hệ số trái                         | ngoại lệ                            | Must             | KHO-FR-003, KHO-BR-005, KHO-UC-001                   | ok    |
| KHO-AC-013  | Đơn vị mua đã có hệ số được nhận                                                     | đúng                                | Must             | KHO-FR-004, KHO-BR-004, KHO-UC-001                   | ok    |
| KHO-AC-014  | Đơn vị mua chưa có hệ số bị từ chối                                                  | sai                                 | Must             | KHO-FR-004, KHO-BR-004, KHO-UC-001                   | ok    |
| KHO-AC-015  | Hệ số của mặt hàng khác không dùng chung                                             | sai                                 | Must             | KHO-FR-004, KHO-BR-004, KHO-UC-001                   | ok    |
| KHO-AC-016  | Quản trị khai hệ số quy đổi mới rồi ghi tiếp dòng                                    | đúng                                | Must             | KHO-FR-005, KHO-BR-004, KHO-UC-001                   | ok    |
| KHO-AC-017  | Hệ số bằng 0 bị từ chối                                                              | biên                                | Must             | KHO-FR-005, KHO-BR-004, KHO-UC-001                   | ok    |
| KHO-AC-018  | Người không có việc 6 không khai được hệ số                                          | sai                                 | Must             | KHO-FR-005, CA-BR-003, KHO-UC-001                    | ok    |
| KHO-AC-019  | Quản trị thấy lượng quy đổi và đơn giá trước khi xác nhận                            | đúng                                | Must             | KHO-FR-006, KHO-BR-004, CA-BR-010, KHO-UC-001        | ok    |
| KHO-AC-020  | Người có việc 14 thấy đơn giá theo đơn vị gốc                                        | đúng                                | Must             | KHO-FR-006, CA-BR-010, KHO-UC-001                    | ok    |
| KHO-AC-021  | Người có việc 8, không có việc 14: chỉ thấy lượng quy đổi                            | ngoại lệ                            | Must             | KHO-FR-006, CA-BR-010, KHO-UC-001                    | ok    |
| KHO-AC-022  | Xác nhận phiếu: mỗi dòng thành một lô, tồn tăng đúng lượng gốc                       | đúng                                | Must             | KHO-FR-007, KHO-BR-004, KHO-BR-001, KHO-UC-001       | ok    |
| KHO-AC-023  | Hai dòng cùng mặt hàng trong một phiếu thành hai lô                                  | biên                                | Must             | KHO-FR-007, KHO-BR-004, MENU-BR-004, KHO-UC-001      | ok    |
| KHO-AC-024  | Mất điện khi đang ghi phiếu: không có nửa phiếu                                      | sai                                 | Must             | KHO-FR-007, KHO-BR-001, KHO-UC-001                   | ok    |
| KHO-AC-025  | Phiếu nhập trả bằng quỹ ca gắn với khoản chi                                         | đúng                                | Must             | KHO-FR-008, KHO-UC-001, TT-UC-001                    | ok    |
| KHO-AC-026  | Tiền mua không lấy từ quỹ ca: phiếu không có khoản chi                               | ngoại lệ                            | Must             | KHO-FR-008, KHO-UC-001                               | ok    |
| KHO-AC-027  | Nhập nhầm lượng: sửa bằng dòng điều chỉnh âm                                         | đúng                                | Must             | KHO-FR-010, KHO-BR-001, KHO-UC-001                   | ok    |
| KHO-AC-028  | Sửa tổng tiền dòng nhập khi lô chưa dùng, giá lô tính lại                            | đúng                                | Must             | KHO-FR-010, KHO-BR-001, KHO-UC-001                   | ok    |
| KHO-AC-029  | Lô đã pha nhiều ly: khoá sửa tổng tiền                                               | ngoại lệ                            | Must             | KHO-FR-010, KHO-BR-001, KHO-UC-001                   | ok    |
| KHO-AC-030  | Lô chỉ có một dòng hao hụt cũng tính là đã dùng                                      | biên                                | Must             | KHO-FR-010, KHO-BR-001, KHO-UC-001                   | ok    |
| KHO-AC-031  | Dòng điều chỉnh thiếu lý do không ghi được, kể cả quản trị                           | sai                                 | Must             | KHO-FR-010, KHO-BR-001, CA-BR-005, KHO-UC-001        | ok    |
| KHO-AC-032  | Không ai sửa hay xoá trực tiếp dòng kho đã ghi                                       | sai                                 | Must             | KHO-FR-010, KHO-BR-001, CA-BR-003, KHO-UC-001        | ok    |
| KHO-AC-033  | Món xong: ghi dòng dùng từng nguyên liệu × số lượng                                  | đúng                                | Must             | KHO-FR-011, KHO-BR-006, DON-UC-002                   | ok    |
| KHO-AC-034  | Tuỳ chọn "ít ngọt" giảm lượng trừ                                                    | đúng                                | Must             | KHO-FR-011, KHO-BR-006, MENU-BR-006, DON-UC-002      | ok    |
| KHO-AC-035  | Thay nguyên liệu: trừ nguyên liệu thay, không trừ nguyên liệu gốc                    | ngoại lệ                            | Must             | KHO-FR-011, KHO-BR-006, DON-BR-008, DON-UC-002       | ok    |
| KHO-AC-036  | Lượng sau gia giảm âm thì lấy 0, không ghi dòng âm                                   | biên                                | Must             | KHO-FR-011, KHO-BR-006, DON-UC-002                   | ok    |
| KHO-AC-037  | Dòng tặng 0đ vẫn trừ kho đủ công thức                                                | ngoại lệ                            | Must             | KHO-FR-011, KHO-BR-006, DON-BR-006, DON-UC-002       | ok    |
| KHO-AC-038  | Ly làm lại trừ kho khi đánh dấu xong, gắn đơn gốc                                    | ngoại lệ                            | Must             | KHO-FR-011, KHO-BR-006, DON-BR-007, DON-UC-002       | ok    |
| KHO-AC-039  | Công thức sửa sau lúc bán: trừ theo phiên bản lúc bán                                | ngoại lệ                            | Must             | KHO-FR-011, KHO-BR-006, MENU-BR-003, DON-UC-002      | ok    |
| KHO-AC-040  | Món huỷ trước khi xong không trừ kho                                                 | sai                                 | Must             | KHO-FR-011, KHO-BR-006, DON-UC-002                   | ok    |
| KHO-AC-041  | Nguyên liệu tự kiểm soát (đá) không có dòng dùng                                     | đúng                                | Must             | KHO-FR-012, KHO-BR-016, DON-UC-002                   | ok    |
| KHO-AC-042  | Nguyên liệu có lượng 0 sau gia giảm không có dòng dùng                               | đúng                                | Must             | KHO-FR-012, KHO-BR-006, DON-UC-002                   | ok    |
| KHO-AC-043  | Nguyên liệu bị bỏ không có dòng dùng                                                 | ngoại lệ                            | Must             | KHO-FR-012, KHO-BR-006, DON-BR-008, DON-UC-002       | ok    |
| KHO-AC-044  | Nguyên liệu theo định lượng vẫn bị trừ                                               | sai                                 | Must             | KHO-FR-012, KHO-BR-016, DON-UC-002                   | ok    |
| KHO-AC-045  | Công thức theo trái đổi ra g bằng bình quân lô đang dùng                             | đúng                                | Must             | KHO-FR-013, KHO-BR-005, DON-UC-002                   | ok    |
| KHO-AC-046  | Lô cũ hết: dùng bình quân của lô kế tiếp                                             | biên                                | Must             | KHO-FR-013, KHO-BR-005, MENU-BR-004, DON-UC-002      | ok    |
| KHO-AC-047  | Lô đang dùng không đếm trái: dùng lô gần nhất có đếm                                 | ngoại lệ                            | Must             | KHO-FR-013, KHO-BR-005, DON-UC-002                   | ok    |
| KHO-AC-048  | Chưa có lô nào đếm trái: báo quản trị, ghi dòng chờ xem                              | sai                                 | Must             | KHO-FR-013, KHO-BR-005, DON-UC-002                   | ok    |
| KHO-AC-049  | Ghi dùng thêm nguyên liệu cho một đơn, có lý do                                      | đúng                                | Must             | KHO-FR-014, KHO-BR-007, KHO-UC-003                   | ok    |
| KHO-AC-050  | Ghi món bị bỏ trước khi xong                                                         | đúng                                | Must             | KHO-FR-014, KHO-BR-007, KHO-UC-003                   | ok    |
| KHO-AC-051  | Số lượng hao hụt bằng 0 bị từ chối                                                   | biên                                | Must             | KHO-FR-014, KHO-BR-007, KHO-UC-003                   | ok    |
| KHO-AC-052  | Không chọn được nguyên liệu tự kiểm soát                                             | sai                                 | Must             | KHO-FR-014, KHO-BR-016, KHO-UC-003                   | ok    |
| KHO-AC-053  | Thiếu lý do khi loại đang bật bắt buộc                                               | sai                                 | Must             | KHO-FR-014, KHO-BR-007, CA-BR-005, KHO-UC-003        | ok    |
| KHO-AC-054  | Món bị bỏ: tính lượng theo công thức thực và giá trị                                 | đúng                                | Must             | KHO-FR-015, KHO-BR-006, MENU-BR-004, KHO-UC-003      | ok    |
| KHO-AC-055  | Người có việc 14 thấy giá trị hao hụt                                                | đúng                                | Must             | KHO-FR-015, CA-BR-010, KHO-UC-003                    | ok    |
| KHO-AC-056  | Người không có việc 14 chỉ thấy lượng                                                | ngoại lệ                            | Must             | KHO-FR-015, CA-BR-010, KHO-UC-003                    | ok    |
| KHO-AC-057  | Giá trị tính theo lô cũ nhất còn tồn                                                 | biên                                | Must             | KHO-FR-015, MENU-BR-004, KHO-UC-003                  | ok    |
| KHO-AC-058  | Ghi dòng trừ kho đủ trường, tồn giảm                                                 | đúng                                | Must             | KHO-FR-016, KHO-BR-001, KHO-UC-003                   | ok    |
| KHO-AC-059  | Không có đơn liên quan vẫn ghi được                                                  | ngoại lệ                            | Must             | KHO-FR-016, KHO-BR-001, KHO-UC-003                   | ok    |
| KHO-AC-060  | Dòng trừ kho đã ghi không sửa trực tiếp được                                         | sai                                 | Must             | KHO-FR-016, KHO-BR-001, KHO-UC-003                   | ok    |
| KHO-AC-061  | Dòng dùng ngoài công thức vào danh sách riêng                                        | đúng                                | Must             | KHO-FR-017, KHO-BR-008, KHO-UC-003                   | ok    |
| KHO-AC-062  | Dòng tặng 0đ vào danh sách riêng                                                     | đúng                                | Must             | KHO-FR-017, KHO-BR-008, DON-BR-006, KHO-UC-003       | ok    |
| KHO-AC-063  | Bản ghi làm lại vào danh sách riêng                                                  | đúng                                | Must             | KHO-FR-017, KHO-BR-008, DON-BR-007, KHO-UC-003       | ok    |
| KHO-AC-064  | Nhiều dòng trong ngày vẫn không chặn việc ghi                                        | ngoại lệ                            | Must             | KHO-FR-017, KHO-BR-008, KHO-UC-003                   | ok    |
| KHO-AC-065  | Dòng dùng theo công thức của ly bán thường không vào danh sách                       | sai                                 | Must             | KHO-FR-017, KHO-BR-008, KHO-UC-003                   | ok    |
| KHO-AC-066  | Không còn món Chờ pha: bắt đầu đối soát được                                         | đúng                                | Must             | KHO-FR-018, KHO-BR-011, KHO-UC-004                   | ok    |
| KHO-AC-067  | Còn món Chờ pha: từ chối bắt đầu đối soát                                            | sai                                 | Must             | KHO-FR-018, KHO-BR-011, KHO-UC-004                   | ok    |
| KHO-AC-068  | Chỉ còn một ly làm lại chờ pha cũng bị từ chối                                       | ngoại lệ                            | Must             | KHO-FR-018, KHO-BR-011, KHO-UC-004                   | ok    |
| KHO-AC-069  | Món Chờ pha cuối cùng vừa huỷ: bắt đầu được                                          | biên                                | Must             | KHO-FR-018, KHO-BR-011, KHO-UC-004                   | ok    |
| KHO-AC-070  | Danh sách đếm theo mặt hàng và tần suất đã cấu hình                                  | đúng                                | Must             | KHO-FR-019, KHO-BR-012, KHO-UC-004                   | ok    |
| KHO-AC-071  | Thêm mặt hàng ngoài danh sách                                                        | ngoại lệ                            | Must             | KHO-FR-019, KHO-BR-012, KHO-UC-004                   | ok    |
| KHO-AC-072  | Đếm toàn bộ: không gồm nguyên liệu tự kiểm soát                                      | ngoại lệ                            | Must             | KHO-FR-019, KHO-BR-016, KHO-UC-004                   | ok    |
| KHO-AC-073  | Không thêm được nguyên liệu tự kiểm soát vào danh sách đếm                           | sai                                 | Must             | KHO-FR-019, KHO-BR-016, KHO-UC-004                   | ok    |
| KHO-AC-074  | Số đếm theo đơn vị gốc: tính chênh lệch thiếu                                        | đúng                                | Must             | KHO-FR-020, KHO-BR-011, KHO-UC-004                   | ok    |
| KHO-AC-075  | Số đếm theo đơn vị mua có số lẻ: quy đổi rồi tính chênh                              | đúng                                | Must             | KHO-FR-020, KHO-BR-011, KHO-BR-004, KHO-UC-004       | ok    |
| KHO-AC-076  | Số đếm có 2 chữ số thập phân bị từ chối                                              | biên                                | Must             | KHO-FR-020, KHO-BR-011, KHO-UC-004                   | ok    |
| KHO-AC-077  | Tồn tính 0, đếm được 12,5 g: chênh dương                                             | biên                                | Must             | KHO-FR-020, KHO-BR-011, KHO-UC-004                   | ok    |
| KHO-AC-078  | Số đếm âm bị từ chối                                                                 | sai                                 | Must             | KHO-FR-020, KHO-BR-011, KHO-UC-004                   | ok    |
| KHO-AC-079  | Chênh tính theo tồn tính tại giờ đếm, không theo giờ xác nhận                        | ngoại lệ                            | Must             | KHO-FR-020, KHO-BR-011, KHO-UC-004                   | ok    |
| KHO-AC-080  | Sữa tươi lệch vượt mức % tồn tính thì được đánh dấu vượt mức                         | đúng                                | Must             | KHO-FR-021, KHO-BR-015, KHO-BR-002, KHO-UC-004       | ok    |
| KHO-AC-081  | Chênh lệch bằng đúng mức cho phép thì không đánh dấu                                 | biên                                | Must             | KHO-FR-021, KHO-BR-002, KHO-BR-015                   | ok    |
| KHO-AC-082  | Chênh lệch lớn hơn mức cho phép 0,1 thì đánh dấu                                     | biên                                | Must             | KHO-FR-021, KHO-BR-002, KHO-BR-015                   | ok    |
| KHO-AC-083  | Tồn tính bằng 0 với kiểu % tồn tính thì mức bằng 0, mọi chênh khác 0 đều đánh dấu    | ngoại lệ                            | Must             | KHO-FR-021, KHO-BR-015                               | ok    |
| KHO-AC-084  | Mức kiểu % lượng đã dùng tính theo lượng dùng trong kỳ                               | đúng                                | Must             | KHO-FR-021, KHO-BR-015, KHO-UC-004                   | ok    |
| KHO-AC-085  | Mức kiểu lượng cố định 2 cái, ly nhựa lệch 3 cái thì đánh dấu                        | đúng                                | Must             | KHO-FR-021, KHO-BR-015, KHO-BR-002                   | ok    |
| KHO-AC-086  | Mọi mặt hàng vượt mức đã có lý do thì xác nhận đối soát được                         | đúng                                | Must             | KHO-FR-022, KHO-BR-002, KHO-UC-004                   | ok    |
| KHO-AC-087  | Còn mặt hàng vượt mức chưa có lý do thì không xác nhận được                          | sai                                 | Must             | KHO-FR-022, KHO-BR-002, KHO-UC-004                   | ok    |
| KHO-AC-088  | Chênh lệch trong mức không có lý do vẫn xác nhận được                                | ngoại lệ                            | Must             | KHO-FR-022, KHO-BR-002                               | ok    |
| KHO-AC-089  | Quản trị tắt bắt buộc lý do loại "chênh lệch đối soát" vẫn bị chặn khi vượt mức      | ngoại lệ                            | Must             | KHO-FR-022, KHO-BR-002, CA-BR-005                    | ok    |
| KHO-AC-090  | Đối soát xác nhận ghi dòng điều chỉnh âm bằng đúng chênh, dòng cũ giữ nguyên         | đúng                                | Must             | KHO-FR-023, KHO-BR-011, KHO-BR-001, KHO-UC-004       | ok    |
| KHO-AC-091  | Đếm dư ghi dòng điều chỉnh dương                                                     | đúng                                | Must             | KHO-FR-023, KHO-BR-011                               | ok    |
| KHO-AC-092  | Chênh lệch bằng 0 thì không ghi dòng điều chỉnh                                      | ngoại lệ                            | Must             | KHO-FR-023, KHO-BR-011                               | ok    |
| KHO-AC-093  | Biên bản đối soát lưu khoảng thời gian, số liệu, mức đã dùng, lý do, người, giờ      | đúng                                | Must             | KHO-FR-024, KHO-BR-011, KHO-BR-012, KHO-UC-004       | ok    |
| KHO-AC-094  | Không mặt hàng nào lệch thì lưu biên bản không lệch                                  | ngoại lệ                            | Must             | KHO-FR-024, KHO-UC-004                               | ok    |
| KHO-AC-095  | Mới cài, nhóm sữa hiện mức khởi điểm % tồn tính 5,0                                  | đúng                                | Must             | KHO-FR-027, KHO-BR-015, KHO-UC-008                   | ok    |
| KHO-AC-096  | Nguyên liệu tự kiểm soát không hiện giá trị mức                                      | ngoại lệ                            | Must             | KHO-FR-027, KHO-BR-016                               | ok    |
| KHO-AC-097  | Nguyên liệu có mức riêng thì hiện mức riêng thay mức nhóm                            | ngoại lệ                            | Must             | KHO-FR-027, KHO-BR-015                               | ok    |
| KHO-AC-098  | Lưu mức kiểu % lượng đã dùng giá trị 3,5                                             | đúng                                | Must             | KHO-FR-028, KHO-BR-015, KHO-UC-008                   | ok    |
| KHO-AC-099  | Giá trị 0 được nhận                                                                  | biên                                | Must             | KHO-FR-028, KHO-BR-015                               | ok    |
| KHO-AC-100  | Giá trị âm −0,1 bị từ chối                                                           | sai                                 | Must             | KHO-FR-028, KHO-BR-015, KHO-UC-008                   | ok    |
| KHO-AC-101  | Giá trị không phải số bị từ chối                                                     | sai                                 | Must             | KHO-FR-028, KHO-UC-008                               | ok    |
| KHO-AC-102  | Lưu mức mới ghi người, giờ, giá trị trước và sau                                     | đúng                                | Must             | KHO-FR-029, KHO-BR-015, KHO-UC-008                   | ok    |
| KHO-AC-103  | Mức mới áp cho lần đối soát sau, biên bản cũ giữ mức đã dùng                         | ngoại lệ                            | Must             | KHO-FR-029, KHO-BR-015                               | ok    |
| KHO-AC-104  | Nhân viên không có việc 7 không lưu được mức                                         | sai                                 | Must             | KHO-FR-029, CA-BR-003, KHO-UC-008                    | ok    |
| KHO-AC-105  | Mức riêng của sữa tươi được dùng thay mức nhóm khi đối soát                          | đúng                                | Must             | KHO-FR-030, KHO-BR-015, KHO-UC-008                   | ok    |
| KHO-AC-106  | Nguyên liệu cùng nhóm không có mức riêng vẫn dùng mức nhóm                           | ngoại lệ                            | Must             | KHO-FR-030, KHO-BR-015                               | ok    |
| KHO-AC-107  | Đặt Đá loại "nhân viên tự kiểm soát" với đơn vị báo và đầu kỳ                        | đúng                                | Must             | KHO-FR-031, KHO-BR-016, KHO-UC-008                   | ok    |
| KHO-AC-108  | Đổi cách kiểm soát chỉ áp từ lúc lưu, dòng kho cũ giữ nguyên                         | ngoại lệ                            | Must             | KHO-FR-031, KHO-BR-016                               | ok    |
| KHO-AC-109  | Số còn đầu kỳ âm bị từ chối                                                          | sai                                 | Must             | KHO-FR-031, KHO-BR-016                               | ok    |
| KHO-AC-110  | Danh sách báo cuối ngày có đơn vị mua, đầu kỳ, nhập trong kỳ                         | đúng                                | Must             | KHO-FR-032, KHO-BR-017, KHO-UC-009                   | ok    |
| KHO-AC-111  | Nguyên liệu theo định lượng không có trong danh sách báo cuối ngày                   | ngoại lệ                            | Must             | KHO-FR-032, KHO-BR-016                               | ok    |
| KHO-AC-112  | Nhận số còn, chưa hết, đã dùng hợp lệ                                                | đúng                                | Must             | KHO-FR-033, KHO-BR-017, KHO-UC-009                   | ok    |
| KHO-AC-113  | Số còn 0 kèm "đã hết" được nhận                                                      | biên                                | Must             | KHO-FR-033, KHO-BR-017                               | ok    |
| KHO-AC-114  | "Đã hết" mà số còn 0,5 bị từ chối                                                    | sai                                 | Must             | KHO-FR-033, KHO-BR-017, KHO-UC-009                   | ok    |
| KHO-AC-115  | Số còn 0 mà không đánh dấu "đã hết" bị từ chối                                       | sai                                 | Must             | KHO-FR-033, KHO-BR-017                               | ok    |
| KHO-AC-116  | Số đã dùng âm bị từ chối                                                             | sai                                 | Must             | KHO-FR-033, KHO-BR-017, KHO-UC-009                   | ok    |
| KHO-AC-117  | Số báo không khớp đầu kỳ + nhập − còn thì hiện chênh, vẫn cho lưu                    | đúng                                | Must             | KHO-FR-034, KHO-BR-018, KHO-UC-009                   | ok    |
| KHO-AC-118  | Số báo khớp thì không hiện chênh                                                     | ngoại lệ                            | Must             | KHO-FR-034, KHO-BR-018                               | ok    |
| KHO-AC-119  | Lần báo đầu tiên lấy đầu kỳ là số còn lúc đặt loại                                   | ngoại lệ                            | Must             | KHO-FR-034, KHO-BR-018, KHO-BR-016                   | ok    |
| KHO-AC-120  | Số còn lớn hơn đầu kỳ + nhập thì cảnh báo, vẫn lưu kèm ghi chú                       | đúng                                | Must             | KHO-FR-035, KHO-BR-018, KHO-UC-009                   | ok    |
| KHO-AC-121  | Số còn bằng đúng đầu kỳ + nhập thì không cảnh báo                                    | biên                                | Must             | KHO-FR-035, KHO-BR-018                               | ok    |
| KHO-AC-122  | Lưu lần báo có chênh ghi dòng dùng và dòng điều chỉnh, tồn bằng số còn               | đúng                                | Must             | KHO-FR-036, KHO-BR-018, KHO-BR-001, KHO-UC-009       | ok    |
| KHO-AC-123  | Lưu lần báo chênh 0 chỉ ghi dòng dùng                                                | ngoại lệ                            | Must             | KHO-FR-036, KHO-BR-018                               | ok    |
| KHO-AC-124  | Chốt ca khi còn nguyên liệu chưa báo thì hiện nhắc                                   | đúng                                | Must             | KHO-FR-039, KHO-BR-017, KHO-UC-009, TT-UC-002        | ok    |
| KHO-AC-125  | Nhân viên bỏ qua nhắc vẫn chốt được ca                                               | ngoại lệ                            | Must             | KHO-FR-039, KHO-BR-017, TT-UC-002                    | ok    |
| KHO-AC-126  | Đã báo trong ca thì chốt ca không nhắc                                               | ngoại lệ                            | Must             | KHO-FR-039, KHO-BR-017                               | ok    |
| KHO-AC-127  | Ngày quán nghỉ không tính là thiếu báo                                               | ngoại lệ                            | Must             | KHO-FR-039, KHO-BR-017                               | ok    |
| KHO-AC-128  | Người có việc 9 thấy số đếm khi chốt ca đang chờ xác nhận                            | đúng                                | Must             | KHO-FR-054, KHO-BR-019, KHO-UC-004                   | ok    |
| KHO-AC-129  | Nguyên liệu có 2 lần đếm chờ thì chỉ hiện lần mới nhất                               | ngoại lệ                            | Must             | KHO-FR-054, KHO-BR-019                               | ok    |
| KHO-AC-130  | Người không có việc 9 không thấy danh sách chờ xác nhận                              | sai                                 | Must             | KHO-FR-054, KHO-BR-019, CA-BR-003                    | ok    |
| KHO-AC-131  | Không còn số đếm chờ thì báo hết                                                     | biên                                | Must             | KHO-FR-054, KHO-BR-019                               | ok    |
| KHO-AC-132  | Xác nhận số đếm ghi điều chỉnh theo tồn tính tại giờ đếm                             | đúng                                | Must             | KHO-FR-055, KHO-BR-019, KHO-BR-011, KHO-UC-004       | ok    |
| KHO-AC-133  | Xác nhận chỉ dùng số đếm mới nhất, số đếm cũ hơn thành "không dùng"                  | ngoại lệ                            | Must             | KHO-FR-055, KHO-BR-019                               | ok    |
| KHO-AC-134  | Số đếm chưa xác nhận thì tồn không đổi                                               | sai                                 | Must             | KHO-FR-055, KHO-BR-019, KHO-BR-011                   | ok    |
| KHO-AC-135  | Quản trị thấy chênh đối soát quy ra tiền                                             | đúng                                | Must             | KHO-FR-056, CA-BR-010, KHO-BR-011, KHO-UC-004        | ok    |
| KHO-AC-136  | Nhân viên có việc 9 và việc 14 thấy chênh quy ra tiền                                | đúng                                | Must             | KHO-FR-056, CA-BR-010                                | ok    |
| KHO-AC-137  | Nhân viên có việc 9 không có việc 14 chỉ thấy lượng chênh                            | sai                                 | Must             | KHO-FR-056, CA-BR-010                                | ok    |
| KHO-AC-138  | Quản trị xem lại phiếu nhập cũ                                                       | đúng                                | Must             | KHO-FR-057, KHO-UC-001                               | ok    |
| KHO-AC-139  | Sửa tổng tiền dòng nhập có lô chưa dùng, giá lô tính lại                             | đúng                                | Must             | KHO-FR-057, KHO-BR-001, KHO-UC-001                   | ok    |
| KHO-AC-140  | Lô đã dùng thì khoá sửa tổng tiền                                                    | sai                                 | Must             | KHO-FR-057, KHO-BR-001, KHO-UC-001                   | ok    |
| KHO-AC-141  | Lô mới bị trừ 20 ml cũng tính là đã dùng                                             | biên                                | Must             | KHO-FR-057, KHO-BR-001                               | ok    |
| KHO-AC-142  | Người có việc 8 không có việc 14 xem phiếu cũ không thấy đơn giá                     | sai                                 | Must             | KHO-FR-057, CA-BR-010                                | ok    |
| KHO-AC-143  | Người không có việc 8 không xem được phiếu cũ                                        | sai                                 | Must             | KHO-FR-057, CA-BR-003                                | ok    |

## 3. Kịch bản Cho trước / Khi / Thì

Bắt buộc cho AC mức Must. Dữ liệu là dữ liệu giả.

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
  # Chữ khớp DOC-06 0.9 MENU-FR-009, DOC-19 0.13: câu hỏi 1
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
  # Chữ khớp DOC-06 0.9 MENU-FR-009, DOC-19 0.13: câu hỏi 1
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
  # Chữ khớp DOC-06 0.9 MENU-FR-012, DOC-19 0.13: câu hỏi 5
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
  # Chữ khớp DOC-06 0.9 MENU-FR-014, DOC-19 0.13: câu hỏi 6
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
  # Báo hết mọi người đăng nhập thấy (CR-013), khớp DOC-19 0.13: câu hỏi 4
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
  # Chữ khớp DOC-06 0.9 MENU-FR-018, DOC-19 0.13: câu hỏi 2
```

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
Thì hệ thống từ chối, hiện "Chỉ Quản trị làm được việc này." (DOC-06 DON-FR-054, CA-FR-034)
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
  Và hiện "Chỉ Quản trị làm được việc này."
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
  Và hiện "Chỉ Quản trị làm được việc này."
```

### CA-AC-110 — Quản trị sửa mẫu phiếu in được (CA-FR-034, CA-BR-007)

```gherkin
Cho trước QUANLY vai trò Quản trị; mẫu hoá đơn có dòng cuối "Cảm ơn quý khách"
Khi QUANLY sửa dòng cuối mẫu hoá đơn thành "Hẹn gặp lại ở HIÊN" và lưu
Thì mẫu hoá đơn có dòng cuối "Hẹn gặp lại ở HIÊN"
  Và không hiện "Chỉ Quản trị làm được việc này."
```

### CA-AC-111 — Nhân viên tự đổi mật khẩu mình không bị chặn (CA-FR-034, CA-BR-009)

```gherkin
Cho trước AN01 vai trò Nhân viên, không có quyền nào, mật khẩu "an123456"
Khi An tự đổi mật khẩu của mình thành "an654321" (mật khẩu cũ đúng, nhập lại khớp)
Thì hiện "Đã đổi mật khẩu."
  Và không hiện "Chỉ Quản trị làm được việc này."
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

## 4. Tiêu chí phi chức năng

| ID | Kịch bản / Cách đo | Ngưỡng đạt (lấy từ NFR) | Môi trường đo | Trace (NFR) | Kết quả | Người kiểm | Ngày | Duyệt |
|---|---|---|---|---|---|---|---|---|
| AC-NFR-001 | Nạp sẵn dữ liệu giả 1 năm (khoảng 11.000 đơn, A-001). Trên màn bán hàng ghi đơn 1 cà phê sữa mang đi, chọn tiền mặt, bấm "Xác nhận đã thu"; đo thời gian từ lúc bấm tới lúc hiện mã đơn bằng quay màn hình (đếm khung hình) hoặc mốc giờ trong nhật ký. Lặp 20 lần, ghi lần chậm nhất. | Từ lúc bấm "Xác nhận đã thu" tới lúc hiện mã đơn ≤ 2 giây, ở mọi lần đo | Máy quầy (cấu hình chốt ở DEV-01), dữ liệu 1 năm khoảng 11.000 đơn | NFR-P01 | | | | ok |
| AC-NFR-002 | Nạp dữ liệu giả 1 năm (khoảng 11.000 đơn và nhật ký thao tác sinh ra từ các đơn đó). Tìm lịch sử thao tác theo một người trong khoảng 1 năm và theo một mã đơn; đo thời gian từ lúc bấm tìm tới lúc hiện xong kết quả. Lặp 10 lần mỗi kiểu tìm, ghi lần chậm nhất. | Tìm lịch sử thao tác ≤ 5 giây với 1 năm dữ liệu | Máy quầy, dữ liệu 1 năm | NFR-P02 | | | | ok |
| AC-NFR-003 | Cùng dữ liệu 1 năm. Chốt một ca có 40 đơn, 3 khoản chi; đo thời gian từ lúc bấm Chốt ca (sau khi đã đếm tiền và nguyên liệu) tới lúc hiện xong báo cáo ca. Lặp 10 lần trên các ca khác nhau, ghi lần chậm nhất. | Lập báo cáo ca ≤ 5 giây với 1 năm dữ liệu | Máy quầy, dữ liệu 1 năm | NFR-P02 | | | | ok |
| AC-NFR-004 | Ngắt hẳn internet của máy quầy (tắt wifi, rút cáp mạng). Chạy lại các kịch bản DOC-07 và ca kiểm thử DOC-16 của mọi FR đợt 1 và đợt 2, bỏ phần đồng bộ; ghi FR nào không làm được. Sau đó nối lại internet, kiểm phần đồng bộ chạy tiếp. | Mọi FR của đợt 1 và đợt 2 làm được khi không có internet, trừ đồng bộ | Máy quầy không có internet | NFR-A01 | | | | ok |
| AC-NFR-005 | Diễn tập hỏng máy: máy quầy A đang bán, bản sao lưu tự động gần nhất đã có ở nơi khác máy quầy. Tắt hẳn máy A, bấm giờ. Chủ quán cài phần mềm lên máy B theo hướng dẫn, khôi phục bản sao lưu, đăng nhập, mở ca, bán 1 đơn tiền mặt. Dừng giờ khi in hoặc hiện mã đơn đầu tiên trên máy B. | Máy quầy hỏng thì bán lại được trên máy khác trong ≤ 4 giờ | Máy B khác máy quầy, chưa cài phần mềm; bản sao lưu ở nơi khác máy quầy | NFR-A02 | | | | ok |
| AC-NFR-006 | Để phần mềm chạy bình thường 7 ngày bán liên tiếp, không ai bấm sao lưu tay. Mỗi ngày kiểm nơi sao lưu: có đúng 1 bản sao lưu mới của ngày đó, nằm ngoài máy quầy, mở và khôi phục thử được vào máy kiểm thử. | Tự sao lưu mỗi ngày 1 lần ra nơi khác máy quầy | Máy quầy và nơi sao lưu ngoài máy quầy (chốt ở DEV-01, câu hỏi N2) | NFR-A03 | | | | ok |
| AC-NFR-007 | Ghi đơn giả ngày D và ngày D+1. Cuối ngày D+1, trước lần sao lưu của ngày D+1, tắt hẳn máy quầy và coi như mất ổ đĩa. Khôi phục bản sao lưu gần nhất lên máy khác; so số đơn, dòng kho, khoản chi, ca đã có với danh sách đã ghi: liệt kê dữ liệu bị mất và ngày của chúng. | Mất tối đa dữ liệu của 1 ngày | Máy quầy, máy khôi phục, nơi sao lưu | NFR-A03 | | | | ok |
| AC-NFR-008 | Với từng thao tác lưu một bản ghi (thu tiền đơn, ghi khoản chi, ghi hao hụt, lưu mức cho phép, lưu món): làm thao tác rồi tắt cưỡng bức tiến trình hoặc rút điện ở giữa lúc lưu, 10 lần mỗi thao tác (bản dựng kiểm thử có điểm dừng để cắt đúng lúc). Bật lại, kiểm từng lần: bản ghi có đủ mọi phần hoặc không có gì. | Thao tác đó hoặc lưu đủ, hoặc không lưu gì; 0 bản ghi lưu dở | Máy quầy, bản dựng kiểm thử có điểm cắt điện giả lập | NFR-A04 | | | | ok |
| AC-NFR-009 | Với từng thao tác lưu nhiều dòng cùng lúc (phiếu nhập 5 dòng, đối soát 8 mặt hàng, chốt ca kèm bảng số lượng, lần báo cuối ngày có dòng dùng và dòng điều chỉnh, xác nhận tất cả số đếm): cắt điện giữa lúc lưu, 10 lần mỗi thao tác. Bật lại, đếm số dòng đã ghi của thao tác và so tồn tính trước và sau. | Thao tác đó hoặc lưu đủ, hoặc không lưu gì; 0 bản ghi lưu dở | Máy quầy, bản dựng kiểm thử có điểm cắt điện giả lập | NFR-A04 | | | | ok |
| AC-NFR-010 | Quản trị tạo tài khoản LAN01 với mật khẩu "hien2026quay". Mở tệp dữ liệu và bản sao lưu bằng công cụ đọc tệp bên ngoài phần mềm; tìm chuỗi "hien2026quay" và các dạng mã hoá đảo ngược được (base64, hex). | Mật khẩu không lưu ở dạng đọc được: 0 chỗ tìm thấy | Máy quầy, tệp dữ liệu và một bản sao lưu | NFR-S01 | | | | ok |
| AC-NFR-011 | Thử luật CA-BR-008 ở giá trị biên: tên 3, 4, 20, 21 ký tự; tên có dấu, có khoảng trắng; "lan01" phải lưu thành "LAN01"; tên trùng; mật khẩu 5, 6, 50, 51 ký tự; sai mật khẩu 5 lần liên tiếp rồi đăng nhập đúng ở phút thứ 14 và phút thứ 15; quản trị mở khoá sớm. | Luật tên và mật khẩu theo CA-BR-008 | Máy quầy | NFR-S01 | | | | ok |
| AC-NFR-012 | Lập danh sách mọi thao tác thuộc 17 việc của quản trị (CA-BR-003) và 6 việc riêng quản trị (CA-BR-007). Đăng nhập nhân viên HOA01 chưa được cấp việc nào; thử từng thao tác qua màn hình và qua đường gọi trực tiếp không qua nút (gõ địa chỉ màn, gọi lệnh của phần mềm). Mỗi lần ghi: có bị từ chối không, dữ liệu có đổi không. | 100% thao tác thuộc 17 việc của quản trị và 6 việc riêng quản trị được hệ thống kiểm quyền trước khi làm | Máy quầy, tài khoản nhân viên không có quyền | NFR-S02 | | | | ok |
| AC-NFR-013 | Cấp riêng việc 8 "nhập hàng" cho HOA01, lặp lại danh sách ở AC-NFR-012: việc 8 làm được, mọi thao tác của 16 việc còn lại và 6 việc riêng vẫn bị từ chối; thu hồi việc 8 rồi thử lại việc 8. | 100% thao tác thuộc 17 việc của quản trị và 6 việc riêng quản trị được hệ thống kiểm quyền trước khi làm | Máy quầy, tài khoản nhân viên được cấp 1 việc | NFR-S02 | | | | ok |
| AC-NFR-014 | Đăng nhập quản trị. Với mỗi loại: đơn, dòng kho, khoản chi, ca đã chốt, nhật ký — tìm trên mọi màn hình chức năng sửa hoặc xoá bản ghi đã lưu; thử sửa, xoá. Chụp nội dung bản ghi (mã băm từng dòng) trước và sau; kiểm cách sửa duy nhất là ghi thêm dòng điều chỉnh. | Đơn, dòng kho, khoản chi, ca đã chốt và nhật ký không sửa, không xoá được; chỉ ghi thêm dòng điều chỉnh | Máy quầy, tài khoản quản trị | NFR-S03 | | | | ok |
| AC-NFR-015 | Như AC-NFR-014 nhưng qua công cụ của phần mềm: cài đặt, sao lưu và khôi phục, cập nhật, nhập và xuất dữ liệu, lưu trữ và lấy lại đơn. So mã băm từng bản ghi của 5 loại trước và sau mỗi công cụ. | Không sửa, không xoá được kể cả qua công cụ của phần mềm | Máy quầy, tài khoản quản trị, mọi công cụ đi kèm phần mềm | NFR-S03 | | | | ok |
| AC-NFR-016 | Mở lần lượt mọi màn hình ở DOC-19 (bản hiện hành) ở bề rộng 320, 599, 600, 819, 820, 1366 và 1920 px. Mỗi lần: kiểm trang không có thanh cuộn ngang (bề rộng nội dung ≤ bề rộng khung nhìn), mọi trường và nút thấy và chạm được; ghi bố cục đang dùng và so với mốc đổi bố cục ở DOC-19. | Mọi màn hình dùng được ở bề rộng 320 px đến 1920 px, không phải cuộn ngang; đổi bố cục tại 820 px và 600 px theo DOC-19 | Trình duyệt của máy quầy, chế độ giả lập bề rộng; thêm 1 điện thoại thật bề rộng 360 px | NFR-U01 | | | | ok |
| AC-NFR-017 | Bắt đầu ở màn bán hàng, ca đang mở. Ghi đơn 1 cà phê đen mang đi, khách trả tiền mặt đúng số tiền; đếm mọi lần chạm màn hình (mỗi chạm, kể cả chạm phím số, tính 1) tới khi hiện mã đơn. Làm 5 lần do 2 người khác nhau. | Đơn 1 món mang đi trả tiền mặt xong trong ≤ 6 lần chạm từ màn hình bán hàng | Máy quầy cảm ứng hoặc chuột (chốt ở DEV-01) | NFR-U02 | | | | ok |
| AC-NFR-018 | Duyệt mọi màn hình, thông báo, phiếu in ở DOC-19; ghi mọi chữ hiển thị không phải tiếng Việt, trừ tên riêng và dữ liệu do người dùng nhập (tên món, tên khách). | Toàn bộ chữ trên màn hình bằng tiếng Việt | Máy quầy, dữ liệu giả có tên món tiếng Việt | NFR-U03 | | | | ok |
| AC-NFR-019 | Ở mọi chỗ hiện hoặc nhập tiền (giá món, đơn, thối, khoản chi, quỹ, phiếu nhập, báo cáo): nhập thử 25.000,5 và kiểm bị từ chối hoặc không gõ được; kiểm số tiền tính ra (chia đơn giá, chênh quy ra tiền, giá vốn) hiện không có phần lẻ. | Tiền là số nguyên đồng | Máy quầy | NFR-U03 | | | | ok |
| AC-NFR-020 | Ở mọi chỗ hiện hoặc nhập lượng và % (tồn, công thức, số đếm, mức cho phép, báo cuối ngày): nhập 12,5 và kiểm lưu, hiện lại 12,5; kiểm số tính ra (mức theo %, chênh, đã dùng tính) hiện đúng 1 chữ số sau dấu phẩy. | Lượng và % lấy 1 chữ số thập phân | Máy quầy | NFR-U03 | | | | ok |
| AC-NFR-021 | Trên bản đã cài, chủ quán đổi qua màn hình quản trị: thêm 1 lý do vào loại "dùng ngoài công thức", cấp và thu hồi việc 8 cho HOA01, đổi một ngưỡng (danh sách ngưỡng: câu hỏi N4), đổi mức cho phép nhóm sữa từ 5,0 sang 4,0. Mỗi thay đổi kiểm có hiệu lực ở thao tác kế tiếp; ghi có phải mở, sửa mã nguồn hay cài lại không. | Đổi danh sách lý do, quyền, ngưỡng, mức cho phép không cần sửa mã nguồn | Bản cài trên máy quầy, không có công cụ lập trình | NFR-M01 | | | | ok |
| AC-NFR-022 | Khi có đợt 3: chủ quán đổi cấu hình điểm (số tiền cho 1 điểm, điểm đổi quà) qua màn hình quản trị; kiểm đơn kế tiếp tích điểm theo cấu hình mới; ghi có phải sửa mã nguồn không. | Đổi cấu hình điểm không cần sửa mã nguồn | Bản cài đợt 3 trên máy quầy | NFR-M01 | | | | ok |
| AC-NFR-023 | Chủ quán một mình, chỉ dùng hướng dẫn viết sẵn, không ai khác giúp: cài mới phần mềm lên máy sạch; sau đó cập nhật lên bản mới hơn. Ghi từng bước làm theo được hay phải hỏi ngoài hướng dẫn; sau cập nhật kiểm dữ liệu cũ còn nguyên (số đơn, tồn). | Một người (chủ quán) tự cài, cập nhật theo hướng dẫn viết sẵn | Máy sạch chưa cài, bản cài và bản cập nhật, hướng dẫn in hoặc tệp | NFR-M02 | | | | ok |
| AC-NFR-024 | Chủ quán một mình, chỉ dùng hướng dẫn viết sẵn: sao lưu tay một lần, rồi khôi phục bản đó lên máy khác. Ghi từng bước làm theo được hay phải hỏi ngoài hướng dẫn; so số đơn, tồn, ca trước và sau khôi phục. | Một người (chủ quán) tự sao lưu và khôi phục theo hướng dẫn viết sẵn | Máy quầy, máy khôi phục, nơi sao lưu | NFR-M02 | | | | ok |
| AC-NFR-025 | Máy quầy 1 đã có dữ liệu 1 tháng. Cài phần mềm lên máy quầy 2, khai báo máy; ghi có sửa mã nguồn không. So mã băm dữ liệu cũ của máy 1 trước và sau. Hai máy cùng bán 20 đơn trong cùng ngày; kiểm mã đơn có phần phân biệt máy, không trùng mã nào (DON-BR-003). | Thêm máy quầy thứ 2 chỉ cần cài và khai báo máy, không sửa mã nguồn, không đổi dữ liệu đã có; mã đơn có phần phân biệt máy | Máy quầy 1 có dữ liệu, máy quầy 2 mới cài | NFR-SC01 | | | | ok |
| AC-NFR-026 | Xem xét mã nguồn và cấu hình: không có hằng hay cài đặt giới hạn số đơn mỗi ngày, độ dài số thứ tự trong mã đơn không chặn số đơn. Thử tạo 1.000 đơn giả trong 1 ngày bằng công cụ sinh dữ liệu; kiểm đơn thứ 1.000 vẫn ghi được, mã đơn không trùng. | Phần mềm không đặt giới hạn số đơn mỗi ngày | Máy kiểm thử, công cụ sinh dữ liệu | NFR-SC01 | | | | ok |
| AC-NFR-027 | Khi có đợt 3: khách không đồng ý thì không lưu gì (kiểm tệp dữ liệu không có tên, số điện thoại vừa đọc); khách đồng ý thì lưu kèm thời điểm và người ghi nhận đồng ý (KH-BR-001). | Dữ liệu khách theo KH-BR-001 | Bản cài đợt 3 trên máy quầy | NFR-C01 | | | | ok |
| AC-NFR-028 | Khi có đợt 3: khách yêu cầu xoá, quản trị xoá; kiểm tệp dữ liệu không còn tên, số điện thoại của khách, đơn cũ còn nhưng không gắn khách (KH-BR-004). Rà soát theo danh mục nghĩa vụ của luật bảo vệ dữ liệu cá nhân (danh mục: câu hỏi N6). | Dữ liệu khách theo KH-BR-004 và luật bảo vệ dữ liệu cá nhân | Bản cài đợt 3 trên máy quầy, tệp dữ liệu, bản sao lưu sau ngày xoá | NFR-C01 | | | | ok |

## 5. Bảng phủ FR → AC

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

## 6. Định nghĩa hoàn thành (DoD)

Một đợt phát hành được nghiệm thu khi:

- [ ] 100% AC mức Must của các FR thuộc đợt đó đạt
- [ ] 100% AC-NFR đạt (ngưỡng đúng như DOC-06 mục 5)
- [ ] Không còn lỗi mức nghiêm trọng / cao chưa xử lý
- [ ] Kiểm thử hồi quy (regression) đạt theo DOC-16 (khi có)
- [ ] Chủ quán (Business Owner) đã ký nghiệm thu
- [ ] Máy quầy chạy được offline cho mọi FR đợt 1–2 trừ đồng bộ (NFR-A01)

## 7. Câu hỏi mở

| # | Câu hỏi | Liên quan tới (AC / FR / BR) | Hỏi ai (SH) | Hạn | Trả lời | Duyệt |
|---|---|---|---|---|---|---|
| 1 | Chữ thông báo khi công thức sai: DOC-19 (màn Công thức món) ghi "Lượng phải lớn hơn 0 và đủ cho từng hình thức bán.", DOC-06 mục 3 ghi "Số không hợp lệ.". AC theo DOC-19. Ngoài ra chưa có chữ cho trường hợp thiếu bước làm và nguyên liệu không có trong danh mục; AC giả định "Thiếu bước làm." và "Nguyên liệu chưa có trong danh mục.". Nguyên liệu "không có trong danh mục" xảy ra thế nào nếu nguyên liệu được chọn từ danh sách (gõ tên mới)? Chốt chữ nào? | MENU-AC-026, 027, 029, 031, 032 · MENU-FR-009 · MENU-BR-002 | SH chủ quán (BA đề xuất chữ) | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08). Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08) | ok |
| 2 | Chữ thông báo khi không có quyền mở bán lại: DOC-19 ghi "Bạn không có quyền mở bán lại. Nhờ quản trị.", DOC-06 mục 3 ghi "Bạn không có quyền làm việc này.". AC theo DOC-19. Sửa DOC-06 cho khớp? | MENU-AC-066 · MENU-FR-018 · MENU-BR-007 | SH chủ quán (BA đề xuất chữ) | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08). Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08) | ok |
| 3 | Mở bán lại thành công có hiện thông báo không? DOC-19 mục 5 không có dòng này; bản vẽ prototype hiện "Đã mở bán lại.". | MENU-AC-064, 065 · MENU-FR-018 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 4 | DOC-19 màn Bán hàng (DON-SCR-001) ghi lệnh "Báo hết" chỉ "Người có quyền" thấy, trái CR-013 và màn Báo hết (MENU-SCR-003: mọi người đăng nhập). MENU-AC-058 kiểm theo CR-013 (Lan không có quyền vẫn báo hết từ màn Bán hàng). Sửa dòng đó ở DOC-19? | MENU-AC-058 · MENU-FR-015 · MENU-BR-007 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08). Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08) | ok |
| 5 | Khai báo nguyên liệu: DOC-06 dùng chữ "Tên đã có hoặc giá không hợp lệ." cho tên nguyên liệu trùng, dù nguyên liệu không có giá; DOC-19 màn Công thức món không có thông báo nào cho việc khai báo nguyên liệu. Cần chữ cho: tên trùng, chưa chọn đơn vị gốc, (nếu có) cố đổi đơn vị gốc đã khoá. | MENU-AC-044, 045, 046 · MENU-FR-012 · KHO-BR-003 | SH chủ quán (BA đề xuất chữ) | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08). Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08) | ok |
| 6 | Tuỳ chọn gia giảm sai số (lượng hai chữ số thập phân, giá âm, giá lẻ): chữ "Số không hợp lệ." chỉ có ở DOC-06, DOC-19 chưa có. Giữ chữ này và thêm vào DOC-19? | MENU-AC-054, 055, 056 · MENU-FR-014 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08). Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08) | ok |
| 7 | "Có lựa chọn mặc định" bắt buộc với cả nhóm chọn nhiều (Topping) không, hay nhóm chọn nhiều mặc định là không chọn gì? Nhóm chọn một chưa đặt mặc định thì từ chối lưu hay tự lấy lựa chọn đầu? Chưa viết AC cho trường hợp này. | MENU-FR-014 · MENU-BR-006 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 8 | Đơn mang đi gặp món chỉ có giá tại quán: ẩn món khỏi danh sách hay hiện mờ kèm thông báo (chữ nào)? Đổi hình thức đơn từ Tại quán sang Mang đi khi đơn đã có dòng "Sinh tố bơ" (không có giá mang đi) thì xử lý thế nào? | MENU-AC-018 · MENU-FR-005 · MENU-BR-001 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 9 | Kiểm tên trùng có coi "cà phê sữa", "Cà phê  sữa" (khác hoa thường, thừa dấu cách) là trùng "Cà phê sữa" không? FR ghi "trùng một món đang bán": tên trùng món Tạm ngừng (ví dụ thêm mới "Cà phê trứng") có được lưu không, và khi mở bán lại món tạm ngừng thì có hai món cùng tên? Chưa viết AC. | MENU-AC-005 · MENU-FR-002 · MENU-BR-001 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 10 | Thêm giá cho hình thức đang để trống (ví dụ "Sinh tố bơ" mang đi trống → 33.000đ) hoặc xoá giá một hình thức: có ghi dòng nhật ký đổi giá không, giá cũ / giá mới ghi là "trống"? Thêm món mới có ghi dòng nhật ký giá không? | MENU-FR-004 · CA-BR-001 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 11 | Màn Lịch sử thao tác (CA-SCR-004) bắt buộc nhập một trong ba: mã đơn, mã dòng kho hoặc ca. Đổi giá món không gắn đơn, có thể làm lúc chưa mở ca: tra dòng nhật ký đổi giá bằng gì (thêm ô tìm theo món hoặc loại thao tác)? MENU-AC-014, 015 chỉ kiểm dòng nhật ký có ghi, chưa kiểm cách tra. | MENU-AC-014, 015, 016 · MENU-FR-004 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 12 | Nhân viên không có quyền tạm ngừng món (hoặc khai báo nguyên liệu): lệnh bị ẩn (DOC-19 cột "Ai được thấy") hay hiện rồi báo "Bạn không có quyền làm việc này." (DOC-06)? Dòng món đã có trong đơn đang ghi (chưa thu) khi món bị tạm ngừng thì giữ hay bỏ? | MENU-AC-021, 043 · MENU-FR-006, MENU-FR-012 · CA-BR-003 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 13 | Đánh dấu món "không cần công thức" mà chưa chọn mặt hàng kho: từ chối lưu (MENU-AC-050 giả định) hay cho lưu? Nếu từ chối thì chữ thông báo là gì? | MENU-AC-050 · MENU-FR-013 · MENU-BR-002 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 14 | Báo hết một món hoặc nguyên liệu đang ở trạng thái hết: ghi thêm một lần báo (người, giờ mới) hay báo "đã hết" và giữ lần đầu? Báo hết lúc mất internet có ghi trên máy quầy như đơn hàng không? Chưa viết AC. | MENU-FR-015 · MENU-BR-007 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 15 | Dòng món có sẵn trong đơn đang ghi trước lúc báo hết (MENU-AC-060): sau lúc báo hết, tăng số lượng dòng đó (2 → 3 ly Trà vải) có bị chặn như thêm món mới không? | MENU-AC-060 · MENU-FR-016 · MENU-BR-007 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 16 | Nguyên liệu đang hết chỉ nằm trong một lựa chọn tuỳ chọn (ví dụ "Trân châu đen" trong nhóm Topping), không nằm trong công thức gốc của "Trà đào": cảnh báo thiếu nguyên liệu khi chọn món, khi chọn lựa chọn đó, hay ẩn lựa chọn đó? Chưa viết AC. | MENU-FR-017 · MENU-BR-007, DON-BR-008 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 17 | Sau khi lưu công thức mà không còn món đang bán nào thiếu công thức: không hiện gì (MENU-AC-041 giả định) hay hiện câu báo "đủ công thức"? | MENU-AC-041 · MENU-FR-011 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 18 | DOC-06 mục 3 ghi MENU-FR-001 có trường hợp "Món không còn → báo 'Không có bản ghi.'", nhưng menu không có lệnh xoá món (chỉ Tạm ngừng). Trường hợp này xảy ra khi nào? Chưa viết AC. | MENU-FR-001 | SH chủ quán (BA làm rõ) | trước khi duyệt DOC-07 | Bỏ trường hợp (chủ quán quyết 2026-12-08). Đã sửa DOC-06 0.10; không cần AC | ok |
| 19 | Mã đơn cấp "khi đơn được ghi lần đầu": lần đầu là lúc nào — lúc chọn chuyển khoản (cần mã trong VietQR), lúc xác nhận thu, lúc trả sau, hay cả lúc huỷ đơn chưa thu (DON-UC-001 EF-4 ghi đơn Đã huỷ)? Đề xuất: cấp mã ở lần lưu đầu tiên của đơn (chọn chuyển khoản, xác nhận thu, trả sau, bill tặng 0đ, hoặc huỷ); đơn huỷ khi chưa lưu lần nào cũng được lưu Đã huỷ kèm mã | DON-AC-020 … 023, DON-AC-069; DON-FR-006, DON-BR-003 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 20 | Số tiền trong thông báo "(số tiền)" hiện theo dạng nào? AC đang viết "7.000đ". Đề xuất: dấu chấm ngăn nghìn, chữ "đ" liền sau | DON-AC-017, 018, 024, 039, 043; DON-FR-005, 007, 013, 014 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 21 | Hàng chờ pha tính theo dòng món hay theo từng ly? Dòng "Trà sữa × 2" là 1 hay 2 món chờ (ảnh hưởng đánh dấu xong, huỷ món, số món chờ ở DON-FR-061)? Đề xuất: theo từng ly, mỗi ly đánh dấu xong riêng | DON-AC-027, 080; DON-FR-008, DON-FR-027, DON-FR-030 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 22 | Chưa khai tài khoản nhận mà nhân viên chọn chuyển khoản: câu chữ thông báo chưa có ở DOC-19. Đề xuất: "Chưa có tài khoản nhận chuyển khoản. Quản trị khai ở Cài đặt." | DON-AC-031; DON-FR-009 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 23 | Xác nhận tiền về mà chưa chọn tài khoản nhận: chặn bằng nút xác nhận mờ hay báo chữ? Cảnh báo "Chưa thấy tiền về thì chưa xác nhận." hiện thường trực khi đơn Chờ thanh toán hay chỉ khi bấm xác nhận? Đề xuất: chỉ có 1 tài khoản thì chọn sẵn; có 2–3 tài khoản thì nút xác nhận mờ tới khi chọn; cảnh báo hiện thường trực trên hộp VietQR | DON-AC-032, 036; DON-FR-011, TT-BR-002 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 24 | Ghi chú của khoản trả lại khi chuyển dư có bắt buộc không? Đề xuất: điền sẵn "chuyển dư", nhân viên sửa được | DON-AC-037; DON-FR-012 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 25 | Đơn trả sau khi thu xong thì trạng thái hiện là gì, nhất là khi món đã pha xong (đơn Hoàn tất)? Đề xuất: trạng thái pha giữ nguyên (Chờ pha hoặc Hoàn tất), chỉ thêm "đã trả" và rời danh sách chờ thu | DON-AC-053; DON-FR-018 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 26 | DON-BR-006 ghi "bắt buộc chọn loại tặng", nhưng CA-BR-005 cho quản trị tắt bắt buộc lý do với loại "tặng" (không nằm trong các loại khoá). Quản trị tắt thì dòng tặng có được để trống loại không? Đề xuất: loại tặng luôn bắt buộc, thêm "tặng" vào nhóm loại khoá qua CR | DON-AC-056, 060; DON-FR-019, DON-FR-021, DON-BR-006, CA-BR-005 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 27 | Thêm dòng tặng vào bill đã thu thuộc ca đã chốt thì sao (CA-BR-004: ca đã chốt không ghi thêm)? Đề xuất: không cho; tặng thêm thì tạo bill tặng mới ở ca đang mở (DON-FR-020). Chưa viết AC tới khi có trả lời | DON-FR-021, CA-BR-004 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 28 | Bỏ một topping khách đã trả thêm (ví dụ trân châu +5.000đ) vì hết mà không thay: giá dòng vẫn giữ nguyên gồm 5.000đ theo DON-BR-008, hay bỏ lựa chọn topping để bớt giá? Đề xuất: bỏ lựa chọn topping (bớt giá cộng thêm), không ghi là "bỏ nguyên liệu". AC hiện chỉ dùng nguyên liệu trong công thức gốc (đào miếng) | DON-AC-061 … 065; DON-FR-022, DON-BR-008 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 29 | Nguyên liệu dùng để thay có phải cũng có dấu topping không, hay chỉ cần nguyên liệu bị thiếu có dấu topping? Đề xuất: cả hai đều phải có dấu topping | DON-AC-066; DON-FR-023, DON-BR-008 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 30 | Huỷ món hoặc đơn đã thu mà tiền mặt trong quỹ không đủ để hoàn: chặn cả việc huỷ (món vẫn ở hàng chờ) hay vẫn huỷ và ghi nợ hoàn? Đề xuất: chặn cả việc huỷ, báo "Số tiền không hợp lệ hoặc lớn hơn tiền trong quỹ." | DON-AC-074; DON-FR-025 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 31 | Đánh dấu "xong" nhầm có bỏ được không? Món đã xong có được huỷ (KHO-BR-006 nhắc "món bị huỷ sau khi đã xong") hay chỉ huỷ món chưa pha như DON-FR-035? Đề xuất: không bỏ đánh dấu xong; món đã xong muốn bỏ thì huỷ món kèm lý do, không hoàn kho | DON-AC-091, 102; DON-FR-030, DON-FR-035 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 32 | Đơn mà mọi món đều bị huỷ thì đơn thành Hoàn tất hay Đã huỷ? Đề xuất: Đã huỷ | DON-AC-095; DON-FR-031 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 33 | Số lượng làm lại có được lớn hơn số lượng của dòng món gốc không (ví dụ dòng 1 ly, khách làm đổ 2 lần)? Đề xuất: được, mỗi lần làm lại một bản ghi riêng, số lượng nguyên từ 1 | DON-AC-098; DON-FR-033 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 34 | Thông báo thiếu công thức cho quản trị hiện ở đâu và câu chữ thế nào? Ở đợt 1 (chưa có đơn QR) khi nào món thiếu công thức vào được hàng chờ? Đề xuất: hiện ở màn quản trị và danh sách KHO-BR-008, câu "Món đang bán chưa có công thức: (danh sách)." như DOC-19; DON-AC-110 dùng dữ liệu chuẩn bị sẵn | DON-AC-110 … 114; DON-FR-038, DON-FR-039 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 35 | DON-FR-028 có phần "đơn QR đã xác nhận" nhưng DON-UC-004 làm ở đợt 3, nên phần A chưa viết AC cho phần này. Đề xuất: thêm AC cho đơn QR (xác nhận thì cho pha, chưa xác nhận thì chuyển tới bước xác nhận) khi làm DON-UC-004 | DON-FR-028, DON-BR-001 | SH chủ quán | trước đợt 3 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 36 | Đóng lỗi tạm thời mà chưa chọn cách xử lý: báo chữ gì? Đề xuất: nút đóng mờ như ô lý do ở DOC-19, không cần câu báo | DON-AC-108; DON-FR-037 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 37 | Nhóm khách hiện tên thế nào trên màn hình và trong thông báo "Nhóm (tên) …"? Đề xuất: số thứ tự trong ngày của bàn ("Bàn 5 – nhóm 1", "nhóm 2"). AC đang dùng tên giả A, B, C, G | DON-AC-119, DON-AC-151, DON-AC-185; DON-BR-010 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 38 | Bàn có từ 2 nhóm, nhân viên xác nhận khách về mà chưa chọn nhóm: làm mờ nút xác nhận (đề xuất, giống ô chọn lý do) hay hiện thông báo? DOC-19 DON-SCR-006 chưa có chữ | DON-AC-121 | Chủ quán / BA (DOC-19) | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 39 | Nhóm ghép bàn về mà một bàn còn nhóm khác (bàn 7 trống, bàn 8 còn nhóm C): hiện thông báo nào? Đề xuất: "Nhóm G đã về. Đã ghi giờ ra. Bàn 7 đã trống. Bàn 8 vẫn còn nhóm khác." | DON-AC-154; DON-BR-010 | BA (DOC-19) | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 40 | Nhóm mới có đơn duy nhất bị huỷ (Đã huỷ) trước khi thu: bàn vẫn Có khách tới khi đánh dấu về (đề xuất, vì khách có thể còn ngồi), hay tự chuyển Trống? | DON-AC-115; DON-BR-010 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 41 | Ghép bàn 7 + 8 khi bàn 8 đang có nhóm C mà nhân viên chọn "gọi thêm" cho nhóm C: nhóm C được gắn thêm bàn 7 (đề xuất), hay bắt buộc chọn nhóm mới? AC hiện chỉ kiểm trường hợp chọn nhóm mới | DON-AC-150; DON-BR-010 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 42 | Có cho in hoá đơn (phiếu tạm tính) cho đơn chưa trả (Chờ thanh toán, trả sau) không? FR chỉ nói "đơn đã trả"; đề xuất: không, chỉ in sau khi thu | DON-AC-125; DON-BR-009 | Chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 43 | Phiếu pha in theo từng dòng món (một phiếu cho "Cà phê sữa đá ×2") hay từng ly? Một lần In ra một món hay cả các món chờ của đơn? AC đang dùng một dòng, số lượng 1 | DON-AC-129; DON-BR-009 | Chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 44 | Khi mới cài, các dòng chữ cố định mặc định là gì (tên quán "HIÊN"? địa chỉ, số điện thoại để trống hay điền sẵn? lời cảm ơn "Cảm ơn quý khách"?). Cập nhật phần mềm có giữ mẫu quản trị đã sửa không (đề xuất: giữ, không ghi đè)? | DON-AC-133, DON-AC-135; DON-BR-009 | Chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 45 | Chữ báo khi người không phải Quản trị sửa mẫu: "Bạn không có quyền làm việc này." (DOC-06 xử lý lỗi của việc sửa mẫu; DOC-19 CA-SCR) hay "Chỉ Quản trị được cấp quyền." (DOC-06 xử lý lỗi kiểm vai trò Quản trị)? Cần thống nhất và thêm vào DOC-19 DON-SCR-005. Có giới hạn độ dài mỗi dòng chữ cố định trên khổ 80 mm không? | DON-AC-140; CA-BR-007 | BA (DOC-06, DOC-19) | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08). Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08); CA-AC-108, 109, 110, 111 và DON-AC-140 đổi chữ theo đó (v0.2, giữ ok) | ok |
| 46 | "Số món chờ pha" đếm theo dòng món hay theo số ly (dòng "Trà sữa ×2" là 1 hay 2)? Ly làm lại đang chờ có tính vào số đơn, số món không? AC đang dùng dòng số lượng 1, không có ly làm lại | DON-AC-158 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 47 | Đơn trả kết hợp đã nhận một phần tiền mặt, phần còn lại chờ chuyển khoản: ô Chưa thu tính phần còn phải thu (đề xuất, 30.000đ) hay cả giá trị đơn (50.000đ)? | DON-AC-162; DON-BR-002 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 48 | Màn Tổng quan tự cập nhật trong bao lâu sau thao tác (đề xuất ≤ 5 giây)? Chưa có NFR cho ngưỡng này. Khi có máy thứ 2 (NFR-SC01), thao tác ở máy khác có phải hiện trên màn không? | DON-AC-172 | Chủ quán / BA (DOC-06 NFR) | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 49 | Số phút ngồi làm tròn thế nào (đề xuất: làm tròn xuống theo phút, 09:00:00 → 09:25:59 ghi 25 phút)? Ngồi trên 60 phút ghi "75 phút" hay "1 giờ 15 phút"? AC đang tránh các mốc này | DON-AC-122, DON-AC-178; DON-BR-010 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 50 | Mở lại nhóm về nhầm: (a) chưa chọn lý do thì làm mờ nút hay hiện "Chọn lý do."? DOC-19 DON-SCR-006 chưa có chữ này; (b) giờ vào giữ như cũ (đề xuất)? (c) bàn đã có nhóm mới ngồi sau đó thì vẫn mở lại được, bàn có 2 nhóm (đề xuất)? (d) có giới hạn chỉ mở lại trong ca đang mở không (đề xuất: có)? | DON-AC-186, DON-AC-185; CA-BR-005, DON-BR-010 | Chủ quán / BA (DOC-19) | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 51 | Ở TT-SCR-001, "Mục đích" ghi bắt buộc "Có" nhưng giới hạn "Theo cài đặt". Khi quản trị tắt bắt buộc lý do của loại "khoản chi" (loại này không nằm trong các loại luôn bắt buộc ở CA-BR-005), có được lưu khoản chi không có mục đích không? Để trống "Người nhận" thì báo chữ gì? | TT-AC-002, TT-AC-003; TT-FR-001; CA-BR-005 | Chủ quán | 2026-12-15 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 52 | DOC-19 chưa có chữ thông báo khi người duyệt chọn không đồng ý, và khi nhân viên tự duyệt khoản chi của chính mình. Đề xuất: "Khoản chi chưa được duyệt, không lưu." và "Không tự duyệt khoản chi của mình." | TT-AC-017, TT-AC-018; TT-FR-004 | Chủ quán | 2026-12-15 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08). Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08) | ok |
| 53 | Dòng điều chỉnh khoản chi chọn lý do theo loại nào ở CA-BR-005 (loại "khoản chi" hay loại riêng)? Điều chỉnh làm tăng khoản chi (ví dụ +45.000đ) có phải kiểm tiền mặt phải có và ngưỡng tự chi như khoản mới không? | TT-AC-023, TT-AC-026; TT-FR-006 | Chủ quán | 2026-12-15 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 54 | Ghi khoản chi khi chưa có ca Đang mở: chữ thông báo là gì? (DOC-19 chỉ ghi "yêu cầu mở ca".) | TT-AC-021; TT-FR-005; CA-BR-004 | Chủ quán | 2026-12-15 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 55 | Chuyển khoản dư (về 60.000đ cho đơn 55.000đ): AC viết tổng chuyển khoản theo tài khoản cộng số thực nhận 60.000đ, khoản trả lại 5.000đ tính ở chi tiền mặt. Xác nhận cách này? Báo cáo ca "doanh thu theo cách trả" ghi chuyển khoản 55.000đ hay 60.000đ? | TT-AC-043; TT-FR-012; TT-BR-002, TT-BR-004 | Chủ quán | 2026-12-15 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 56 | Thông báo "Lệch (số tiền). Chọn lý do." ghi dấu thế nào: "Lệch −10.000đ", "Lệch +1.000đ" (AC đang viết vậy), hay "Thiếu 10.000đ" / "Dư 1.000đ"? | TT-AC-049, TT-AC-050; TT-FR-014 | Chủ quán | 2026-12-15 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 57 | Lý do "cần kiểm" của khoản chuyển khoản chọn theo danh sách (loại nào) hay ghi tự do? Thiếu lý do thì báo chữ gì? Khoản "cần kiểm" vẫn được cộng vào tổng chuyển khoản theo tài khoản và doanh thu của ca không? | TT-AC-052, TT-AC-053; TT-FR-015 | Chủ quán | 2026-12-15 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 58 | TT-UC-002 bước 5e "lưu số đếm" trước bước xác nhận chốt, còn TT-FR-020 ghi "không lưu số đếm khi chốt bị ngắt trước lúc xác nhận". AC viết theo TT-FR-020: mất điện hoặc đóng hộp chốt ca thì số đếm đã nhập mất, phải đếm lại. Chủ quán có muốn giữ số đếm đã nhập để khỏi đếm lại không? | TT-AC-066, TT-AC-067, TT-AC-100; TT-FR-020, TT-FR-029 | Chủ quán | 2026-12-15 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 59 | "Trùng tài khoản" là trùng cả ngân hàng và số tài khoản, hay chỉ trùng số tài khoản? Khi có 2–3 tài khoản nhận, ai chọn tài khoản dùng tạo mã VietQR cho một đơn (mặc định một tài khoản, hay nhân viên chọn mỗi lần)? "Bỏ tài khoản" vẫn là đề xuất của DOC-05: chủ quán có duyệt không? | TT-AC-071, TT-AC-073, TT-AC-076; TT-FR-021; TT-BR-002 | Chủ quán | 2026-12-15 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 60 | Lệch quỹ ở báo cáo ngày là tổng đại số các ca (ca dư +10.000đ và ca thiếu −10.000đ ra 0đ) hay liệt kê lệch từng ca? | TT-AC-077; TT-FR-025; TT-BR-006 | Chủ quán | 2026-12-15 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 61 | Nhân viên không có việc 16: TT-FR-025 và TT-SCR-003 ẩn cả số đơn và tổng giá niêm yết món tặng, còn TT-UC-004/AF-3 chỉ nêu ẩn khoản chi, lệch quỹ, khoản chuyển khoản cần kiểm. AC viết theo FR (ẩn cả số đơn và món tặng). Xác nhận? | TT-AC-081; TT-FR-025; TT-BR-006 | Chủ quán | 2026-12-15 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08). Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08) | ok |
| 62 | "Số đơn" ở báo cáo ca và báo cáo ngày có tính đơn Đã huỷ không? AC đang tính chỉ đơn đã thu. | TT-AC-059, TT-AC-077; TT-FR-018, TT-FR-025 | Chủ quán | 2026-12-15 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 63 | Đặt ngưỡng tự chi không có trong 17 việc của CA-BR-003, nên AC viết chỉ quản trị đặt được (nhân viên bị từ chối). Xác nhận? | TT-AC-032; TT-FR-008; CA-BR-003 | Chủ quán | 2026-12-15 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 64 | Ly làm lại (DON-BR-007) không tính vào "bán ra theo món", chỉ tính vào "đã dùng" của nguyên liệu. AC đang viết vậy. Xác nhận? | TT-AC-083; TT-FR-026; KHO-BR-019 | Chủ quán | 2026-12-15 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 65 | CA-FR-025 ghi "13 loại ở DOC-04 CA-BR-005", nhưng CA-BR-005 bản 0.10 liệt kê 15 loại (thêm "chênh số đếm khi chốt ca" theo CR-026 và "mở lại nhóm khách đã đánh dấu về" theo DOC-05 câu 37). CA-AC-075 đang dùng 15 loại. Đề xuất: sửa chữ CA-FR-025 thành 15 loại qua CR. | CA-AC-075, CA-FR-025, CA-BR-005 | BA, SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 66 | Trong 15 phút bị khoá tạm, người dùng nhập đúng mật khẩu thì hiện chữ gì? DOC-19 chỉ có chữ cho lần sai thứ 5. Lần thử trong lúc khoá có kéo dài thời gian khoá không? Đề xuất: hiện "Tài khoản đang bị khoá tạm. Thử lại sau HH:MM." và không kéo dài. | CA-AC-009, CA-FR-003, CA-BR-008 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 67 | Sau khi tự mở (hết 15 phút), quản trị mở khoá sớm, hoặc quản trị đặt lại mật khẩu, số lần sai liên tiếp có về 0 không? Đặt lại mật khẩu có tự gỡ khoá tạm không? Đề xuất: cả ba trường hợp đều về 0; đặt lại mật khẩu gỡ luôn khoá tạm. | CA-AC-010, CA-AC-059, CA-FR-003, CA-FR-019, CA-FR-020 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 68 | Đăng nhập để trống mật khẩu, hoặc mở ca khi danh sách người chịu trách nhiệm trống: DOC-19 chưa có chữ thông báo. Đề xuất: nút xác nhận mờ, không hiện thông báo (giống ô lý do), và không tính là một lần sai mật khẩu. | CA-AC-003, CA-AC-020, CA-FR-001, CA-FR-006 | BA | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08). Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08) | ok |
| 69 | Ca đầu tiên sau khi cài (chưa có ca chốt trước) thì so tiền đầu ca với gì? Đề xuất: bỏ qua bước so, không hỏi lý do. | CA-FR-007, CA-UC-001 bước 5 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 70 | CA-FR-007 ghi "bắt chọn lý do khi hai số khác nhau", nhưng loại "tiền đầu ca khác tiền đếm ca trước" không thuộc loại luôn bắt buộc ở CA-BR-005, nên quản trị tắt được. Khi đã tắt thì vẫn hiện cảnh báo và cho để trống lý do? Đề xuất: theo cài đặt của CA-BR-005; cảnh báo vẫn hiện. CA-AC-022, 023 giả định loại này đang bật. | CA-AC-022, CA-AC-023, CA-FR-007, CA-BR-005 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 71 | Hộp Đổi mật khẩu (CA-SCR-006): mật khẩu mới sai độ dài hoặc nhập lại không khớp thì hiện chữ gì? DOC-19 chỉ có "Mật khẩu cũ không đúng.". Mật khẩu mới trùng mật khẩu cũ có được không? Đề xuất: hiện "Mật khẩu 6–50 ký tự và hai lần phải khớp."; cho trùng. | CA-AC-029, CA-AC-031, CA-FR-009 | BA, SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08). Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08) | ok |
| 72 | Tên tài khoản trùng: DOC-19 chỉ có chữ chung "Tên 4–20 chữ không dấu hoặc số; …", không nói trùng; DOC-06 chỉ ghi "ô tô đỏ". Đề xuất thêm chữ "Tên tài khoản đã có." vào DOC-19 qua CR. | CA-AC-041, CA-FR-014 | BA | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 73 | Khoá một tài khoản đang đăng nhập hoặc đang là người chịu trách nhiệm của ca Đang mở thì sao? Đề xuất: người đó bị từ chối từ thao tác kế tiếp; ca vẫn mở để người khác chốt. | CA-FR-017, CA-BR-006 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 74 | Nhân viên đã nghỉ (Đã khoá) quay lại làm: quản trị có mở lại tài khoản Đã khoá được không, và quyền cũ có tự trở lại không? FR chưa có việc này. Đề xuất: có thao tác mở lại; quyền không tự trở lại, quản trị cấp lại. | CA-AC-052, CA-AC-060, CA-FR-017, CA-FR-020 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 75 | Đổi vai trò của Quản trị Hoạt động cuối cùng sang Nhân viên có bị chặn như khoá không? CA-FR-018 chỉ nói khoá. Đề xuất: chặn, cùng chữ "Phải còn ít nhất một Quản trị." | CA-FR-018, CA-BR-003 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 76 | Lọc lịch sử theo khoảng ngày có gồm cả ngày đầu và ngày cuối (tới 23:59:59) không? CA-AC-070 giả định gồm. | CA-AC-070, CA-FR-023 | BA | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 77 | DOC-06 dùng một chữ "Chỉ Quản trị được cấp quyền." cho cả 6 việc riêng quản trị, nhưng chữ này chỉ hợp với việc cấp quyền. Đề xuất: giữ chữ đó cho cấp, thu hồi quyền; các việc còn lại dùng "Chỉ Quản trị làm được việc này." (sửa DOC-06, DOC-19 qua CR). CA-AC-108, 109 đang theo DOC-06. | CA-AC-108, CA-AC-109, CA-FR-034, CA-BR-007 | BA | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08). Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08); CA-AC-108, 109, 110, 111 và DON-AC-140 đổi chữ theo đó (v0.2, giữ ok) | ok |
| 78 | Kiểm trùng tên lý do có phân biệt chữ hoa thường và khoảng trắng đầu cuối không ("Khách quen " với "khách quen")? Tên chỉ có khoảng trắng có coi là trống? Đề xuất: không phân biệt hoa thường, bỏ khoảng trắng đầu cuối; chỉ khoảng trắng là trống. | CA-AC-082, CA-AC-083, CA-FR-027 | BA | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 79 | Lý do "Khác" là mục cố định luôn có (DOC-19: "thêm ô Khác") hay là một lý do trong danh sách, quản trị ngừng dùng được? Đề xuất: luôn có, không sửa, không ngừng được. | CA-AC-079, CA-AC-091, CA-FR-026, CA-FR-030 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 80 | KHO-BR-019 (câu 46a) bắt lý do khi chênh số đếm khác 0, nhưng loại "chênh số đếm khi chốt ca" chưa thuộc loại luôn bắt buộc ở CA-BR-005 nên vẫn tắt được. Có thêm loại này vào danh sách luôn bắt buộc không? Đề xuất: thêm qua CR. | CA-AC-085, CA-FR-028, CA-BR-005, KHO-BR-019 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 81 | Khi không ghi được nhật ký (NFR-A04) thì thao tác không lưu: hiện chữ gì cho người dùng? Đề xuất: "Chưa lưu được. Thử lại." | CA-AC-073, CA-FR-024 | BA | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 82 | Mã dòng kho có dạng gì? CA-AC-062 dùng mã giả "NK-0012". | CA-AC-062, CA-FR-021 | BA (DOC-06 KHO) | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 83 | Câu chữ cảnh báo bật việc 14 ở CA-SCR-003 đang là đề xuất (DOC-19). CA-AC-097 dùng nguyên chữ đó; chủ quán chốt chữ? | CA-AC-097, CA-FR-031, CA-BR-010 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 84 | Mật khẩu có phân biệt chữ hoa, chữ thường không ("an123456" với "AN123456")? Đề xuất: có. | CA-FR-001, CA-FR-002, CA-BR-008 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 85 | Dòng trái cây thiếu tổng khối lượng cân: DOC-19 KHO-SCR-001 chưa có câu thông báo. Đề xuất: "Nhập tổng khối lượng cân." Đồng ý? | KHO-AC-004; KHO-FR-001; KHO-BR-005 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 86 | Số lượng mua được nhập số lẻ tới mấy chữ số (ví dụ 1,5 kg đường; 0,25 kg trà)? Đề xuất: 1 chữ số sau dấu phẩy như số đếm đối soát. | KHO-AC-011; KHO-FR-002, KHO-FR-003 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 87 | Hàng nhà cung cấp tặng kèm (0đ) thì ghi thế nào, vì dòng tiền 0đ bị từ chối? Đề xuất: ghi chung một dòng với hàng mua cùng loại (tổng lượng, tổng tiền đã trả), giá lô tự chia đều. | KHO-AC-008; KHO-FR-002; MENU-BR-004 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 88 | Câu "Số không hợp lệ." có ở DOC-06 (khai hệ số, hao hụt lượng 0, số đếm sai) nhưng DOC-19 KHO-SCR-001, 002, 003 chưa có dòng thông báo này. Đề xuất: thêm vào bảng thông báo của ba màn, giữ đúng chữ "Số không hợp lệ." | KHO-AC-017, KHO-AC-051, KHO-AC-076, KHO-AC-078; KHO-FR-005, KHO-FR-014, KHO-FR-020 | BA (sửa DOC-19) / Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08). Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08) | ok |
| 89 | Khai hệ số quy đổi làm ở màn nào (ngay trên KHO-SCR-001 khi dòng bị từ chối, hay màn khai nguyên liệu)? Khai xong hiện chữ gì? Đề xuất: hộp nổi ngay trên KHO-SCR-001, chữ "Đã lưu quy đổi." | KHO-AC-016; KHO-FR-005; KHO-UC-001 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 90 | Đơn giá theo đơn vị gốc hiện làm tròn thế nào khi chia không chẵn (ví dụ 156.000đ ÷ 380 g = 410,526… đ/g)? Đề xuất: lưu đủ số lẻ để tính, hiện 1 chữ số sau dấu phẩy. | KHO-AC-019, KHO-AC-020; KHO-FR-006; MENU-BR-004 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 91 | Sửa tổng tiền thiếu lý do: DOC-06 ghi báo "Chọn lý do.", DOC-19 KHO-SCR-001 ghi nút ghi mờ. AC KHO-AC-031 viết theo DOC-19 (nút mờ, không báo chữ). Giữ như vậy hay cần cả câu "Chọn lý do."? | KHO-AC-031; KHO-FR-010; CA-BR-005 | BA / Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08). Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08) | ok |
| 92 | Dòng điều chỉnh giảm lượng lớn hơn tồn tính hiện có (ví dụ giảm 2.000 g cam khi tồn chỉ còn 1.500 g vì đã dùng một phần) có được ghi không, tồn có được âm không? Đề xuất: vẫn cho ghi, tồn âm hiện đỏ để đối soát xử lý. | KHO-AC-027; KHO-FR-010; KHO-BR-001 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 93 | Phiếu nhập trả bằng quỹ ca: tổng tiền phiếu khác số tiền khoản chi (chi 110.000đ, phiếu 105.000đ) thì xử lý sao? Một khoản chi gắn được nhiều phiếu không? Ghi phiếu trước rồi mới ghi khoản chi được không? Đề xuất: cho lệch nhưng hiện cảnh báo; một khoản chi một phiếu; luôn đi từ khoản chi. | KHO-AC-025; KHO-FR-008; TT-UC-001 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 94 | Nguyên liệu đổi cách kiểm soát giữa lúc bán và lúc món xong (bán 13:50 theo định lượng, 14:00 đổi sang tự kiểm soát, xong 14:05): trừ hay không? Đề xuất: theo cách kiểm soát tại giờ món xong (giờ ghi dòng dùng). | KHO-AC-041; KHO-FR-012; KHO-BR-016 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 95 | Món trái cây không đổi được ra g (chưa có lô nào đếm trái): món vẫn được đánh dấu xong không? Báo quản trị bằng chữ gì, ở đâu? Quản trị xử lý dòng chờ xem thế nào (nhập g tay rồi ghi dòng dùng)? Đề xuất: không chặn pha; báo "Chưa có số trái để đổi ra g: (nguyên liệu), đơn (mã)."; quản trị nhập g để ghi dòng dùng. | KHO-AC-048; KHO-FR-013; KHO-BR-005 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 96 | Một dòng dùng lấn qua hai lô (lô cũ còn ít hơn lượng cần): bình quân trái và giá trị tính theo phần của từng lô (đề xuất ở MENU-BR-004), hay theo lô cũ cho cả dòng? AC hiện chỉ thử trường hợp lô cũ đủ hoặc đã hết. | KHO-AC-045, KHO-AC-046, KHO-AC-057; KHO-FR-013, KHO-FR-015; MENU-BR-004 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 97 | Dòng trừ kho có "người" và "người chịu trách nhiệm": khác nhau thế nào? Người ghi có chọn người chịu trách nhiệm khác mình không? Đề xuất: mặc định là người ghi, được chọn nhân viên khác trong ca. | KHO-AC-058; KHO-FR-016; KHO-UC-003 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 98 | Màn xem danh sách riêng (KHO-UC-007) ở đợt 2, nhưng dòng được ghi vào danh sách từ đợt 1. Nghiệm thu đợt 1 kiểm KHO-AC-061 … 065 bằng cách nào? Đề xuất: kiểm qua dữ liệu (bản xuất hoặc công cụ kiểm thử), không cần màn. | KHO-AC-061 … KHO-AC-065; KHO-FR-017; KHO-BR-008 | Chủ quán / TEST | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 99 | Món ở trạng thái "Chưa thu – Chờ pha" và đơn QR "chờ xác nhận" có tính là "còn món Chờ pha" khi bắt đầu đối soát không? Đề xuất: "Chưa thu – Chờ pha" có tính; đơn QR chờ xác nhận không tính (chưa vào hàng chờ pha). | KHO-AC-066 … KHO-AC-069; KHO-FR-018; KHO-BR-011 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 100 | "Tồn tính tại giờ đếm" là giờ nhập số đếm của từng mặt hàng hay giờ bắt đầu đối soát? Trong lúc đối soát có cho bán và trừ kho tiếp không? KHO-AC-079 viết theo giờ nhập số đếm từng mặt hàng và vẫn cho bán. | KHO-AC-079; KHO-FR-020; KHO-BR-011 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 101 | Tần suất "mỗi tuần" tính 7 ngày lịch hay 7 ngày quán mở (ngày quán nghỉ không tính, KHO-BR-012)? KHO-AC-070 giả định 05/12 → 08/12 là chưa tới lịch theo cả hai cách. | KHO-AC-070; KHO-FR-019; KHO-BR-012 | Chủ quán | trước đợt 1 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 102 | Mức cho phép tính ra theo % (ví dụ 5% × 1.225 ml = 61,25 ml) làm tròn thế nào, và so chênh lệch với mức trước hay sau khi làm tròn? Chênh quy ra tiền có phần lẻ (ví dụ −40 ml × 121,875 đ/ml) làm tròn về đồng thế nào? Đề xuất: so trên số chưa làm tròn; hiện mức làm tròn gần nhất 1 chữ số thập phân; tiền làm tròn gần nhất về đồng. AC 101–106, 156 đã chọn dữ liệu không phải làm tròn. | KHO-AC-080 … KHO-AC-085, KHO-AC-135; KHO-BR-015, CA-BR-010 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 103 | Nhập giá trị mức có 2 chữ số sau dấu phẩy (ví dụ 2,55): từ chối hay tự làm tròn? Thông báo hiện có "Giá trị phải là số không âm." không nói về số chữ số. Đề xuất: ô nhập không cho gõ chữ số thứ hai sau dấu phẩy. | KHO-AC-098 … KHO-AC-101; KHO-BR-015 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 104 | Lần đối soát đầu tiên của một mặt hàng (chưa có lần đối soát trước): khoảng thời gian trong biên bản bắt đầu từ đâu? Đề xuất: từ dòng kho đầu tiên của mặt hàng. | KHO-AC-093; KHO-BR-011, KHO-BR-012 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 105 | "Chưa báo kể từ lần báo trước" khi một ngày có 2 ca: Đá đã báo lúc chốt ca sáng 14:00, lúc chốt ca chiều 21:00 có nhắc lại Đá không? AC 147 đang hiểu "đã báo trong ca này thì không nhắc"; chưa có AC cho trường hợp báo ở ca trước cùng ngày. Đề xuất: nhắc khi nguyên liệu chưa được báo kể từ lần chốt ca trước. | KHO-AC-110, KHO-AC-126; KHO-BR-017 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 106 | DOC-19 KHO-SCR-005 chưa có câu chữ cảnh báo khi số còn lớn hơn đầu kỳ + nhập, và chưa nói ghi chú có bắt buộc không. Đề xuất: "Số còn lớn hơn đầu kỳ + nhập. Kiểm lại phiếu nhập và số còn, ghi chú rồi gửi."; ghi chú bắt buộc trong trường hợp này. | KHO-AC-120; KHO-BR-018 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 107 | Thông báo "Chênh (số) so với đầu kỳ + nhập − còn." hiện số kèm dấu và đơn vị không? AC 138 đang viết "Chênh −0,5 so với …". Đề xuất: kèm dấu và đơn vị mua ("Chênh −0,5 bao so với …"). | KHO-AC-117; KHO-BR-018 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 108 | Dòng dùng và dòng điều chỉnh của lần báo cuối ngày lưu theo đơn vị mua (bao) hay quy về đơn vị gốc theo hệ số? KHO-BR-001 ghi dòng điều chỉnh theo đơn vị gốc. Đề xuất: lưu theo đơn vị gốc (bao × hệ số), hiện theo đơn vị mua. AC 143, 144 đang viết theo bao. | KHO-AC-122, KHO-AC-123; KHO-BR-018, KHO-BR-001 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 109 | DOC-19 KHO-SCR-004 chưa có trường "đơn vị báo" và "số còn thực tế" khi chọn loại "nhân viên tự kiểm soát", chưa có thông báo khi thiếu số còn, và chưa có dòng thông báo "không có quyền". AC 125, 130 đang dùng "Bạn không có quyền làm việc này." và "Số không hợp lệ." (cùng chữ ở KHO-SCR-001 và DOC-06). Đề xuất: bổ sung vào DOC-19 đúng các chữ này (qua CR nếu đã baseline). | KHO-AC-104, KHO-AC-107, KHO-AC-109; KHO-BR-016 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 110 | Người không có việc 9 mở màn đối soát: chỉ ẩn danh sách chờ xác nhận (AC 151) hay hiện thông báo "Bạn không có quyền làm việc này."? KHO-SCR-003 chưa ghi. Đề xuất: ẩn danh sách và nút, không báo. | KHO-AC-130; KHO-BR-019 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 111 | Ghi chú: KHO-FR-054 ở DOC-06 0.8 còn ô Duyệt trống (các FR khác của phần này đã `ok`). AC 149–152 viết theo nội dung hiện hành; FR đổi thì AC xem lại. | KHO-AC-128 … KHO-AC-131 | SH chủ quán | trước khi duyệt DOC-07 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 112 | Số lần lặp và dữ liệu thử trong cách đo (20 lần cho thu tiền, 10 lần cho tìm và báo cáo ca, ca 40 đơn, 10 lần cắt điện mỗi thao tác, 7 ngày theo dõi sao lưu, 1.000 đơn một ngày) là đề xuất cách đo, không đổi ngưỡng. Ngưỡng "≤ 2 giây", "≤ 5 giây" hiểu là cho mọi lần đo (không lấy trung bình). Đồng ý không? | AC-NFR-001 … AC-NFR-003, AC-NFR-006, AC-NFR-008, AC-NFR-009, AC-NFR-026 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 113 | "Nơi khác máy quầy" để sao lưu là gì (USB, máy khác trong quán, đám mây)? Cần biết để dựng môi trường đo. Đề xuất: chốt ở DEV-01 cùng lúc chọn máy quầy. | AC-NFR-005 … AC-NFR-007, AC-NFR-024 | SH chủ quán | DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 114 | Đếm lần chạm khi trả tiền mặt: chạm phím số để nhập tiền khách đưa có tính không, và khách đưa tiền chẵn (cần nhập số tiền để thối) có thuộc phạm vi 6 lần chạm không? AC-NFR-017 đang đo với khách trả đúng số tiền, mỗi chạm tính 1. | AC-NFR-017 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 115 | "Ngưỡng" ở NFR-M01 gồm những gì (ví dụ mức tối thiểu cảnh báo sắp hết, thời gian cảnh báo trước hạn bán thành phẩm, bật/tắt bắt buộc lý do)? Cần danh sách để AC-NFR-021 thử đủ. | AC-NFR-021 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 116 | "Lưu trữ và lấy lại đơn" (việc 12, DON-BR-003) có được chuyển đơn ra khỏi dữ liệu đang dùng không? AC-NFR-015 đang coi lưu trữ rồi lấy lại phải giữ nguyên nội dung đơn (mã băm không đổi). | AC-NFR-015; DON-BR-003 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 117 | NFR-C01 "theo luật bảo vệ dữ liệu cá nhân": ai lập danh mục nghĩa vụ để rà soát (Luật 91/2025/QH15, NĐ 356/2025)? Bản sao lưu cũ còn tên, số điện thoại của khách đã xoá thì xử lý thế nào? | AC-NFR-028; KH-BR-004 | SH chủ quán | trước đợt 3 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |
| 118 | NFR-U03 tiếng Việt: có chữ nào được phép không phải tiếng Việt (ví dụ "QR", "VietQR", tên đơn vị "ml", "g")? AC-NFR-018 đang trừ tên riêng và dữ liệu người dùng nhập. | AC-NFR-018 | SH chủ quán | trước DEV-01 | Chấp nhận theo đề xuất/cách viết hiện tại của DOC-07 (chủ quán duyệt toàn bộ 2026-12-08) | ok |

## 8. Phê duyệt ▸ full

> Nợ tài liệu: chế độ mvp — chưa cần ký RACI đầy đủ; nghiệm thu bằng duyệt cột Duyệt trên từng AC và bảng việc BA-07.

| Vai trò | SH | Họ tên | Ngày |
|---|---|---|---|
| PO / Business Owner | | | |

