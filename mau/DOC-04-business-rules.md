# DOC-04 — Quy tắc nghiệp vụ: [Tên dự án] — Module [MOD]

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.1 | YYYY-MM-DD | Draft | BA-xx | mvp / standard |

> Nguyên tắc: `quy-tac/BA/DOC-04-business-rules.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.

## 1. Mục đích & phạm vi
- Module: [MOD — tên module]
- Dựa trên: DOC-03 phiên bản [x.y], mục 7

## 2. Danh mục quy tắc
Loại: Kiểm tra (Validation) · Tính toán (Calculation) · Phân quyền (Authorization) · Suy luận (Inference) · Thời hạn (Timing).

| ID | Tên quy tắc | Loại | Ưu tiên (MoSCoW) | Nguồn | Hiệu lực từ | Trace |
|---|---|---|---|---|---|---|
| MOD-BR-001 | | | Must | | YYYY-MM-DD | MOD-BRD-001 |

## 3. Chi tiết quy tắc
Bắt buộc cho mọi `BR` mức Must. Các mức khác ▸ full.

### MOD-BR-001 — [Tên quy tắc]
| Trường | Nội dung |
|---|---|
| Phát biểu | [Một câu đầy đủ, người không rành đọc cũng hiểu] |
| Nếu (IF) | [Điều kiện 1] VÀ / HOẶC [Điều kiện 2] |
| Thì (THEN) | [Hệ thống / người phải làm gì] |
| Trừ khi (UNLESS) | [Ngoại lệ, hoặc "Không có"] |
| Ví dụ đúng | [Một trường hợp áp dụng quy tắc] |
| Ví dụ ngoại lệ | [Một trường hợp rơi vào UNLESS] |
| Nguồn | [Văn bản số…, Điều… / SOP… / SH-xxx] |
| Hiệu lực | Từ YYYY-MM-DD đến [YYYY-MM-DD hoặc "không thời hạn"] |
| Ưu tiên khi xung đột | [Quy tắc này thắng / thua MOD-BR-xxx, hoặc "Không có"] |
| Trace | MOD-BRD-001 [, MOD-UC-xxx, MOD-FR-xxx khi có] |

## 4. Bảng quyết định ▸ full
Dùng cho quy tắc có từ 3 điều kiện kết hợp. Mỗi cột là một tổ hợp; phải phủ hết mọi tổ hợp.

**Quy tắc:** MOD-BR-xxx

| Điều kiện / Kết quả | TH1 | TH2 | TH3 | TH4 |
|---|---|---|---|---|
| [Điều kiện A] | Có | Có | Không | Không |
| [Điều kiện B] | Có | Không | Có | Không |
| **Kết quả** | | | | |

## 5. Câu hỏi mở
| # | Câu hỏi | Liên quan tới (BR) | Hỏi ai (SH) | Hạn | Trả lời |
|---|---|---|---|---|---|
| 1 | | | | | |

## 6. Nhật ký thay đổi ▸ full
| Ngày | Phiên bản | BR thay đổi | Nội dung | CR |
|---|---|---|---|---|
| | | | | CR-xxx |
