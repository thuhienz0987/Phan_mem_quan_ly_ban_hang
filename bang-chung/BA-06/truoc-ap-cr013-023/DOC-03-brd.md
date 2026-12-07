# DOC-03 — Tài liệu yêu cầu nghiệp vụ (BRD): Phần mềm quản lý bán hàng quán HIÊN


| Phiên bản | Ngày       | Trạng thái | Việc  | Chế độ |
| --------- | ---------- | ---------- | ----- | ------ |
| 1.5       | 2026-12-04 | Draft      | BA-08 | mvp    |


> Nguồn yêu cầu: ý tưởng người dùng gửi trong chat 2026-12-03 (viết tắt "ND"). Khảo sát: `ghi-chu/chung/khao-sat-2026-12.md`.

## 1. Tóm tắt điều hành

Quán cà phê vườn tại Mang Yang (12 bàn, chưa khai trương) cần quản lý bán hàng, công thức pha, kho nguyên liệu, ca làm và tiền.
Trọng tâm là biết mỗi ngày nhập gì, dùng cho đơn nào, còn bao nhiêu, lệch vì sao, do ai.
Đề xuất làm 3 đợt: bán hàng trước, kho và đối soát tiếp, gọi món QR và tích điểm sau.

## 2. Mục tiêu nghiệp vụ


| ID     | Mục tiêu nghiệp vụ                               | Chỉ số đo                                             | Ưu tiên (MoSCoW) | Trace | Duyệt |
| ------ | ------------------------------------------------ | ----------------------------------------------------- | ---------------- | ----- | ----- |
| BO-001 | Mọi lần bán và thu tiền đều truy lại được        | Số đơn không truy được người làm, giờ, tiền: 0        | Must             |       | ok    |
| BO-002 | Kiểm soát được thất thoát nguyên liệu và đồ dùng | Mọi chênh lệch vượt mức cho phép đều có lý do         | Must             |       | ok    |
| BO-003 | Người mới pha đúng công thức                     | Món trong menu có công thức: 100%                     | Must             |       | ok    |
| BO-004 | Khách gọi món, trả tiền nhanh và quay lại        | Thời gian chờ món tối đa 7 phút (plan quán, sheet 15) | Should           |       | ok    |




## 3. Phạm vi



### 3.1 Trong phạm vi

- Đợt 1 (trước khai trương): menu, giá, công thức; bán tại chỗ và mang đi; tiền mặt, chuyển khoản; ca và người thao tác; báo cáo ngày.
- Đợt 2: nhập hàng, tồn kho, bán thành phẩm, đối soát, đồ dùng lại.
- Đợt 3: QR gọi món theo bàn, tự xác nhận chuyển khoản, tích điểm.



### 3.2 Ngoài phạm vi

- Hoá đơn điện tử, kế toán thuế (doanh thu dự kiến dưới ngưỡng bắt buộc).
- Bán hàng, giao hàng online; bán nông sản.
- Tính lương, chấm công.



### 3.3 Danh mục module


| Mã MOD | Tên module        | Mô tả ngắn                        | Người phụ trách nghiệp vụ (SH) |
| ------ | ----------------- | --------------------------------- | ------------------------------ |
| MENU   | Menu và công thức | Món, giá, định lượng, khuyến mãi  | Chủ quán                       |
| DON    | Đơn hàng và bàn   | Gọi món, trạng thái bàn, pha xong | Chủ quán                       |
| TT     | Thanh toán        | Tiền mặt, chuyển khoản, quỹ       | Chủ quán                       |
| CA     | Ca và tài khoản   | Đăng nhập, phân quyền, nhật ký    | Chủ quán                       |
| KHO    | Kho và đối soát   | Nhập, dùng, huỷ, điều chỉnh       | Chủ quán                       |
| KH     | Khách hàng        | Tích điểm                         | Chủ quán                       |




### 3.4 Biên giới & giao diện ▸ full

> Nợ tài liệu: chế độ mvp.



## 4. Hiện trạng (AS-IS) ▸ full

> Nợ tài liệu: quán chưa hoạt động, chưa có hiện trạng.



## 5. Tương lai (TO-BE) ▸ full

> Nợ tài liệu: chế độ mvp; luồng sẽ viết ở DOC-05.



## 6. Yêu cầu nghiệp vụ


| ID           | Yêu cầu nghiệp vụ (nhu cầu, không phải giải pháp)                                                                                                                                                                                         | Ưu tiên (MoSCoW) | Tiêu chí thành công                                                                                                | Nguồn             | Trace          | Duyệt |
| ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- | ------------------------------------------------------------------------------------------------------------------ | ----------------- | -------------- | ----- |
| MENU-BRD-001 | Quản trị cần quản lý món, giá bán theo hình thức uống tại quán hoặc mang đi                                                                                                                                                               | Must             | Đổi giá không làm đổi đơn cũ                                                                                       | ND                | BO-001         | ok    |
| MENU-BRD-002 | Nhân viên cần biết định lượng và cách làm từng món có pha chế                                                                                                                                                                             | Must             | Xem được công thức từ món trong đơn                                                                                | ND                | BO-003         | ok    |
| MENU-BRD-003 | Quản trị cần biết giá vốn từng món theo giá mua nguyên liệu; trừ nguyên liệu nhân viên tự kiểm soát                                                                                                                                       | Should           | Mỗi món có giá vốn và lãi gộp                                                                                      | ND                | BO-002         | ok    |
| MENU-BRD-004 | Quản trị cần áp dụng mã khuyến mãi                                                                                                                                                                                                        | Could            | Đơn ghi rõ mã và số tiền giảm                                                                                      | ND                | BO-004         | ok    |
| MENU-BRD-005 | Quán cần cho khách chọn gia giảm (đường, đá, topping) theo món; topping thêm thì cộng tiền; kho trừ theo lượng thực                                                                                                                       | Must             | Đơn ghi đúng lựa chọn, giá cộng thêm và lượng dùng                                                                 | Chủ quán          | BO-001, BO-002 | ok    |
| MENU-BRD-006 | Quán cần báo hết món, hết nguyên liệu và mở bán lại                                                                                                                                                                                       | Must             | Món báo hết không vào đơn mới                                                                                      | Chủ quán (CR-007) | BO-001, BO-002 | ok    |
| MENU-BRD-007 | Quán cần mỗi món có tối đa 4 ảnh do người có quyền tải lên | Should | Món hiện đúng ảnh đã tải; mỗi ảnh lưu nhỏ hơn 1 MB | Chủ quán (CR-010) | BO-004 | ok |
| DON-BRD-001  | Nhân viên cần ghi đơn có mã không trùng                                                                                                                                                                                                   | Must             | Tra một mã ra đúng một đơn                                                                                         | ND                | BO-001         | ok    |
| DON-BRD-002  | Nhân viên cần đánh dấu từng món đã pha xong                                                                                                                                                                                               | Must             | Biết món nào còn chờ                                                                                               | ND                | BO-004         | ok    |
| DON-BRD-003  | Quán cần biết bàn đang có khách hay trống, giờ vào, giờ ra                                                                                                                                                                                | Should           | Trạng thái bàn đúng khi kiểm tại chỗ                                                                               | ND                | BO-004         | ok    |
| DON-BRD-004  | Khách tại bàn cần tự gửi món                                                                                                                                                                                                              | Could            | Đơn tới quầy gắn đúng bàn, nhân viên xác nhận                                                                      | ND                | BO-004         | ok    |
| DON-BRD-005  | Quán cần bán được món khi hết hoặc thiếu nguyên liệu nếu khách đồng ý: mặc định làm thiếu, không tự thay; đổi chỉ khi nhân viên chấp nhận thủ công; giá giữ nguyên                                                                        | Must             | Dòng món ghi thay đổi, kho trừ theo lượng thực                                                                     | Chủ quán          | BO-001, BO-002 | ok    |
| TT-BRD-001   | Thu ngân cần thu tiền mặt và biết tiền thối                                                                                                                                                                                               | Must             | Đơn ghi tiền nhận, tiền thối, giờ                                                                                  | ND                | BO-001         | ok    |
| TT-BRD-002   | Thu ngân cần thu chuyển khoản đúng số tiền từ nhiều ngân hàng                                                                                                                                                                             | Must             | Đơn ghi số tiền, giờ, nội dung chuyển khoản                                                                        | ND                | BO-001         | ok    |
| TT-BRD-003   | Quản trị cần biết chuyển khoản đã về mà không phải kiểm tay                                                                                                                                                                               | Could            | Đơn tự đổi sang đã trả khi tiền về đúng                                                                            | Khảo sát          | BO-001         | ok    |
| TT-BRD-004   | Quản trị cần theo dõi nguồn tiền và chênh lệch quỹ cuối ca                                                                                                                                                                                | Must             | Mỗi ca có số đầu, thu, chi, đếm thực, lệch                                                                         | ND                | BO-001         | ok    |
| CA-BRD-001   | Mỗi thao tác cần gắn với người làm và thời điểm                                                                                                                                                                                           | Must             | Xem được lịch sử của bất kỳ đơn, dòng kho                                                                          | ND                | BO-001         | ok    |
| CA-BRD-002   | Nhiều người dùng chung một máy cần chọn một hoặc nhiều người chịu trách nhiệm                                                                                                                                                             | Should           | Ghi nhận được cả hai hoặc một người                                                                                | ND                | BO-002         | ok    |
| CA-BRD-003   | Quản trị cần toàn quyền xem và quản lý mọi dữ liệu và quyết định nhân viên được làm việc nào                                                                                                                                              | Must             | Nhân viên không làm được việc của quản trị khi chưa được cấp quyền                                                 | ND                | BO-001         | ok    |
| CA-BRD-004   | Quản trị cần tự cấu hình danh sách lý do theo loại thao tác và bật/tắt bắt buộc; lệch quỹ, huỷ đơn hoặc món, dòng điều chỉnh kho, chênh lệch đối soát vượt mức luôn bắt buộc                                                              | Must             | Đổi lý do không cần sửa phần mềm; dòng cũ giữ lý do cũ                                                             | Chủ quán          | BO-001, BO-002 | ok    |
| CA-BRD-005   | Quản trị cần cấp và thu hồi từng quyền cho từng nhân viên để họ làm việc của quản trị; mọi thao tác vẫn ghi người và giờ                                                                                                                  | Must             | Nhân viên chỉ làm được việc đang được cấp                                                                          | Chủ quán (CR-007) | BO-001         | ok    |
| KHO-BRD-001  | Quản trị cần ghi hàng nhập theo đơn vị mua (trái, kg, túi, lít, cái, ly, ống)                                                                                                                                                             | Must             | Quy đổi đúng về đơn vị dùng                                                                                        | ND                | BO-002         | ok    |
| KHO-BRD-002  | Quán cần biết nguyên liệu đã dùng theo đơn bán; trừ nguyên liệu nhân viên tự kiểm soát                                                                                                                                                    | Must             | Truy được mỗi lượng trừ về đơn                                                                                     | ND                | BO-002         | ok    |
| KHO-BRD-003  | Quán cần theo dõi trà, nước pha sẵn theo thể tích                                                                                                                                                                                         | Should           | Biết còn bao nhiêu và hạn dùng                                                                                     | ND                | BO-002         | ok    |
| KHO-BRD-004  | Nhân viên cần ghi hao hụt, đổ vỡ, ly làm lại và món tặng kèm lý do hoặc loại tặng: món tặng nằm trên bill với giá bán 0đ; ly làm đổ, bù, pha sai ghi riêng, gắn đơn gốc, không ra bill cho khách; cả hai trừ kho và tính tiền nguyên liệu | Must             | Không có khoản trừ thiếu lý do hoặc loại tặng (trừ loại quản trị đã tắt bắt buộc); ly làm lại truy được về đơn gốc | ND                | BO-002         | ok    |
| KHO-BRD-005  | Quản trị cần đối soát tồn thực với tồn tính cho khoảng thời gian bất kỳ; cuối ngày được nhắc đối soát để có báo cáo ngày; trừ nguyên liệu nhân viên tự kiểm soát                                                                          | Must             | Biết đối soát từ lúc nào đến lúc nào; chênh lệch có dòng điều chỉnh, vượt mức thì có lý do                         | ND                | BO-002         | ok    |
| KHO-BRD-006  | Quán cần được cảnh báo nguyên liệu sắp hết                                                                                                                                                                                                | Should           | Cảnh báo trước khi hết theo mức tối thiểu                                                                          | ND                | BO-002         | ok    |
| KHO-BRD-007  | Quán cần theo dõi đồ dùng lại như ly thuỷ tinh                                                                                                                                                                                            | Could            | Biết số sạch, đang chờ rửa, đã vỡ, đã nhập thêm                                                                    | ND                | BO-002         | ok    |
| KHO-BRD-008  | Quán cần theo dõi nguyên liệu không đo được theo ly (ví dụ đá mua theo bao) bằng báo cáo cuối ngày của nhân viên: còn, đã hết, đã dùng                                                                                                    | Must             | Mỗi ngày có số còn và đã dùng theo đơn vị mua; số không khớp thì thấy chênh                                        | Chủ quán (CR-008) | BO-002         | ok    |
| KH-BRD-001   | Quán cần tích điểm cho khách đồng ý cung cấp tên, số điện thoại                                                                                                                                                                           | Could            | Có ghi nhận đồng ý; xoá được khi khách yêu cầu                                                                     | ND                | BO-004         | ok    |
| KH-BRD-002   | Quản trị cần tự đặt số ly tích được để đổi thưởng                                                                                                                                                                                         | Could            | Đổi số ly không cần sửa phần mềm                                                                                   | ND (câu 6)        | BO-004         | ok    |




## 7. Quy tắc nghiệp vụ (đăng ký)


| ID          | Tên quy tắc                                                                                                                                                                                                                               | Nguồn (luật / SOP / SH)                                                                | Trace                                   | Duyệt |
| ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | --------------------------------------- | ----- |
| KHO-BR-001  | Dữ liệu kho chỉ ghi thêm, sửa bằng dòng điều chỉnh (đề xuất)                                                                                                                                                                              | Khảo sát                                                                               | KHO-BRD-005                             | ok    |
| KHO-BR-002  | Chênh lệch vượt mức cho phép phải có lý do (đề xuất)                                                                                                                                                                                      | Khảo sát                                                                               | KHO-BRD-005                             | ok    |
| DON-BR-001  | Đơn khách tự gửi chỉ được pha sau khi nhân viên xác nhận (đề xuất)                                                                                                                                                                        | Khảo sát                                                                               | DON-BRD-004                             | ok    |
| KH-BR-001   | Chỉ lưu dữ liệu khách khi khách đồng ý                                                                                                                                                                                                    | Luật 91/2025/QH15                                                                      | KH-BRD-001                              | ok    |
| DON-BR-002  | Mặc định thu tiền trước khi pha                                                                                                                                                                                                           | Chủ quán (câu 7)                                                                       | DON-BRD-002                             | ok    |
| KHO-BR-003  | Mỗi nguyên liệu, đồ dùng có đúng một đơn vị gốc                                                                                                                                                                                           | Khảo sát mục 4.1; ND (trái, kg, túi, lít, cái, ly, ống)                                | KHO-BRD-001                             | ok    |
| KHO-BR-004  | Lượng nhập quy đổi về đơn vị gốc theo hệ số quy đổi                                                                                                                                                                                       | ND; Khảo sát mục 4.1                                                                   | KHO-BRD-001                             | ok    |
| KHO-BR-005  | Trái cây nhập theo lô: số trái và tổng khối lượng cân                                                                                                                                                                                     | ND (trái to nhỏ, theo kg); Khảo sát mục 4.1; Chủ quán (câu 3)                          | KHO-BRD-001                             | ok    |
| KHO-BR-006  | Trừ kho theo công thức thực của dòng món khi món được đánh dấu xong (đề xuất)                                                                                                                                                             | ND (dùng theo đơn); YC3, YC4                                                           | KHO-BRD-002, MENU-BRD-002               | ok    |
| KHO-BR-007  | Mọi lượng dùng ngoài công thức phải có lý do                                                                                                                                                                                              | ND (dư, thêm trái, làm lại, lý do)                                                     | KHO-BRD-004                             | ok    |
| KHO-BR-008  | Lượng dùng ngoài công thức, ly tặng và ly làm lại được lập danh sách riêng cho quản trị, xem theo từng ngày và có tổng                                                                                                                    | Khảo sát mục 4.5; Chủ quán (sửa tên; câu 4, câu 18)                                    | KHO-BRD-004, CA-BRD-003                 | ok    |
| KHO-BR-009  | Mẻ bán thành phẩm trừ nguyên liệu đầu vào, cộng thể tích ra thực tế                                                                                                                                                                       | ND (trà ủ, nước pha sẵn tính ml/lít); Khảo sát mục 4.2                                 | KHO-BRD-003                             | ok    |
| KHO-BR-010  | Mẻ bán thành phẩm hết hạn không được dùng và phải ghi huỷ                                                                                                                                                                                 | Khảo sát mục 4.2; Chủ quán (câu 5)                                                     | KHO-BRD-003, KHO-BRD-004                | ok    |
| KHO-BR-011  | Chênh lệch đối soát = tồn đếm − tồn tính, ghi thành dòng điều chỉnh                                                                                                                                                                       | ND (đối soát cuối ngày, điều chỉnh)                                                    | KHO-BRD-005                             | ok    |
| KHO-BR-012  | Mặt hàng trong danh sách đếm ngày được đếm mỗi ngày, còn lại mỗi tuần (đề xuất), có thể linh động thời điểm đối soát bất kỳ không cần theo thời gian cố định, chỉ cần biết từ ngày nào đến ngày nào, quản trị có quyền cấu hình linh hoạt | Khảo sát mục 3 (RR-09); Chủ quán (sửa tên; câu 6)                                      | KHO-BRD-005                             | ok    |
| KHO-BR-013  | Tồn tính nhỏ hơn hoặc bằng mức tối thiểu thì cảnh báo sắp hết                                                                                                                                                                             | Khảo sát mục 4.10; Chủ quán (câu 5)                                                    | KHO-BRD-006                             | ok    |
| KHO-BR-014  | Ly thuỷ tinh là đồ dùng lại: không trừ theo đơn, theo dõi theo trạng thái                                                                                                                                                                 | ND (ly rửa dùng lại); DOC-03 câu 5; Khảo sát mục 4.6                                   | KHO-BRD-007                             | ok    |
| KHO-BR-015  | Mức cho phép đối soát: lượng cố định, % tồn tính hoặc % lượng đã dùng; đặt theo nhóm nguyên liệu, 1 chữ số thập phân, quản trị chỉnh                                                                                                      | Chủ quán (câu 2, câu 20); YC2; mức khởi điểm là đề xuất                                | KHO-BRD-005                             | ok    |
| KHO-BR-016  | Nguyên liệu loại "nhân viên tự kiểm soát" không trừ theo công thức, không áp mức cho phép đối soát                                                                                                                                        | YC7                                                                                    | KHO-BRD-008, KHO-BRD-002, KHO-BRD-005   | ok    |
| KHO-BR-017  | Cuối ngày nhân viên báo số còn, đã hết chưa và đã dùng của nguyên liệu tự kiểm soát, theo đơn vị mua                                                                                                                                      | YC7                                                                                    | KHO-BRD-008, KHO-BRD-005                | ok    |
| KHO-BR-018  | Kiểm tra đầu kỳ + nhập − còn với số đã dùng được báo, không khớp thì ghi chênh (đề xuất)                                                                                                                                                  | YC7; cách ghi là đề xuất                                                               | KHO-BRD-008, KHO-BRD-005                | ok    |
| MENU-BR-001 | Giá bán theo món và hình thức (tại quán / mang đi); đơn giữ giá lúc bán                                                                                                                                                                   | ND (menu tại quán và mang đi)                                                          | MENU-BRD-001                            | ok    |
| MENU-BR-002 | Món có pha chế phải có công thức định lượng mới được bán                                                                                                                                                                                  | ND (mỗi món có công thức định lượng)                                                   | MENU-BRD-002                            | ok    |
| MENU-BR-003 | Công thức lưu theo phiên bản; đơn dùng phiên bản tại lúc bán (đề xuất)                                                                                                                                                                    | Đề xuất (suy từ MENU-BRD-001)                                                          | MENU-BRD-002, MENU-BRD-003              | ok    |
| MENU-BR-004 | Giá vốn món tính theo giá nhập của lô đang dùng, hết lô cũ mới sang lô mới                                                                                                                                                                | Chủ quán (câu 7)                                                                       | MENU-BRD-003                            | ok    |
| MENU-BR-005 | Khuyến mãi: giảm %, giảm tiền hoặc tặng món; một đơn dùng được nhiều mã, không dùng cùng đổi thưởng; tổng giảm không vượt tổng đơn                                                                                                        | Chủ quán (câu 8, câu 26)                                                               | MENU-BRD-004                            | ok    |
| MENU-BR-006 | Tuỳ chọn gia giảm (đường, đá, topping…) khai báo theo món; mỗi lựa chọn đổi lượng nguyên liệu và giá cộng thêm                                                                                                                            | YC4; Chủ quán (câu 21: topping thêm thì cộng tiền); cách khai báo là đề xuất           | MENU-BRD-001, MENU-BRD-002, KHO-BRD-002 | ok    |
| MENU-BR-007 | Báo hết món, hết nguyên liệu và mở bán lại (đề xuất cách xử lý)                                                                                                                                                                           | YC6; cách xử lý là đề xuất                                                             | MENU-BRD-006, MENU-BRD-001, DON-BRD-001 | ok    |
| MENU-BR-008 | Mỗi món tối đa 4 ảnh; mỗi ảnh lưu dưới 1 MB, ảnh lớn hơn được tự thu nhỏ trước khi lưu | Chủ quán (CR-010) | MENU-BRD-007 | ok |
| DON-BR-003  | Mã đơn duy nhất, không dùng lại; đơn không xoá, chỉ huỷ kèm lý do, mã đơn tự sinh theo ngày tháng và số thứ tự tăng tiến, reset theo ngày . Có quyền cho vào lưu trữ theo khoảng thời gian để hạn chế dung lượng                          | ND; Đề xuất (không xoá); Chủ quán (sửa tên)                                            | DON-BRD-001, CA-BRD-001                 | ok    |
| DON-BR-005  | Lỗi tạm thời phải được đóng kèm cách xử lý trước khi chốt ca                                                                                                                                                                              | ND (quên ly của khách ghi lỗi tạm thời); Chủ quán (câu 13)                             | DON-BRD-002, TT-BRD-004                 | ok    |
| DON-BR-006  | Món tặng nằm trên bill của khách: ghi giá gốc, giá bán 0đ, bắt buộc chọn loại tặng, vẫn tính lượng dùng và tiền nguyên liệu                                                                                                               | YC5; Chủ quán (câu 23, câu 24; thêm "chọn loại tặng" vào tên quy tắc ly 0đ cũ, đã huỷ) | KHO-BRD-004, DON-BRD-001, MENU-BRD-004  | ok    |
| DON-BR-007  | Ly làm lại (làm đổ, bù, pha sai) ghi riêng để kiểm soát, gắn đơn gốc, không ra bill cho khách                                                                                                                                             | ND (khách làm đổ thì làm ly 0đ); Chủ quán (câu 23)                                     | KHO-BRD-004, DON-BRD-001                | ok    |
| DON-BR-008  | Hết hoặc thiếu nguyên liệu: vẫn bán nếu khách đồng ý thay hoặc bỏ nguyên liệu; ghi trên dòng món                                                                                                                                          | YC3; Chủ quán (câu 21, câu 22); cách ghi là đề xuất                                    | DON-BRD-001, KHO-BRD-002                | ok    |
| TT-BR-001   | Tiền mặt: tiền nhận lớn hơn hoặc bằng số phải trả; tiền thối = nhận − phải trả. Nhập liệu phải ra tiền cần thối                                                                                                                           | ND (tiền mặt có tiền thối); Chủ quán (sửa tên; câu 10)                                 | TT-BRD-001                              | ok    |
| TT-BR-002   | Chuyển khoản ghi số tiền, giờ, mã đơn và chỉ tính là đã nhận khi người thu xác nhận                                                                                                                                                       | ND (lưu giờ, số tiền, đơn); Chủ quán (câu 11)                                          | TT-BRD-002                              | ok    |
| TT-BR-003   | Đơn chỉ thành "đã trả" khi tổng các khoản thu bằng số phải trả                                                                                                                                                                            | Đề xuất; Chủ quán (câu 10)                                                             | TT-BRD-001, TT-BRD-002                  | ok    |
| TT-BR-004   | Chốt ca: lệch quỹ = tiền đếm − (đầu ca + thu tiền mặt − chi tiền mặt); lệch khác 0 phải có lý do                                                                                                                                          | Khảo sát mục 4.8; Chủ quán (câu 12)                                                    | TT-BRD-004                              | ok    |
| TT-BR-005 | Quản trị cấu hình ngưỡng nhân viên được tự chi, mặc định 10.000.000đ, tính theo từng khoản; khoản lớn hơn ngưỡng phải được người có quyền duyệt | Chủ quán (CR-012) | TT-BRD-004 | ok |
| CA-BR-001   | Mọi thao tác ghi người chịu trách nhiệm và thời điểm do hệ thống tự lấy                                                                                                                                                                   | ND (luôn ghi giờ)                                                                      | CA-BRD-001                              | ok    |
| CA-BR-002   | Chung máy: chọn một người hoặc cả nhóm đang trong ca chịu trách nhiệm                                                                                                                                                                     | ND (chịu trách nhiệm cùng hoặc chọn người); Chủ quán (câu 14)                          | CA-BRD-002                              | ok    |
| CA-BR-003   | Việc của quản trị; nhân viên chỉ làm được khi được cấp quyền                                                                                                                                                                              | ND; DOC-03 CA-BRD-003                                                                  | CA-BRD-003                              | ok    |
| CA-BR-004   | Đơn, khoản thu chi chỉ ghi vào ca đang mở; ca đã chốt không ghi thêm (đề xuất)                                                                                                                                                            | Đề xuất                                                                                | TT-BRD-004, CA-BRD-001                  | ok    |
| CA-BR-005   | Lý do chọn từ danh sách theo loại thao tác; quản trị cấu hình danh sách và bật/tắt bắt buộc lý do                                                                                                                                         | YC1; danh sách khởi đầu và loại khoá là đề xuất                                        | CA-BRD-003, KHO-BRD-004                 | ok    |
| CA-BR-006   | Quản trị cấp và thu hồi từng quyền cho từng nhân viên                                                                                                                                                                                     | YC6; cách cấp là đề xuất                                                               | CA-BRD-005, CA-BRD-003, CA-BRD-001      | ok    |
| CA-BR-007   | Các việc không cấp cho nhân viên (đề xuất)                                                                                                                                                                                                | Đề xuất (theo YC6)                                                                     | CA-BRD-003                              | ok    |
| CA-BR-008 | Tên tài khoản gồm chữ không dấu và số, không khoảng trắng, tự viết hoa, 4 đến 20 ký tự (gồm mốc); mật khẩu 6 đến 50 ký tự (gồm mốc); sai mật khẩu 5 lần liên tiếp thì khoá đăng nhập 15 phút, quản trị mở sớm được; quản trị tạo tài khoản | Chủ quán (CR-011) | CA-BRD-001 | ok |
| CA-BR-009 | Người dùng tự đổi được mật khẩu của mình; không bắt đổi ở lần đăng nhập đầu | Chủ quán (CR-012) | CA-BRD-001 | ok |
| KH-BR-002   | Mỗi ly có tính tiền cộng 1 điểm cho khách gắn với đơn đã trả hoặc mỗi đơn, quản trị viên được cấu hình phần này                                                                                                                           | Chủ quán (DOC-03 câu 6; sửa tên; câu 16, câu 27)                                       | KH-BRD-001, KH-BRD-002                  | ok    |
| KH-BR-003   | Đủ số điểm do quản trị đặt thì được đổi thưởng, đổi xong trừ đúng số điểm đó                                                                                                                                                              | Chủ quán (DOC-03 câu 6; câu 16, câu 27)                                                | KH-BRD-002                              | ok    |
| KH-BR-004   | Khách yêu cầu xoá thì xoá tên, số điện thoại; đơn cũ giữ lại không gắn khách                                                                                                                                                              | Luật 91/2025/QH15; DOC-03 KH-BRD-001                                                   | KH-BRD-001                              | ok    |




## 8. Ràng buộc


| ID    | Ràng buộc                                                                          | Loại (pháp lý / ngân sách / thời gian / công nghệ) | Nguồn                  | Duyệt |
| ----- | ---------------------------------------------------------------------------------- | -------------------------------------------------- | ---------------------- | ----- |
| C-001 | Vốn quán đang vượt trần 100 triệu; ưu tiên thiết bị sẵn có                         | ngân sách                                          | Dự án quán             | ok    |
| C-002 | Bán được khi mất internet                                                          | công nghệ                                          | plan-v5 sheet 07       | ok    |
| C-003 | Một người vừa pha vừa phục vụ; thao tác phải nhanh                                 | thời gian                                          | plan-v5 RR-09          | ok    |
| C-004 | Dữ liệu khách theo luật bảo vệ dữ liệu cá nhân                                     | pháp lý                                            | Khảo sát               | ok    |
| C-005 | Tự làm toàn bộ, không thuê phần mềm bán hàng                                       | công nghệ                                          | Người dùng, 2026-12-03 | ok    |
| C-006 | Một mình chủ quán lập trình và bảo trì                                             | thời gian                                          | Chủ quán (câu 3)       | ok    |
| C-007 | Máy quầy là laptop, máy cảm ứng hoặc máy tính bảng; chọn ở bước kiến trúc (DEV-01) | công nghệ                                          | Chủ quán (câu 4)       | ok    |
| C-008 | Giao diện dùng được trên mọi cỡ màn hình (khoảng thử đề xuất: rộng 320 px đến 1920 px) | công nghệ | Chủ quán (CR-009) | ok |




## 9. Giả định


| ID    | Giả định                        | Cách kiểm chứng         | Người xác nhận (SH) | Duyệt |
| ----- | ------------------------------- | ----------------------- | ------------------- | ----- |
| A-001 | 12 bàn, khoảng 30 bill mỗi ngày | Số liệu sau khai trương | Chủ quán            | ok    |
| A-002 | Menu đầu khoảng 15–18 món       | plan-v5 sheet 06, 15    | Chủ quán            | ok    |




## 10. Phụ thuộc ▸ full

> Nợ tài liệu: chế độ mvp.



## 11. Thuật ngữ dự án


| Thuật ngữ      | Nghĩa trong dự án này                   |
| -------------- | --------------------------------------- |
| Bán thành phẩm | Trà ủ, cold brew, syrup làm sẵn theo mẻ |
| Đối soát       | So số đếm thực với số phần mềm tính     |
| Đồ dùng lại    | Ly thuỷ tinh, thìa: rửa rồi dùng tiếp   |




## 12. Câu hỏi mở


| #   | Câu hỏi                                                                   | Loại (phạm vi / yêu cầu / khác) | Liên quan tới | Hỏi ai (SH) | Hạn        | Trả lời                                                                                                              | Duyệt |
| --- | ------------------------------------------------------------------------- | ------------------------------- | ------------- | ----------- | ---------- | -------------------------------------------------------------------------------------------------------------------- | ----- |
| 1   | Tự làm toàn bộ, thuê phần mềm có sẵn, hay thuê lúc mở quán và tự làm dần? | phạm vi                         | 3.1           | Chủ quán    | 2027-01-10 | Tự làm toàn bộ (người dùng chốt trong chat 2026-12-03)                                                               | ok    |
| 2   | Có đồng ý chia 3 đợt như 3.1, gọi món QR để đợt 3?                        | phạm vi                         | DON-BRD-004   | Chủ quán    | 2027-01-10 | có                                                                                                                   | ok    |
| 3   | Ai lập trình và bảo trì?                                                  | khác                            | C-001         | Chủ quán    | 2027-01-10 | hoàn toàn 1 người là chủ quán                                                                                        | ok    |
| 4   | Máy ở quầy là gì (điện thoại, máy tính bảng, laptop)? Có mấy máy?         | yêu cầu                         | C-002         | Chủ quán    | 2027-01-10 | có thể là laptop hoặc máy cảm ứng, có thể đề xuất hoặc máy tính bảng                                                 | ok    |
| 5   | "Lấp đầy lại" đồ dùng lại nghĩa là quay vòng rửa ly, hay mua bù số vỡ?    | yêu cầu                         | KHO-BRD-007   | Chủ quán    | 2027-01-10 | rửa ly hoặc nhập thêm, những món đồ khác nhập thêm nữa ,...                                                          | ok    |
| 6   | Quy tắc tích điểm và đổi thưởng?                                          | yêu cầu                         | KH-BRD-001    | Chủ quán    | 2027-06-30 | hiện tại tích theo số lượng ly để đổi , số lượng sẽ được tính toán sau, có thể cấu hình bên phía quản trị, linh động | ok    |
| 7   | Khách trả tiền trước hay sau khi uống?                                    | yêu cầu                         | DON-BRD-002   | Chủ quán    | 2027-01-10 | ưu tiên trước khi uống                                                                                               | ok    |




## 13. Phê duyệt ▸ full

> Nợ tài liệu: chế độ mvp. Người dùng duyệt bằng cột Duyệt của BA-02.

