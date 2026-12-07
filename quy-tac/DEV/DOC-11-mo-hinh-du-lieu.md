# Nguyên tắc DOC-11 — Mô hình dữ liệu (Data Model)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-12-01 | Review | DEV-04 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-11-mo-hinh-du-lieu.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- Mô tả **hệ thống lưu những thông tin gì, chúng liên quan với nhau ra sao, mỗi trường có ý nghĩa và ràng buộc gì**,
  dữ liệu nào nhạy cảm, giữ bao lâu, và chuyển từ hệ thống cũ sang thế nào.
- Là cầu nối giữa yêu cầu (FR, `BR`) và cơ sở dữ liệu thật: mỗi ràng buộc dữ liệu phải lần ra được quy tắc nghiệp vụ sinh ra nó.

## 2. Khi nào làm, khi nào không
| Chế độ | DOC-11 |
|---|---|
| mvp | Không bắt buộc theo bộ tối thiểu. **Nên có bản lõi** (quy ước, sơ đồ thực thể, bảng thực thể chính, phân loại dữ liệu nhạy cảm) khi hệ thống có cơ sở dữ liệu riêng. |
| standard | Bắt buộc, đủ mục lõi + `▸ full`. |
| maintain | Cập nhật khi CR làm đổi cấu trúc dữ liệu; kèm kế hoạch di chuyển dữ liệu. |

- Làm **sau khi DOC-06 (SRS) và DOC-10 (Tích hợp) được `ok`**, trước DOC-12 (API).
- Có dữ liệu từ hệ thống cũ thì mục "Di chuyển dữ liệu" thành lõi.

## 3. Đầu vào và đầu ra
- **Đầu vào:** DOC-06 (FR: đầu vào / đầu ra), DOC-04 / DOC-03 (`BR` loại Kiểm tra, Tính toán, Thời hạn), DOC-05 (đối tượng
  trong use case), DOC-10 (payload của tích hợp), DOC-13 (NFR bảo mật, tuân thủ, mở rộng), DOC-08 (cơ sở dữ liệu nằm ở
  thành phần nào), DOC-03 mục 11 (thuật ngữ dự án → tên thực thể).
- **Đầu ra cho:**
  - DOC-12: các trường trong yêu cầu / phản hồi API.
  - Đội lập trình: tạo bảng, ràng buộc, chỉ mục, script di chuyển dữ liệu.
  - DOC-16: dữ liệu thử, kiểm thử di chuyển dữ liệu.
  - DOC-17: các bước di chuyển dữ liệu khi triển khai.

## 4. Các mục
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 1 | Giới thiệu & quy ước đặt tên | lõi | Phạm vi, cơ sở dữ liệu nào (theo ADR), quy ước tên |
| 2 | Sơ đồ thực thể (ERD khái niệm) | lõi | Mermaid `erDiagram`, đủ thực thể và quan hệ |
| 3 | Mô hình logic | lõi cho thực thể phục vụ FR mức Must, ▸ full cho các thực thể khác | Mỗi thực thể: trường, khoá, ràng buộc, chỉ mục |
| 4 | Phân loại dữ liệu nhạy cảm & lưu giữ | lõi | Trường nào là dữ liệu cá nhân / tài chính / bí mật; giữ bao lâu; xoá / ẩn thế nào |
| 5 | Dữ liệu gốc dùng chung (master data) | ▸ full | Nguồn chuẩn, ai được sửa, đồng bộ từ đâu |
| 6 | Ánh xạ tích hợp | lõi nếu có `INT` | Trường của đối tác ↔ trường của mình |
| 7 | Di chuyển dữ liệu | lõi nếu có hệ thống cũ | Ánh xạ cũ → mới, làm sạch, khối lượng, chạy thử, đối chiếu |
| 8 | Câu hỏi mở | lõi | Mọi `TBD` phải có câu hỏi ở đây |

So với nguồn minipower:
- Phân loại dữ liệu nhạy cảm và thời gian lưu giữ thành lõi.
- Di chuyển dữ liệu có **đối chiếu số bản ghi bằng script**.
- Ràng buộc dữ liệu phải dẫn về `BR`.
- Thêm "Câu hỏi mở".

## 5. Tên và ID
- DOC-11 **không thêm loại ID mới**. Thực thể và trường gọi bằng tên. Bảng thực thể có cột đầu là "Thực thể" (không phải `ID`),
  và dẫn chiếu `FR`, `BR`, `INT`, `NFR` ở cột Trace để script kiểm.
- **Quy ước tên mặc định** (đổi được, nhưng phải ghi ở mục 1 và dùng thống nhất):
  - Bảng, cột: tiếng Anh, `snake_case` (ví dụ `invoice_line`). Tên hiển thị tiếng Việt ghi ở cột "Ý nghĩa".
  - Khoá chính: `id`. Khoá ngoại: `<thực thể>_id`.
  - Cột kiểm toán: `created_at`, `created_by`, `updated_at`, `updated_by` (bắt buộc khi có NFR về nhật ký kiểm toán).
  - Thời gian lưu theo giờ UTC, có múi giờ; ngày không giờ thì dùng kiểu ngày.
  - Tiền: kiểu số thập phân cố định (decimal), không dùng số thực (float); ghi đơn vị tiền.

## 6. Quy tắc viết
1. **Mỗi thực thể phục vụ ít nhất một FR.** Thực thể không phục vụ FR nào là thừa hoặc thiếu FR.
2. **Mỗi ràng buộc dữ liệu** (bắt buộc, duy nhất, giới hạn giá trị, định dạng) **dẫn về một `BR`** nếu nó là luật nghiệp vụ.
   Ràng buộc kỹ thuật thuần tuý (khoá chính, khoá ngoại) thì không cần.
3. **Giá trị liệt kê** (trạng thái, loại) phải liệt kê đủ các giá trị và ý nghĩa, khớp trạng thái trong UC / `BR`.
4. **Mỗi chỉ mục có lý do**: phục vụ tra cứu nào, NFR hiệu năng nào. Không thêm chỉ mục "cho chắc".
5. **Dữ liệu nhạy cảm**: ghi loại, có mã hoá khi lưu không, ai được xem, che bớt khi hiển thị / ghi log thế nào,
   giữ bao lâu, hết hạn thì xoá hay ẩn danh. Dẫn NFR-S / NFR-C.
6. **Xoá dữ liệu**: ghi rõ xoá thật hay chỉ đánh dấu đã xoá (soft delete), và áp dụng cho thực thể nào.
7. **Di chuyển dữ liệu**: mỗi bảng cũ có ánh xạ sang bảng mới, quy tắc làm sạch, khối lượng (số bản ghi),
   và **cách đối chiếu số bản ghi trước / sau bằng script** (không đếm tay).
8. **Ví dụ dữ liệu là dữ liệu giả.**

## 7. Checklist duyệt
Claude tự kiểm trước khi đánh `xong`. Người dùng dùng lại danh sách này khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | Bảng đầu đủ; "Dựa trên" đúng phiên bản DOC-06, DOC-10 | lõi |
| 2 | Quy ước tên ghi ở mục 1 và được dùng thống nhất | lõi |
| 3 | Sơ đồ thực thể có đủ thực thể của mục 3 và quan hệ, có ghi số lượng hai đầu (1–n, n–n) | lõi |
| 4 | Mỗi thực thể phục vụ ít nhất một FR (cột Trace) | lõi |
| 5 | Mỗi thực thể phục vụ FR mức Must có đủ trường, kiểu, bắt buộc, khoá, ràng buộc | lõi |
| 6 | Ràng buộc nghiệp vụ dẫn về `BR`; giá trị liệt kê đủ và khớp UC / `BR` | lõi |
| 7 | Tiền dùng kiểu thập phân cố định; thời gian có múi giờ | lõi |
| 8 | Mọi trường dữ liệu cá nhân / tài chính / bí mật được phân loại, có cách bảo vệ và thời gian lưu giữ | lõi |
| 9 | Có `INT` thì có ánh xạ trường; có hệ thống cũ thì có kế hoạch di chuyển với đối chiếu bằng script | lõi |
| 10 | Mọi `TBD` có câu hỏi ở mục 8 | lõi |
| 11 | Mỗi chỉ mục có lý do (tra cứu / NFR) | full |
| 12 | Dữ liệu gốc dùng chung có nguồn chuẩn và người được sửa | full |
| 13 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 8. Cổng sau tài liệu này
- DOC-11 được `ok` thì mở **DEV-05 / DOC-12 (API)**.
- Sau baseline: đổi cấu trúc dữ liệu phải qua CR, kèm kế hoạch chuyển dữ liệu cũ sang cấu trúc mới.

## 9. Phân công mô hình
- Haiku: gom các trường dữ liệu từ FR, payload tích hợp, file dữ liệu cũ.
- Opus: thiết kế thực thể, quan hệ, phân loại dữ liệu nhạy cảm, kế hoạch di chuyển.
- Sonnet: viết script tạo bảng, script di chuyển và script đối chiếu số bản ghi.
