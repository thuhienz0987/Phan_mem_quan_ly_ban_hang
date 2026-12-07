# Quy trình làm việc theo loại việc — tổng quan

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-12-01 | Review | C-15 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md`, `ghi-chu/chung/quyet-dinh-cai-tien-minipower-2-3.md` |

Mẫu bằng chứng: `mau/bang-chung.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Thư mục này để làm gì
- Mỗi loại việc có **một quy trình cố định**: làm bước nào, ai làm (mô hình nào), mỗi bước phải để lại **bằng chứng** gì.
- Mục đích: người dùng mở thư mục bằng chứng là biết việc đã được làm đến đâu, đã kiểm gì, kết quả ra sao,
  **không phải tin lời Claude**.
- Quy trình không thay thế nguyên tắc từng tài liệu (`quy-tac/BA/`, `quy-tac/DEV/`); quy trình nói **thứ tự làm và cách chứng minh**.

## 2. Chọn quy trình nào
| Loại việc | Dùng file | Ví dụ |
|---|---|---|
| Viết mới hoặc sửa một tài liệu dự án (DOC-xx) | `viet-tai-lieu.md` | Viết DOC-06 cho module BILL; sửa DOC-07 theo CR-003 |
| Làm một tính năng từ FR / AC | `lap-trinh.md` | Làm `BILL-FR-021` "Lập hoá đơn" |
| Sửa một lỗi (phần mềm chạy khác với tài liệu đã chốt) | `sua-loi.md` | Hoá đơn tính sai thuế khi có giảm giá |

Không rõ thuộc loại nào:
- Phần mềm chạy **đúng tài liệu** nhưng người dùng muốn khác → **không phải lỗi**, là thay đổi: mở CR (DOC-18), rồi đi `lap-trinh.md`.
- Tài liệu **sai** (viết nhầm so với ý khách hàng) → CR, rồi `viet-tai-lieu.md`.
- Việc nhỏ không thuộc ba loại (sửa script khung, dọn bộ nhớ…) → làm theo `CLAUDE.md`, không bắt buộc thư mục bằng chứng,
  nhưng vẫn ghi kết quả kiểm vào Ghi chú của việc.

## 3. Nguyên tắc chung cho mọi quy trình
1. **Mỗi việc có một dòng trong bảng việc** (`dang-lam.md` của nhánh) trước khi bắt đầu. Không làm việc "ngoài bảng".
2. **Đọc đầu vào theo ID trước**: `node thong-ke/truy-vet.js xem ID` (ví dụ `xem BILL-FR-021`). Chỉ mở cả tài liệu khi phần đó không đủ.
3. **Lập kế hoạch bằng `node thong-ke/ke-hoach.js`**. Trình đợt việc cho người dùng; người dùng duyệt đợt thì mới giao.
4. **Mỗi việc một subagent, đúng mô hình** (Haiku: tra cứu, việc đơn giản · Opus: phân tích sâu · Sonnet: lập trình).
   Các việc cùng sửa một file thì chạy lần lượt hoặc gộp cho một subagent (`ke-hoach.js` có cảnh báo).
5. **Đầu vào phải đã `xong` và `ok`** (cột "Cần trước"). Thiếu thì dừng, báo người dùng, không đoán.
6. **Claude không tự commit / push git** trừ khi người dùng yêu cầu.

## 4. Quy ước bằng chứng
- **Thư mục**: `bang-chung/ID-việc/` ở gốc dự án, ví dụ `bang-chung/DEV-07/`, `bang-chung/BA-12/`.
- **Bên trong**:
  - `README.md` điền từ mẫu `mau/bang-chung.md`: bảng các bước, mỗi bước trỏ tới file bằng chứng và ghi đạt / không đạt.
  - **File gốc** (không chép tay, không tóm tắt lại): kết quả lệnh, báo cáo test, ảnh chụp màn hình, tóm tắt thay đổi (diff).
  - Đặt tên theo số bước để dễ dò: `01-xem-id.txt`, `04-test-lan-1.txt`, `05-build.txt`, `06-anh-man-hinh.png`.
- **Lấy kết quả lệnh nguyên văn**: chuyển thẳng đầu ra vào file, ví dụ `node thong-ke/truy-vet.js > bang-chung/BA-12/05-truy-vet.txt`.
- **Ghi chú của việc** trong bảng việc trỏ tới thư mục: `bằng chứng: bang-chung/DEV-07/`.
- **Không đưa vào bằng chứng**: mật khẩu, khoá API, token, chuỗi kết nối cơ sở dữ liệu, dữ liệu cá nhân thật
  (tên, số điện thoại, CCCD, email khách hàng). Cần ví dụ thì dùng dữ liệu giả; ảnh chụp có dữ liệu thật thì che trước khi lưu.
- **Bước nào không có bằng chứng thì bước đó chưa xong.** Claude không bao giờ đánh `xong` khi còn bước bắt buộc chưa có bằng chứng.
  Bước được bỏ qua phải ghi lý do trong README bằng chứng (ví dụ "không có giao diện nên không chụp màn hình").
- Bằng chứng là **kết quả thật của lần chạy cuối**. Sửa code / tài liệu sau khi đã chạy kiểm thì phải chạy lại và thay file.

## 5. Khi nào dừng chờ người dùng
| Chỗ dừng | Vì sao |
|---|---|
| Giữa các đợt việc (`ke-hoach.js`) | Đợt sau dựa trên kết quả đợt trước; người dùng phải `ok` đợt trước |
| Ba cổng: Tiền đề, Prototype, QC | Luôn dừng, không ngoại lệ (C-06) |
| Các chỗ ghi "Dừng chờ duyệt: có" trong bảng bước của từng quy trình | Quyết định ngoài phạm vi việc đã giao (đổi thiết kế, thêm thư viện, đổi cấu trúc dữ liệu, lỗi nghiêm trọng…) |

- **Bên trong một việc**, subagent được tự làm liền các bước, miễn mỗi bước có bằng chứng.
- Đây là chỗ **cố ý khác minipower 2.3** (cho agent tự chạy hết): ở khung này mọi kết quả vẫn phải được người dùng duyệt
  (`ghi-chu/chung/quyet-dinh-cai-tien-minipower-2-3.md`).

## 6. Kết thúc một việc (chung cho mọi quy trình)
1. README bằng chứng đủ mọi bước bắt buộc, mục "Đủ bằng chứng chưa" đã tích hết.
2. `node thong-ke/thong-ke.js` chạy không lỗi; cảnh báo nào còn lại thì ghi lý do.
3. Cập nhật bộ nhớ: Ghi chú của việc (kèm đường dẫn bằng chứng), `nhat-ky.md` một dòng, `tom-tat.md` nhánh nếu đổi trạng thái.
4. Đánh `xong` bằng `node thong-ke/sua-viec.js ID ai=xong them_ghi_chu="bằng chứng: bang-chung/ID/"`.
5. Báo người dùng: đã làm gì, đường dẫn bằng chứng, việc gì cần họ duyệt. Cột Duyệt để trống chờ người dùng.

## 7. Phân công mô hình (chung)
- Haiku: đọc đầu vào theo ID, gom danh sách, quét lỗi đơn giản (từ cấm, thiếu dòng), chạy lệnh và lưu kết quả.
- Opus: phân tích, viết nội dung tài liệu, tìm nguyên nhân gốc lỗi khó, tự review so với AC / NFR.
- Sonnet: viết code, viết test, viết script.
- Mỗi quy trình có mục "Phân công mô hình" riêng chi tiết hơn.
