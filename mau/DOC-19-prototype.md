# DOC-19 — Bản phác giao diện (Prototype): [Tên dự án] — Module [MOD]

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.1 | YYYY-MM-DD | Draft | BA-xx | mvp / standard |

> Nguyên tắc: `quy-tac/BA/DOC-19-prototype.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.

## 1. Phạm vi prototype
- Dựa trên: DOC-05 phiên bản [x.y], DOC-04 phiên bản [x.y]
- Use case được vẽ: [MOD-UC-001, …]
- Mức chi tiết: bản phác đơn giản / thiết kế chi tiết
- Công cụ / nơi lưu bản vẽ: [ví dụ `tai-lieu/prototype/`, link công cụ thiết kế]

## 2. Danh sách màn hình
| ID | Tên màn hình | Mục đích | Tác nhân | Ưu tiên (MoSCoW) | File / Link bản vẽ | Trace |
|---|---|---|---|---|---|---|
| MOD-SCR-001 | | | ACT-001 | Must | tai-lieu/prototype/MOD-SCR-001-ten.png | MOD-UC-001 |

### Bảng phủ use case
| UC | Bước của tác nhân (luồng chính) | Màn hình |
|---|---|---|
| MOD-UC-001 | 1 | MOD-SCR-001 |
| MOD-UC-001 | 3 | MOD-SCR-002 |

## 3. Wireframe
Mỗi màn hình một ảnh / file / link, đặt tên theo ID. Có thể mô tả khung bằng chữ nếu chưa có bản vẽ:

### MOD-SCR-001 — [Tên màn hình]
![MOD-SCR-001](tai-lieu/prototype/MOD-SCR-001-ten.png)

```
+--------------------------------------------------+
| [Tiêu đề]                                        |
| Trường A: [__________]   Trường B: [__________]  |
| [Nút Lưu]  [Nút Huỷ]                             |
+--------------------------------------------------+
```

## 4. Luồng điều hướng
```mermaid
flowchart LR
  SCR001[MOD-SCR-001 Danh sách] -- "Chọn Tạo mới" --> SCR002[MOD-SCR-002 Tạo mới]
  SCR002 -- "Lưu thành công" --> SCR001
  SCR002 -- "Huỷ" --> SCR001
```

## 5. Chi tiết màn hình
Bắt buộc cho màn hình mức Must. Các mức khác ▸ full.

### MOD-SCR-001 — [Tên màn hình]
**Trường dữ liệu**
| Trường (nhãn hiển thị) | Kiểu | Bắt buộc | Giới hạn / Định dạng | Quy tắc (BR) |
|---|---|---|---|---|
| | | Có / Không | | MOD-BR-001 |

**Hành động**
| Hành động (nhãn nút / liên kết) | Ai được thấy | Kết quả | Đi tới |
|---|---|---|---|
| | ACT-001 | | MOD-SCR-002 |

**Thông báo**
| Khi nào | Nội dung hiển thị (đúng chữ) | Loại (thành công / cảnh báo / lỗi) | Quy tắc (BR) / Luồng (UC) |
|---|---|---|---|
| | | lỗi | MOD-BR-001 / MOD-UC-001 EF-1 |

## 6. Trạng thái màn hình ▸ full
| Màn hình | Trống (chưa có dữ liệu) | Đang tải | Lỗi | Không có quyền |
|---|---|---|---|---|
| MOD-SCR-001 | | | | |

## 7. Câu hỏi mở
| # | Câu hỏi | Liên quan tới (SCR / UC) | Có làm đổi danh sách màn hình / luồng? | Hỏi ai (SH) | Hạn | Trả lời |
|---|---|---|---|---|---|---|
| 1 | | | Có / Không | | | |

## 8. Cổng chốt Prototype
| Người chốt (SH, theo RACI DOC-02) | Ngày | Phiên bản bản vẽ được chốt | Ghi chú |
|---|---|---|---|
| | YYYY-MM-DD | | |

- [ ] Đã chốt → mở viết SRS (DOC-06).
