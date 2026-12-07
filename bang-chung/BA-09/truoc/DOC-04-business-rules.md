# DOC-04 — Quy tắc nghiệp vụ: Phần mềm quản lý bán hàng quán HIÊN — Module KHO, MENU, DON, TT, CA, KH

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.3 | 2026-12-03 | Draft | BA-03 | mvp |

> Nguyên tắc: `quy-tac/BA/DOC-04-business-rules.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.

## 1. Mục đích & phạm vi

- Module: KHO (kho và đối soát), MENU (menu và công thức), DON (đơn hàng), TT (thanh toán), CA (ca và tài khoản), KH (khách hàng, tích điểm). Một DOC-04 chung, chia theo module.
- Dựa trên: DOC-03 phiên bản 1.1, mục 7 (5 `BR` đã đăng ký) và mục 6 (`BRD`); khảo sát `ghi-chu/chung/khao-sat-2026-12.md`; ý tưởng gốc của chủ quán trong chat 2026-12-03 (viết tắt "ND"); chủ quán tự sửa bản 0.1 của tài liệu này và trả lời câu hỏi mục 5 (2026-12-03); yêu cầu bổ sung của chủ quán trong chat 2026-12-03 (viết tắt "YC", đánh số YC1–YC5).
- Đã đăng ký ở DOC-03 mục 7, giữ nguyên ID: KHO-BR-001, KHO-BR-002, DON-BR-001, DON-BR-002, KH-BR-001.
- **Quy tắc mới (chưa đăng ký)**: mọi `BR` còn lại trong mục 2 (trừ dòng [HUỶ]). DOC-03 đã baseline nên phải mở CR (DOC-18) để thêm vào DOC-03 mục 7 trước khi DOC-04 được `ok` (chủ quán đồng ý mở CR: câu hỏi 17).
- Ký hiệu nguồn: "ND" = chủ quán nói trong ý tưởng gốc; "Chủ quán (câu N)" = trả lời câu hỏi N ở mục 5; "YC" = yêu cầu bổ sung trong chat; "Đề xuất" = Claude đề xuất, chủ quán chưa xác nhận. Tên quy tắc có "(đề xuất)" là chưa được chủ quán chốt.
- Đơn vị gốc dùng trong tài liệu: g (gam), ml, cái. Lượng (tồn kho, công thức, tuỳ chọn gia giảm, mức cho phép) được dùng số thập phân (YC2); lấy 1 chữ số sau dấu phẩy, giá trị % cũng 1 chữ số (câu 20). Tiền tính bằng đồng (đ), số nguyên.
- Hiệu lực ghi theo đợt ở DOC-03 mục 3.1; ngày chạy từng đợt chưa xác định (câu hỏi 1: chủ quán ưu tiên chính xác, dễ bảo trì, quản trị tự cấu hình).
- Nguyên tắc chung từ trả lời của chủ quán: các con số, danh sách (mức cho phép, lý do, chu kỳ đối soát, hạn dùng, tích điểm, tuỳ chọn) là cấu hình của quản trị, có giá trị mặc định, không cần sửa phần mềm khi đổi.

## 2. Danh mục quy tắc

Loại: Kiểm tra (Validation) · Tính toán (Calculation) · Phân quyền (Authorization) · Suy luận (Inference) · Thời hạn (Timing).

| ID | Tên quy tắc | Loại | Ưu tiên (MoSCoW) | Nguồn | Hiệu lực từ | Trace | Duyệt |
|---|---|---|---|---|---|---|---|
| KHO-BR-001 | Dữ liệu kho chỉ ghi thêm, sửa bằng dòng điều chỉnh (đề xuất) | Kiểm tra | Must | Khảo sát mục 4.4 | Đợt 2 (ngày TBD) | KHO-BRD-005, KHO-BRD-002 | |
| KHO-BR-002 | Chênh lệch vượt mức cho phép phải có lý do (đề xuất) | Kiểm tra | Must | Khảo sát mục 4.3; ND (đối soát kèm lý do) | Đợt 2 (ngày TBD) | KHO-BRD-005 | |
| KHO-BR-003 | Mỗi nguyên liệu, đồ dùng có đúng một đơn vị gốc | Kiểm tra | Must | Khảo sát mục 4.1; ND (trái, kg, túi, lít, cái, ly, ống) | Đợt 1 (ngày TBD) | KHO-BRD-001 | |
| KHO-BR-004 | Lượng nhập quy đổi về đơn vị gốc theo hệ số quy đổi | Tính toán | Must | ND; Khảo sát mục 4.1 | Đợt 2 (ngày TBD) | KHO-BRD-001 | |
| KHO-BR-005 | Trái cây nhập theo lô: số trái và tổng khối lượng cân | Tính toán | Must | ND (trái to nhỏ, theo kg); Khảo sát mục 4.1; Chủ quán (câu 3) | Đợt 2 (ngày TBD) | KHO-BRD-001 | |
| KHO-BR-006 | Trừ kho theo công thức thực của dòng món khi món được đánh dấu xong (đề xuất) | Tính toán | Must | ND (dùng theo đơn); YC3, YC4 | Đợt 2 (ngày TBD) | KHO-BRD-002, MENU-BRD-002 | |
| KHO-BR-007 | Mọi lượng dùng ngoài công thức phải có lý do | Kiểm tra | Must | ND (dư, thêm trái, làm lại, lý do) | Đợt 2 (ngày TBD) | KHO-BRD-004 | |
| KHO-BR-008 | Lượng dùng ngoài công thức, ly tặng và ly làm lại được lập danh sách riêng cho quản trị, xem theo từng ngày và có tổng | Suy luận | Should | Khảo sát mục 4.5; Chủ quán (sửa tên; câu 4, câu 18) | Đợt 2 (ngày TBD) | KHO-BRD-004, CA-BRD-003 | |
| KHO-BR-009 | Mẻ bán thành phẩm trừ nguyên liệu đầu vào, cộng thể tích ra thực tế | Tính toán | Should | ND (trà ủ, nước pha sẵn tính ml/lít); Khảo sát mục 4.2 | Đợt 2 (ngày TBD) | KHO-BRD-003 | |
| KHO-BR-010 | Mẻ bán thành phẩm hết hạn không được dùng và phải ghi huỷ | Thời hạn | Should | Khảo sát mục 4.2; Chủ quán (câu 5) | Đợt 2 (ngày TBD) | KHO-BRD-003, KHO-BRD-004 | |
| KHO-BR-011 | Chênh lệch đối soát = tồn đếm − tồn tính, ghi thành dòng điều chỉnh | Tính toán | Must | ND (đối soát cuối ngày, điều chỉnh) | Đợt 2 (ngày TBD) | KHO-BRD-005 | |
| KHO-BR-012 | Mặt hàng trong danh sách đếm ngày được đếm mỗi ngày, còn lại mỗi tuần (đề xuất), có thể linh động thời điểm đối soát bất kỳ không cần theo thời gian cố định, chỉ cần biết từ ngày nào đến ngày nào, quản trị có quyền cấu hình linh hoạt | Thời hạn | Should | Khảo sát mục 3 (RR-09); Chủ quán (sửa tên; câu 6) | Đợt 2 (ngày TBD) | KHO-BRD-005 | |
| KHO-BR-013 | Tồn tính nhỏ hơn hoặc bằng mức tối thiểu thì cảnh báo sắp hết | Suy luận | Should | Khảo sát mục 4.10; Chủ quán (câu 5) | Đợt 2 (ngày TBD) | KHO-BRD-006 | |
| KHO-BR-014 | Ly thuỷ tinh là đồ dùng lại: không trừ theo đơn, theo dõi theo trạng thái | Tính toán | Could | ND (ly rửa dùng lại); DOC-03 câu 5; Khảo sát mục 4.6 | Đợt 2 (ngày TBD) | KHO-BRD-007 | |
| KHO-BR-015 | Mức cho phép đối soát: lượng cố định, % tồn tính hoặc % lượng đã dùng; đặt theo nhóm nguyên liệu, 1 chữ số thập phân, quản trị chỉnh | Tính toán | Must | Chủ quán (câu 2, câu 20); YC2; mức khởi điểm là đề xuất | Đợt 2 (ngày TBD) | KHO-BRD-005 | |
| MENU-BR-001 | Giá bán theo món và hình thức (tại quán / mang đi); đơn giữ giá lúc bán | Tính toán | Must | ND (menu tại quán và mang đi) | Đợt 1 (ngày TBD) | MENU-BRD-001 | |
| MENU-BR-002 | Món có pha chế phải có công thức định lượng mới được bán | Kiểm tra | Must | ND (mỗi món có công thức định lượng) | Đợt 1 (ngày TBD) | MENU-BRD-002 | |
| MENU-BR-003 | Công thức lưu theo phiên bản; đơn dùng phiên bản tại lúc bán (đề xuất) | Kiểm tra | Should | Đề xuất (suy từ MENU-BRD-001) | Đợt 1 (ngày TBD) | MENU-BRD-002, MENU-BRD-003 | |
| MENU-BR-004 | Giá vốn món tính theo giá nhập của lô đang dùng, hết lô cũ mới sang lô mới | Tính toán | Should | Chủ quán (câu 7) | Đợt 2 (ngày TBD) | MENU-BRD-003 | |
| MENU-BR-005 | Khuyến mãi: giảm %, giảm tiền hoặc tặng món; một đơn dùng được nhiều mã, không dùng cùng đổi thưởng; tổng giảm không vượt tổng đơn | Tính toán | Could | Chủ quán (câu 8, câu 26) | Đợt 3 (ngày TBD) | MENU-BRD-004 | |
| MENU-BR-006 | Tuỳ chọn gia giảm (đường, đá, topping…) khai báo theo món; mỗi lựa chọn đổi lượng nguyên liệu và giá cộng thêm | Tính toán | Must | YC4; Chủ quán (câu 21: topping thêm thì cộng tiền); cách khai báo là đề xuất | Đợt 1 (ngày TBD); trừ kho từ đợt 2 | MENU-BRD-001, MENU-BRD-002, KHO-BRD-002 | |
| DON-BR-001 | Đơn khách tự gửi chỉ được pha sau khi nhân viên xác nhận (đề xuất) | Phân quyền | Could | Khảo sát mục 4.9 | Đợt 3 (ngày TBD) | DON-BRD-004 | |
| DON-BR-002 | Mặc định thu tiền trước khi pha | Thời hạn | Must | Chủ quán (DOC-03 câu 7; câu 9) | Đợt 1 (ngày TBD) | DON-BRD-002, TT-BRD-001 | |
| DON-BR-003 | Mã đơn duy nhất, không dùng lại; đơn không xoá, chỉ huỷ kèm lý do, mã đơn tự sinh theo ngày tháng và số thứ tự tăng tiến, reset theo ngày . Có quyền cho vào lưu trữ theo khoảng thời gian để hạn chế dung lượng | Kiểm tra | Must | ND; Đề xuất (không xoá); Chủ quán (sửa tên) | Đợt 1 (ngày TBD) | DON-BRD-001, CA-BRD-001 | |
| DON-BR-004 | [HUỶ] Ly 0đ là đơn riêng, bắt buộc lý do, vẫn trừ kho theo công thức - hoặc ly tặng thì chọn loại tặng. Huỷ ở 0.2 theo YC5 (không tách đơn), thay bằng DON-BR-006, DON-BR-007 | Kiểm tra | Must | ND (khách làm đổ thì làm ly 0đ); huỷ theo YC5 | Không áp dụng | KHO-BRD-004, DON-BRD-001 | |
| DON-BR-005 | Lỗi tạm thời phải được đóng kèm cách xử lý trước khi chốt ca | Thời hạn | Should | ND (quên ly của khách ghi lỗi tạm thời); Chủ quán (câu 13) | Đợt 1 (ngày TBD) | DON-BRD-002, TT-BRD-004 | |
| DON-BR-006 | Món tặng nằm trên bill của khách: ghi giá gốc, giá bán 0đ, bắt buộc chọn loại tặng, vẫn tính lượng dùng và tiền nguyên liệu | Tính toán | Must | YC5; Chủ quán (câu 23, câu 24; thêm "chọn loại tặng" vào tên quy tắc ly 0đ cũ, đã huỷ) | Đợt 1 (ngày TBD); trừ kho từ đợt 2 | KHO-BRD-004, DON-BRD-001, MENU-BRD-004 | |
| DON-BR-007 | Ly làm lại (làm đổ, bù, pha sai) ghi riêng để kiểm soát, gắn đơn gốc, không ra bill cho khách | Kiểm tra | Must | ND (khách làm đổ thì làm ly 0đ); Chủ quán (câu 23) | Đợt 1 (ngày TBD); trừ kho từ đợt 2 | KHO-BRD-004, DON-BRD-001 | |
| DON-BR-008 | Hết hoặc thiếu nguyên liệu: vẫn bán nếu khách đồng ý thay hoặc bỏ nguyên liệu; ghi trên dòng món | Kiểm tra | Must | YC3; Chủ quán (câu 21, câu 22); cách ghi là đề xuất | Đợt 1 (ngày TBD); trừ kho từ đợt 2 | DON-BRD-001, KHO-BRD-002 | |
| TT-BR-001 | Tiền mặt: tiền nhận lớn hơn hoặc bằng số phải trả; tiền thối = nhận − phải trả. Nhập liệu phải ra tiền cần thối | Tính toán | Must | ND (tiền mặt có tiền thối); Chủ quán (sửa tên; câu 10) | Đợt 1 (ngày TBD) | TT-BRD-001 | |
| TT-BR-002 | Chuyển khoản ghi số tiền, giờ, mã đơn và chỉ tính là đã nhận khi người thu xác nhận | Kiểm tra | Must | ND (lưu giờ, số tiền, đơn); Chủ quán (câu 11) | Đợt 1 (ngày TBD) | TT-BRD-002 | |
| TT-BR-003 | Đơn chỉ thành "đã trả" khi tổng các khoản thu bằng số phải trả | Kiểm tra | Must | Đề xuất; Chủ quán (câu 10) | Đợt 1 (ngày TBD) | TT-BRD-001, TT-BRD-002 | |
| TT-BR-004 | Chốt ca: lệch quỹ = tiền đếm − (đầu ca + thu tiền mặt − chi tiền mặt); lệch khác 0 phải có lý do | Tính toán | Must | Khảo sát mục 4.8; Chủ quán (câu 12) | Đợt 1 (ngày TBD) | TT-BRD-004 | |
| CA-BR-001 | Mọi thao tác ghi người chịu trách nhiệm và thời điểm do hệ thống tự lấy | Kiểm tra | Must | ND (luôn ghi giờ) | Đợt 1 (ngày TBD) | CA-BRD-001 | |
| CA-BR-002 | Chung máy: chọn một người hoặc cả nhóm đang trong ca chịu trách nhiệm | Phân quyền | Should | ND (chịu trách nhiệm cùng hoặc chọn người); Chủ quán (câu 14) | Đợt 1 (ngày TBD) | CA-BRD-002 | |
| CA-BR-003 | Việc chỉ quản trị được làm | Phân quyền | Must | ND; DOC-03 CA-BRD-003 | Đợt 1 (ngày TBD) | CA-BRD-003 | |
| CA-BR-004 | Đơn, khoản thu chi chỉ ghi vào ca đang mở; ca đã chốt không ghi thêm (đề xuất) | Thời hạn | Must | Đề xuất | Đợt 1 (ngày TBD) | TT-BRD-004, CA-BRD-001 | |
| CA-BR-005 | Lý do chọn từ danh sách theo loại thao tác; quản trị cấu hình danh sách và bật/tắt bắt buộc lý do | Kiểm tra | Must | YC1; danh sách khởi đầu và loại khoá là đề xuất | Đợt 1 (ngày TBD) | CA-BRD-003, KHO-BRD-004 | |
| KH-BR-001 | Chỉ lưu dữ liệu khách khi khách đồng ý | Kiểm tra | Must | Luật 91/2025/QH15; NĐ 356/2025; Chủ quán (câu 15) | 2026-01-01 (luật); phần mềm áp dụng từ đợt 3 | KH-BRD-001 | |
| KH-BR-002 | Mỗi ly có tính tiền cộng 1 điểm cho khách gắn với đơn đã trả hoặc mỗi đơn, quản trị viên được cấu hình phần này | Tính toán | Could | Chủ quán (DOC-03 câu 6; sửa tên; câu 16, câu 27) | Đợt 3 (ngày TBD) | KH-BRD-001, KH-BRD-002 | |
| KH-BR-003 | Đủ số điểm do quản trị đặt thì được đổi thưởng, đổi xong trừ đúng số điểm đó | Suy luận | Could | Chủ quán (DOC-03 câu 6; câu 16, câu 27) | Đợt 3 (ngày TBD) | KH-BRD-002 | |
| KH-BR-004 | Khách yêu cầu xoá thì xoá tên, số điện thoại; đơn cũ giữ lại không gắn khách | Kiểm tra | Must | Luật 91/2025/QH15; DOC-03 KH-BRD-001 | 2026-01-01 (luật); phần mềm áp dụng từ đợt 3 | KH-BRD-001 | |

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
| Ưu tiên khi xung đột | Thắng CA-BR-003 (quyền toàn bộ của quản trị không gồm xoá, sửa dòng kho). Lý do của dòng điều chỉnh luôn bắt buộc, quản trị không tắt được (CA-BR-005; chủ quán, câu 19) |
| Trace                | KHO-BRD-005, KHO-BRD-002                                                                                                                                                         |

### KHO-BR-002 — Chênh lệch vượt mức cho phép phải có lý do (đề xuất)

| Trường | Nội dung |
|---|---|
| Phát biểu | Khi đối soát, nếu chênh lệch của một nguyên liệu vượt mức cho phép của nguyên liệu đó (KHO-BR-015) thì phải chọn lý do mới chốt được đối soát. |
| Nếu (IF) | Giá trị tuyệt đối của chênh lệch (KHO-BR-011) lớn hơn mức cho phép của nguyên liệu tính theo KHO-BR-015 (không bao gồm mốc) |
| Thì (THEN) | Không cho chốt đối soát của nguyên liệu đó khi chưa có lý do (chọn từ danh sách lý do của loại thao tác "chênh lệch đối soát" theo CA-BR-005, kèm ghi chú tự do) |
| Trừ khi (UNLESS) | Chênh lệch nhỏ hơn hoặc bằng mức cho phép: vẫn ghi dòng điều chỉnh, lý do không bắt buộc |
| Ví dụ đúng | Sữa đặc: tồn tính 1.200 g, đếm 1.050 g, lệch −150 g; mức cho phép 5% tồn tính = 60 g; 150 g lớn hơn 60 g nên phải chọn lý do (ví dụ "đổ", "pha dư"). |
| Ví dụ ngoại lệ | Cùng mức 60 g, lệch −42,5 g: chốt được, không bắt lý do. |
| Nguồn | Khảo sát mục 4.3 (đề xuất); ND: đối soát cuối ngày kèm lý do; Chủ quán (câu 2) |
| Hiệu lực | Từ ngày chạy đợt 2 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Thắng CA-BR-005: với chênh lệch vượt mức, lý do luôn bắt buộc, quản trị không tắt được (chủ quán, câu 19) |
| Trace | KHO-BRD-005 |

### KHO-BR-003 — Mỗi nguyên liệu, đồ dùng có đúng một đơn vị gốc

| Trường | Nội dung |
|---|---|
| Phát biểu | Mỗi nguyên liệu hoặc đồ dùng chọn một đơn vị gốc trong ba loại: g, ml, cái. Mọi tồn, công thức, đối soát của nó đều lưu theo đơn vị gốc này. |
| Nếu (IF) | Tạo một nguyên liệu hoặc đồ dùng mới |
| Thì (THEN) | Bắt buộc chọn đúng một đơn vị gốc (g, ml hoặc cái); không đổi đơn vị gốc khi nguyên liệu đã có dòng kho |
| Trừ khi (UNLESS) | Không có. Dòng công thức trái cây được ghi theo trái (KHO-BR-005) nhưng lượng trừ kho vẫn tính ra g. |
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
| Thì (THEN) | Lượng gốc = số lượng mua × hệ số quy đổi (đơn vị gốc trên 1 đơn vị mua); lưu cả số lượng mua, đơn vị mua, hệ số đã dùng, lượng gốc và giá nhập; mỗi lần nhập là một lô (dùng cho MENU-BR-004) |
| Trừ khi (UNLESS) | Đơn vị mua chưa có hệ số với nguyên liệu này: không cho ghi dòng nhập tới khi quản trị khai báo hệ số. Trái cây theo KHO-BR-005. |
| Ví dụ đúng | Cà phê: 2 túi × 500 g/túi = 1.000 g. Sữa tươi: 3 lít × 1.000 ml/lít = 3.000 ml. (Hệ số là dữ liệu giả.) |
| Ví dụ ngoại lệ | Nhập "1 thùng" sữa khi chưa khai báo thùng = bao nhiêu ml: bị từ chối. |
| Nguồn | ND; Khảo sát mục 4.1; lô theo lần nhập: Chủ quán (câu 7) |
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
| Nguồn | ND (trái cây to nhỏ, theo kg); Khảo sát mục 4.1; Chủ quán (câu 3) |
| Hiệu lực | Từ ngày chạy đợt 2 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Thắng KHO-BR-004 với trái cây |
| Trace | KHO-BRD-001 |

Công thức món trái cây (chủ quán, câu 3): mặc định ghi theo số trái, vẫn cho ghi theo g. Dòng ghi theo trái thì khi trừ kho đổi ra g bằng bình quân 1 trái của lô đang dùng (lô cũ nhất còn tồn, theo MENU-BR-004) (đề xuất). Lô không đếm trái thì dòng công thức theo trái không đổi được: dùng bình quân của lô gần nhất có đếm trái, không có thì báo quản trị (đề xuất).

### KHO-BR-006 — Trừ kho theo công thức thực của dòng món khi món được đánh dấu xong (đề xuất)

| Trường | Nội dung |
|---|---|
| Phát biểu | Mỗi món trong đơn khi được đánh dấu xong thì hệ thống trừ kho từng nguyên liệu bằng lượng trong công thức thực của dòng món nhân số lượng, mỗi dòng trừ gắn mã đơn. Công thức thực = công thức (phiên bản tại lúc bán, theo hình thức) + thay đổi do tuỳ chọn gia giảm (MENU-BR-006) + thay, bỏ nguyên liệu (DON-BR-008). |
| Nếu (IF) | Một món trong đơn được đánh dấu "pha xong" (hoặc "đã giao" với món không qua pha chế) |
| Thì (THEN) | Ghi dòng dùng cho mỗi nguyên liệu của công thức thực: lượng = lượng sau khi cộng, trừ tuỳ chọn và thay, bỏ (nhỏ nhất là 0, không âm) × số lượng món; gắn mã đơn, người, giờ. Áp cả cho dòng tặng 0đ (DON-BR-006) và ly làm lại ghi riêng (DON-BR-007) |
| Trừ khi (UNLESS) | Món bị huỷ trước khi đánh dấu xong: không trừ. Món bị huỷ sau khi đã xong: không hoàn kho, phần đã làm ghi theo KHO-BR-007. Nguyên liệu có lượng 0 sau gia giảm hoặc bị bỏ: không ghi dòng dùng. |
| Ví dụ đúng | Đơn có 2 cà phê sữa mang đi, công thức mỗi ly 20 g cà phê, 30 ml sữa đặc, 1 ly nhựa, 1 ống: trừ 40 g, 60 ml, 2 ly nhựa, 2 ống. Cùng đơn nhưng chọn "ít ngọt" (−10 ml sữa đặc mỗi ly): trừ 40 ml sữa đặc. |
| Ví dụ ngoại lệ | Khách đổi ý trước khi pha, món bị huỷ: không có dòng trừ nào. Hết sữa đặc, khách đồng ý thay bằng 25 ml sữa tươi: trừ sữa tươi, không trừ sữa đặc. |
| Nguồn | ND (dùng theo đơn); YC3, YC4 (trừ đúng lượng thực); thời điểm trừ là đề xuất |
| Hiệu lực | Từ ngày chạy đợt 2 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Lượng thay, bỏ, gia giảm đã ghi trên dòng món tính ở đây, không ghi lại theo KHO-BR-007 |
| Trace | KHO-BRD-002, MENU-BRD-002 |

### KHO-BR-007 — Mọi lượng dùng ngoài công thức phải có lý do

| Trường | Nội dung |
|---|---|
| Phát biểu | Lượng nguyên liệu dùng thêm hoặc mất đi không theo công thức thực của một dòng món đều phải ghi thành dòng riêng có lý do. |
| Nếu (IF) | Có lượng dùng thêm cho một món (ví dụ trái ít nước phải thêm trái), đổ vỡ nguyên liệu, hư hỏng, hết hạn, dư sau khi pha, hoặc ly đã pha xong bị bỏ đi (pha sai, khách làm đổ) |
| Thì (THEN) | Ghi dòng kho riêng: nguyên liệu, lượng (đơn vị gốc), lý do chọn từ danh sách của loại thao tác "dùng ngoài công thức" (CA-BR-005), gắn mã đơn nếu liên quan, người, giờ. Lý do đang bật bắt buộc mà không có thì không ghi được. |
| Trừ khi (UNLESS) | Ly tặng: là dòng món 0đ trên bill (DON-BR-006). Ly làm lại (làm đổ, bù, pha sai): ghi riêng theo DON-BR-007. Cả hai trừ kho theo KHO-BR-006, không ghi ở đây. Thay, bỏ, gia giảm đã ghi trên dòng món: không ghi ở đây. |
| Ví dụ đúng | Cam ít nước, thêm 1 trái cho đơn D-0012: dòng dùng thêm 180 g cam, lý do "trái ít nước", gắn D-0012. |
| Ví dụ ngoại lệ | Khách làm đổ ly trà đào: ly mới ghi ở bản ghi làm lại gắn đơn gốc (DON-BR-007), không ghi theo quy tắc này. |
| Nguồn | ND (dư, thêm trái, đối soát kèm lý do) |
| Hiệu lực | Từ ngày chạy đợt 2 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Bắt buộc lý do theo cấu hình CA-BR-005. Vào danh sách KHO-BR-008. |
| Trace | KHO-BRD-004 |

Danh sách lý do khởi đầu cho loại "dùng ngoài công thức" (đề xuất, quản trị sửa được theo CA-BR-005): trái ít nước, đổ vỡ, hư hỏng, hết hạn, pha dư, bỏ ly pha sai, bỏ ly khách làm đổ, khác (ghi chú bắt buộc).

### KHO-BR-011 — Chênh lệch đối soát = tồn đếm − tồn tính, ghi thành dòng điều chỉnh

| Trường | Nội dung |
|---|---|
| Phát biểu | Khi đối soát, mỗi nguyên liệu được đếm có chênh lệch = tồn đếm − tồn tính tại giờ đếm; chênh lệch khác 0 được ghi thành dòng điều chỉnh để tồn tính bằng tồn đếm. |
| Nếu (IF) | Người đếm nhập tồn đếm của một nguyên liệu (được nhập số thập phân) và chốt đối soát |
| Thì (THEN) | Tồn tính = tổng mọi dòng kho của nguyên liệu tới giờ đếm; chênh lệch = tồn đếm − tồn tính (âm là thiếu, dương là dư); chênh lệch khác 0 thì ghi dòng điều chỉnh bằng đúng chênh lệch, kèm người đếm, giờ, khoảng thời gian đối soát (từ giờ đối soát trước tới giờ đếm, KHO-BR-012) |
| Trừ khi (UNLESS) | Chênh lệch bằng 0: không ghi dòng điều chỉnh, chỉ ghi lần đếm |
| Ví dụ đúng | Tồn tính sữa tươi 2.400 ml, đếm 2.250 ml: chênh lệch −150 ml, ghi dòng điều chỉnh −150 ml. |
| Ví dụ ngoại lệ | Tồn tính 500 g, đếm 500 g: không có dòng điều chỉnh. |
| Nguồn | ND (đối soát cuối ngày, điều chỉnh) |
| Hiệu lực | Từ ngày chạy đợt 2 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có. Lý do theo KHO-BR-002. |
| Trace | KHO-BRD-005 |

### KHO-BR-015 — Mức cho phép đối soát: lượng cố định, % tồn tính hoặc % lượng đã dùng; đặt theo nhóm nguyên liệu, 1 chữ số thập phân, quản trị chỉnh

| Trường | Nội dung |
|---|---|
| Phát biểu | Mỗi nguyên liệu có một mức cho phép dùng cho KHO-BR-002, thuộc một trong ba kiểu: lượng cố định (đơn vị gốc), phần trăm của tồn tính tại giờ đếm, hoặc phần trăm của lượng đã dùng trong kỳ đối soát. Mức đặt theo nhóm nguyên liệu, nguyên liệu riêng được đặt khác nhóm. Giá trị không âm, 1 chữ số sau dấu phẩy. Chỉ quản trị đặt và sửa. |
| Nếu (IF) | Cần mức cho phép của một nguyên liệu khi đối soát |
| Thì (THEN) | Lấy mức của nguyên liệu nếu có, không có thì lấy mức của nhóm. Kiểu lượng cố định: mức = giá trị đã đặt. Kiểu % tồn tính: mức = tồn tính × giá trị % ÷ 100. Kiểu % lượng đã dùng: mức = lượng đã dùng trong kỳ × giá trị % ÷ 100; kỳ tính từ lần đối soát trước tới giờ đếm (KHO-BR-012), lượng đã dùng = tổng các dòng dùng trong kỳ (theo công thức và ngoài công thức) (đề xuất, câu hỏi 30). Lần đối soát lưu kiểu và giá trị đã dùng; sửa mức sau đó không đổi kết quả lần đối soát cũ |
| Trừ khi (UNLESS) | Kiểu % tồn tính mà tồn tính nhỏ hơn hoặc bằng 0, hoặc kiểu % lượng đã dùng mà trong kỳ không dùng gì: mức = 0, mọi chênh lệch khác 0 đều cần lý do. Nguyên liệu chưa thuộc nhóm nào và chưa đặt mức: mức = 0 (đề xuất) |
| Ví dụ đúng | Nhóm sữa, kem: 5%. Sữa tươi tồn tính 2.400 ml: mức 120 ml. Nhóm đồ dùng một lần: cố định 2 cái; ly nhựa lệch −3 cái thì cần lý do. |
| Ví dụ ngoại lệ | Cà phê hạt tồn tính 0 g mà đếm được 12,5 g: mức 0, phải có lý do. |
| Nguồn | Chủ quán (câu 2: quản trị cấu hình; câu 20: 1 chữ số thập phân, có thêm kiểu %); YC2 (theo loại nguyên liệu, số lẻ, quản trị chỉnh); mức khởi điểm ở bảng dưới là đề xuất |
| Hiệu lực | Từ ngày chạy đợt 2 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | KHO-BRD-005 |

**Mức khởi điểm đề xuất (YC2).** Đây là số khởi điểm do Claude đề xuất từ đặc điểm từng nhóm. Chưa có số đo thật nào của quán. Sau 2–4 tuần chạy thật, quản trị xem chênh lệch thực tế của từng nhóm và chỉnh lại.

| Nhóm nguyên liệu | Đơn vị gốc | Kiểu | Mức khởi điểm | Lý do chọn |
|---|---|---|---|---|
| Cà phê hạt, cà phê bột | g | % tồn tính | 3% | Rơi vãi khi xay, nén; cân được tới 1 g nên lệch nhỏ |
| Trà khô, bột (matcha, cacao…) | g | % tồn tính | 3% | Như cà phê: đong bằng muỗng, hao khi múc |
| Sữa đặc, sữa tươi, kem béo | g hoặc ml | % tồn tính | 5% | Dính thành hộp, bình; rót ước lượng; khó đong phần còn lại trong hộp đã mở |
| Đường, syrup, mứt, sốt | g hoặc ml | % tồn tính | 5% | Chất sệt dính chai, bơm định lượng lệch |
| Bán thành phẩm (trà ủ, cold brew, syrup tự nấu) | ml | % tồn tính | 5% | Đo bằng vạch bình, có bay hơi |
| Topping (trân châu, thạch…) | g | % tồn tính | 5% | Múc theo muỗng, nở nước |
| Trái cây | g | % tồn tính | 10% | Trái to nhỏ, mất nước, dập hỏng; cân cả lô lệch nhiều nhất |
| Đồ dùng một lần (ly nhựa, nắp, ống, túi) | cái | lượng cố định | 2 cái | Đếm chính xác; lệch chủ yếu do rơi, hỏng vài cái |
| Hàng nguyên chai, lon, gói (nước suối…) | cái | lượng cố định | 0 cái | Đếm chính xác; mọi lệch đều cần lý do |
| Đồ dùng lại (ly thuỷ tinh, thìa) | cái | lượng cố định | 0 cái | Có giá trị, đếm chính xác; vỡ phải ghi theo KHO-BR-014 |

Lưu ý: kiểu % theo tồn tính cho mức nhỏ khi tồn thấp (cuối ngày) và mức lớn khi vừa nhập hàng; kiểu % lượng đã dùng (câu 20) không phụ thuộc tồn còn lại, quản trị chọn theo nhóm.

### MENU-BR-001 — Giá bán theo món và hình thức; đơn giữ giá lúc bán

| Trường | Nội dung |
|---|---|
| Phát biểu | Mỗi món có giá riêng cho uống tại quán và mang đi; dòng món trong đơn lưu giá tại lúc bán, đổi giá sau đó không làm đổi đơn cũ. |
| Nếu (IF) | Thêm một món vào đơn |
| Thì (THEN) | Lấy giá theo hình thức của dòng món (tại quán hoặc mang đi) đang hiệu lực tại giờ thêm; lưu giá đó vào dòng món. Giá cộng thêm của tuỳ chọn (MENU-BR-006) cũng lưu theo giá tại lúc bán |
| Trừ khi (UNLESS) | Món chỉ bán một hình thức: không cho chọn hình thức còn lại |
| Ví dụ đúng | Cà phê sữa tại quán 25.000đ, mang đi 22.000đ (giá giả). Hôm sau tăng giá, đơn hôm trước vẫn 25.000đ. |
| Ví dụ ngoại lệ | Món chỉ có tại quán: không thêm được với hình thức mang đi. |
| Nguồn | ND (menu uống tại quán và mang đi) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có. Dòng món tặng vẫn ghi giá gốc theo quy tắc này rồi giá bán về 0đ (DON-BR-006) |
| Trace | MENU-BRD-001 |

### MENU-BR-002 — Món có pha chế phải có công thức định lượng mới được bán

| Trường | Nội dung |
|---|---|
| Phát biểu | Món đánh dấu "có pha chế" phải có công thức gồm ít nhất một dòng nguyên liệu với lượng lớn hơn 0 (đơn vị gốc, hoặc số trái với trái cây theo KHO-BR-005; được dùng số thập phân) cho mỗi hình thức bán; thiếu thì món không được bán. |
| Nếu (IF) | Món có pha chế VÀ hình thức bán (tại quán hoặc mang đi) chưa có công thức hợp lệ |
| Thì (THEN) | Không cho thêm món đó với hình thức đó vào đơn |
| Trừ khi (UNLESS) | Món không có pha chế (ví dụ nước đóng chai): công thức là một dòng chính món đó, số lượng 1 cái |
| Ví dụ đúng | Trà đào mang đi có công thức: trà ủ 150 ml, syrup đào 20 ml, đào 2 miếng, ly nhựa 1 cái, ống 1 cái. Tại quán: như trên nhưng không có ly nhựa, ống (ly thuỷ tinh theo KHO-BR-014). Nước cam: 2 trái cam (đổi ra g theo lô). |
| Ví dụ ngoại lệ | Nước suối chai: công thức 1 chai. |
| Nguồn | ND (mỗi món có công thức định lượng); Chủ quán (câu 3) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có. Thay, bỏ nguyên liệu theo DON-BR-008 không làm món thành "thiếu công thức" |
| Trace | MENU-BRD-002 |

### MENU-BR-006 — Tuỳ chọn gia giảm khai báo theo món; mỗi lựa chọn đổi lượng nguyên liệu và giá cộng thêm

| Trường | Nội dung |
|---|---|
| Phát biểu | Quản trị khai báo cho từng món các nhóm tuỳ chọn (ví dụ mức đường, mức đá, topping). Mỗi lựa chọn có: tên; danh sách thay đổi lượng nguyên liệu (cộng hoặc trừ, đơn vị gốc, số thập phân, có thể là nguyên liệu không có trong công thức); giá cộng thêm (lớn hơn hoặc bằng 0đ). Khi bán, dòng món lưu các lựa chọn khách chọn. |
| Nếu (IF) | Nhân viên chọn tuỳ chọn cho một dòng món |
| Thì (THEN) | Giá dòng = giá món (MENU-BR-001) + tổng giá cộng thêm của các lựa chọn; công thức thực của dòng = công thức + thay đổi lượng của các lựa chọn (dùng cho KHO-BR-006); lưu tên, thay đổi lượng, giá cộng thêm tại lúc bán. Nhóm "chọn một" (mức đường, mức đá) chỉ nhận một lựa chọn; nhóm "chọn nhiều" (topping) nhận nhiều lựa chọn, mỗi lựa chọn có số phần là số nguyên dương (đề xuất) |
| Trừ khi (UNLESS) | Khách không chọn: dùng lựa chọn mặc định của nhóm (ví dụ "đường bình thường"), không đổi lượng, không cộng giá. Lượng sau khi trừ nhỏ hơn 0 thì tính là 0 |
| Ví dụ đúng | Trà sữa: "ít đường" = −10 ml syrup đường, 0đ; thêm 1 phần trân châu = +30 g trân châu, +5.000đ (số giả). Khách chọn ít đường và 1 trân châu: giá + 5.000đ, kho trừ syrup ít hơn 10 ml, thêm 30 g trân châu. |
| Ví dụ ngoại lệ | "Không đá": đá chưa theo dõi kho thì chỉ ghi lựa chọn, không trừ kho (theo dõi đá hay không: câu hỏi 28). |
| Nguồn | YC4; Chủ quán (câu 21: topping thêm thì cộng tiền); cấu trúc nhóm là đề xuất; danh sách nhóm tuỳ chọn chưa chốt (câu hỏi 28) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD; ghi lựa chọn và giá); trừ kho theo lựa chọn từ đợt 2 |
| Ưu tiên khi xung đột | Đổi tuỳ chọn tạo phiên bản mới như công thức (MENU-BR-003); đơn cũ giữ lựa chọn đã lưu. Chỉ quản trị khai báo (CA-BR-003) |
| Trace | MENU-BRD-001, MENU-BRD-002, KHO-BRD-002 |

### DON-BR-002 — Mặc định thu tiền trước khi pha

| Trường | Nội dung |
|---|---|
| Phát biểu | Đơn phải ở trạng thái "đã trả" (TT-BR-003) thì các món mới được chuyển sang pha. |
| Nếu (IF) | Đơn chưa "đã trả" VÀ có người muốn bắt đầu pha món của đơn |
| Thì (THEN) | Không cho chuyển món sang pha |
| Trừ khi (UNLESS) | (1) Đơn có số phải trả 0đ (chỉ gồm dòng tặng): "đã trả" ngay theo TT-BR-003. (2) Đơn được đánh dấu "trả sau" bởi nhân viên hoặc quản trị (chủ quán, câu 9), bắt buộc lý do (loại thao tác "trả sau", CA-BR-005), ghi người và giờ; đơn trả sau phải "đã trả" trước khi chốt ca. Ly làm lại (DON-BR-007) không thu tiền nên được pha ngay. |
| Ví dụ đúng | Khách gọi 2 món, chưa trả: chưa pha được. |
| Ví dụ ngoại lệ | Khách quen gọi thêm, nhân viên cho trả sau, lý do "khách quen": được pha, đơn ghi "trả sau". |
| Nguồn | Chủ quán (DOC-03 câu 7: ưu tiên trước khi uống; câu 9: nhân viên và quản trị đều cho trả sau được, ghi lý do) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Dòng tặng thêm vào đơn đã "đã trả" không làm đổi trạng thái (số phải trả không đổi) |
| Trace | DON-BRD-002, TT-BRD-001 |

### DON-BR-003 — Mã đơn duy nhất, tự sinh theo ngày và số thứ tự; đơn không xoá, chỉ huỷ kèm lý do; được lưu trữ theo khoảng thời gian

| Trường | Nội dung |
|---|---|
| Phát biểu | Mỗi đơn có một mã không trùng với mọi đơn khác, kể cả đơn đã huỷ. Mã tự sinh gồm ngày tháng và số thứ tự tăng dần trong ngày; số thứ tự bắt đầu lại mỗi ngày (phần ngày giữ mã không trùng giữa các ngày). Đơn đã tạo không bị xoá, chỉ chuyển sang "đã huỷ" với lý do. Đơn cũ được chuyển vào lưu trữ theo khoảng thời gian để giảm dung lượng; lưu trữ không phải xoá. |
| Nếu (IF) | Tạo đơn mới, hoặc có người muốn bỏ một đơn, hoặc quản trị chọn lưu trữ đơn của một khoảng thời gian |
| Thì (THEN) | Tạo đơn: cấp mã = ngày tạo + phần phân biệt máy + số thứ tự kế tiếp của ngày đó trên máy, chưa từng cấp. Bỏ đơn: chuyển trạng thái "đã huỷ", bắt buộc lý do (CA-BR-005, không tắt được), ghi người, giờ. Lưu trữ (chỉ quản trị): chuyển các đơn trong khoảng thời gian đã chọn vào kho lưu trữ, giữ nguyên mã và nội dung, ghi người, giờ, khoảng thời gian; đơn đã lưu trữ vẫn tra cứu, vào báo cáo và lấy lại được |
| Trừ khi (UNLESS) | Đơn đã "đã trả" muốn huỷ thì phải ghi hoàn tiền tương ứng. Không lưu trữ đơn thuộc ca chưa chốt (đề xuất). |
| Ví dụ đúng | Đơn thứ 7 ngày 03/12/2026 của máy 1: mã dạng 20261203-1-007 (định dạng giả, chốt ở DOC-08). Ngày 04/12 đơn đầu tiên của máy đó lại là số 001: 20261204-1-001. |
| Ví dụ ngoại lệ | Hai máy cùng tạo đơn khi mất mạng: số thứ tự có thể giống nhau, phần phân biệt máy giữ cho mã không trùng (cách sinh mã thuộc DOC-08). |
| Nguồn | ND (mã đơn); không xoá là đề xuất; Chủ quán (sửa tên: mã theo ngày, đặt lại số thứ tự theo ngày, lưu trữ theo khoảng thời gian; câu 19, câu 25) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Thắng CA-BR-003 (quản trị cũng không xoá đơn; lưu trữ không phải xoá). KH-BR-004 chỉ bỏ liên kết khách, không xoá đơn. |
| Trace | DON-BRD-001, CA-BRD-001 |

### Quy tắc ly 0đ là đơn riêng — [HUỶ]

Quy tắc này (ID xem dòng [HUỶ] ở mục 2) huỷ ở 0.2 (2026-12-03) theo yêu cầu chủ quán YC5: món tặng không tách đơn mà nằm trong bill, ghi giá gốc rồi giảm về 0đ. Phần "ly tặng thì chọn loại tặng" chủ quán đã thêm được giữ ở DON-BR-006. Làm lại do đổ vỡ, pha sai chuyển sang DON-BR-007 (từ 0.3: ghi riêng, không ra bill). Không dùng lại ID này.

### DON-BR-006 — Món tặng nằm trên bill của khách: ghi giá gốc, giá bán 0đ, bắt buộc chọn loại tặng, vẫn tính lượng dùng và tiền nguyên liệu

| Trường | Nội dung |
|---|---|
| Phát biểu | Món tặng theo chính sách tặng, khuyến mãi của quán là một dòng món trên chính bill của khách, không tách thành đơn riêng. Dòng ghi giá gốc (MENU-BR-001, gồm giá cộng thêm của tuỳ chọn) và một khoản giảm bằng đúng giá đó, nên giá bán là 0đ. Lượng nguyên liệu dùng và tiền nguyên liệu (giá vốn, MENU-BR-004) của ly tặng vẫn được tính. Bắt buộc chọn loại tặng. |
| Nếu (IF) | Nhân viên thêm một món tặng vào bill |
| Thì (THEN) | Ghi dòng món: giá gốc, khoản giảm = giá gốc, thành tiền 0đ, loại tặng chọn từ danh sách của loại thao tác "tặng" (CA-BR-005), ghi chú nếu cần, người, giờ. Số phải trả của bill không đổi vì dòng tặng. Món tặng vẫn pha và trừ kho như món thường (KHO-BR-006), tính tiền nguyên liệu theo MENU-BR-004; không cộng điểm (KH-BR-002); vào danh sách KHO-BR-008 |
| Trừ khi (UNLESS) | Tặng khi khách không có bill nào (ví dụ mời khách): tạo bill mới chỉ có dòng tặng, số phải trả 0đ (đề xuất, câu hỏi 31). Ly làm đổ, bù, pha sai không phải món tặng: ghi riêng theo DON-BR-007 |
| Ví dụ đúng | Bill D-0020 có 2 cà phê sữa 50.000đ, quán tặng 1 trà đào giá 30.000đ loại "khách quen": bill có 3 dòng; dòng trà đào 30.000đ, giảm 30.000đ, thành tiền 0đ; phải trả 50.000đ. |
| Ví dụ ngoại lệ | Khách quen ghé, quán mời 1 ly, không gọi gì: bill mới 1 dòng tặng, phải trả 0đ, "đã trả" ngay (TT-BR-003). |
| Nguồn | YC5; Chủ quán (câu 23: ly tặng theo chính sách mới nằm trên bill; câu 24: giá bán 0đ, vẫn tính lượng dùng và tiền nguyên liệu; thêm "ly tặng thì chọn loại tặng" vào tên quy tắc ly 0đ cũ, đã huỷ); bill mới khi không có bill là đề xuất |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD); trừ kho từ đợt 2 |
| Ưu tiên khi xung đột | Ly tặng áp trước, giảm giá sau (chủ quán, câu 26): mã khuyến mãi (MENU-BR-005) chỉ áp trên phần còn lại của bill. Khuyến mãi loại "tặng món" cũng ghi theo quy tắc này, loại tặng = mã khuyến mãi |
| Trace | KHO-BRD-004, DON-BRD-001, MENU-BRD-004 |

Danh sách loại tặng khởi đầu (đề xuất, quản trị sửa được): khách quen, bù khách chờ lâu (xếp là tặng hay làm lại: câu hỏi 31), khuyến mãi (mã), đổi thưởng (KH-BR-003), khác (ghi chú bắt buộc).

### DON-BR-007 — Ly làm lại (làm đổ, bù, pha sai) ghi riêng để kiểm soát, gắn đơn gốc, không ra bill cho khách

| Trường | Nội dung |
|---|---|
| Phát biểu | Ly làm lại không thu tiền (khách làm đổ, làm bù, pha sai, làm hỏng…) được ghi thành một bản ghi làm lại riêng để quản trị kiểm soát. Bản ghi gắn đơn gốc và dòng món gốc để truy vết, trừ kho, có lý do và người làm. Không thêm dòng vào bill, không in ra bill cho khách. |
| Nếu (IF) | Cần làm lại một món của một đơn mà không thu thêm tiền |
| Thì (THEN) | Ghi bản ghi làm lại: mã đơn gốc, dòng món gốc, món và số lượng, lý do chọn từ danh sách của loại thao tác "làm lại" (CA-BR-005), người làm, giờ. Bill và số phải trả của đơn gốc không đổi. Trừ kho ly mới theo công thức thực (KHO-BR-006) và tính tiền nguyên liệu (MENU-BR-004). Ly hỏng đã pha xong đã trừ kho khi xong, không trừ lại; ly pha sai bị bỏ trước khi đánh dấu xong thì lượng đã dùng ghi theo KHO-BR-007. Không cộng điểm; vào danh sách KHO-BR-008 |
| Trừ khi (UNLESS) | Không có. Đơn gốc thuộc ca đã chốt vẫn ghi được: bản ghi làm lại thuộc ca đang mở và chỉ trỏ về đơn gốc, không ghi thêm vào ca cũ (đề xuất) |
| Ví dụ đúng | Khách làm đổ ly trà đào của đơn D-0020: ghi bản ghi làm lại trỏ D-0020 và dòng trà đào, lý do "khách làm đổ", người làm An. Bill D-0020 giữ nguyên. |
| Ví dụ ngoại lệ | Khách đơn D-0005 ca sáng làm đổ lúc 14:00 khi ca sáng đã chốt: bản ghi làm lại ở ca chiều, trỏ D-0005; không tạo bill mới. |
| Nguồn | ND (khách làm đổ thì làm ly 0đ); Chủ quán (câu 23: ghi riêng để kiểm soát, không ra bill cho khách) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD); trừ kho từ đợt 2 |
| Ưu tiên khi xung đột | Thắng KHO-BR-007 với ly mới làm ra. Không đụng CA-BR-004 vì không ghi thêm vào bill hay ca đã chốt |
| Trace | KHO-BRD-004, DON-BRD-001 |

### DON-BR-008 — Hết hoặc thiếu nguyên liệu: vẫn bán nếu khách đồng ý thay hoặc bỏ nguyên liệu; ghi trên dòng món

| Trường | Nội dung |
|---|---|
| Phát biểu | Khi một nguyên liệu của món hết hoặc không đủ, quán vẫn được bán món đó nếu khách đồng ý. Mặc định là làm thiếu nguyên liệu đó; không tự thay. Chỉ đổi (ví dụ lấy topping này thay topping kia) khi nhân viên chấp nhận và chọn thủ công. Thay đổi ghi trên dòng món và trừ kho theo lượng thực. |
| Nếu (IF) | Nhân viên báo một nguyên liệu của dòng món hết hoặc thiếu VÀ khách đồng ý thay hoặc bỏ |
| Thì (THEN) | Ghi trên dòng món: nguyên liệu bị bỏ; nếu nhân viên chấp nhận đổi thì thêm nguyên liệu thay và lượng thay (đơn vị gốc, 1 chữ số thập phân); "khách đồng ý"; lý do chọn từ danh sách của loại thao tác "thay, bỏ nguyên liệu" (CA-BR-005); người, giờ. Công thức thực của dòng đổi theo đó (KHO-BR-006). Giá dòng giữ nguyên. Hệ thống không tự chọn và không có danh sách nguyên liệu thay thế khai báo sẵn |
| Trừ khi (UNLESS) | Khách không đồng ý: không bán món đó (huỷ dòng món theo DON-BR-003 nếu đã ghi). Nguyên liệu thay phải có trong danh mục kho; chưa có thì quản trị thêm trước (đề xuất) |
| Ví dụ đúng | Hết trân châu, khách đồng ý: dòng trà sữa ghi "bỏ trân châu, khách đồng ý", không trừ trân châu. Khách muốn lấy thạch thay trân châu và nhân viên chấp nhận: nhân viên chọn thạch, trừ thạch, giá giữ nguyên. |
| Ví dụ ngoại lệ | Hết cam, khách không muốn thay: không bán nước cam, khách chọn món khác. |
| Nguồn | YC3; Chủ quán (câu 21: làm thiếu, không tự thay, đổi topping khi nhân viên chấp nhận thủ công; câu 22: giá giữ nguyên, không khai báo sẵn). Thay nguyên liệu không phải topping (YC3): câu hỏi 29; nguyên liệu thay phải có trong danh mục là đề xuất |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD; ghi trên dòng món); trừ kho theo lượng thực từ đợt 2 |
| Ưu tiên khi xung đột | Không xét tồn tính để chặn bán: tồn tính có thể sai tới lúc đối soát, nhân viên là người xác nhận hết (đề xuất). Lượng thay, bỏ không ghi lại theo KHO-BR-007 |
| Trace | DON-BRD-001, KHO-BRD-002 |

### TT-BR-001 — Tiền mặt: tiền nhận lớn hơn hoặc bằng số phải trả; tiền thối = nhận − phải trả

| Trường | Nội dung |
|---|---|
| Phát biểu | Khoản thu tiền mặt ghi số tiền khách đưa, số phải trả, tiền thối và giờ; hệ thống tự tính tiền thối = tiền nhận − số phải trả. |
| Nếu (IF) | Thu tiền mặt cho phần còn phải trả của đơn |
| Thì (THEN) | Tiền nhận phải lớn hơn hoặc bằng phần còn phải trả; tiền thối = tiền nhận − phần còn phải trả; ghi giờ thu |
| Trừ khi (UNLESS) | Đơn trả một phần tiền mặt, một phần chuyển khoản (chủ quán, câu 10): tiền mặt nhận nhỏ hơn phần còn phải trả là hợp lệ, phần còn lại trả chuyển khoản (TT-BR-003); đơn ghi rõ số tiền mặt, số chuyển khoản |
| Ví dụ đúng | Phải trả 47.000đ, khách đưa 100.000đ: tiền thối 53.000đ. |
| Ví dụ ngoại lệ | Phải trả 47.000đ, khách đưa 40.000đ tiền mặt và chuyển khoản 7.000đ: đơn ghi tiền mặt 40.000đ, chuyển khoản 7.000đ. |
| Nguồn | ND (tiền mặt có tiền thối); Chủ quán (sửa tên; câu 10) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | TT-BRD-001 |

### TT-BR-002 — Chuyển khoản ghi số tiền, giờ, mã đơn và chỉ tính là đã nhận khi người thu xác nhận

| Trường | Nội dung |
|---|---|
| Phát biểu | Khoản thu chuyển khoản ghi số tiền, giờ, mã đơn (trong nội dung chuyển khoản), ngân hàng nhận; chỉ được tính vào đơn khi người thu xác nhận đã thấy tiền về đúng số. |
| Nếu (IF) | Khách trả bằng chuyển khoản |
| Thì (THEN) | Ghi khoản chờ: số tiền phải chuyển, mã đơn, giờ tạo; khi người thu xác nhận đã thấy tiền về: ghi số tiền thực nhận, giờ xác nhận, người xác nhận |
| Trừ khi (UNLESS) | (1) Đợt 3 có tự xác nhận (TT-BRD-003): khoản được tính khi dịch vụ báo số dư khớp mã đơn và số tiền, không cần người xác nhận. (2) Tiền về dư: trả lại phần dư bằng tiền mặt, ghi khoản trả lại kèm ghi chú (chủ quán, câu 11); khoản trả lại tính là chi tiền mặt của ca (TT-BR-004). (3) Tiền về thiếu: thu thêm phần thiếu bằng tiền mặt hoặc chuyển khoản (suy từ câu 10, đề xuất) |
| Ví dụ đúng | Đơn D-0031 phải trả 55.000đ, khách chuyển, thu ngân thấy 55.000đ về lúc 09:42 và xác nhận. |
| Ví dụ ngoại lệ | Tiền về 60.000đ: ghi thực nhận 60.000đ, trả lại 5.000đ tiền mặt, ghi chú "chuyển dư". Tiền về 50.000đ: đơn chưa "đã trả", thu thêm 5.000đ tiền mặt. |
| Nguồn | ND (chuyển khoản lưu giờ, số tiền, đơn); Chủ quán (câu 11) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | TT-BRD-002 |

### TT-BR-003 — Đơn chỉ thành "đã trả" khi tổng các khoản thu bằng số phải trả

| Trường | Nội dung |
|---|---|
| Phát biểu | Số phải trả = tổng thành tiền các dòng món (dòng tặng là 0đ) − giảm giá khuyến mãi; đơn thành "đã trả" khi tổng các khoản đã nhận (tiền mặt sau khi trừ tiền thối, chuyển khoản đã xác nhận sau khi trừ khoản trả lại) bằng đúng số phải trả. |
| Nếu (IF) | Tổng các khoản đã nhận của đơn bằng số phải trả |
| Thì (THEN) | Đơn chuyển "đã trả", ghi giờ |
| Trừ khi (UNLESS) | Số phải trả là 0đ (bill chỉ có dòng tặng theo DON-BR-006): "đã trả" ngay khi tạo |
| Ví dụ đúng | Phải trả 80.000đ: tiền mặt 50.000đ và chuyển khoản đã xác nhận 30.000đ, đơn "đã trả". |
| Ví dụ ngoại lệ | Bill chỉ có 1 dòng tặng: "đã trả" khi tạo. |
| Nguồn | Đề xuất; Chủ quán (câu 10: trả kết hợp) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | TT-BRD-001, TT-BRD-002 |

### TT-BR-004 — Chốt ca: lệch quỹ phải có lý do khi khác 0

| Trường | Nội dung |
|---|---|
| Phát biểu | Khi chốt ca, tiền mặt tính = tiền đầu ca + thu tiền mặt − chi tiền mặt trong ca (gồm tiền trả lại khi chuyển khoản dư, hoàn tiền khi huỷ); lệch = tiền đếm thực − tiền mặt tính; lệch khác 0 phải có lý do mới chốt được. |
| Nếu (IF) | Người chốt ca nhập tiền đếm thực VÀ lệch khác 0đ |
| Thì (THEN) | Bắt buộc lý do; ghi số đầu ca, thu, chi, tính, đếm, lệch, người, giờ |
| Trừ khi (UNLESS) | Lệch bằng 0đ: chốt không cần lý do. Không có ngưỡng bỏ qua (chủ quán, câu 12) |
| Ví dụ đúng | Đầu ca 500.000đ, thu 820.000đ, chi 120.000đ: tính 1.200.000đ; đếm 1.190.000đ; lệch −10.000đ, phải ghi lý do. |
| Ví dụ ngoại lệ | Đếm đúng 1.200.000đ: lệch 0đ. |
| Nguồn | Khảo sát mục 4.8; Chủ quán (câu 12: mọi lệch đều ghi lý do) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Thắng CA-BR-005: quản trị không tắt được bắt buộc lý do lệch quỹ |
| Trace | TT-BRD-004 |

### CA-BR-001 — Mọi thao tác ghi người chịu trách nhiệm và thời điểm do hệ thống tự lấy

| Trường | Nội dung |
|---|---|
| Phát biểu | Mọi lần tạo, đổi trạng thái, thu tiền, ghi kho, chốt ca, đổi cấu hình đều lưu người chịu trách nhiệm (CA-BR-002) và thời điểm (ngày, giờ, phút, giây) lấy từ đồng hồ máy; người dùng không nhập tay giờ. |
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
| Phát biểu | Chỉ quản trị được: sửa món, giá, công thức, tuỳ chọn gia giảm, khuyến mãi; khai báo nguyên liệu, nhóm nguyên liệu, hệ số quy đổi, mức cho phép (KHO-BR-015), mức tối thiểu, hạn dùng bán thành phẩm, lịch đối soát; cấu hình danh sách lý do (CA-BR-005); đánh dấu đã xem danh sách KHO-BR-008; lưu trữ và lấy lại đơn (lưu trữ: chủ quán, câu 25; lấy lại: đề xuất); cấu hình tích điểm; xoá dữ liệu khách; quản lý tài khoản, PIN; xem báo cáo mọi ca. |
| Nếu (IF) | Người chịu trách nhiệm không có vai trò quản trị VÀ thao tác thuộc danh sách trên |
| Thì (THEN) | Không cho thực hiện |
| Trừ khi (UNLESS) | Không có. Cho trả sau không thuộc danh sách này: nhân viên cũng được (DON-BR-002, chủ quán câu 9). |
| Ví dụ đúng | Nhân viên muốn đổi giá món: bị từ chối. |
| Ví dụ ngoại lệ | Không có |
| Nguồn | DOC-03 CA-BRD-003; danh sách cụ thể là đề xuất; Chủ quán (câu 9) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Thua KHO-BR-001 và DON-BR-003 (quản trị cũng không xoá, sửa dòng kho và đơn) |
| Trace | CA-BRD-003 |

### CA-BR-004 — Đơn, khoản thu chi chỉ ghi vào ca đang mở; ca đã chốt không ghi thêm (đề xuất)

| Trường | Nội dung |
|---|---|
| Phát biểu | Đơn, khoản thu, khoản chi tiền mặt thuộc đúng một ca đang mở trên máy; khi chưa mở ca thì không ghi được; ca đã chốt thì không ghi thêm vào ca đó. |
| Nếu (IF) | Có thao tác tạo đơn, thêm dòng món vào đơn, thu hoặc chi tiền |
| Thì (THEN) | Gắn vào ca đang mở; không có ca mở thì yêu cầu mở ca (nhập tiền đầu ca) trước |
| Trừ khi (UNLESS) | Không có. Sai sót của ca đã chốt ghi vào ca đang mở, có ghi chú trỏ về ca cũ (ly làm lại cho đơn của ca đã chốt: DON-BR-007). |
| Ví dụ đúng | Ca sáng chốt 13:00; đơn 13:05 thuộc ca chiều. |
| Ví dụ ngoại lệ | Không có |
| Nguồn | Đề xuất (để tính được TT-BR-004) |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Không có |
| Trace | TT-BRD-004, CA-BRD-001 |

### CA-BR-005 — Lý do chọn từ danh sách theo loại thao tác; quản trị cấu hình danh sách và bật/tắt bắt buộc lý do

| Trường | Nội dung |
|---|---|
| Phát biểu | Mỗi loại thao tác cần lý do có một danh sách lý do chọn sẵn và một cài đặt "bắt buộc lý do" (bật/tắt). Quản trị thêm, sửa tên, ngừng dùng lý do và bật/tắt bắt buộc cho từng loại. Người thao tác chọn lý do từ danh sách, ghi chú tự do thêm nếu cần. |
| Nếu (IF) | Thực hiện một thao tác thuộc các loại: huỷ đơn hoặc huỷ món; tặng; làm lại; trả sau; thay, bỏ nguyên liệu; dùng ngoài công thức; huỷ bán thành phẩm; dòng điều chỉnh kho; chênh lệch đối soát vượt mức; lỗi tạm thời; khoản chi; lệch quỹ; tiền đầu ca khác tiền đếm ca trước |
| Thì (THEN) | Bắt buộc đang bật: không cho ghi khi chưa chọn lý do. Bắt buộc đang tắt: lý do được để trống. Lý do "khác": ghi chú bắt buộc. Dòng đã ghi lưu tên lý do tại lúc ghi; sửa hoặc ngừng dùng lý do sau đó không đổi dòng cũ. Mặc định khi mới cài: bật bắt buộc cho mọi loại |
| Trừ khi (UNLESS) | Các loại luôn bắt buộc, quản trị không tắt được: lệch quỹ (chủ quán, câu 12); huỷ đơn hoặc huỷ món, dòng điều chỉnh kho, chênh lệch đối soát vượt mức (chủ quán, câu 19) |
| Ví dụ đúng | Quản trị thêm lý do "khách đổi ý" vào loại "huỷ món"; tắt bắt buộc lý do cho loại "trả sau": nhân viên cho trả sau không cần chọn lý do. |
| Ví dụ ngoại lệ | Quản trị muốn tắt bắt buộc lý do lệch quỹ: không cho. |
| Nguồn | YC1; Chủ quán (câu 19: các loại khoá); mặc định bật là đề xuất |
| Hiệu lực | Từ ngày chạy đợt 1 (TBD) đến không thời hạn |
| Ưu tiên khi xung đột | Cài đặt của quy tắc này quyết định lý do có bắt buộc hay không ở KHO-BR-007, DON-BR-002, DON-BR-005, DON-BR-006, DON-BR-007, DON-BR-008; trừ các loại luôn bắt buộc ở UNLESS. Chỉ quản trị cấu hình (CA-BR-003) |
| Trace | CA-BRD-003, KHO-BRD-004 |

### KH-BR-001 — Chỉ lưu dữ liệu khách khi khách đồng ý

| Trường | Nội dung |
|---|---|
| Phát biểu | Tên, số điện thoại của khách chỉ được lưu khi khách đồng ý, sau khi được nói rõ mục đích là tích điểm; lưu kèm thời điểm và người ghi nhận đồng ý. |
| Nếu (IF) | Muốn lưu tên hoặc số điện thoại của một khách |
| Thì (THEN) | Phải có ghi nhận đồng ý (có / không, thời điểm, người ghi nhận, mục đích "tích điểm"); không có thì không lưu |
| Trừ khi (UNLESS) | Không có. Chủ quán xác định không miễn trừ, phải được khách cho phép (câu 15). |
| Ví dụ đúng | Khách đồng ý tích điểm: lưu số điện thoại kèm đồng ý lúc 10:05, nhân viên An ghi nhận. |
| Ví dụ ngoại lệ | Không có |
| Nguồn | Luật 91/2025/QH15; NĐ 356/2025 (khảo sát mục 2; số điều khoản cụ thể chưa tra); Chủ quán (câu 15) |
| Hiệu lực | Từ 2026-01-01 (ngày luật có hiệu lực theo khảo sát) đến không thời hạn; phần mềm áp dụng từ đợt 3 |
| Ưu tiên khi xung đột | Thắng KH-BR-002 (không đồng ý thì không tích điểm) |
| Trace | KH-BRD-001 |

### KH-BR-004 — Khách yêu cầu xoá thì xoá tên, số điện thoại; đơn cũ giữ lại không gắn khách

| Trường | Nội dung |
|---|---|
| Phát biểu | Khi khách yêu cầu xoá dữ liệu, quản trị xoá tên, số điện thoại và điểm của khách; các đơn cũ vẫn giữ nhưng không còn gắn với khách. |
| Nếu (IF) | Khách yêu cầu xoá dữ liệu của mình |
| Thì (THEN) | Xoá tên, số điện thoại, điểm; bỏ liên kết khách khỏi các đơn (kể cả đơn đã lưu trữ); ghi lại việc xoá (người, giờ) không kèm dữ liệu đã xoá |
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
| 1 | KHO-BR-008 | Có dòng dùng ngoài công thức (KHO-BR-007), dòng tặng 0đ (DON-BR-006) hoặc bản ghi làm lại (DON-BR-007) | Đưa vào danh sách riêng cho quản trị, xem theo từng ngày và có tổng (tổng lượng theo nguyên liệu, tổng số ly). Không có ngưỡng, không chặn bán, pha hay ghi. Quản trị đánh dấu "đã xem"; dòng chưa xem dồn sang các ngày sau tới khi được xem (chủ quán, câu 4, câu 18) | Dòng do quản trị ghi: tính là đã xem (đề xuất) |
| 2 | KHO-BR-009 | Ghi một mẻ bán thành phẩm (trà ủ, cold brew, syrup) | Trừ nguyên liệu đầu vào theo công thức mẻ; cộng thể tích ra thực tế (ml, số thập phân) do người làm đo; ghi hạn dùng = giờ làm + thời hạn của loại đó (KHO-BR-010) | Không có |
| 3 | KHO-BR-010 | Mẻ bán thành phẩm đã quá hạn dùng (quá giờ hạn, không bao gồm mốc) | Không trừ mẻ đó cho đơn; phần còn lại phải ghi huỷ, lý do "hết hạn". Thời hạn của từng loại do quản trị đặt, tính theo giờ hoặc theo ngày (chủ quán, câu 5) | Không có |
| 4 | KHO-BR-012 | Quản trị cấu hình lịch đối soát; hoặc tới cuối ngày | Đối soát làm vào thời điểm bất kỳ, không bắt buộc theo ngày hay tuần; mỗi lần đối soát ghi khoảng thời gian từ lần đối soát trước của mặt hàng tới giờ đếm. Quản trị chọn mặt hàng và tần suất đếm (không có mặc định ngày hay tuần). Cuối ngày hệ thống tự nhắc làm đối soát để có báo cáo ngày (chủ quán, câu 6) | Quản trị chọn đếm toàn bộ trong lần đó |
| 5 | KHO-BR-013 | Tồn tính của nguyên liệu nhỏ hơn hoặc bằng mức tối thiểu do quản trị đặt (bao gồm mốc), hoặc mẻ bán thành phẩm còn ít hơn thời gian cảnh báo tới hạn (không bao gồm mốc; mặc định 2 giờ, quản trị chỉnh được; chủ quán, câu 5) | Cảnh báo và đưa vào danh sách cần mua / cần làm mẻ mới | Nguyên liệu chưa đặt mức tối thiểu: không cảnh báo |
| 6 | KHO-BR-014 | Đồ dùng lại (ly thuỷ tinh, thìa) | Không trừ theo đơn; theo dõi số theo trạng thái sạch, chờ rửa, vỡ; vỡ ghi lý do theo KHO-BR-007; nhập thêm cộng vào sạch; đếm đối soát như nguyên liệu | Ly, ống, nắp mang đi là đồ dùng một lần: trừ theo công thức (MENU-BR-002) |
| 7 | MENU-BR-003 | Quản trị sửa công thức hoặc tuỳ chọn gia giảm của một món | Tạo phiên bản mới có hiệu lực từ giờ lưu; đơn đã bán giữ phiên bản cũ | Không có |
| 8 | MENU-BR-004 | Tính giá vốn món | Mỗi nguyên liệu dùng đơn giá gốc của lô đang dùng = giá nhập của lô ÷ lượng gốc của lô; lô đang dùng là lô nhập sớm nhất còn tồn; dùng hết lô đó mới sang lô kế tiếp (chủ quán, câu 7). Giá vốn = tổng (lượng trong công thức thực × đơn giá gốc); lãi gộp = giá bán − giá vốn. Ly tặng (giá bán 0đ) và ly làm lại vẫn tính lượng dùng và tiền nguyên liệu (chủ quán, câu 24; ly làm lại: câu 23). Một dòng dùng lấn qua hai lô thì tính phần của từng lô (đề xuất) | Nguyên liệu chưa có giá nhập: giá vốn món ghi "thiếu giá". Dòng điều chỉnh đối soát trừ vào lô đang dùng (đề xuất) |
| 9 | MENU-BR-005 | Áp mã khuyến mãi vào đơn | Mã phải đang trong thời gian hiệu lực; loại: giảm %, giảm số tiền, tặng món (dòng tặng theo DON-BR-006); một đơn được áp nhiều mã; áp ly tặng trước, rồi giảm %, rồi giảm số tiền (chủ quán, câu 26); làm ở đợt 3; tổng giảm nhỏ hơn hoặc bằng tổng thành tiền các dòng; đơn lưu từng mã và số tiền giảm (chủ quán, câu 8). Giới hạn số mã: câu hỏi 32 | Đơn có đổi thưởng (KH-BR-003): không áp mã khuyến mãi (chủ quán, câu 8) |
| 10 | DON-BR-001 | Đơn do khách tự gửi từ QR tại bàn | Đơn ở trạng thái "chờ xác nhận"; chỉ khi nhân viên xác nhận mới vào hàng chờ pha | Không có |
| 11 | DON-BR-005 | Có sự cố chưa giải quyết xong với đơn: (a) đã thu tiền nhưng quên làm món, hoặc (b) đã làm món nhưng quên ghi đơn (chủ quán, câu 13: cả hai là lỗi) | Ghi "lỗi tạm thời" gắn đơn (nếu có), người, giờ, lý do (CA-BR-005); phải đóng kèm cách xử lý (làm bù, hoàn tiền, ghi bổ sung đơn, ghi nhầm) trước khi chốt ca | Không có |
| 12 | CA-BR-002 | Nhiều người dùng chung một máy trong ca | Người dùng đăng nhập bằng PIN; mặc định một người chịu trách nhiệm (người đang chọn); cho phép chọn theo từng thao tác, hoặc chọn "chịu trách nhiệm cùng" cho cả nhóm đang trong ca (chủ quán, câu 14) | Không có |
| 13 | KH-BR-002 | Đơn gắn khách đã đồng ý (KH-BR-001) VÀ đơn "đã trả" VÀ đơn có ly tính điểm (thành tiền lớn hơn 0đ, thuộc nhóm món tính điểm, đúng hình thức được tính) | Cộng điểm theo cách tính quản trị chọn: 1 điểm mỗi đơn (mặc định khi mới cài, chủ quán câu 27) hoặc 1 điểm mỗi ly tính điểm; xem bảng quyết định mục 4. Mang đi mặc định không tính, quản trị bật được (chủ quán, câu 16) | Dòng tặng, đổi thưởng (thành tiền 0đ) và ly làm lại: không tính |
| 14 | KH-BR-003 | Điểm của khách lớn hơn hoặc bằng số điểm đổi thưởng do quản trị đặt (bao gồm mốc) | Được đổi phần thưởng đang cấu hình; món thưởng ghi là dòng tặng loại "đổi thưởng" (DON-BR-006); trừ đúng số điểm đó; đổi cấu hình không làm mất điểm đã tích. Số điểm, phần thưởng, hạn điểm: quản trị cấu hình (chủ quán, câu 16); mặc định khi mới cài: 10 điểm đổi thưởng, hạn điểm 3 tháng (chủ quán, câu 27); mốc tính hạn và phần thưởng mặc định: câu hỏi 33 | Không có |

## 4. Bảng quyết định ▸ full

Dùng cho quy tắc có từ 3 điều kiện kết hợp. Mỗi cột là một tổ hợp; "—" là không xét (cột đó phủ cả Có và Không).

**Quy tắc:** KH-BR-002

| Điều kiện / Kết quả | TH1 | TH2 | TH3 | TH4 |
|---|---|---|---|---|
| Đơn gắn khách đã đồng ý | Có | Không | Có | Có |
| Đơn "đã trả" | Có | — | Không | Có |
| Đơn có ít nhất một ly tính điểm (thành tiền lớn hơn 0đ, đúng nhóm món và hình thức được tính) | Có | — | — | Không |
| **Kết quả** | Cộng điểm theo cấu hình: 1 điểm / ly tính điểm, hoặc 1 điểm / đơn | Không cộng | Chưa cộng; cộng khi đơn "đã trả" | Không cộng |

**Quy tắc:** DON-BR-002

| Điều kiện / Kết quả | TH1 | TH2 | TH3 | TH4 |
|---|---|---|---|---|
| Đơn "đã trả" | Có | Không | Không | Không |
| Số phải trả 0đ (chỉ dòng tặng) | — | Có | Không | Không |
| Đơn được đánh dấu "trả sau" | — | — | Có | Không |
| **Kết quả** | Được pha | Được pha (TH2 thực tế là "đã trả" ngay theo TT-BR-003) | Được pha; phải "đã trả" trước khi chốt ca | Không được pha |

## 5. Câu hỏi mở

Câu 1–17: chủ quán đã trả lời ngày 2026-12-03 (cột Trả lời giữ nguyên lời chủ quán); đã áp vào các BR ghi "Chủ quán (câu N)". Câu 18–27: chủ quán đã trả lời, đã áp ở 0.3 (giữ nguyên lời chủ quán). Câu 28–34: mới ở 0.3, là phần chưa được trả lời hoặc cần làm rõ.

| #   | Câu hỏi                                                                                                                                                                                                                                                 | Liên quan tới (BR)                            | Hỏi ai (SH)                       | Hạn        | Trả lời                                                                                                                                                                    | Duyệt |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------- | --------------------------------- | ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----- |
| 1   | Ngày chạy dự kiến của đợt 1, 2, 3 (để ghi ngày hiệu lực)?                                                                                                                                                                                               | Mọi BR có "ngày TBD"                          | Chủ quán                          | 2027-01-10 | không xác định, nhưng cần làm nhanh mà chính xác, ưu tiên độ chính xác và bảo trì dễ cho sau này, với sự linh hoạt của quản trị nữa                                        | ok    |
| 2   | Mức lệch cho phép khi đối soát: tính theo % tồn hay theo lượng cố định (g, ml, cái)? Mức cho từng nguyên liệu?                                                                                                                                          | KHO-BR-002                                    | Chủ quán                          | 2027-01-10 | cho cả 2 option do quản trị cấu hình                                                                                                                                       | ok    |
| 3   | Công thức món trái cây ghi theo g hay theo số trái (đổi sang g bằng bình quân của lô)?                                                                                                                                                                  | KHO-BR-005, MENU-BR-002                       | Chủ quán                          | 2027-01-10 | tùy chủ quán, nên ưu tiên ghi trái nhưng vân linh hoạt đc                                                                                                                  | ok    |
| 4   | Ngưỡng trong ngày (lượng dùng ngoài công thức, số ly 0đ) vượt thì cần quản trị duyệt? Quản trị vắng thì xử lý thế nào?                                                                                                                                  | KHO-BR-008                                    | Chủ quán                          | 2027-01-10 | để tồn sang các ngày khác cộng dồn, có thể xem lại từng ngày                                                                                                               | ok    |
| 5   | Hạn dùng từng loại bán thành phẩm (trà ủ, cold brew, syrup)? Cảnh báo trước hạn bao lâu (đề xuất 2 giờ)?                                                                                                                                                | KHO-BR-010, KHO-BR-013                        | Chủ quán                          | 2027-01-10 | theo giờ hay theo ngày , tùy vào setup của quán, mặc định là trước 2 giờ                                                                                                   | ok    |
| 6   | Có đồng ý chỉ đếm hằng ngày một danh sách mặt hàng, còn lại hằng tuần? Danh sách gồm những gì?                                                                                                                                                          | KHO-BR-012                                    | Chủ quán                          | 2027-01-10 | do quản trị cấu hình, khôgn mặc định theo ngày hay tuần, chỉ cân đôis soát đúng trong khoảng thời gian là được, cuối ngày thì tự yêu cầu làm điều đó để có báo cáo         | ok    |
| 7   | Giá vốn dùng giá nhập gần nhất hay giá bình quân?                                                                                                                                                                                                       | MENU-BR-004                                   | Chủ quán                          | 2027-01-10 | giá nhập lúc đó cho món nguyê liệu đó , hết cái cũ thì mới tính sang cái mới                                                                                               | ok    |
| 8   | Khuyến mãi gồm loại nào (giảm %, giảm số tiền, tặng món)? Một đơn mấy mã? Có dùng cùng với đổi thưởng? Làm ở đợt nào?                                                                                                                                   | MENU-BR-005                                   | Chủ quán                          | 2027-06-30 | cả tất , app đc nhiều mã , kh đổi thưởng                                                                                                                                   | ok    |
| 9   | Trường hợp nào được trả sau khi uống, ai được cho phép (mọi nhân viên hay chỉ quản trị)?                                                                                                                                                                | DON-BR-002, CA-BR-003                         | Chủ quán                          | 2027-01-10 | cả hai, trả thì ghi lý do là được                                                                                                                                          | ok    |
| 10  | Một đơn có được trả một phần tiền mặt, một phần chuyển khoản?                                                                                                                                                                                           | TT-BR-001, TT-BR-003                          | Chủ quán                          | 2027-01-10 | được, ghi chú nhận bn, ck bao nhiêu                                                                                                                                        | ok    |
| 11  | Khách chuyển khoản thiếu hoặc dư thì xử lý thế nào (thu thêm tiền mặt, trả lại, ghi nợ)?                                                                                                                                                                | TT-BR-002                                     | Chủ quán                          | 2027-01-10 | nếu dư thì trả tiền mặt, ghi chú                                                                                                                                           | ok    |
| 12  | Lệch quỹ cuối ca: mọi lệch khác 0đ đều phải ghi lý do, hay có ngưỡng nhỏ được bỏ qua?                                                                                                                                                                   | TT-BR-004                                     | Chủ quán                          | 2027-01-10 | đều ghi lý do                                                                                                                                                              | ok    |
| 13  | "Quên ly của khách ghi lỗi tạm thời" nghĩa là: (a) đã thu tiền nhưng quên làm, (b) đã làm nhưng quên ghi đơn, hay cả hai? Lỗi tạm thời phải đóng trước khi chốt ca có được không?                                                                       | DON-BR-005                                    | Chủ quán                          | 2027-01-10 | được . cả 2 đều lỗi                                                                                                                                                        | ok    |
| 14  | Chung máy: chọn người chịu trách nhiệm cho từng thao tác, hay chọn một lần cho tới khi đổi? Mặc định là một người hay cả nhóm?                                                                                                                          | CA-BR-002                                     | Chủ quán                          | 2027-01-10 | mặc định 1 người, cho phép chọn theo từng thao tác hoặc chung                                                                                                              | ok    |
| 15  | Hộ kinh doanh có được miễn trừ phần nào của Luật 91/2025/QH15, NĐ 356/2025? Điều khoản cụ thể về đồng ý và xoá dữ liệu?                                                                                                                                 | KH-BR-001, KH-BR-004                          | Chủ quán (tra văn bản chính thức) | 2027-06-30 | không, phải đc cho phép                                                                                                                                                    | ok    |
| 16  | Số điểm đổi thưởng mặc định, phần thưởng, món nào tính điểm (mang đi có tính?), điểm có hết hạn?                                                                                                                                                        | KH-BR-002, KH-BR-003                          | Chủ quán                          | 2027-06-30 | mang đi k tính, hay tính tùy cấu hình , tất cả cáu hình linh hoạt                                                                                                          | ok    |
| 17  | Đồng ý mở CR thêm các BR mới của tài liệu này vào DOC-03 mục 7?                                                                                                                                                                                         | Mọi BR ngoài 5 BR đã đăng ký                  | Chủ quán                          | 2027-01-10 | oke                                                                                                                                                                        | ok    |
| 18  | Câu 4: hiện hiểu là danh sách không chặn, dòng chưa xem dồn sang ngày sau. Đúng không? Ngưỡng ngày bao nhiêu (theo lượng từng nguyên liệu, theo số dòng 0đ), hay bỏ ngưỡng và chỉ cần danh sách? "Cộng dồn" có nghĩa ngưỡng tính cộng nhiều ngày không? | KHO-BR-008                                    | Chủ quán                          | 2027-01-10 | có từng ngày để dễ xem và tổng                                                                                                                                             | ok    |
| 19  | Quản trị được tắt bắt buộc lý do cho mọi loại thao tác, trừ: lệch quỹ (đã chốt câu 12); đề xuất khoá thêm huỷ đơn hoặc huỷ món, dòng điều chỉnh kho, chênh lệch đối soát vượt mức. Đồng ý danh sách khoá này?                                           | CA-BR-005, KHO-BR-001, KHO-BR-002, DON-BR-003 | Chủ quán                          | 2027-01-10 | đồng ý                                                                                                                                                                     | ok    |
| 20  | Lượng số thập phân lấy mấy chữ số sau dấu phẩy (đề xuất: 1 chữ số cho g, ml, cái; % lấy 1 chữ số)? Có cần thêm kiểu mức cho phép "% lượng đã dùng trong kỳ" (ổn định hơn % tồn tính khi tồn thấp)?                                                      | KHO-BR-015, KHO-BR-011                        | Chủ quán                          | 2027-01-10 | 1 chữ , có %                                                                                                                                                               | ok    |
| 21  | Tuỳ chọn gia giảm: topping có tính tiền thêm không, "bớt" có giảm tiền không? Đá có theo dõi kho không? Danh sách nhóm tuỳ chọn ban đầu (mức đường, mức đá, topping nào) và lượng của từng mức?                                                         | MENU-BR-006                                   | Chủ quán                          | 2027-01-10 | theem toping bình thường thì thêm tiền, còn ly hết nguyên liệu khách chịu thì lấy chứ k thay toping , cho phep đổi toping này lấy toping kia nếu nhân viên accept thủ công | ok    |
| 22  | Thay hoặc bỏ nguyên liệu vì hết: giá món giữ nguyên hay đổi (bỏ topping có giảm tiền)? Có cần quản trị khai báo sẵn nguyên liệu thay thế cho từng món không?                                                                                            | DON-BR-008                                    | Chủ quán                          | 2027-01-10 | giữ nguyên, không                                                                                                                                                          | ok    |
| 23  | Làm lại do khách làm đổ, pha sai: có đúng ghi thành dòng 0đ trong bill gốc như món tặng không? Bill gốc thuộc ca đã chốt thì tạo bill 0đ mới ở ca đang mở, trỏ về bill gốc: đồng ý?                                                                     | DON-BR-007, CA-BR-004                         | Chủ quán                          | 2027-01-10 | kh, ly tặng theo chính sách mới có, ly đổ bù thì ghi riêng kiểm soát chứ k ra bill cho khách                                                                               | ok    |
| 24  | Tặng khi khách không có bill (mời khách): tạo bill mới chỉ có dòng tặng, đồng ý? Báo cáo doanh thu có cần hiện riêng tổng giá gốc món tặng và tổng giảm không?                                                                                          | DON-BR-006                                    | Chủ quán                          | 2027-01-10 | tính giá dùng nhưng giá bán 0d để trừ nguyên liệu và tiền nguyên liệu                                                                                                      | ok    |
| 25  | Mã đơn theo ngày: nhiều máy cùng bán khi mất mạng thì thêm phần phân biệt máy vào mã? Ai được lưu trữ đơn (đề xuất: chỉ quản trị)? Đơn đã lưu trữ còn tra cứu và vào báo cáo được không, có lấy lại được không?                                         | DON-BR-003, CA-BR-003                         | Chủ quán                          | 2027-01-10 | được hết                                                                                                                                                                   | ok    |
| 26  | Nhiều mã khuyến mãi trên một đơn: áp theo thứ tự nào (đề xuất: tặng món trước, rồi giảm %, rồi giảm số tiền), có giới hạn số mã không? Khuyến mãi làm ở đợt nào?                                                                                        | MENU-BR-005, DON-BR-006                       | Chủ quán                          | 2027-06-30 | oke, làm ly tặng trc, áp mã đợt cuối                                                                                                                                       | ok    |
| 27  | Giá trị mặc định khi mới cài cho tích điểm: tính theo ly hay theo đơn, số điểm đổi thưởng, hạn điểm?                                                                                                                                                    | KH-BR-002, KH-BR-003                          | Chủ quán                          | 2027-06-30 | theo đơn , 10 điểm , hạn 3 tháng                                                                                                                                           | ok    |
| 28  | Còn lại của câu 21: đá có theo dõi kho không? Danh sách nhóm tuỳ chọn ban đầu (mức đường, mức đá, topping nào) và lượng từng mức? Khách chọn "bớt" có giảm tiền không?                                                                                  | MENU-BR-006                                   | Chủ quán                          | 2027-01-10 |                                                                                                                                                                            | ok    |
| 29  | Hết nguyên liệu không phải topping (ví dụ sữa đặc): còn được thay bằng nguyên liệu khác khi khách đồng ý và nhân viên chấp nhận (YC3), hay chỉ làm thiếu?                                                                                               | DON-BR-008                                    | Chủ quán                          | 2027-01-10 |                                                                                                                                                                            | ok    |
| 30  | Kiểu "% lượng đã dùng": lượng đã dùng tính theo kỳ từ lần đối soát trước, gồm cả dùng ngoài công thức và ly làm lại: đúng không? Số tính ra lẻ hơn 1 chữ số thì làm tròn thế nào?                                                                       | KHO-BR-015                                    | Chủ quán                          | 2027-01-10 |                                                                                                                                                                            | ok    |
| 31  | Ly tặng khi khách không có bill: tạo bill chỉ có dòng tặng? Báo cáo có hiện riêng tổng giá gốc món tặng? "Bù khách chờ lâu" là ly tặng trên bill hay ly bù ghi riêng; tặng khách quen có tính là chính sách tặng được lên bill?                         | DON-BR-006, DON-BR-007                        | Chủ quán                          | 2027-01-10 |                                                                                                                                                                            | ok    |
| 32  | Một đơn có giới hạn số mã khuyến mãi không?                                                                                                                                                                                                             | MENU-BR-005                                   | Chủ quán                          | 2027-06-30 |                                                                                                                                                                            | ok    |
| 33  | Hạn điểm 3 tháng tính từ ngày cộng từng điểm hay từ lần mua cuối? Phần thưởng mặc định khi đủ 10 điểm là gì?                                                                                                                                            | KH-BR-002, KH-BR-003                          | Chủ quán                          | 2027-06-30 |                                                                                                                                                                            | ok    |
| 34  | Lý do của ly làm lại có luôn bắt buộc (quản trị không tắt được) không? Câu 19 chưa gồm loại này; hiện quản trị tắt được.                                                                                                                                | DON-BR-007, CA-BR-005                         | Chủ quán                          | 2027-01-10 |                                                                                                                                                                            | ok    |

## 6. Nhật ký thay đổi ▸ full

> Nợ tài liệu: chế độ mvp, tài liệu chưa baseline. Thay đổi 0.1 → 0.2 ghi ở `bang-chung/BA-03/04-thay-doi-0.2.txt`; 0.2 → 0.3 ở `bang-chung/BA-03/04-thay-doi-0.3.txt`.
