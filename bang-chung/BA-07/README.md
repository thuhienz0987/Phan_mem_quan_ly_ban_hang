# Bằng chứng — BA-07: DOC-07 tiêu chí chấp nhận quán HIÊN

| Việc | Quy trình | Ngày bắt đầu | Ngày xong | Mô hình đã dùng | Người duyệt |
|---|---|---|---|---|---|
| BA-07 | viết tài liệu | 2026-12-08 | 2026-12-08 | Opus (subagent theo module) + phiên chính ghép | chủ quán `ok` chat 2026-12-08 |

> Quy ước bằng chứng: `quy-tac/quy-trinh/README.md` mục 4. Quy trình: `quy-tac/quy-trinh/viet-tai-lieu.md`.

## 1. Phạm vi
- ID liên quan: DOC-07 0.1; **623 AC** + **28 AC-NFR**; phủ **174 FR Must** (DOC-06 0.8) và **16 NFR**.
- Đầu vào đã `ok`: BA-06 / DOC-06 0.8.

## 3. Các bước

| Bước | Việc | Bằng chứng (file / link) | Kết quả (đạt / không) | Ghi chú |
|---|---|---|---|---|
| 1 | Đọc nguyên tắc | `quy-tac/BA/DOC-07-acceptance-criteria.md`, `mau/DOC-07-acceptance-criteria.md` | đạt | mvp |
| 2 | Đọc đầu vào theo ID | `01-fr-must.json`, `partials/*-fr.json`, `00-truy-vet-truoc.txt` | đạt | Trước: 3 lỗi, 175 cảnh báo |
| 3 | Câu hỏi mở | DOC-07 mục 7 | đạt | 118 câu; không tự quyết |
| 4 | Viết bản nháp | `partials/*-ac.md` → `tai-lieu/DOC-07-acceptance-criteria.md` | đạt | `04-thay-doi.txt` |
| 5 | Checklist | `05-checklist.md` | đạt | Mục lõi đạt; 4 và 6 một phần → câu hỏi mở |
| 6 | Sửa mục không đạt | sửa ID trần AC-xxx trong mục 7; phiên bản DOC-04 | đạt | |
| 7 | truy-vet, thong-ke | `07-truy-vet.txt`, `07-thong-ke.txt` | đạt (lỗi còn lại không thuộc DOC-07) | Sau: 2 lỗi (A3 DOC-16, B4), 1 cảnh báo E1; **C6 = 0**, hết A3 thiếu DOC-07 |
| 8 | Thuật ngữ mới | — | đạt | không có từ mới |
| 9 | Nợ tài liệu | mục 8 Phê duyệt ▸ full, `ghi-chu/chung/no-tai-lieu.md` | đạt | mvp: giữ tiêu đề + nợ; đã thêm dòng DOC-07 vào no-tai-lieu |
| 10 | Bộ nhớ, đánh `xong` | `ghi-chu/nhanh/BA/dang-lam.md` | đạt | Không tự `ok` |

## 6. Kết quả số
| Module | AC |
|---|---:|
| MENU | 66 |
| DON | 188 |
| TT | 108 |
| CA | 118 |
| KHO | 143 |
| **Cộng AC** | **623** |
| AC-NFR | 28 |

## 7. Đủ bằng chứng chưa
- [x] Mọi bước bắt buộc có dòng ở mục 3
- [x] `truy-vet.js`: hết lỗi thiếu DOC-07; hết C6
- [x] Không có mật khẩu / dữ liệu cá nhân thật (mật khẩu ví dụ trong AC-NFR là giả)
- [x] Ghi chú việc trỏ `bang-chung/BA-07/`
- [x] Người dùng `ok` BA-07 (chat 2026-12-08; xem 08-ok-doc07.md)

## Phiên tiếp (2026-12-08, sau khi dừng vì giới hạn lượt)
- Kiểm lại: 651 dòng ID không trùng, đánh số liên tục từng module; 623 AC đều có kịch bản, mỗi kịch bản đúng một "Khi"; không ô Duyệt nào `ok`.
- Thêm bảng "Duyệt ý chính" (5 dòng, trống) ở đầu DOC-07; thêm dòng DOC-07 vào `ghi-chu/chung/no-tai-lieu.md`; gộp `ghi-chu/nhanh/BA/tom-tat.md` (≤ 20 dòng).
- Chạy lại script, ghi lại `07-truy-vet.txt`, `07-thong-ke.txt` bằng UTF-8 (bản trước là UTF-16). Kết quả: 2 lỗi, 1 cảnh báo (không thuộc DOC-07).
- Không sửa DOC-06 (đã `ok`); tham chiếu FR → AC xem ở `tai-lieu/ma-tran-truy-vet.md` (script sinh).
