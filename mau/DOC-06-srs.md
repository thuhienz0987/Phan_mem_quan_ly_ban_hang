# DOC-06 — Đặc tả yêu cầu phần mềm (SRS): [Tên dự án] — Module [MOD]

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.1 | YYYY-MM-DD | Draft | BA-xx | mvp / standard |

> Nguyên tắc: `quy-tac/BA/DOC-06-srs.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.

## 1. Giới thiệu & phạm vi
- Module: [MOD — tên module]
- Dựa trên: DOC-03 [x.y], DOC-04 [x.y], DOC-05 [x.y], DOC-19 [x.y]
- Trong phạm vi tài liệu này: [ ]

### 1.1 Định nghĩa & tài liệu tham chiếu ▸ full
- Thuật ngữ dự án: DOC-03 mục 11. Từ viết tắt chung: `quy-tac/thuat-ngu-viet-tat.md`.
- Tài liệu tham chiếu: [ ]

## 2. Mô tả tổng quan ▸ full
### 2.1 Bối cảnh sản phẩm
### 2.2 Nhóm người dùng (trỏ ACT ở DOC-05)
### 2.3 Môi trường vận hành
### 2.4 Ràng buộc thiết kế & triển khai (trỏ C ở DOC-01 / DOC-03)
### 2.5 Giả định & phụ thuộc (trỏ A ở DOC-01 / DOC-03)

## 3. Yêu cầu chức năng

### 3.1 Danh sách yêu cầu chức năng
Kiểm bằng: Kiểm thử (Test) · Trình diễn (Demonstration) · Xem xét (Inspection) · Phân tích (Analysis).

| ID | Yêu cầu (Hệ thống phải …) | Ưu tiên (MoSCoW) | Nguồn (UC / BRD) | Quy tắc (BR) | Màn hình (SCR) | Kiểm bằng | Trace |
|---|---|---|---|---|---|---|---|
| MOD-FR-001 | Hệ thống phải … | Must | MOD-UC-001#2 | MOD-BR-001 | MOD-SCR-001 | Kiểm thử | MOD-UC-001, MOD-BRD-001 |

### 3.2 Bảng phủ use case → FR
Mọi bước của hệ thống (luồng chính, thay thế, ngoại lệ) trong UC mức Must.

| UC | Bước / Luồng | Hành động của hệ thống | FR |
|---|---|---|---|
| MOD-UC-001 | 2 | | MOD-FR-001 |
| MOD-UC-001 | EF-1 | | MOD-FR-002 |

### 3.3 Chi tiết yêu cầu chức năng
Bắt buộc cho FR mức Must.

#### MOD-FR-001 — [Tên ngắn]
| Trường | Nội dung |
|---|---|
| Mô tả | Hệ thống phải … |
| Đầu vào | [Dữ liệu nào, từ đâu, định dạng] |
| Xử lý | [Các bước hệ thống làm, dẫn chiếu BR] |
| Đầu ra | [Kết quả, dữ liệu thay đổi, thông báo] |
| Điều kiện trước | [Đo được] |
| Điều kiện sau | [Đo được] |
| Xử lý lỗi | [Điều kiện lỗi → hệ thống làm gì → người dùng thấy gì (thông báo ở DOC-19)] |
| Ghi chú | |

## 4. Giao diện bên ngoài ▸ full
### 4.1 Giao diện người dùng — xem DOC-19
### 4.2 Giao diện phần cứng
### 4.3 Giao diện phần mềm — xem DOC-10, DOC-12
### 4.4 Giao diện truyền thông

## 5. Yêu cầu phi chức năng (tóm tắt)
mvp: ghi ở đây các yêu cầu tối thiểu. standard: tóm tắt, chi tiết ở DOC-13.

| ID | Nhóm | Yêu cầu (có con số) | Áp dụng cho (FR / module) | Chi tiết |
|---|---|---|---|---|
| NFR-S01 | Bảo mật | | | DOC-13 / tại đây |
| NFR-P01 | Hiệu năng | | | DOC-13 / tại đây |

## 6. Ma trận truy vết ▸ full
Sinh bằng `node thong-ke/thong-ke.js` khi có việc C-07. Chưa có thì lập tay.

| FR | UC | BR | AC | TC |
|---|---|---|---|---|
| MOD-FR-001 | MOD-UC-001 | MOD-BR-001 | | |

## 7. Câu hỏi mở
| # | Câu hỏi | Liên quan tới (FR / UC) | Hỏi ai (SH) | Hạn | Trả lời |
|---|---|---|---|---|---|
| 1 | | | | | |

## 8. Phê duyệt / Baseline ▸ full
Người ký theo RACI dòng DOC-06 của DOC-02.

| Vai trò | SH | Họ tên | Ngày | Baseline |
|---|---|---|---|---|
| Business Owner | | | | ☐ v1.0 |
