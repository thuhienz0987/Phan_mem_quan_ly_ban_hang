# Quy trình: sửa lỗi

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-12-01 | Review | C-15 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Nguyên tắc chung và quy ước bằng chứng: `quy-tac/quy-trinh/README.md`. Mẫu bằng chứng: `mau/bang-chung.md`.

## 1. Quy trình này để làm gì
- Sửa một lỗi sao cho: **tái hiện được**, có **test bắt được lỗi**, biết **nguyên nhân gốc**, sửa xong **không làm hỏng chỗ khác**.
- Phân biệt rõ: lỗi ở **code** (sửa code) hay lỗi ở **tài liệu** (đi CR, không sửa lặng lẽ tài liệu đã chốt).

## 2. Khi nào dùng, khi nào không
| Dùng | Không dùng |
|---|---|
| Phần mềm chạy khác với FR / AC / BR đã baseline | Người dùng muốn hành vi mới khác tài liệu → CR rồi `lap-trinh.md` |
| Test tự động đang đạt bỗng hỏng | Lỗi chính tả, câu chữ trong tài liệu chưa baseline → sửa theo `viet-tai-lieu.md` |
| Lỗi do người dùng / người kiểm thử báo | Sự cố đang chạy thật cần xử lý gấp → báo người dùng ngay, làm theo hướng dẫn của họ, sau đó mới ghi lại theo quy trình này |

## 3. Ghi nhận lỗi
- Mỗi lỗi là **một dòng việc** trong `dang-lam.md` của nhánh DEV (hoặc TEST nếu lỗi ở bộ test), cột Việc bắt đầu bằng `Lỗi:`.
  Ví dụ: `| DEV-15 | Lỗi: hoá đơn tính sai thuế khi có giảm giá (BILL-FR-021) | đang làm | | | Opus+Sonnet; mức: Cao |`.
- Ghi trong Ghi chú: **mức độ**, ID bị ảnh hưởng (FR / AC / BR / TC), nguồn báo (ai, khi nào), đường dẫn bằng chứng.
- Nhóm dùng công cụ theo dõi lỗi riêng (Jira, Lark…) thì vẫn có dòng việc, Ghi chú dẫn mã lỗi bên đó.

### Mức độ nghiêm trọng
| Mức | Nghĩa | Ví dụ | Dừng hỏi người dùng? |
|---|---|---|---|
| Nghiêm trọng | Mất / hỏng dữ liệu, lỗ hổng bảo mật, lộ dữ liệu cá nhân, không dùng được chức năng chính | Xoá nhầm hoá đơn; người khác xem được hoá đơn | **Có, ngay khi phát hiện**, trước khi sửa |
| Cao | Chức năng Must chạy sai, không có cách đi vòng | Tính sai tiền | Có, khi trình nguyên nhân và cách sửa (bước 4) |
| Trung bình | Chạy sai nhưng có cách đi vòng, hoặc chức năng Should / Could | Lọc danh sách sai khi chọn 2 điều kiện | Không, trừ các trường hợp ở mục 6 |
| Thấp | Hiển thị, câu chữ, không ảnh hưởng kết quả | Lệch chữ trên nút | Không |

## 4. Các bước
| Bước | Làm gì | Ai / mô hình | Đầu ra | Bằng chứng bắt buộc | Dừng chờ duyệt? |
|---|---|---|---|---|---|
| 1 | Ghi nhận lỗi (mục 3); `xem` các FR / AC / BR liên quan để biết **hành vi đúng** là gì | Haiku | Dòng việc, ID liên quan | `01-xem-id.txt` | **có** nếu mức Nghiêm trọng |
| 2 | Tái hiện: các bước làm, dữ liệu giả dùng, kết quả thực tế so với mong đợi (trích AC), log lỗi | Sonnet | Lỗi tái hiện được | `02-tai-hien.md` + `02-log.txt` / ảnh chụp | không (không tái hiện được thì dừng, hỏi thêm thông tin) |
| 3 | Viết test **đang hỏng** đúng vì lỗi này (tên test chứa ID AC hoặc ID việc lỗi) | Sonnet | Test đỏ | `03-test-do.txt` | không |
| 4 | Tìm nguyên nhân gốc: vì sao sai, từ khi nào, còn chỗ nào cùng kiểu lỗi; đề xuất cách sửa | Opus (lỗi khó, nhiều module) / Sonnet (lỗi đơn giản) | Phân tích ngắn | README: mục "Nguyên nhân gốc" 3–5 dòng | **có** nếu mức Cao trở lên hoặc rơi vào mục 6 |
| 5 | Xác định lỗi ở đâu: code sai so với tài liệu, hay **tài liệu sai** | Opus | Kết luận | README: một dòng kết luận | **có** nếu tài liệu sai (đi CR, mục 5) |
| 6 | Sửa code, giữ thay đổi nhỏ nhất đủ sửa lỗi | Sonnet | Code | `06-diff.txt` (`git diff --stat`) | không |
| 7 | Chạy lại test bước 3 (phải đạt) + hồi quy: `truy-vet.js anh-huong` trên FR / BR bị ảnh hưởng để tìm AC, TC liên quan, chạy các test đó và toàn bộ test | Sonnet (Haiku chạy `anh-huong`) | Tất cả đạt | `07-anh-huong.txt`, `07-test.txt`, `07-build.txt` | không |
| 8 | Bổ sung TC vào DOC-16 nếu lỗi lọt qua vì thiếu ca kiểm thử; chạy `truy-vet.js` | Haiku | 0 lỗi truy vết | `08-truy-vet.txt` | không |
| 9 | Cập nhật bộ nhớ, đánh `xong` (README quy trình mục 6) | Haiku | Bảng việc cập nhật | Ghi chú việc trỏ `bang-chung/ID/` | **có**: chờ người dùng `ok` |

## 5. Khi tài liệu sai
- Hành vi "đúng tài liệu" nhưng tài liệu viết sai ý khách hàng → **không** sửa thẳng tài liệu đã baseline, **không** sửa code
  theo ý mình cho khác tài liệu.
- Làm: dừng, báo người dùng, mở CR trong DOC-18 (`Proposed`) kèm `anh-huong`. CR `Approved` thì sửa tài liệu theo
  `viet-tai-lieu.md` mục 5, rồi sửa code theo quy trình này hoặc `lap-trinh.md`.
- Tài liệu chưa baseline thì sửa theo `viet-tai-lieu.md`, ghi vào Ghi chú việc lỗi.

## 6. Luôn dừng hỏi người dùng
- Lỗi có thể đã làm **mất hoặc sai dữ liệu thật** (cần sửa dữ liệu, khôi phục bản sao lưu).
- Lỗi **bảo mật** hoặc **lộ dữ liệu cá nhân**. Không ghi chi tiết cách khai thác vào bằng chứng dùng chung; chỉ ghi đủ để sửa.
- Cách sửa **đổi hành vi đã baseline** mà người dùng cuối nhìn thấy (kể cả khi hành vi cũ "có vẻ sai").
- Cách sửa cần đổi cấu trúc dữ liệu, đổi API, thêm thư viện (như `lap-trinh.md` mục 6).
- Không tái hiện được sau khi đã thử các bước được báo.

## 7. Quy tắc
1. **Không sửa khi chưa có test đỏ** (trừ lỗi không thể tự động hoá; ghi lý do và bằng chứng kiểm tay trước / sau).
2. **Không xoá, không tắt test đang hỏng** để cho qua. Test sai thì sửa test và ghi lý do.
3. Sửa đúng nguyên nhân gốc, không chỉ che triệu chứng (ví dụ bắt lỗi rồi bỏ qua).
4. Chỗ khác cùng kiểu lỗi: ghi thành việc lỗi mới, không gộp lặng lẽ vào việc này.
5. Log và ảnh chụp trong bằng chứng không chứa mật khẩu, token, dữ liệu cá nhân thật.

## 8. Checklist ngắn trước khi đánh `xong`
- [ ] Có dòng việc `Lỗi:` với mức độ và ID liên quan
- [ ] Tái hiện có bằng chứng (bước, thực tế, mong đợi, log)
- [ ] Test đỏ trước khi sửa, đạt sau khi sửa
- [ ] Nguyên nhân gốc ghi ngắn trong README bằng chứng
- [ ] Hồi quy: đã chạy test của AC / TC do `anh-huong` chỉ ra và toàn bộ test
- [ ] Tài liệu sai thì đã có CR, không sửa lặng lẽ
- [ ] Các trường hợp ở mục 6 đã được người dùng trả lời

## 9. Phân công mô hình
- Haiku: ghi nhận lỗi, `xem`, `anh-huong`, cập nhật DOC-16 và bộ nhớ.
- Sonnet: tái hiện, viết test đỏ, sửa code, chạy hồi quy; tìm nguyên nhân với lỗi đơn giản.
- Opus: tìm nguyên nhân gốc lỗi khó (nhiều module, chạy lúc được lúc không, dữ liệu, bảo mật); kết luận code sai hay tài liệu sai.
