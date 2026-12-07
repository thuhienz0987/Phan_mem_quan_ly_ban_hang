# DOC-13 — Yêu cầu phi chức năng (NFR): [Tên dự án]

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.1 | YYYY-MM-DD | Draft | BA-xx | standard |

> Nguyên tắc: `quy-tac/BA/DOC-13-nfr.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.

## 1. Giới thiệu
- Phạm vi: [toàn hệ thống / module …]
- Dựa trên: DOC-06 [x.y] mục 5, DOC-03 [x.y]

## 2. Ma trận tóm tắt NFR
| ID | Nhóm | Yêu cầu | Chỉ số | Ngưỡng | Điều kiện đo | Áp dụng cho | Ưu tiên | Nguồn | Trace |
|---|---|---|---|---|---|---|---|---|---|
| NFR-P01 | Hiệu năng | | Thời gian phản hồi p95 | < 2 giây | 200 người dùng cùng lúc | MOD-FR-xxx | Must | SH-xxx | |
| NFR-A01 | Khả dụng | | Thời gian chạy / tháng | ≥ 99,5% | Trừ giờ bảo trì đã báo trước | Toàn hệ thống | Must | | |
| NFR-A02 | Khả dụng | Phục hồi sau sự cố | RTO | ≤ 4 giờ | | Toàn hệ thống | | | |
| NFR-A03 | Khả dụng | Mất dữ liệu tối đa | RPO | ≤ 15 phút | | Toàn hệ thống | | | |
| NFR-S01 | Bảo mật | | | | | | | | |

## 3. Chi tiết NFR theo nhóm
Bắt buộc cho NFR mức Must. Nhóm không áp dụng: ghi "Không áp dụng — lý do".

### 3.1 Hiệu năng (P)
#### NFR-P01 — [Tên ngắn]
| Trường | Nội dung |
|---|---|
| Phát biểu | [Câu đầy đủ, có con số] |
| Chỉ số | |
| Ngưỡng | |
| Điều kiện đo | [Tải, dữ liệu, môi trường] |
| Cách đo | [Công cụ / phương pháp] |
| Áp dụng cho | |
| Nguồn | [SH / hợp đồng / SLA / giả định A-xxx] |
| Ảnh hưởng chi phí | [Nếu đáng kể] |
| Trace | [ADR-xxx, AC-NFR-xxx, TC-xxx khi có] |

### 3.2 Khả dụng & tin cậy (A)
### 3.3 Bảo mật (S)
### 3.4 Bảo trì & vận hành (M)
### 3.5 Mở rộng (SC)
### 3.6 Tuân thủ (C)
### 3.7 Dễ dùng & tiếp cận (U)

## 4. Truy vết ▸ full
Sinh bằng script khi có việc C-07. Chưa có thì lập tay.

| NFR | Thiết kế (DOC-08 / ADR) | AC-NFR (DOC-07) | Kiểm thử (DOC-16) | Giám sát |
|---|---|---|---|---|
| NFR-P01 | | | | |

## 5. Câu hỏi mở
| # | Câu hỏi | Nhóm / NFR | Hỏi ai (SH) | Hạn | Trả lời |
|---|---|---|---|---|---|
| 1 | | | | | |

## 6. Phê duyệt ▸ full
Người ký theo RACI dòng DOC-13 của DOC-02.

| Vai trò | SH | Họ tên | Ngày |
|---|---|---|---|
| Architect | | | |
| Security | | | |
