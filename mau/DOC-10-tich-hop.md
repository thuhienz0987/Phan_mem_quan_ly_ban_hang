# DOC-10 — Đặc tả tích hợp: [Tên dự án]

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.1 | YYYY-MM-DD | Draft | DEV-xx | mvp / standard |

> Nguyên tắc: `quy-tac/DEV/DOC-10-tich-hop.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`. **Không ghi mật khẩu, khoá, chứng chỉ vào tài liệu này.**

## 1. Tổng quan
Dựa trên: DOC-08 [x.y], DOC-06 [x.y], DOC-03 [x.y] mục 3.4.

```mermaid
flowchart LR
  HT[Hệ thống của mình]
  ERP[[ERP]] -- "INT-001: đơn hàng (vào)" --> HT
  HT -- "INT-002: hoá đơn điện tử (ra)" --> HDDT[[Nhà cung cấp hoá đơn]]
```

**Nguyên tắc chung:** [ví dụ: mọi gọi ra ngoài đi qua một thành phần tích hợp; mọi tích hợp có timeout và ghi log có mã liên kết.]

## 2. Danh mục tích hợp
Chiều: Vào · Ra · Hai chiều. Kiểu: API đồng bộ · Sự kiện / Webhook · Hàng đợi · File theo lô · ETL.

| ID | Hệ thống đối tác | Mục đích | Chiều | Kiểu | Ưu tiên (MoSCoW) | Đầu mối đối tác (SH) | Trace |
|---|---|---|---|---|---|---|---|
| INT-001 | | | Vào | API đồng bộ | Must | SH-xxx | MOD-FR-xxx, MOD-UC-xxx |

## 3. Chi tiết tích hợp
Bắt buộc cho `INT` mức Must.

### INT-001 — [Tên ngắn]
| Trường | Nội dung |
|---|---|
| Đối tác / thành phần phía mình | [hệ thống ngoài] / [thành phần ở DOC-08] |
| Giao thức, định dạng | [HTTPS + JSON / SFTP + CSV / …] |
| Phiên bản API đối tác | [v2; đối tác báo trước … ngày khi đổi] |
| Tần suất, khối lượng | [ví dụ: 2.000 yêu cầu/ngày, cao điểm 50/phút] |
| SLA đối tác | [khả dụng %, thời gian phản hồi] |
| Xác thực | [OAuth2 / khoá API / mTLS] — nơi lưu bí mật: [ ] |
| Môi trường thử của đối tác | [có / không, địa chỉ, ai cấp quyền] |
| Dữ liệu cá nhân | [trường nào, cơ sở pháp lý, có mã hoá không] |
| Trace | MOD-FR-xxx, ADR-xxx, NFR-xxx |

```mermaid
sequenceDiagram
  participant HT as Hệ thống của mình
  participant DT as Đối tác
  HT->>DT: [yêu cầu]
  DT-->>HT: [phản hồi]
```

## 4. Hợp đồng dữ liệu (payload)
Bắt buộc cho `INT` mức Must. Ví dụ dùng dữ liệu giả. Ánh xạ sang thực thể của mình ở DOC-11.

**INT-001 — Yêu cầu**
| Trường | Kiểu | Bắt buộc | Ràng buộc / định dạng | Ý nghĩa |
|---|---|---|---|---|
| | | Có | | |

```json
{ "vi_du": "dữ liệu giả" }
```

**INT-001 — Phản hồi / mã lỗi của đối tác**
| Mã | Ý nghĩa | Mình xử lý thế nào |
|---|---|---|
| | | |

## 5. Xử lý lỗi & phục hồi
| INT | Timeout | Thử lại (số lần, giãn cách) | Chống xử lý trùng | Lỗi mãi thì đi đâu | Người dùng thấy gì (FR / DOC-19) |
|---|---|---|---|---|---|
| INT-001 | | | [khoá chống trùng / kiểm tra mã giao dịch] | | |

## 6. Bảo mật
| INT | Xác thực | Mã hoá khi truyền | Nơi lưu bí mật | Giới hạn IP / tường lửa | NFR |
|---|---|---|---|---|---|
| INT-001 | | TLS 1.2+ | | | NFR-S01 |

## 7. Giám sát & hỗ trợ ▸ full
| INT | Chỉ số theo dõi | Ngưỡng cảnh báo | Ai nhận cảnh báo | Đầu mối hỗ trợ đối tác |
|---|---|---|---|---|
| INT-001 | Tỷ lệ lỗi, thời gian phản hồi | | | |

## 8. Câu hỏi mở cho đối tác
| # | Câu hỏi | INT | Hỏi ai (SH) | Hạn | Trả lời |
|---|---|---|---|---|---|
| 1 | | INT-001 | | | |
