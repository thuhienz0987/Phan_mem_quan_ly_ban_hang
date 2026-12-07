# DOC-18 — Sổ yêu cầu thay đổi: [Tên dự án]

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.1 | YYYY-MM-DD | Draft | BA-xx | mvp / standard / maintain |

> Nguyên tắc: `quy-tac/BA/DOC-18-change-request.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.

## 1. Tổng quan
**Baseline hiện tại**
| Tài liệu | Phiên bản baseline | Ngày |
|---|---|---|
| DOC-03 BRD | 1.0 | YYYY-MM-DD |
| DOC-06 SRS | 1.0 | YYYY-MM-DD |

**Người duyệt CR** (theo RACI của DOC-02): [SH-xxx]. CR loại Lớn: thêm Sponsor [SH-xxx].

## 2. Nhật ký CR
Trạng thái: Proposed · Approved · Rejected · Deferred · Implemented.
Loại: Thêm · Sửa · Bỏ · Biên tập · Lớn.

| ID | Ngày | Tiêu đề | Loại | Người yêu cầu (SH) | Trạng thái | Người quyết | Ngày quyết | Trace (ID bị ảnh hưởng) |
|---|---|---|---|---|---|---|---|---|
| CR-001 | YYYY-MM-DD | | Sửa | SH-xxx | Proposed | | | MOD-FR-xxx |

## 3. Chi tiết CR

### CR-001 — [Tiêu đề]
**Mô tả**
| Trường | Nội dung |
|---|---|
| Đổi gì | |
| Lý do | |
| Loại | Thêm / Sửa / Bỏ / Biên tập / Lớn |
| Mức khẩn | Cao / Trung bình / Thấp |

**Ảnh hưởng**
| ID bị ảnh hưởng | Tài liệu | Phiên bản hiện tại → mới | Thay đổi cụ thể |
|---|---|---|---|
| MOD-FR-xxx | DOC-06 | 1.0 → 1.1 | |
| MOD-AC-xxx | DOC-07 | 1.0 → 1.1 | |

**Phân tích tác động**
| Mặt | Tác động (có con số) |
|---|---|
| Phạm vi | |
| Thời gian | [+ x ngày công; mốc bị lùi] |
| Chi phí | |
| NFR / Kiến trúc | |
| Rủi ro | |

**Kiểm thử hồi quy phải chạy lại:** [MOD-TC-xxx, …]

**Quyết định**
| Trạng thái | Người quyết (SH) | Ngày | Lý do | Ngày xem lại (nếu Deferred) |
|---|---|---|---|---|
| | | | | |

**Triển khai**
| Việc sinh ra (bảng việc) | Việc `ok` bị trả lại | Tài liệu đã cập nhật (phiên bản) | Hồi quy đạt | Ngày Implemented |
|---|---|---|---|---|
| | | | ☐ | |

## 4. Lịch sử baseline
| ID | Tài liệu | Phiên bản | Ngày | Lý do (CR) | Người ký (SH) |
|---|---|---|---|---|---|
| BL-DOC06-1.0 | DOC-06 | 1.0 | YYYY-MM-DD | Baseline đầu tiên | SH-xxx |

## 5. Biên bản họp duyệt thay đổi ▸ full
| Ngày | Người dự (SH) | CR đã xét | Kết luận |
|---|---|---|---|
| | | | |

## 6. Chỉ số ▸ full
Do `node thong-ke/thong-ke.js` đếm, không điền tay.

| Chỉ số | Giá trị |
|---|---|
| Số CR theo trạng thái | (script) |
| Số CR theo loại | (script) |
| Tổng ngày công tăng thêm từ CR đã duyệt | (script) |
