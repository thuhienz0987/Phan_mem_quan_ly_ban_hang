# DOC-07 — Tiêu chí chấp nhận: [Tên dự án] — Module [MOD]

| Phiên bản | Ngày | Trạng thái | Việc | Chế độ |
|---|---|---|---|---|
| 0.1 | YYYY-MM-DD | Draft | BA-xx | mvp / standard |

> Nguyên tắc: `quy-tac/BA/DOC-07-acceptance-criteria.md`. Mục có `▸ full` chỉ bắt buộc ở chế độ standard.
> Từ viết tắt và thuật ngữ: `quy-tac/thuat-ngu-viet-tat.md`.
> Bỏ mục full thì giữ tiêu đề và ghi `> Nợ tài liệu: <lý do>`.

## 1. Mục đích & phạm vi
- Module / đợt phát hành: [ ]
- Dựa trên: DOC-06 [x.y], DOC-13 [x.y nếu có], DOC-04 [x.y], DOC-19 [x.y]

## 2. Danh mục tiêu chí chấp nhận
| ID | Tên kịch bản | Loại (đúng / sai / biên / ngoại lệ) | Ưu tiên (MoSCoW) | Trace (FR, BR, UC) |
|---|---|---|---|---|
| MOD-AC-001 | | đúng | Must | MOD-FR-001, MOD-UC-001 |
| MOD-AC-002 | | sai | Must | MOD-FR-001, MOD-BR-001 |

## 3. Kịch bản Cho trước / Khi / Thì
Bắt buộc cho AC mức Must. Dữ liệu là dữ liệu giả.

### MOD-AC-001 — [Tên kịch bản] (MOD-FR-001)
```gherkin
Cho trước [trạng thái ban đầu, có dữ liệu cụ thể]
  Và [điều kiện thêm, nếu có]
Khi [một hành động nghiệp vụ]
Thì [kết quả quan sát được: trạng thái / dữ liệu]
  Và [thông báo hiển thị đúng chữ ở DOC-19]
```

### MOD-AC-002 — [Tên kịch bản sai] (MOD-FR-001, MOD-BR-001)
```gherkin
Cho trước [dữ liệu làm điều kiện của MOD-BR-001 sai]
Khi [hành động]
Thì [hệ thống từ chối / xử lý thế nào]
  Và [thông báo lỗi đúng chữ]
```

## 4. Tiêu chí phi chức năng
| ID | Kịch bản / Cách đo | Ngưỡng đạt (lấy từ NFR) | Môi trường đo | Trace (NFR) | Kết quả | Người kiểm | Ngày |
|---|---|---|---|---|---|---|---|
| AC-NFR-001 | | | | NFR-P01 | Đạt / Không đạt | | |

## 5. Bảng phủ FR → AC
| FR | Ưu tiên | AC đúng | AC sai / biên / ngoại lệ | Đủ? |
|---|---|---|---|---|
| MOD-FR-001 | Must | MOD-AC-001 | MOD-AC-002 | ✅ |

## 6. Định nghĩa hoàn thành (DoD)
Một đợt phát hành được nghiệm thu khi:
- [ ] 100% AC mức Must đạt
- [ ] 100% AC-NFR mức Must đạt
- [ ] Không còn lỗi mức nghiêm trọng / cao chưa xử lý
- [ ] Kiểm thử hồi quy (regression) đạt
- [ ] Người duyệt theo RACI đã ký nghiệm thu
- [ ] [Điều kiện riêng của dự án]

## 7. Câu hỏi mở
| # | Câu hỏi | Liên quan tới (AC / FR / BR) | Hỏi ai (SH) | Hạn | Trả lời |
|---|---|---|---|---|---|
| 1 | | | | | |

## 8. Phê duyệt ▸ full
Người ký theo RACI dòng DOC-07 của DOC-02.

| Vai trò | SH | Họ tên | Ngày |
|---|---|---|---|
| PO / Business Owner | | | |
