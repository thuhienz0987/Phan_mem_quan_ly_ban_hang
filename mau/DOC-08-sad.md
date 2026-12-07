# DOC-08 — Tài liệu kiến trúc giải pháp (SAD): [Tên dự án]

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.1 | YYYY-MM-DD | Draft | DEV-xx | mvp (rút gọn) / standard |

> Nguyên tắc: `quy-tac/DEV/DOC-08-sad.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> mvp rút gọn: chỉ cần 1.4, 4.1, 4.4, 6. Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.

## 1. Giới thiệu
- Mục đích: [ ]
- Phạm vi: [module / hệ thống]
- Dựa trên: DOC-06 [x.y], DOC-13 [x.y], DOC-03 [x.y]
- Tài liệu tham chiếu: DOC-09 (ADR), DOC-10 (tích hợp), DOC-11 (dữ liệu), DOC-12 (API)

### 1.4 Tổng quan kiến trúc
```mermaid
flowchart LR
  U([Người dùng]) --> FE[Giao diện web]
  FE --> API[Dịch vụ API]
  API --> DB[(Cơ sở dữ liệu)]
  API --> EXT[[Hệ thống ngoài]]
```
[5–10 câu: kiểu kiến trúc, các thành phần chính, lý do chính (dẫn NFR / ADR).]

## 2. Động lực kiến trúc ▸ full
| NFR / Ràng buộc | Yêu cầu (tóm tắt) | Chiến thuật đáp ứng | Thành phần liên quan | ADR |
|---|---|---|---|---|
| NFR-P01 | | [ví dụ: bộ nhớ đệm cho tra cứu] | | ADR-001 |
| C-001 | | | | |

## 3. Bên liên quan & mối quan tâm ▸ full
| Bên liên quan (SH) | Mối quan tâm | Góc nhìn trả lời |
|---|---|---|
| | | 4.4 Triển khai |

## 4. Các góc nhìn kiến trúc

### 4.1 Góc nhìn logic (thành phần)
```mermaid
flowchart TB
  subgraph He_thong[Hệ thống]
    A[Thành phần A]
    B[Thành phần B]
  end
  A --> B
```
| Thành phần | Trách nhiệm (1 câu) | Module / FR phục vụ | Công nghệ (theo ADR) |
|---|---|---|---|
| | | MOD-FR-xxx | |

### 4.2 Góc nhìn tiến trình (lúc chạy)
| Luồng xử lý | Đồng bộ / bất đồng bộ | Thành phần tham gia | Ghi chú (hàng đợi, tác vụ nền, thời gian chờ) |
|---|---|---|---|
| | | | |

### 4.3 Góc nhìn phát triển (module, package)
| Module code | Chứa gì | Được phụ thuộc vào | Không được phụ thuộc vào |
|---|---|---|---|
| | | | |

### 4.4 Góc nhìn triển khai
```mermaid
flowchart LR
  subgraph Cong_khai[Vùng công khai]
    LB[Cân bằng tải]
  end
  subgraph Noi_bo[Vùng nội bộ]
    APP[Máy chủ ứng dụng]
    DB[(Cơ sở dữ liệu)]
  end
  LB -- HTTPS --> APP --> DB
```
| Môi trường | Thành phần chạy | Hạ tầng (máy chủ / dịch vụ đám mây) | Vùng mạng | Mã hoá khi truyền | Nơi lưu bí mật |
|---|---|---|---|---|---|
| Production | | | | | |
| Kiểm thử | | | | | |

### 4.5 Kịch bản (+1)
**Kịch bản 1 — MOD-UC-xxx [tên use case mức Must]**
```mermaid
sequenceDiagram
  actor ND as Người dùng
  participant FE as Giao diện web
  participant API as Dịch vụ API
  participant DB as Cơ sở dữ liệu
  ND->>FE: [hành động]
  FE->>API: [yêu cầu]
  API->>DB: [truy vấn]
  DB-->>API: [kết quả]
  API-->>FE: [phản hồi]
```

**Kịch bản 2 — NFR-xxx [NFR mức Must]**
[Ví dụ: khi 200 người dùng cùng lúc tra cứu, luồng đi qua bộ nhớ đệm thế nào để đạt p95 < 2 giây.]

## 5. Vấn đề xuyên suốt ▸ full
| Vấn đề | Cách làm thống nhất | ADR |
|---|---|---|
| Xác thực, phân quyền | | |
| Ghi log, giám sát | | |
| Xử lý lỗi | | |
| Cấu hình, bí mật | | |
| Đa ngôn ngữ | | |

## 6. Tóm tắt quyết định kiến trúc
| ADR | Tiêu đề | Trạng thái |
|---|---|---|
| ADR-001 | | Accepted |

## 7. Rủi ro & nợ kỹ thuật ▸ full
| Rủi ro / Nợ | Ảnh hưởng (NFR / FR) | Mức (H/M/L) | Hướng xử lý |
|---|---|---|---|
| | | | |

## 8. Phê duyệt ▸ full
Người ký theo RACI dòng DOC-08 của DOC-02.

| Vai trò | SH | Họ tên | Ngày |
|---|---|---|---|
| Solution Architect | | | |
| Tech Lead | | | |
