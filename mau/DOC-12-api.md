# DOC-12 — Đặc tả API: [Tên dự án]

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.1 | YYYY-MM-DD | Draft | DEV-xx | mvp / standard |

> Nguyên tắc: `quy-tac/DEV/DOC-12-api.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`. Ví dụ dùng dữ liệu giả.

## 1. Tổng quan
| Mục | Nội dung |
|---|---|
| Địa chỉ gốc | `https://[môi trường]/api/v1` |
| Phiên bản hiện tại | v1 |
| `openapi.yaml` (nguồn sự thật) | [đường dẫn trong kho code] |
| Ai dùng API | [giao diện web / ứng dụng di động / đối tác INT-xxx] |
| Dựa trên | DOC-06 [x.y], DOC-10 [x.y], DOC-11 [x.y] |

## 2. Xác thực & phân quyền
- Xác thực: [OAuth2 / JWT Bearer / khoá API cho đối tác] — nơi lưu bí mật: [ ]
- Thời hạn token: [ ]

**Ma trận phân quyền**
| Endpoint | ACT-001 | ACT-002 | Đối tác (INT) | Quy tắc (BR) |
|---|---|---|---|---|
| `GET /api/v1/invoices` | ✅ | ✅ | | MOD-BR-xxx |
| `POST /api/v1/invoices` | ✅ | | | MOD-BR-xxx |

## 3. Quy ước chung
| Quy ước | Áp dụng |
|---|---|
| Đường dẫn | danh từ số nhiều, `kebab-case`, có `/v1` |
| Định dạng | JSON, UTF-8 |
| Ngày giờ | ISO 8601 có múi giờ, ví dụ `2026-12-01T09:30:00+07:00` |
| Tiền | chuỗi thập phân + mã tiền tệ: `"amount": "12000.00", "currency": "VND"` |
| Phân trang | `?page=1&size=20` (tối đa 100); phản hồi có `total` |
| Sắp xếp / lọc | `?sort=created_at:desc`, `?status=ISSUED` |
| Chống trùng | Header `Idempotency-Key` cho POST tạo giao dịch quan trọng |
| Mã liên kết | Header `X-Trace-Id`, trả lại trong lỗi (`trace_id`) |
| Định dạng lỗi | `{"error": {"code": "…", "message": "…", "details": [], "trace_id": "…"}}` |

| Mã HTTP | Dùng khi |
|---|---|
| 200 / 201 / 204 | Thành công / đã tạo / thành công không có nội dung |
| 400 | Dữ liệu gửi lên sai định dạng |
| 401 / 403 | Chưa đăng nhập / không có quyền |
| 404 | Không tìm thấy |
| 409 | Xung đột trạng thái (ví dụ hoá đơn đã huỷ) |
| 422 | Vi phạm quy tắc nghiệp vụ |
| 429 | Gọi quá giới hạn |
| 500 | Lỗi hệ thống (không trả chi tiết kỹ thuật) |

## 4. Danh mục endpoint
| Endpoint | Mục đích | Ưu tiên (MoSCoW) | Vai trò được gọi | Chống trùng | Trace |
|---|---|---|---|---|---|
| `POST /api/v1/invoices` | Tạo hoá đơn | Must | ACT-001 | Có | MOD-FR-xxx, MOD-BR-xxx |
| `POST /api/v1/partner-orders` | Đối tác gửi đơn | Must | Đối tác | Có | INT-xxx |

## 5. Chi tiết endpoint
Có `openapi.yaml` rồi thì chỉ ghi link tới đúng phần trong file. Chưa có thì điền cho endpoint phục vụ FR mức Must.

### `POST /api/v1/invoices` — Tạo hoá đơn
**Yêu cầu**
| Trường | Kiểu | Bắt buộc | Ràng buộc | Trường DOC-11 |
|---|---|---|---|---|
| customer_id | uuid | Có | | invoice.customer_id |
| amount | string (decimal) | Có | ≥ 0 | invoice.total_amount |

```json
{ "customer_id": "00000000-0000-0000-0000-000000000001", "amount": "12000.00", "currency": "VND" }
```

**Phản hồi 201**
```json
{ "id": "00000000-0000-0000-0000-0000000000aa", "status": "DRAFT" }
```

**Lỗi có thể trả:** `INVOICE_AMOUNT_NEGATIVE` (422), `FORBIDDEN` (403)

## 6. Mã lỗi nghiệp vụ
| Mã lỗi | HTTP | Câu cho người đọc | Quy tắc (BR) |
|---|---|---|---|
| INVOICE_AMOUNT_NEGATIVE | 422 | Số tiền không được âm | MOD-BR-xxx |

## 7. Giới hạn & cam kết ▸ full
| Đối tượng | Giới hạn số lần gọi | Thời gian phản hồi (NFR) | Kích thước yêu cầu tối đa |
|---|---|---|---|
| Mỗi người dùng | 100 / phút | NFR-P01 | 1 MB |

## 8. Phiên bản & thay đổi ▸ full
| Phiên bản API | Ngày | Thay đổi | Phá vỡ tương thích? | Ngừng hỗ trợ từ | CR |
|---|---|---|---|---|---|
| v1 | YYYY-MM-DD | Bản đầu | — | | |

## 9. Câu hỏi mở
| # | Câu hỏi | Endpoint | Hỏi ai (SH) | Hạn | Trả lời |
|---|---|---|---|---|---|
| 1 | | | | | |
