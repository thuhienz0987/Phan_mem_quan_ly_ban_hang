# DOC-04 — Quy tắc nghiệp vụ: Phần mềm quản lý bán hàng quán HIÊN — Module KHO, MENU, DON, TT, CA, KH

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.1 | 2026-12-03 | Draft | BA-03 | mvp |

> Nguyên tắc: `quy-tac/BA/DOC-04-business-rules.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.

## 1. Mục đích & phạm vi

- Module: KHO (kho và đối soát), MENU (menu và công thức), DON (đơn hàng), TT (thanh toán), CA (ca và tài khoản), KH (khách hàng, tích điểm). Một DOC-04 chung, chia theo module.
- Dựa trên: DOC-03 phiên bản 1.0, mục 7 (5 `BR` đã đăng ký) và mục 6 (`BRD`); khảo sát `ghi-chu/chung/khao-sat-2026-12.md`; ý tưởng gốc của chủ quán trong chat 2026-12-03 (viết tắt "ND").
- Đã đăng ký ở DOC-03 mục 7, giữ nguyên ID: KHO-BR-001, KHO-BR-002, DON-BR-001, DON-BR-002, KH-BR-001.
- **Quy tắc mới (chưa đăng ký)**: mọi `BR` còn lại trong mục 2. DOC-03 đã baseline nên phải mở CR (DOC-18) để thêm vào DOC-03 mục 7 trước khi DOC-04 được `ok`.
- Ký hiệu nguồn: "ND" = chủ quán nói trong ý tưởng gốc; "Đề xuất" = Claude đề xuất từ khảo sát, chủ quán chưa xác nhận. Tên quy tắc có "(đề xuất)" là chưa được chủ quán chốt.
- Đơn vị gốc dùng trong tài liệu: g (gam), ml, cái. Tiền tính bằng đồng (đ), số nguyên.
- Hiệu lực ghi theo đợt ở DOC-03 mục 3.1; ngày chạy từng đợt chưa có (câu hỏi 1).

## 2. Danh mục quy tắc

Loại: Kiểm tra (Validation) · Tính toán (Calculation) · Phân quyền (Authorization) · Suy luận (Inference) · Thời hạn (Timing).

| ID          | Tên quy tắc                                                                                                                                                                                                                               | Loại       | Ưu tiên (MoSCoW) | Nguồn                                                        | Hiệu lực từ                                  | Trace                      |
| ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ---------------- | ------------------------------------------------------------ | -------------------------------------------- | -------------------------- |
| KHO-BR-001  | Dữ liệu kho chỉ ghi thêm, sửa bằng dòng điều chỉnh (đề xuất)                                                                                                                                                                              | Kiểm tra   | Must             | Khảo sát mục 4.4                                             | Đợt 2 (ngày TBD)                             | KHO-BRD-005, KHO-BRD-002   |
| KHO-BR-002  | Chênh lệch vượt mức cho phép phải có lý do (đề xuất)                                                                                                                                                                                      | Kiểm tra   | Must             | Khảo sát mục 4.3; ND (đối soát kèm lý do)                    | Đợt 2 (ngày TBD)                             | KHO-BRD-005                |
| KHO-BR-003  | Mỗi nguyên liệu, đồ dùng có đúng một đơn vị gốc                                                                                                                                                                                           | Kiểm tra   | Must             | Khảo sát mục 4.1; ND (trái, kg, túi, lít, cái, ly, ống)      | Đợt 1 (ngày TBD)                             | KHO-BRD-001                |
| KHO-BR-004  | Lượng nhập quy đổi về đơn vị gốc theo hệ số quy đổi                                                                                                                                                                                       | Tính toán  | Must             | ND; Khảo sát mục 4.1                                         | Đợt 2 (ngày TBD)                             | KHO-BRD-001                |
| KHO-BR-005  | Trái cây nhập theo lô: số trái và tổng khối lượng cân                                                                                                                                                                                     | Tính toán  | Must             | ND (trái to nhỏ, theo kg); Khảo sát mục 4.1                  | Đợt 2 (ngày TBD)                             | KHO-BRD-001                |
| KHO-BR-006  | Trừ kho theo công thức khi món được đánh dấu xong (đề xuất)                                                                                                                                                                               | Tính toán  | Must             | ND (dùng theo đơn)                                           | Đợt 2 (ngày TBD)                             | KHO-BRD-002, MENU-BRD-002  |
| KHO-BR-007  | Mọi lượng dùng ngoài công thức phải có lý do                                                                                                                                                                                              | Kiểm tra   | Must             | ND (dư, thêm trái, làm lại, lý do)                           | Đợt 2 (ngày TBD)                             | KHO-BRD-004                |
| KHO-BR-008  | Lượng dùng ngoài công thức và ly 0đ vượt ngưỡng ngày phải được quản trị nắm bắt bảng danh sách riêng (đề xuất)                                                                                                                            | Phân quyền | Should           | Khảo sát mục 4.5                                             | Đợt 2 (ngày TBD)                             | KHO-BRD-004, CA-BRD-003    |
| KHO-BR-009  | Mẻ bán thành phẩm trừ nguyên liệu đầu vào, cộng thể tích ra thực tế                                                                                                                                                                       | Tính toán  | Should           | ND (trà ủ, nước pha sẵn tính ml/lít); Khảo sát mục 4.2       | Đợt 2 (ngày TBD)                             | KHO-BRD-003                |
| KHO-BR-010  | Mẻ bán thành phẩm hết hạn không được dùng và phải ghi huỷ                                                                                                                                                                                 | Thời hạn   | Should           | Khảo sát mục 4.2                                             | Đợt 2 (ngày TBD)                             | KHO-BRD-003, KHO-BRD-004   |
| KHO-BR-011  | Chênh lệch đối soát = tồn đếm − tồn tính, ghi thành dòng điều chỉnh                                                                                                                                                                       | Tính toán  | Must             | ND (đối soát cuối ngày, điều chỉnh)                          | Đợt 2 (ngày TBD)                             | KHO-BRD-005                |
| KHO-BR-012  | Mặt hàng trong danh sách đếm ngày được đếm mỗi ngày, còn lại mỗi tuần (đề xuất), có thể linh động thời điểm đối soát bất kỳ không cần theo thời gian cố định, chỉ cần biết từ ngày nào đến ngày nào, quản trị có quyền cấu hình linh hoạt | Thời hạn   | Should           | Khảo sát mục 3 (RR-09)                                       | Đợt 2 (ngày TBD)                             | KHO-BRD-005                |
| KHO-BR-013  | Tồn tính nhỏ hơn hoặc bằng mức tối thiểu thì cảnh báo sắp hết                                                                                                                                                                             | Suy luận   | Should           | Khảo sát mục 4.10                                            | Đợt 2 (ngày TBD)                             | KHO-BRD-006                |
| KHO-BR-014  | Ly thuỷ tinh là đồ dùng lại: không trừ theo đơn, theo dõi theo trạng thái                                                                                                                                                                 | Tính toán  | Could            | ND (ly rửa dùng lại); DOC-03 câu 5; Khảo sát mục 4.6         | Đợt 2 (ngày TBD)                             | KHO-BRD-007                |
| MENU-BR-001 | Giá bán theo món và hình thức (tại quán / mang đi); đơn giữ giá lúc bán                                                                                                                                                                   | Tính toán  | Must             | ND (menu tại quán và mang đi)                                | Đợt 1 (ngày TBD)                             | MENU-BRD-001               |
| MENU-BR-002 | Món có pha chế phải có công thức định lượng mới được bán                                                                                                                                                                                  | Kiểm tra   | Must             | ND (mỗi món có công thức định lượng)                         | Đợt 1 (ngày TBD)                             | MENU-BRD-002               |
| MENU-BR-003 | Công thức lưu theo phiên bản; đơn dùng phiên bản tại lúc bán (đề xuất)                                                                                                                                                                    | Kiểm tra   | Should           | Đề xuất (suy từ MENU-BRD-001)                                | Đợt 1 (ngày TBD)                             | MENU-BRD-002, MENU-BRD-003 |
| MENU-BR-004 | Giá vốn món = tổng (lượng × đơn giá gốc) của các dòng công thức (đề xuất)                                                                                                                                                                 | Tính toán  | Should           | Đề xuất                                                      | Đợt 2 (ngày TBD)                             | MENU-BRD-003               |
| MENU-BR-005 | Khuyến mãi: mỗi đơn tối đa một mã, số giảm không vượt tổng đơn (đề xuất)                                                                                                                                                                  | Tính toán  | Could            | ND (khuyến mãi); chi tiết là đề xuất                         | TBD                                          | MENU-BRD-004               |
| DON-BR-001  | Đơn khách tự gửi chỉ được pha sau khi nhân viên xác nhận (đề xuất)                                                                                                                                                                        | Phân quyền | Could            | Khảo sát mục 4.9                                             | Đợt 3 (ngày TBD)                             | DON-BRD-004                |
| DON-BR-002  | Mặc định thu tiền trước khi pha                                                                                                                                                                                                           | Thời hạn   | Must             | Chủ quán (DOC-03 câu 7)                                      | Đợt 1 (ngày TBD)                             | DON-BRD-002, TT-BRD-001    |
| DON-BR-003  | Mã đơn duy nhất, không dùng lại; đơn không xoá, chỉ huỷ kèm lý do, mã đơn tự sinh theo ngày tháng và số thứ tự tăng tiến, reset theo ngày . Có quyền cho vào lưu trữ theo khoảng thời gian để hạn chế dung lượng                          | Kiểm tra   | Must             | ND; Đề xuất (không xoá)                                      | Đợt 1 (ngày TBD)                             | DON-BRD-001, CA-BRD-001    |
| DON-BR-004  | Ly 0đ là đơn riêng, bắt buộc lý do, vẫn trừ kho theo công thức - hoặc ly tặng thì chọn loại tặng                                                                                                                                          | Kiểm tra   | Must             | ND (khách làm đổ thì làm ly 0đ)                              | Đợt 1 (ngày TBD)                             | KHO-BRD-004, DON-BRD-001   |
| DON-BR-005  | Lỗi tạm thời phải được đóng kèm cách xử lý trước khi chốt ca (đề xuất)                                                                                                                                                                    | Thời hạn   | Should           | ND (quên ly của khách ghi lỗi tạm thời); chi tiết là đề xuất | Đợt 1 (ngày TBD)                             | DON-BRD-002, TT-BRD-004    |
| TT-BR-001   | Tiền mặt: tiền nhận lớn hơn hoặc bằng số phải trả; tiền thối = nhận − phải trả. Nhập liệu phải ra tiền cần thối                                                                                                                           | Tính toán  | Must             | ND (tiền mặt có tiền thối)                                   | Đợt 1 (ngày TBD)                             | TT-BRD-001                 |
| TT-BR-002   | Chuyển khoản ghi số tiền, giờ, mã đơn và chỉ tính là đã nhận khi người thu xác nhận                                                                                                                                                       | Kiểm tra   | Must             | ND (lưu giờ, số tiền, đơn)                                   | Đợt 1 (ngày TBD)                             | TT-BRD-002                 |
| TT-BR-003   | Đơn chỉ thành "đã trả" khi tổng các khoản thu bằng số phải trả                                                                                                                                                                            | Kiểm tra   | Must             | Đề xuất                                                      | Đợt 1 (ngày TBD)                             | TT-BRD-001, TT-BRD-002     |
| TT-BR-004   | Chốt ca: lệch quỹ = tiền đếm − (đầu ca + thu tiền mặt − chi tiền mặt); lệch khác 0 phải có lý do (đề xuất)                                                                                                                                | Tính toán  | Must             | Khảo sát mục 4.8                                             | Đợt 1 (ngày TBD)                             | TT-BRD-004                 |
| CA-BR-001   | Mọi thao tác ghi người chịu trách nhiệm và thời điểm do hệ thống tự lấy                                                                                                                                                                   | Kiểm tra   | Must             | ND (luôn ghi giờ)                                            | Đợt 1 (ngày TBD)                             | CA-BRD-001                 |
| CA-BR-002   | Chung máy: chọn một người hoặc cả nhóm đang trong ca chịu trách nhiệm                                                                                                                                                                     | Phân quyền | Should           | ND (chịu trách nhiệm cùng hoặc chọn người)                   | Đợt 1 (ngày TBD)                             | CA-BRD-002                 |
| CA-BR-003   | Việc chỉ quản trị được làm                                                                                                                                                                                                                | Phân quyền | Must             | ND; DOC-03 CA-BRD-003                                        | Đợt 1 (ngày TBD)                             | CA-BRD-003                 |
| CA-BR-004   | Đơn, khoản thu chi chỉ ghi vào ca đang mở; ca đã chốt không ghi thêm (đề xuất)                                                                                                                                                            | Thời hạn   | Must             | Đề xuất                                                      | Đợt 1 (ngày TBD)                             | TT-BRD-004, CA-BRD-001     |
| KH-BR-001   | Chỉ lưu dữ liệu khách khi khách đồng ý                                                                                                                                                                                                    | Kiểm tra   | Must             | Luật 91/2025/QH15; NĐ 356/2025                               | 2026-01-01 (luật); phần mềm áp dụng từ đợt 3 | KH-BRD-001                 |
| KH-BR-002   | Mỗi ly có tính tiền cộng 1 điểm cho khách gắn với đơn đã trả hoặc mỗi đơn, quản trị viên được cấu hình phần này                                                                                                                           | Tính toán  | Could            | Chủ quán (DOC-03 câu 6); chi tiết là đề xuất                 | Đợt 3 (ngày TBD)                             | KH-BRD-001, KH-BRD-002     |
| KH-BR-003   | Đủ số điểm do quản trị đặt thì được đổi thưởng, đổi xong trừ đúng số điểm đó                                                                                                                                                              | Suy luận   | Could            | Chủ quán (DOC-03 câu 6)                                      | Đợt 3 (ngày TBD)                             | KH-BRD-002                 |
| KH-BR-004   | Khách yêu cầu xoá thì xoá tên, số điện thoại; đơn cũ giữ lại không gắn khách                                                                                                                                                              | Kiểm tra   | Must             | Luật 91/2025/QH15; DOC-03 KH-BRD-001                         | 2026-01-01 (luật); phần mềm áp dụng từ đợt 3 | KH-BRD-001                 |

## 3. Chi tiết quy tắc

Bắt buộc cho mọi `BR` mức Must. Các mức khác ▸ full: viết gọn ở mục 3.2.

### 3.1 Quy tắc mức Must

### KHO-BR-001 — Dữ liệu kho chỉ ghi thêm, sửa bằng dòng điều chỉnh (đề xuất)

| Trường               | Nội dung                                                                                                                                                                         |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Phát biểu            | Dòng kho (nhập, dùng, huỷ, đối soát, điều chỉnh) đã ghi thì không được sửa hay xoá; muốn sửa sai thì ghi thêm một dòng điều chỉnh trỏ về dòng sai.                               |
| Nếu (IF)             | Có người muốn thay đổi số lượng, đơn giá hoặc lý do của một dòng kho đã ghi                                                                                                      |
| Thì (THEN)           | Giữ nguyên dòng cũ; ghi dòng điều chỉnh mới gồm: dòng gốc, lượng chênh (âm hoặc dương, đơn vị gốc), lý do, người, giờ. chọn tăng hay giảm , bao nhiêu, bổ sung hay nhầm, trừ bớt |
| Trừ khi (UNLESS)     | Không có. Quản trị cũng sửa bằng dòng điều chỉnh.                                                                                                                                |
| Ví dụ đúng           | Nhập nhầm 5 kg cam thay vì 3 kg: thêm dòng điều chỉnh −2.000 g, lý do "nhập nhầm", trỏ về dòng nhập.                                                                             |
| Ví dụ ngoại lệ       | Không có. Đối soát hôm qua đếm sai: không sửa dòng đối soát cũ, thêm dòng điều chỉnh có ghi chú "đối soát ngày … đếm sai" (ND: đối soát sai ghi chú).                            |
| Nguồn                | Khảo sát mục 4.4 (đề xuất)                                                                                                                                                       |
| Hiệu lực             | Từ ngày chạy đợt 2 (TBD) đến không thời hạn                                                                                                                                      |
| Ưu tiên khi xung đột | Thắng CA-BR-003 (quyền toàn bộ của quản trị không gồm xoá, sửa dòng kho)                                                                                                         |
| Trace                | KHO-BRD-005, KHO-BRD-002                                                                                                                                                         |

### KHO-BR-002 — Chênh lệch vượt mức cho phép phải có lý do (đề xuất)

| Trường | Nội dung |
|---|---|
| Phát biểu | Khi đối soát, nếu chênh lệch của một nguyên liệu vượt mức cho phép của nguyên liệu đó thì phải chọn lý do mới chốt được đối soát. |
| Nếu (IF) | Giá trị tuyệt đối của chênh lệch (KHO-BR-011) lớn hơn mức cho phép của nguyên liệu (không bao gồm mốc) |
| Thì (THEN) | Không cho chốt đối soát của nguyên liệu đó khi chưa có lý do (chọn từ danh sách lý do, kèm ghi chú tự do) |
| Trừ khi (UNLESS) | Chênh lệch nhỏ hơn hoặc bằng mức cho phép: vẫn ghi dòng điều chỉnh, lý do không bắt buộc |
| Ví dụ đúng | Sữa đặc: tồn tính 1.200 g, đếm 1.050 g, lệch −150 g; giả sử mức cho phép 50 g thì phải chọn lý do (ví dụ "đổ", "pha dư"). |
| Ví dụ ngoại lệ | Cùng mức cho phép 50 g, lệch −30 g: chốt được, không bắt lý do. |
| Nguồn | Khảo sát mục 4.3 (đề xuất); ND: đối soát cuối ngày kèm lý do |
| Hiệu lực | Từ ngày chạy đợt 2 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | KHO-BRD-005 |

Mức cho phép của từng nguyên liệu: TBD (câu hỏi 2). Số trong ví dụ là giả.

### KHO-BR-003 — Mỗi nguyên liệu, đồ dùng có đúng một đơn vị gốc

| Trường | Nội dung |
|---|---|
| Phát biểu | Mỗi nguyên liệu hoặc đồ dùng chọn một đơn vị gốc trong ba loại: g, ml, cái. Mọi tồn, công thức, đối soát của nó đều lưu theo đơn vị gốc này. |
| Nếu (IF) | Tạo một nguyên liệu hoặc đồ dùng mới |
| Thì (THEN) | Bắt buộc chọn đúng một đơn vị gốc (g, ml hoặc cái); không đổi đơn vị gốc khi nguyên liệu đã có dòng kho |
| Trừ khi (UNLESS) | Không có |
| Ví dụ đúng | Cà phê hạt: g. Sữa tươi: ml. Ly nhựa mang đi: cái. Trái cam: g (xem KHO-BR-005). |
| Ví dụ ngoại lệ | Không có |
| Nguồn | Khảo sát mục 4.1; ND: đơn vị trái, kg, túi, lít, cái, ly, ống |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD; công thức cần đơn vị gốc) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | KHO-BRD-001 |

### KHO-BR-004 — Lượng nhập quy đổi về đơn vị gốc theo hệ số quy đổi

| Trường | Nội dung |
|---|---|
| Phát biểu | Hàng nhập ghi theo đơn vị mua (túi, kg, lít, hộp, trái, ống…), hệ thống nhân với hệ số quy đổi của nguyên liệu để ra lượng theo đơn vị gốc. |
| Nếu (IF) | Ghi một dòng nhập theo đơn vị mua |
| Thì (THEN) | Lượng gốc = số lượng mua × hệ số quy đổi (đơn vị gốc trên 1 đơn vị mua); lưu cả số lượng mua, đơn vị mua, hệ số đã dùng và lượng gốc |
| Trừ khi (UNLESS) | Đơn vị mua chưa có hệ số với nguyên liệu này: không cho ghi dòng nhập tới khi quản trị khai báo hệ số. Trái cây theo KHO-BR-005. |
| Ví dụ đúng | Cà phê: 2 túi × 500 g/túi = 1.000 g. Sữa tươi: 3 lít × 1.000 ml/lít = 3.000 ml. (Hệ số là dữ liệu giả.) |
| Ví dụ ngoại lệ | Nhập "1 thùng" sữa khi chưa khai báo thùng = bao nhiêu ml: bị từ chối. |
| Nguồn | ND; Khảo sát mục 4.1 |
| Hiệu lực | Từ ngày chạy đợt 2 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Thua KHO-BR-005 với trái cây |
| Trace | KHO-BRD-001 |

### KHO-BR-005 — Trái cây nhập theo lô: số trái và tổng khối lượng cân

| Trường | Nội dung |
|---|---|
| Phát biểu | Trái cây to nhỏ không đều nên mỗi lần nhập là một lô, ghi số trái và tổng khối lượng cân thực tế; tồn tính theo g. |
| Nếu (IF) | Nhập một nguyên liệu thuộc nhóm trái cây |
| Thì (THEN) | Bắt buộc ghi số trái và tổng khối lượng (g); lượng gốc = tổng khối lượng; khối lượng bình quân 1 trái của lô = tổng khối lượng ÷ số trái (để đổi khi công thức ghi theo trái) |
| Trừ khi (UNLESS) | Mua theo kg không đếm trái: chỉ bắt buộc tổng khối lượng, số trái để trống |
| Ví dụ đúng | Lô cam: 20 trái, cân 3.600 g; bình quân 180 g/trái. |
| Ví dụ ngoại lệ | Chanh dây mua 2 kg không đếm: ghi 2.000 g, không có số trái. |
| Nguồn | ND (trái cây to nhỏ, theo kg); Khảo sát mục 4.1 |
| Hiệu lực | Từ ngày chạy đợt 2 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Thắng KHO-BR-004 với trái cây |
| Trace | KHO-BRD-001 |

Công thức món trái cây ghi theo g hay theo trái: TBD (câu hỏi 3).

### KHO-BR-006 — Trừ kho theo công thức khi món được đánh dấu xong (đề xuất)

| Trường | Nội dung |
|---|---|
| Phát biểu | Mỗi món trong đơn khi được đánh dấu xong thì hệ thống trừ kho từng nguyên liệu bằng lượng trong công thức nhân số lượng, mỗi dòng trừ gắn mã đơn. |
| Nếu (IF) | Một món trong đơn được đánh dấu "pha xong" (hoặc "đã giao" với món không qua pha chế) |
| Thì (THEN) | Ghi dòng dùng cho mỗi nguyên liệu: lượng = lượng trong công thức (theo hình thức tại quán / mang đi, phiên bản tại lúc bán) × số lượng món; gắn mã đơn, người, giờ |
| Trừ khi (UNLESS) | Món bị huỷ trước khi đánh dấu xong: không trừ. Món bị huỷ sau khi đã xong: không hoàn kho, phần đã làm ghi theo KHO-BR-007. |
| Ví dụ đúng | Đơn có 2 cà phê sữa mang đi, công thức mỗi ly 20 g cà phê, 30 ml sữa đặc, 1 ly nhựa, 1 ống: trừ 40 g, 60 ml, 2 ly nhựa, 2 ống. |
| Ví dụ ngoại lệ | Khách đổi ý trước khi pha, món bị huỷ: không có dòng trừ nào. |
| Nguồn | ND (dùng theo đơn); thời điểm trừ là đề xuất |
| Hiệu lực | Từ ngày chạy đợt 2 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | KHO-BRD-002, MENU-BRD-002 |

### KHO-BR-007 — Mọi lượng dùng ngoài công thức phải có lý do

| Trường | Nội dung |
|---|---|
| Phát biểu | Lượng nguyên liệu dùng thêm hoặc mất đi không theo công thức của một đơn bán đều phải ghi thành dòng riêng có lý do. |
| Nếu (IF) | Có lượng dùng thêm cho một món (ví dụ trái ít nước phải thêm trái), làm lại, đổ vỡ, hư hỏng, hết hạn, hoặc dư sau khi pha |
| Thì (THEN) | Ghi dòng kho riêng: nguyên liệu, lượng (đơn vị gốc), lý do chọn từ danh sách, gắn mã đơn nếu liên quan, người, giờ. Không có lý do thì không ghi được. |
| Trừ khi (UNLESS) | Không có |
| Ví dụ đúng | Cam ít nước, thêm 1 trái cho đơn D-0012: dòng dùng thêm 180 g cam, lý do "trái ít nước", gắn D-0012. |
| Ví dụ ngoại lệ | Không có |
| Nguồn | ND (dư, thêm trái, đối soát kèm lý do) |
| Hiệu lực | Từ ngày chạy đợt 2 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có. Vượt ngưỡng thì áp thêm KHO-BR-008. |
| Trace | KHO-BRD-004 |

Danh sách lý do khởi đầu (đề xuất, quản trị sửa được): khách làm đổ, làm lại do pha sai, trái ít nước, đổ vỡ, hư hỏng, hết hạn, pha dư, khác (ghi chú bắt buộc).

### KHO-BR-011 — Chênh lệch đối soát = tồn đếm − tồn tính, ghi thành dòng điều chỉnh

| Trường | Nội dung |
|---|---|
| Phát biểu | Khi đối soát, mỗi nguyên liệu được đếm có chênh lệch = tồn đếm − tồn tính tại giờ đếm; chênh lệch khác 0 được ghi thành dòng điều chỉnh để tồn tính bằng tồn đếm. |
| Nếu (IF) | Người đếm nhập tồn đếm của một nguyên liệu và chốt đối soát |
| Thì (THEN) | Tồn tính = tổng mọi dòng kho của nguyên liệu tới giờ đếm; chênh lệch = tồn đếm − tồn tính (âm là thiếu, dương là dư); chênh lệch khác 0 thì ghi dòng điều chỉnh bằng đúng chênh lệch, kèm người đếm, giờ |
| Trừ khi (UNLESS) | Chênh lệch bằng 0: không ghi dòng điều chỉnh, chỉ ghi lần đếm |
| Ví dụ đúng | Tồn tính sữa tươi 2.400 ml, đếm 2.250 ml: chênh lệch −150 ml, ghi dòng điều chỉnh −150 ml. |
| Ví dụ ngoại lệ | Tồn tính 500 g, đếm 500 g: không có dòng điều chỉnh. |
| Nguồn | ND (đối soát cuối ngày, điều chỉnh) |
| Hiệu lực | Từ ngày chạy đợt 2 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có. Lý do theo KHO-BR-002. |
| Trace | KHO-BRD-005 |

### MENU-BR-001 — Giá bán theo món và hình thức; đơn giữ giá lúc bán

| Trường | Nội dung |
|---|---|
| Phát biểu | Mỗi món có giá riêng cho uống tại quán và mang đi; dòng món trong đơn lưu giá tại lúc bán, đổi giá sau đó không làm đổi đơn cũ. |
| Nếu (IF) | Thêm một món vào đơn |
| Thì (THEN) | Lấy giá theo hình thức của dòng món (tại quán hoặc mang đi) đang hiệu lực tại giờ thêm; lưu giá đó vào dòng món |
| Trừ khi (UNLESS) | Món chỉ bán một hình thức: không cho chọn hình thức còn lại |
| Ví dụ đúng | Cà phê sữa tại quán 25.000đ, mang đi 22.000đ (giá giả). Hôm sau tăng giá, đơn hôm trước vẫn 25.000đ. |
| Ví dụ ngoại lệ | Món chỉ có tại quán: không thêm được với hình thức mang đi. |
| Nguồn | ND (menu uống tại quán và mang đi) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | MENU-BRD-001 |

### MENU-BR-002 — Món có pha chế phải có công thức định lượng mới được bán

| Trường | Nội dung |
|---|---|
| Phát biểu | Món đánh dấu "có pha chế" phải có công thức gồm ít nhất một dòng nguyên liệu với lượng lớn hơn 0 (đơn vị gốc) cho mỗi hình thức bán; thiếu thì món không được bán. |
| Nếu (IF) | Món có pha chế VÀ hình thức bán (tại quán hoặc mang đi) chưa có công thức hợp lệ |
| Thì (THEN) | Không cho thêm món đó với hình thức đó vào đơn |
| Trừ khi (UNLESS) | Món không có pha chế (ví dụ nước đóng chai): công thức là một dòng chính món đó, số lượng 1 cái |
| Ví dụ đúng | Trà đào mang đi có công thức: trà ủ 150 ml, syrup đào 20 ml, đào 2 miếng, ly nhựa 1 cái, ống 1 cái. Tại quán: như trên nhưng không có ly nhựa, ống (ly thuỷ tinh theo KHO-BR-014). |
| Ví dụ ngoại lệ | Nước suối chai: công thức 1 chai. |
| Nguồn | ND (mỗi món có công thức định lượng) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | MENU-BRD-002 |

### DON-BR-002 — Mặc định thu tiền trước khi pha

| Trường | Nội dung |
|---|---|
| Phát biểu | Đơn phải ở trạng thái "đã trả" (TT-BR-003) thì các món mới được chuyển sang pha. |
| Nếu (IF) | Đơn chưa "đã trả" VÀ có người muốn bắt đầu pha món của đơn |
| Thì (THEN) | Không cho chuyển món sang pha |
| Trừ khi (UNLESS) | (1) Đơn 0đ (DON-BR-004). (2) Đơn được đánh dấu "trả sau" bởi người có quyền, ghi người và giờ; đơn trả sau phải "đã trả" trước khi chốt ca. Ai được cho trả sau: TBD (câu hỏi 9). |
| Ví dụ đúng | Khách gọi 2 món, chưa trả: chưa pha được. |
| Ví dụ ngoại lệ | Khách quen gọi thêm, chủ quán cho trả sau: được pha, đơn ghi "trả sau". |
| Nguồn | Chủ quán (DOC-03 câu 7: ưu tiên trước khi uống) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Thua DON-BR-004 (ly 0đ không cần thu tiền) |
| Trace | DON-BRD-002, TT-BRD-001 |

### DON-BR-003 — Mã đơn duy nhất, không dùng lại; đơn không xoá, chỉ huỷ kèm lý do

| Trường | Nội dung |
|---|---|
| Phát biểu | Mỗi đơn có một mã không trùng với mọi đơn khác, kể cả đơn đã huỷ; đơn đã tạo không bị xoá, chỉ chuyển sang "đã huỷ" với lý do. |
| Nếu (IF) | Tạo đơn mới, hoặc có người muốn bỏ một đơn |
| Thì (THEN) | Tạo đơn: cấp mã mới chưa từng cấp. Bỏ đơn: chuyển trạng thái "đã huỷ", bắt buộc lý do, ghi người, giờ |
| Trừ khi (UNLESS) | Không có. Đơn đã "đã trả" muốn huỷ thì phải ghi hoàn tiền tương ứng. |
| Ví dụ đúng | Hai máy cùng tạo đơn khi mất mạng vẫn ra hai mã khác nhau (cách sinh mã thuộc DOC-08). |
| Ví dụ ngoại lệ | Không có |
| Nguồn | ND (mã đơn); không xoá là đề xuất |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Thắng CA-BR-003 (quản trị cũng không xoá đơn). KH-BR-004 chỉ bỏ liên kết khách, không xoá đơn. |
| Trace | DON-BRD-001, CA-BRD-001 |

### DON-BR-004 — Ly 0đ là đơn riêng, bắt buộc lý do, vẫn trừ kho theo công thức

| Trường | Nội dung |
|---|---|
| Phát biểu | Ly làm không thu tiền (khách làm đổ làm ly mới, làm lại do pha sai…) được ghi thành đơn riêng tổng 0đ, có lý do, gắn đơn gốc nếu có; nguyên liệu vẫn trừ theo công thức. |
| Nếu (IF) | Cần làm một ly không thu tiền |
| Thì (THEN) | Tạo đơn 0đ: bắt buộc lý do (danh sách ở KHO-BR-007), gắn mã đơn gốc nếu có; đơn coi như "đã trả" với số tiền 0đ; trừ kho theo KHO-BR-006 |
| Trừ khi (UNLESS) | Không có |
| Ví dụ đúng | Khách làm đổ ly trà đào của đơn D-0020: tạo đơn 0đ, lý do "khách làm đổ", gắn D-0020. |
| Ví dụ ngoại lệ | Không có |
| Nguồn | ND (khách làm đổ thì làm ly 0đ) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD); trừ kho từ đợt 2 |
| Ưu tiên khi xung đột | Thắng DON-BR-002. Không cộng điểm (KH-BR-002). Vượt ngưỡng thì áp thêm KHO-BR-008. |
| Trace | KHO-BRD-004, DON-BRD-001 |

### TT-BR-001 — Tiền mặt: tiền nhận lớn hơn hoặc bằng số phải trả; tiền thối = nhận − phải trả

| Trường | Nội dung |
|---|---|
| Phát biểu | Khoản thu tiền mặt ghi số tiền khách đưa, số phải trả, tiền thối và giờ; tiền thối = tiền nhận − số phải trả. |
| Nếu (IF) | Thu tiền mặt cho phần còn phải trả của đơn |
| Thì (THEN) | Tiền nhận phải lớn hơn hoặc bằng phần còn phải trả; tiền thối = tiền nhận − phần còn phải trả; ghi giờ thu |
| Trừ khi (UNLESS) | Tiền nhận nhỏ hơn phần còn phải trả: chỉ hợp lệ khi phần còn lại được trả bằng chuyển khoản (TT-BR-003, câu hỏi 10) |
| Ví dụ đúng | Phải trả 47.000đ, khách đưa 100.000đ: tiền thối 53.000đ. |
| Ví dụ ngoại lệ | Phải trả 47.000đ, khách đưa 50.000đ tiền mặt: thối 3.000đ. Khách đưa 40.000đ: không đóng được đơn bằng tiền mặt. |
| Nguồn | ND (tiền mặt có tiền thối) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | TT-BRD-001 |

### TT-BR-002 — Chuyển khoản ghi số tiền, giờ, mã đơn và chỉ tính là đã nhận khi người thu xác nhận

| Trường | Nội dung |
|---|---|
| Phát biểu | Khoản thu chuyển khoản ghi số tiền, giờ, mã đơn (trong nội dung chuyển khoản), ngân hàng nhận; chỉ được tính vào đơn khi người thu xác nhận đã thấy tiền về đúng số. |
| Nếu (IF) | Khách trả bằng chuyển khoản |
| Thì (THEN) | Ghi khoản chờ: số tiền phải chuyển, mã đơn, giờ tạo; khi người thu xác nhận đã thấy tiền về: ghi số tiền thực nhận, giờ xác nhận, người xác nhận |
| Trừ khi (UNLESS) | Đợt 3 có tự xác nhận (TT-BRD-003): khoản được tính khi dịch vụ báo số dư khớp mã đơn và số tiền, không cần người xác nhận |
| Ví dụ đúng | Đơn D-0031 phải trả 55.000đ, khách chuyển, thu ngân thấy 55.000đ về lúc 09:42 và xác nhận. |
| Ví dụ ngoại lệ | Tiền về 50.000đ: ghi thực nhận 50.000đ, đơn chưa "đã trả" (TT-BR-003); xử lý dư, thiếu: TBD (câu hỏi 11). |
| Nguồn | ND (chuyển khoản lưu giờ, số tiền, đơn) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | TT-BRD-002 |

### TT-BR-003 — Đơn chỉ thành "đã trả" khi tổng các khoản thu bằng số phải trả

| Trường | Nội dung |
|---|---|
| Phát biểu | Số phải trả = tổng tiền món − giảm giá; đơn thành "đã trả" khi tổng các khoản đã nhận (tiền mặt sau khi trừ tiền thối, chuyển khoản đã xác nhận) bằng đúng số phải trả. |
| Nếu (IF) | Tổng các khoản đã nhận của đơn bằng số phải trả |
| Thì (THEN) | Đơn chuyển "đã trả", ghi giờ |
| Trừ khi (UNLESS) | Số phải trả là 0đ (DON-BR-004): "đã trả" ngay khi tạo |
| Ví dụ đúng | Phải trả 80.000đ: chuyển khoản đã xác nhận 80.000đ, đơn "đã trả". |
| Ví dụ ngoại lệ | Đơn 0đ: "đã trả" khi tạo. |
| Nguồn | Đề xuất |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | TT-BRD-001, TT-BRD-002 |

### TT-BR-004 — Chốt ca: lệch quỹ phải có lý do khi khác 0 (đề xuất)

| Trường | Nội dung |
|---|---|
| Phát biểu | Khi chốt ca, tiền mặt tính = tiền đầu ca + thu tiền mặt − chi tiền mặt trong ca; lệch = tiền đếm thực − tiền mặt tính; lệch khác 0 phải có lý do mới chốt được. |
| Nếu (IF) | Người chốt ca nhập tiền đếm thực VÀ lệch khác 0đ |
| Thì (THEN) | Bắt buộc lý do; ghi số đầu ca, thu, chi, tính, đếm, lệch, người, giờ |
| Trừ khi (UNLESS) | Lệch bằng 0đ: chốt không cần lý do |
| Ví dụ đúng | Đầu ca 500.000đ, thu 820.000đ, chi 120.000đ: tính 1.200.000đ; đếm 1.190.000đ; lệch −10.000đ, phải ghi lý do. |
| Ví dụ ngoại lệ | Đếm đúng 1.200.000đ: lệch 0đ. |
| Nguồn | Khảo sát mục 4.8 (đề xuất); có ngưỡng hay không: câu hỏi 12 |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | TT-BRD-004 |

### CA-BR-001 — Mọi thao tác ghi người chịu trách nhiệm và thời điểm do hệ thống tự lấy

| Trường | Nội dung |
|---|---|
| Phát biểu | Mọi lần tạo, đổi trạng thái, thu tiền, ghi kho, chốt ca đều lưu người chịu trách nhiệm (CA-BR-002) và thời điểm (ngày, giờ, phút, giây) lấy từ đồng hồ máy; người dùng không nhập tay giờ. |
| Nếu (IF) | Có một thao tác làm thay đổi dữ liệu |
| Thì (THEN) | Ghi kèm người chịu trách nhiệm, thời điểm, máy thao tác |
| Trừ khi (UNLESS) | Không có. Khi mất mạng vẫn ghi theo đồng hồ máy, đồng bộ sau. |
| Ví dụ đúng | Đơn D-0040 tạo 08:15:02 bởi An, đánh dấu pha xong 08:19:40 bởi Bình. |
| Ví dụ ngoại lệ | Không có |
| Nguồn | ND (luôn ghi giờ) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | CA-BRD-001 |

### CA-BR-003 — Việc chỉ quản trị được làm

| Trường | Nội dung |
|---|---|
| Phát biểu | Chỉ quản trị được: sửa món, giá, công thức, khuyến mãi; khai báo nguyên liệu, hệ số quy đổi, mức cho phép, mức tối thiểu, ngưỡng; duyệt việc vượt ngưỡng (KHO-BR-008); cho trả sau (nếu câu hỏi 9 chốt vậy); cấu hình tích điểm; xoá dữ liệu khách; quản lý tài khoản, PIN; xem báo cáo mọi ca. |
| Nếu (IF) | Người chịu trách nhiệm không có vai trò quản trị VÀ thao tác thuộc danh sách trên |
| Thì (THEN) | Không cho thực hiện |
| Trừ khi (UNLESS) | Không có |
| Ví dụ đúng | Nhân viên muốn đổi giá món: bị từ chối. |
| Ví dụ ngoại lệ | Không có |
| Nguồn | DOC-03 CA-BRD-003; danh sách cụ thể là đề xuất |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Thua KHO-BR-001 và DON-BR-003 (quản trị cũng không xoá, sửa dòng kho và đơn) |
| Trace | CA-BRD-003 |

### CA-BR-004 — Đơn, khoản thu chi chỉ ghi vào ca đang mở; ca đã chốt không ghi thêm (đề xuất)

| Trường | Nội dung |
|---|---|
| Phát biểu | Đơn, khoản thu, khoản chi tiền mặt thuộc đúng một ca đang mở trên máy; khi chưa mở ca thì không ghi được; ca đã chốt thì không ghi thêm vào ca đó. |
| Nếu (IF) | Có thao tác tạo đơn, thu hoặc chi tiền |
| Thì (THEN) | Gắn vào ca đang mở; không có ca mở thì yêu cầu mở ca (nhập tiền đầu ca) trước |
| Trừ khi (UNLESS) | Không có. Sai sót của ca đã chốt ghi vào ca đang mở, có ghi chú trỏ về ca cũ. |
| Ví dụ đúng | Ca sáng chốt 13:00; đơn 13:05 thuộc ca chiều. |
| Ví dụ ngoại lệ | Không có |
| Nguồn | Đề xuất (để tính được TT-BR-004) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | TT-BRD-004, CA-BRD-001 |

### KH-BR-001 — Chỉ lưu dữ liệu khách khi khách đồng ý

| Trường | Nội dung |
|---|---|
| Phát biểu | Tên, số điện thoại của khách chỉ được lưu khi khách đồng ý, sau khi được nói rõ mục đích là tích điểm; lưu kèm thời điểm và người ghi nhận đồng ý. |
| Nếu (IF) | Muốn lưu tên hoặc số điện thoại của một khách |
| Thì (THEN) | Phải có ghi nhận đồng ý (có / không, thời điểm, người ghi nhận, mục đích "tích điểm"); không có thì không lưu |
| Trừ khi (UNLESS) | Không có. Mức miễn trừ cho hộ kinh doanh chưa rõ (câu hỏi 15); tới khi rõ, áp dụng đủ quy tắc này. |
| Ví dụ đúng | Khách đồng ý tích điểm: lưu số điện thoại kèm đồng ý lúc 10:05, nhân viên An ghi nhận. |
| Ví dụ ngoại lệ | Không có |
| Nguồn | Luật 91/2025/QH15; NĐ 356/2025 (khảo sát mục 2; số điều khoản chưa tra: câu hỏi 15) |
| Hiệu lực | Từ 2026-01-01 (ngày luật có hiệu lực theo khảo sát) đến không thời hạn; phần mềm áp dụng từ đợt 3 |
| Ưu tiên khi xung đột | Thắng KH-BR-002 (không đồng ý thì không tích điểm) |
| Trace | KH-BRD-001 |

### KH-BR-004 — Khách yêu cầu xoá thì xoá tên, số điện thoại; đơn cũ giữ lại không gắn khách

| Trường | Nội dung |
|---|---|
| Phát biểu | Khi khách yêu cầu xoá dữ liệu, quản trị xoá tên, số điện thoại và điểm của khách; các đơn cũ vẫn giữ nhưng không còn gắn với khách. |
| Nếu (IF) | Khách yêu cầu xoá dữ liệu của mình |
| Thì (THEN) | Xoá tên, số điện thoại, điểm; bỏ liên kết khách khỏi các đơn; ghi lại việc xoá (người, giờ) không kèm dữ liệu đã xoá |
| Trừ khi (UNLESS) | Không có |
| Ví dụ đúng | Khách gọi điện xin xoá: quản trị xoá, đơn cũ của khách còn trong báo cáo doanh thu nhưng không có tên. |
| Ví dụ ngoại lệ | Không có |
| Nguồn | Luật 91/2025/QH15 (khảo sát mục 2); DOC-03 KH-BRD-001 (xoá được khi khách yêu cầu) |
| Hiệu lực | Từ 2026-01-01 (luật) đến không thời hạn; phần mềm áp dụng từ đợt 3 |
| Ưu tiên khi xung đột | Không xung đột với DON-BR-003: đơn không bị xoá |
| Trace | KH-BRD-001 |

### 3.2 Quy tắc mức Should / Could ▸ full

Chế độ mvp: viết gọn một dòng, đủ để DOC-05 và DEV dùng; khối chi tiết theo mẫu để sau (nợ tài liệu).

| # | BR | Nếu (IF) | Thì (THEN) | Trừ khi (UNLESS) |
|---|---|---|---|---|
| 1 | KHO-BR-008 | Trong một ngày, tổng lượng dùng ngoài công thức của một nguyên liệu, hoặc số ly 0đ, vượt ngưỡng (TBD, câu hỏi 4) | Dòng hoặc đơn vượt ngưỡng ở trạng thái "chờ duyệt" tới khi quản trị duyệt; vẫn được làm ly cho khách | Người ghi là quản trị: tự duyệt |
| 2 | KHO-BR-009 | Ghi một mẻ bán thành phẩm (trà ủ, cold brew, syrup) | Trừ nguyên liệu đầu vào theo công thức mẻ; cộng thể tích ra thực tế (ml) do người làm đo; ghi hạn dùng = giờ làm + thời hạn của loại đó | Không có |
| 3 | KHO-BR-010 | Mẻ bán thành phẩm đã quá hạn dùng (quá giờ hạn, không bao gồm mốc) | Không trừ mẻ đó cho đơn; phần còn lại phải ghi huỷ, lý do "hết hạn". Thời hạn từng loại: TBD (câu hỏi 5) | Không có |
| 4 | KHO-BR-012 | Nguyên liệu nằm trong danh sách đếm ngày (đắt, dễ hỏng; quản trị chọn) | Đếm và đối soát mỗi ngày trước khi chốt ngày; nguyên liệu khác đếm mỗi tuần. Danh sách: TBD (câu hỏi 6) | Quản trị chọn đếm toàn bộ trong ngày đó |
| 5 | KHO-BR-013 | Tồn tính của nguyên liệu nhỏ hơn hoặc bằng mức tối thiểu do quản trị đặt (bao gồm mốc), hoặc mẻ bán thành phẩm còn ít hơn 2 giờ tới hạn, không bao gồm mốc (đề xuất, câu hỏi 5) | Cảnh báo và đưa vào danh sách cần mua / cần làm mẻ mới | Nguyên liệu chưa đặt mức tối thiểu: không cảnh báo |
| 6 | KHO-BR-014 | Đồ dùng lại (ly thuỷ tinh, thìa) | Không trừ theo đơn; theo dõi số theo trạng thái sạch, chờ rửa, vỡ; vỡ ghi lý do theo KHO-BR-007; nhập thêm cộng vào sạch; đếm đối soát như nguyên liệu | Ly, ống, nắp mang đi là đồ dùng một lần: trừ theo công thức (MENU-BR-002) |
| 7 | MENU-BR-003 | Quản trị sửa công thức của một món | Tạo phiên bản công thức mới có hiệu lực từ giờ lưu; đơn đã bán giữ phiên bản cũ | Không có |
| 8 | MENU-BR-004 | Tính giá vốn món | Giá vốn = tổng (lượng trong công thức × đơn giá gốc); đơn giá gốc = giá lần nhập gần nhất ÷ lượng gốc của lần nhập đó (đề xuất; bình quân hay gần nhất: câu hỏi 7); lãi gộp = giá bán − giá vốn | Nguyên liệu chưa có giá nhập: giá vốn món ghi "thiếu giá" |
| 9 | MENU-BR-005 | Áp một mã khuyến mãi vào đơn | Mã phải đang trong thời gian hiệu lực; mỗi đơn tối đa một mã (đề xuất); số giảm nhỏ hơn hoặc bằng tổng tiền món; đơn lưu mã và số tiền giảm. Loại giảm và có cộng với đổi thưởng không: TBD (câu hỏi 8) | Không có |
| 10 | DON-BR-001 | Đơn do khách tự gửi từ QR tại bàn | Đơn ở trạng thái "chờ xác nhận"; chỉ khi nhân viên xác nhận mới vào hàng chờ pha | Không có |
| 11 | DON-BR-005 | Có sự cố chưa giải quyết xong với đơn (ví dụ quên làm ly của khách) | Ghi "lỗi tạm thời" gắn đơn, người, giờ; phải đóng kèm cách xử lý (làm bù, hoàn tiền, ghi nhầm) trước khi chốt ca. Nghĩa của "quên ly của khách": TBD (câu hỏi 13) | Không có |
| 12 | CA-BR-002 | Nhiều người dùng chung một máy trong ca | Người dùng đăng nhập bằng PIN; mỗi thao tác ghi cho người đang chọn, hoặc cho cả nhóm đang trong ca nếu chọn "chịu trách nhiệm cùng". Chọn theo từng thao tác hay theo lượt: TBD (câu hỏi 14) | Không có |
| 13 | KH-BR-002 | Đơn gắn khách đã đồng ý (KH-BR-001) VÀ đơn "đã trả" VÀ ly có giá lớn hơn 0đ thuộc nhóm món tính điểm | Cộng 1 điểm cho mỗi ly; xem bảng quyết định mục 4 | Ly 0đ, ly đổi thưởng: không cộng |
| 14 | KH-BR-003 | Điểm của khách lớn hơn hoặc bằng số điểm đổi thưởng do quản trị đặt (bao gồm mốc) | Được đổi phần thưởng đang cấu hình; trừ đúng số điểm đó; đổi cấu hình không làm mất điểm đã tích. Số điểm, phần thưởng, điểm có hết hạn không: TBD (câu hỏi 16) | Không có |

## 4. Bảng quyết định ▸ full

Dùng cho quy tắc có từ 3 điều kiện kết hợp. Mỗi cột là một tổ hợp; "—" là không xét (cột đó phủ cả Có và Không).

**Quy tắc:** KH-BR-002

| Điều kiện / Kết quả | TH1 | TH2 | TH3 | TH4 |
|---|---|---|---|---|
| Đơn gắn khách đã đồng ý | Có | Không | Có | Có |
| Đơn "đã trả" | Có | — | Không | Có |
| Ly có giá lớn hơn 0đ, thuộc nhóm tính điểm | Có | — | — | Không |
| **Kết quả** | Cộng 1 điểm / ly | Không cộng | Chưa cộng; cộng khi đơn "đã trả" | Không cộng |

**Quy tắc:** DON-BR-002

| Điều kiện / Kết quả | TH1 | TH2 | TH3 | TH4 |
|---|---|---|---|---|
| Đơn "đã trả" | Có | Không | Không | Không |
| Đơn 0đ | — | Có | Không | Không |
| Đơn được đánh dấu "trả sau" | — | — | Có | Không |
| **Kết quả** | Được pha | Được pha | Được pha; phải "đã trả" trước khi chốt ca | Không được pha |

## 5. Câu hỏi mở

| #   | Câu hỏi                                                                                                                                                                           | Liên quan tới (BR)           | Hỏi ai (SH)                       | Hạn        | Trả lời                                                                                                                                                            |
| --- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------- | --------------------------------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1   | Ngày chạy dự kiến của đợt 1, 2, 3 (để ghi ngày hiệu lực)?                                                                                                                         | Mọi BR có "ngày TBD"         | Chủ quán                          | 2027-01-10 | không xác định, nhưng cần làm nhanh mà chính xác, ưu tiên độ chính xác và bảo trì dễ cho sau này, với sự linh hoạt của quản trị nữa                                |
| 2   | Mức lệch cho phép khi đối soát: tính theo % tồn hay theo lượng cố định (g, ml, cái)? Mức cho từng nguyên liệu?                                                                    | KHO-BR-002                   | Chủ quán                          | 2027-01-10 | cho cả 2 option do quản trị cấu hình                                                                                                                               |
| 3   | Công thức món trái cây ghi theo g hay theo số trái (đổi sang g bằng bình quân của lô)?                                                                                            | KHO-BR-005, MENU-BR-002      | Chủ quán                          | 2027-01-10 | tùy chủ quán, nên ưu tiên ghi trái nhưng vân linh hoạt đc                                                                                                          |
| 4   | Ngưỡng trong ngày (lượng dùng ngoài công thức, số ly 0đ) vượt thì cần quản trị duyệt? Quản trị vắng thì xử lý thế nào?                                                            | KHO-BR-008                   | Chủ quán                          | 2027-01-10 | để tồn sang các ngày khác cộng dồn, có thể xem lại từng ngày                                                                                                       |
| 5   | Hạn dùng từng loại bán thành phẩm (trà ủ, cold brew, syrup)? Cảnh báo trước hạn bao lâu (đề xuất 2 giờ)?                                                                          | KHO-BR-010, KHO-BR-013       | Chủ quán                          | 2027-01-10 | theo giờ hay theo ngày , tùy vào setup của quán, mặc định là trước 2 giờ                                                                                           |
| 6   | Có đồng ý chỉ đếm hằng ngày một danh sách mặt hàng, còn lại hằng tuần? Danh sách gồm những gì?                                                                                    | KHO-BR-012                   | Chủ quán                          | 2027-01-10 | do quản trị cấu hình, khôgn mặc định theo ngày hay tuần, chỉ cân đôis soát đúng trong khoảng thời gian là được, cuối ngày thì tự yêu cầu làm điều đó để có báo cáo |
| 7   | Giá vốn dùng giá nhập gần nhất hay giá bình quân?                                                                                                                                 | MENU-BR-004                  | Chủ quán                          | 2027-01-10 | giá nhập lúc đó cho món nguyê liệu đó , hết cái cũ thì mới tính sang cái mới                                                                                       |
| 8   | Khuyến mãi gồm loại nào (giảm %, giảm số tiền, tặng món)? Một đơn mấy mã? Có dùng cùng với đổi thưởng? Làm ở đợt nào?                                                             | MENU-BR-005                  | Chủ quán                          | 2027-06-30 | cả tất , app đc nhiều mã , kh đổi thưởng                                                                                                                           |
| 9   | Trường hợp nào được trả sau khi uống, ai được cho phép (mọi nhân viên hay chỉ quản trị)?                                                                                          | DON-BR-002, CA-BR-003        | Chủ quán                          | 2027-01-10 | cả hai, trả thì ghi lý do là được                                                                                                                                  |
| 10  | Một đơn có được trả một phần tiền mặt, một phần chuyển khoản?                                                                                                                     | TT-BR-001, TT-BR-003         | Chủ quán                          | 2027-01-10 | được, ghi chú nhận bn, ck bao nhiêu                                                                                                                                |
| 11  | Khách chuyển khoản thiếu hoặc dư thì xử lý thế nào (thu thêm tiền mặt, trả lại, ghi nợ)?                                                                                          | TT-BR-002                    | Chủ quán                          | 2027-01-10 | nếu dư thì trả tiền mặt, ghi chú                                                                                                                                   |
| 12  | Lệch quỹ cuối ca: mọi lệch khác 0đ đều phải ghi lý do, hay có ngưỡng nhỏ được bỏ qua?                                                                                             | TT-BR-004                    | Chủ quán                          | 2027-01-10 | đều ghi lý do                                                                                                                                                      |
| 13  | "Quên ly của khách ghi lỗi tạm thời" nghĩa là: (a) đã thu tiền nhưng quên làm, (b) đã làm nhưng quên ghi đơn, hay cả hai? Lỗi tạm thời phải đóng trước khi chốt ca có được không? | DON-BR-005                   | Chủ quán                          | 2027-01-10 | được . cả 2 đều lỗi                                                                                                                                                |
| 14  | Chung máy: chọn người chịu trách nhiệm cho từng thao tác, hay chọn một lần cho tới khi đổi? Mặc định là một người hay cả nhóm?                                                    | CA-BR-002                    | Chủ quán                          | 2027-01-10 | mặc định 1 người, cho phép chọn theo từng thao tác hoặc chung                                                                                                      |
| 15  | Hộ kinh doanh có được miễn trừ phần nào của Luật 91/2025/QH15, NĐ 356/2025? Điều khoản cụ thể về đồng ý và xoá dữ liệu?                                                           | KH-BR-001, KH-BR-004         | Chủ quán (tra văn bản chính thức) | 2027-06-30 | không, phải đc cho phép                                                                                                                                            |
| 16  | Số điểm đổi thưởng mặc định, phần thưởng, món nào tính điểm (mang đi có tính?), điểm có hết hạn?                                                                                  | KH-BR-002, KH-BR-003         | Chủ quán                          | 2027-06-30 | mang đi k tính, hay tính tùy cấu hình , tất cả cáu hình linh hoạt                                                                                                  |
| 17  | Đồng ý mở CR thêm các BR mới của tài liệu này vào DOC-03 mục 7?                                                                                                                   | Mọi BR ngoài 5 BR đã đăng ký | Chủ quán                          | 2027-01-10 | oke                                                                                                                                                                |

## 6. Nhật ký thay đổi ▸ full

> Nợ tài liệu: chế độ mvp, tài liệu chưa baseline.
