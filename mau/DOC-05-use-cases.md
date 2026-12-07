# DOC-05 — Kịch bản sử dụng (Use Cases): [Tên dự án] — Module [MOD]

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.1 | YYYY-MM-DD | Draft | BA-xx | mvp / standard |

> Nguyên tắc: `quy-tac/BA/DOC-05-use-cases.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.

Dựa trên: DOC-03 phiên bản [x.y], DOC-04 phiên bản [x.y].

## 1. Danh mục tác nhân
| ID | Tác nhân (vai trò) | Loại (người / hệ thống ngoài) | Mô tả | SH tương ứng |
|---|---|---|---|---|
| ACT-001 | | người | | SH-xxx |

## 2. Danh sách use case
| ID | Tên use case (động từ + danh từ) | Tác nhân chính | Ưu tiên (MoSCoW) | Cách viết (đầy đủ / rút gọn) | Trace |
|---|---|---|---|---|---|
| MOD-UC-001 | | ACT-001 | Must | đầy đủ | MOD-BRD-001 |

### Bảng phủ yêu cầu nghiệp vụ
| BRD | Ưu tiên | Được phủ bởi UC | Lý do nếu không cần UC |
|---|---|---|---|
| MOD-BRD-001 | Must | MOD-UC-001 | |

## 3. Sơ đồ use case ▸ full
```mermaid
flowchart LR
  ACT001([ACT-001 Tên tác nhân]) --> UC001[MOD-UC-001 Tên use case]
```

## 4. Đặc tả use case

### MOD-UC-001 — [Tên use case] (đầy đủ)
| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-001 |
| Tác nhân phụ | [ACT-xxx hoặc "Không có"] |
| Mục tiêu | [Người dùng đạt được gì khi xong] |
| Kích hoạt (Trigger) | [Sự kiện làm bắt đầu UC] |
| Điều kiện trước (Precondition) | [Trạng thái phải có trước, đo được] |
| Điều kiện sau khi thành công | [Trạng thái sau khi xong] |
| Điều kiện sau khi thất bại | [Hệ thống giữ / quay về trạng thái nào] |
| Ưu tiên · Tần suất | Must · [số lần / ngày] |
| Trace | MOD-BRD-001 |

**Luồng chính**
| Bước | Ai | Hành động | Quy tắc (BR) |
|---|---|---|---|
| 1 | ACT-001 | | |
| 2 | Hệ thống | | MOD-BR-001 |
| 3 | ACT-001 | | |

**Luồng thay thế**
| ID | Từ bước | Điều kiện | Các bước | Quay về |
|---|---|---|---|---|
| AF-1 | 2 | | | Bước 3 / Kết thúc |

**Luồng ngoại lệ**
| ID | Từ bước | Điều kiện lỗi | Hệ thống xử lý | Kết thúc ở |
|---|---|---|---|---|
| EF-1 | 2 | | | Điều kiện sau khi thất bại |

### MOD-UC-002 — [Tên use case] (rút gọn)
Chỉ dùng cho UC mức Should / Could.

| Trường | Nội dung |
|---|---|
| Tác nhân chính | ACT-xxx |
| Tóm tắt | [Một đoạn: ai làm gì, hệ thống đáp lại gì, sai thì sao] |
| Trace | MOD-BRD-xxx |

## 5. Câu hỏi mở
| # | Câu hỏi | Liên quan tới (UC / bước) | Hỏi ai (SH) | Hạn | Trả lời |
|---|---|---|---|---|---|
| 1 | | | | | |
