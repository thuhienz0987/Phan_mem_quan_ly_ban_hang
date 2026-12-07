# Nguyên tắc DOC-12 — Đặc tả API (API Specification)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-12-01 | Review | DEV-05 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-12-api.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- Mô tả **các "cửa giao tiếp" (API) mà hệ thống mở ra**: có những đường dẫn nào, ai được gọi, gửi gì, nhận gì,
  lỗi thế nào, giới hạn ra sao. Người dùng của tài liệu là: giao diện web / ứng dụng di động, đối tác tích hợp,
  người kiểm thử.
- **Nguồn sự thật về cấu trúc dữ liệu là file `openapi.yaml`** trong kho code. DOC-12 ghi **quy ước chung, danh mục,
  phân quyền, lỗi và truy vết**, không chép lại toàn bộ cấu trúc để tránh hai nơi lệch nhau.

## 2. Khi nào làm, khi nào không
| Chế độ | DOC-12 |
|---|---|
| mvp | Không bắt buộc theo bộ tối thiểu. **Bắt buộc bản lõi khi API được bên ngoài dùng** (đối tác, ứng dụng di động, nhóm khác). API chỉ dùng nội bộ thì chỉ cần `openapi.yaml` + mục 3 (quy ước). |
| standard | Bắt buộc, đủ mục lõi + `▸ full`. |
| maintain | Cập nhật khi CR thêm / đổi API; thay đổi phá vỡ tương thích phải theo mục 6 quy tắc 7. |

- Làm **sau khi DOC-10 (Tích hợp) và DOC-11 (Dữ liệu) được `ok`**.

## 3. Đầu vào và đầu ra
- **Đầu vào:** DOC-06 (FR), DOC-11 (tên trường, kiểu dữ liệu), DOC-10 (`INT` chiều Vào: đối tác gọi mình), DOC-04 (`BR` loại
  Kiểm tra → mã lỗi; loại Phân quyền → ai được gọi), DOC-13 (NFR: thời gian phản hồi, giới hạn số lần gọi, bảo mật),
  DOC-08 (cổng API, thành phần xử lý), DOC-05 (`ACT` → vai trò gọi API).
- **Đầu ra cho:**
  - Đội lập trình: làm theo quy ước, sinh code từ `openapi.yaml`.
  - DOC-16: kiểm thử API, kiểm thử hợp đồng.
  - Đối tác: tài liệu tích hợp.
  - DOC-17: cấu hình cổng API, giới hạn số lần gọi.

## 4. Các mục
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 1 | Tổng quan | lõi | Địa chỉ gốc, phiên bản, nơi để `openapi.yaml`, ai dùng API |
| 2 | Xác thực & phân quyền | lõi | Cách đăng nhập / cấp token; ma trận đường dẫn × vai trò |
| 3 | Quy ước chung | lõi | Đặt tên, phân trang, sắp xếp, lọc, ngày giờ, tiền, định dạng lỗi, mã trạng thái HTTP |
| 4 | Danh mục đường dẫn (endpoint) | lõi | Mỗi endpoint một dòng, trace tới FR / INT |
| 5 | Chi tiết endpoint | lõi cho endpoint phục vụ FR mức Must **khi chưa có `openapi.yaml`**; có rồi thì dẫn link | Yêu cầu, phản hồi, lỗi |
| 6 | Mã lỗi nghiệp vụ | lõi | Mỗi `BR` loại Kiểm tra / Phân quyền → mã lỗi |
| 7 | Giới hạn & cam kết | ▸ full | Giới hạn số lần gọi, thời gian phản hồi (dẫn NFR), kích thước tối đa |
| 8 | Phiên bản & thay đổi | ▸ full | Lịch sử phiên bản API, endpoint sắp ngừng |
| 9 | Câu hỏi mở | lõi | Mọi `TBD` phải có câu hỏi ở đây |

So với nguồn minipower:
- `openapi.yaml` là nguồn sự thật, DOC-12 không chép lại toàn bộ cấu trúc.
- Thêm ma trận phân quyền, bảng mã lỗi nối với `BR`, và quy tắc thay đổi phá vỡ tương thích.
- Thêm "Câu hỏi mở".

## 5. Tên và ID
- DOC-12 **không thêm loại ID mới**. Endpoint gọi bằng `PHƯƠNG THỨC /đường-dẫn`, ví dụ `POST /api/v1/invoices`.
  Bảng endpoint có cột đầu "Endpoint" và cột Trace dẫn `FR`, `INT`, `BR`, `ACT` để script kiểm.
- Mã lỗi nghiệp vụ viết `CHU_HOA_GACH_DUOI`, ví dụ `INVOICE_AMOUNT_NEGATIVE`, mỗi mã dẫn về một `BR`.

## 6. Quy ước mặc định và quy tắc viết
Quy ước dưới đây là mặc định; đổi thì ghi ADR và ghi lại ở mục 3.

1. **Đường dẫn**: danh từ số nhiều, chữ thường nối gạch ngang (`/invoice-lines`), có phiên bản (`/api/v1/...`).
   Không đưa dữ liệu cá nhân (số điện thoại, email) vào đường dẫn hoặc tham số truy vấn, vì sẽ lộ trong log.
2. **Phương thức**: GET đọc, POST tạo, PUT thay toàn bộ, PATCH sửa một phần, DELETE xoá. GET không được làm thay đổi dữ liệu.
3. **Tên trường khớp DOC-11** (cùng nghĩa, cùng kiểu). Ngày giờ theo ISO 8601 có múi giờ. Tiền gửi dạng chuỗi số
   thập phân kèm mã tiền tệ (`"amount": "12000.00", "currency": "VND"`), không dùng số thực.
4. **Phân trang**: `?page=&size=` (mặc định 20, tối đa 100), phản hồi có tổng số bản ghi. Sắp xếp `?sort=truong:desc`.
5. **Lỗi theo một định dạng duy nhất**: `{"error": {"code", "message", "details": [], "trace_id"}}`.
   `code` là mã máy đọc (mục 6 của mẫu), `message` là câu cho người đọc. Không trả chi tiết lỗi kỹ thuật (câu lệnh SQL,
   ngăn xếp lỗi) ra ngoài.
6. **Mã trạng thái HTTP** dùng đúng nghĩa: 200, 201, 204 thành công; 400 dữ liệu sai; 401 chưa đăng nhập; 403 không có quyền;
   404 không thấy; 409 xung đột trạng thái; 422 vi phạm quy tắc nghiệp vụ; 429 gọi quá giới hạn; 500 lỗi hệ thống.
7. **Thay đổi phá vỡ tương thích** (bỏ trường, đổi kiểu, đổi nghĩa, thêm trường bắt buộc) thì tăng phiên bản đường dẫn
   (v1 → v2). Giữ phiên bản cũ ít nhất [thời gian thống nhất với người dùng API] và báo trước. Thêm trường không bắt buộc thì không cần.
8. **Mỗi endpoint trace tới ít nhất một FR hoặc một `INT` chiều Vào.** Endpoint không phục vụ gì là thừa.
9. **Mỗi endpoint ghi rõ vai trò được gọi** (`ACT`), dẫn `BR` loại Phân quyền nếu có.
10. **Mỗi `BR` loại Kiểm tra / Phân quyền được API kiểm tra phải có mã lỗi** ở mục 6 của mẫu.
11. **Tạo giao dịch quan trọng** (tiền, hoá đơn) phải hỗ trợ khoá chống trùng (`Idempotency-Key`) để bên gọi thử lại an toàn.
12. **Ví dụ yêu cầu / phản hồi dùng dữ liệu giả.**

## 7. Checklist duyệt
Claude tự kiểm trước khi đánh `xong`. Người dùng dùng lại danh sách này khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | Bảng đầu đủ; "Dựa trên" đúng phiên bản DOC-06, DOC-10, DOC-11 | lõi |
| 2 | Mục 1 ghi nơi để `openapi.yaml`; nội dung DOC-12 không mâu thuẫn với file đó | lõi |
| 3 | Mục 3 có đủ quy ước: đặt tên, phân trang, ngày giờ, tiền, định dạng lỗi, mã HTTP | lõi |
| 4 | Mỗi endpoint trace tới FR hoặc `INT` chiều Vào, và ghi vai trò được gọi | lõi |
| 5 | Không có dữ liệu cá nhân trong đường dẫn / tham số truy vấn | lõi |
| 6 | Tên trường, kiểu khớp DOC-11; tiền không dùng số thực | lõi |
| 7 | Mỗi `BR` Kiểm tra / Phân quyền được API kiểm tra có mã lỗi và mã HTTP | lõi |
| 8 | Endpoint tạo giao dịch quan trọng có khoá chống trùng | lõi |
| 9 | Mọi `TBD` có câu hỏi ở mục 9 | lõi |
| 10 | Giới hạn số lần gọi và thời gian phản hồi dẫn đúng NFR | full |
| 11 | Có lịch sử phiên bản API và danh sách endpoint sắp ngừng | full |
| 12 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 8. Cổng sau tài liệu này
- DOC-12 không mở việc DEV mới. **DEV-06 / DOC-17 (Triển khai)** mở khi DOC-08 và **TEST-01 (DOC-16)** đều đã `ok`.
- Sau baseline: thay đổi phá vỡ tương thích phải qua CR và theo quy tắc 7.

## 9. Phân công mô hình
- Haiku: đối chiếu tên trường DOC-12 / DOC-11 / `openapi.yaml`, liệt kê `BR` cần mã lỗi.
- Opus: thiết kế đường dẫn, phân quyền, mã lỗi, chính sách phiên bản.
- Sonnet: viết và kiểm tra `openapi.yaml`, sinh code / kiểm thử hợp đồng.
