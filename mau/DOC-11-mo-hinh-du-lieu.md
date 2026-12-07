# DOC-11 — Mô hình dữ liệu: [Tên dự án] — Module [MOD]

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.1 | YYYY-MM-DD | Draft | DEV-xx | mvp / standard |

> Nguyên tắc: `quy-tac/DEV/DOC-11-mo-hinh-du-lieu.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`. Ví dụ dữ liệu là dữ liệu giả.

## 1. Giới thiệu & quy ước đặt tên
- Phạm vi: [module / toàn hệ thống]
- Cơ sở dữ liệu: [loại, phiên bản] — theo ADR-xxx
- Dựa trên: DOC-06 [x.y], DOC-10 [x.y], DOC-04 [x.y]

| Quy ước | Áp dụng |
|---|---|
| Tên bảng, cột | tiếng Anh, `snake_case` |
| Khoá chính / khoá ngoại | `id` / `<thực thể>_id` |
| Cột kiểm toán | `created_at`, `created_by`, `updated_at`, `updated_by` |
| Thời gian | UTC, có múi giờ |
| Tiền | decimal(18,2), đơn vị: VND |
| Xoá | [xoá thật / đánh dấu đã xoá `deleted_at`] — áp dụng cho: [ ] |

## 2. Sơ đồ thực thể (ERD khái niệm)
```mermaid
erDiagram
  CUSTOMER ||--o{ INVOICE : "có"
  INVOICE ||--|{ INVOICE_LINE : "gồm"
```

## 3. Mô hình logic
Bắt buộc cho thực thể phục vụ FR mức Must.

| Thực thể (bảng) | Ý nghĩa | Phục vụ FR | Trace |
|---|---|---|---|
| invoice | Hoá đơn | MOD-FR-xxx | MOD-FR-xxx, MOD-BR-xxx |

### invoice — Hoá đơn
| Trường | Kiểu | Bắt buộc | Khoá / ràng buộc | Ý nghĩa | Quy tắc (BR) |
|---|---|---|---|---|---|
| id | uuid | Có | Khoá chính | | |
| customer_id | uuid | Có | Khoá ngoại → customer.id | | |
| total_amount | decimal(18,2) | Có | ≥ 0 | Tổng tiền (VND) | MOD-BR-xxx |
| status | varchar(20) | Có | Một trong: DRAFT, ISSUED, CANCELLED | Trạng thái | MOD-BR-xxx |
| created_at | timestamptz | Có | | | |

**Giá trị liệt kê — status**
| Giá trị | Ý nghĩa | Chuyển được sang |
|---|---|---|
| DRAFT | Nháp | ISSUED, CANCELLED |

**Chỉ mục**
| Chỉ mục | Trường | Lý do (tra cứu / NFR) |
|---|---|---|
| | | NFR-P01 |

## 4. Phân loại dữ liệu nhạy cảm & lưu giữ
Loại: Cá nhân · Tài chính · Bí mật kinh doanh · Xác thực (mật khẩu, khoá).

| Bảng.trường | Loại | Mã hoá khi lưu | Ai được xem | Che bớt khi hiển thị / ghi log | Giữ bao lâu | Hết hạn thì | NFR |
|---|---|---|---|---|---|---|---|
| customer.phone | Cá nhân | | | Hiện 3 số cuối | | Ẩn danh | NFR-C01 |

## 5. Dữ liệu gốc dùng chung ▸ full
| Thực thể | Nguồn chuẩn | Ai được sửa | Đồng bộ từ / tới | Tần suất |
|---|---|---|---|---|
| | | | | |

## 6. Ánh xạ tích hợp
Bắt buộc khi có `INT`.

| INT | Trường đối tác | Bảng.trường của mình | Biến đổi | Ghi chú |
|---|---|---|---|---|
| INT-xxx | | | | |

## 7. Di chuyển dữ liệu
Bắt buộc khi có hệ thống cũ.

| Bảng cũ | Bảng mới | Số bản ghi | Quy tắc làm sạch / biến đổi | Bản ghi lỗi xử lý thế nào |
|---|---|---|---|---|
| | | | | |

**Đối chiếu sau di chuyển** (bằng script, không đếm tay)
| Chỉ số đối chiếu | Cách tính (script) | Kết quả mong đợi |
|---|---|---|
| Số bản ghi cũ = mới + bị loại | | |
| Tổng tiền cũ = tổng tiền mới | | |

**Chạy thử:** [môi trường, ngày, kết quả]

## 8. Câu hỏi mở
| # | Câu hỏi | Liên quan tới (thực thể / trường) | Hỏi ai (SH) | Hạn | Trả lời |
|---|---|---|---|---|---|
| 1 | | | | | |
