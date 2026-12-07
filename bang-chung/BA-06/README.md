# Bằng chứng — BA-06: DOC-06 SRS phần mềm quản lý bán hàng quán HIÊN

| Việc | Quy trình | Ngày bắt đầu | Ngày xong | Mô hình đã dùng | Người duyệt |
|---|---|---|---|---|---|
| BA-06 | viết tài liệu | 2026-12-05 | chưa (chờ duyệt) | Opus (subagent, mọi bước) | người dùng (`ok` ở bảng việc) |

> Quy ước bằng chứng: `quy-tac/quy-trinh/README.md` mục 4. Quy trình: `quy-tac/quy-trinh/viet-tai-lieu.md`.

## 1. Phạm vi
- ID liên quan: DOC-06 (mới); MENU/DON/TT/CA/KHO/KH-FR (193), NFR (16); nguồn: 32 UC (DOC-05 0.6), BR (DOC-04 0.6),
  BRD và C / A (DOC-03 1.5), 20 SCR (DOC-19 0.7), CR-001 … CR-012 (DOC-18).
- Đầu vào đã `xong` và `ok`: BA-03 / BA-04 / BA-05 theo bảng việc (DOC-03 1.5, DOC-04 0.6, DOC-05 0.6, DOC-19 0.7 đã chốt).

## 3. Các bước

| Bước | Việc | Bằng chứng (file / link) | Kết quả (đạt / không) | Ghi chú |
|---|---|---|---|---|
| 1 | Đọc nguyên tắc | `quy-tac/BA/DOC-06-srs.md`, `mau/DOC-06-srs.md` | đạt | Chế độ mvp, bố cục phẳng; mục lõi 1, 3, 5, 7; checklist 14 mục |
| 2 | Đọc đầu vào theo ID | `02-xem-id.txt` | đạt | `truy-vet.js xem` 32 UC, C-001/002/003/005/006/007/008, A-001/002; BR, SCR, câu hỏi đọc thêm từ file |
| 3 | Câu hỏi mở | DOC-06 mục 7 | đạt | 13 câu mới (danh sách dưới). Câu 1–5 do đầu vào mâu thuẫn / thiếu, không chặn mục lõi |
| 4 | Viết bản nháp | `tai-lieu/DOC-06-srs.md` 0.1, `04-thay-doi.txt` | đạt | |
| 5 | Checklist | `05-checklist.md` | đạt | |
| 6 | Sửa mục không đạt | `05-checklist.md` lần cuối | đạt | Sửa B2 (CR-013) và E1 (Dễ dùng, nhanh, một số) rồi chạy lại |
| 7 | truy-vet, thong-ke | `07-truy-vet.txt`, `07-thong-ke.txt` | không (3 lỗi có từ trước) | Không lỗi nào thuộc DOC-06. Còn A3 thiếu DOC-07, DOC-16; B4 DON-BR-004 (đã huỷ, vẫn ở DOC-04). Cảnh báo: 140 C6 (FR Must chưa có AC, chờ DOC-07), 3 F1 (DOC-04, DOC-05 trỏ phiên bản cũ) |
| 8 | Thuật ngữ mới | `quy-tac/thuat-ngu-viet-tat.md` mục 10 | đạt | QR, px, MB, Sao lưu / Khôi phục, Đồng bộ dữ liệu, Topping, Nhóm tuỳ chọn gia giảm, Công thức thực |
| 9 | Nợ tài liệu | DOC-06 mục 8 | một phần | Dòng Nợ tài liệu đã có ở mục 8; chưa thêm vào `ghi-chu/chung/no-tai-lieu.md` (subagent không được sửa ghi-chu) |
| 10 | Bộ nhớ, đánh `xong` | — | bỏ qua | Người giao việc làm; chờ người dùng `ok` |

### Câu hỏi mở (DOC-06 mục 7)
1 ai được báo hết · 2 chặn hay nhắc báo cuối ngày · 3 lý do làm lại luôn bắt buộc · 4 món tạm khi thiếu công thức ·
5 báo cáo ngày chưa có CR · 6 tài khoản nhận chuyển khoản · 7 in hoá đơn · 8 con số NFR · 9 nhắc bàn ngồi lâu ·
10 lượng gợi ý mua · 11 cách đánh dấu topping · 12 hạn điểm, phần thưởng mặc định · 13 cách hiểu DOC-05 câu 33.

## 6. Chưa làm được / rủi ro
| # | Nội dung | Vì sao | Đề xuất | Cần người dùng quyết? |
|---|---|---|---|---|
| 1 | Dòng nợ tài liệu mục 8 DOC-06 chưa vào `ghi-chu/chung/no-tai-lieu.md` | không được sửa ghi-chu | người giao việc thêm | không |
| 2 | Mâu thuẫn giữa DOC-04, DOC-05, DOC-19 (câu 1–5 mục 7) | không được sửa tài liệu đầu vào | trả lời câu hỏi rồi mở CR | có |
| 3 | Thuật ngữ "Mức cho phép" còn nhắc PIN (đã bỏ PIN) | không được giao sửa dòng cũ | sửa thành "cần lý do" | không |
| 4 | Chạy script đã ghi lại `tai-lieu/ma-tran-truy-vet.md`, `thong-ke/ket-qua.json`, khối tự động `dang-lam.md` | script tự sinh | giữ | không |

## 7. Đủ bằng chứng chưa
- [x] Mọi bước bắt buộc có dòng ở mục 3
- [x] File bằng chứng là kết quả nguyên văn của lần chạy cuối
- [ ] `truy-vet.js` 0 lỗi — còn 3 lỗi có từ trước, không thuộc DOC-06
- [x] Không có mật khẩu, khoá, token, dữ liệu cá nhân thật
- [ ] Ghi chú của việc trong bảng việc trỏ tới `bang-chung/BA-06/` — người giao việc làm

## Phiên chính
- Đã thêm dòng nợ tài liệu, nhật ký, tóm tắt, bảng việc (ghi-nho.py). Kiểm lại truy-vet: 3 lỗi có từ trước. Phiên chính không đọc toàn văn 193 FR.

## Bản 0.2 (2026-12-05) — theo trả lời 13 câu mục 7
- Đầu vào: trả lời của chủ quán (chat 2026-12-05) do người giao việc chuyển, kèm cách hiểu câu 1, 2, 7, 12.
- DOC-06 0.1 → 0.2 (bản cũ: `DOC-06-0.1.md`); DOC-18 0.2 → 0.3 (bản cũ: `DOC-18-0.2-truoc.md`), thêm CR-013 … CR-023 Proposed, mỗi thay đổi một CR (quy tắc DOC-18: không gộp yêu cầu không liên quan).
- Chi tiết: `04-thay-doi.txt` (phần 0.2), `05-checklist.md` (phần 0.2). Script sửa: chạy từ scratchpad, không lưu vào dự án.
- Truy vết lần cuối: `07-truy-vet.txt`, `07-thong-ke.txt`. Lỗi: 3, đều có từ trước (A3 ×2, B4). Cảnh báo mới: 6 C5 (FR in phiếu, báo cáo ngày chưa có UC/BRD, chờ CR-017, CR-019); C6 tăng lên 146.
- Còn mơ hồ: câu 1 (mở bán lại có cần quyền không), câu 12 (ai chọn món thưởng); Duyệt để trống. Câu mới 14-17.
- Không sửa DOC-03/04/05/19, prototype, bảng việc, ghi-chu.

## Áp CR-013 … CR-023 (2026-12-07)
- Đầu vào: chủ quán trả lời trong chat 2026-12-07 "Duyệt tất cả" (người giao việc chuyển): CR-013 … CR-023 Approved; câu 1, 12 (và 14–17) mục 7 DOC-06 duyệt.
- Bản trước: `truoc-ap-cr013-023/`. Chi tiết thay đổi: `04-thay-doi.txt` (phần 2026-12-07); kiểm: `05-checklist.md` (phần cuối).
- ID mới: DON-BRD-006, TT-BRD-005; DON-BR-009, TT-BR-006; DON-UC-006, TT-UC-004, TT-UC-005.
- Truy vết lần cuối: `07-truy-vet.txt`, `07-thong-ke.txt`. Lỗi 3 (A3 ×2, B4 DON-BR-004, có từ trước). Cảnh báo: C6 ×146 (chưa có AC, dự kiến), C10 ×3 (UC mới chưa có màn), F1 ×2 (DOC-19 trỏ DOC-04/05 0.6).
- Không sửa DOC-19, prototype, bảng việc, ghi-chu. Script chạy từ scratchpad. Chạy thong-ke.js tự sinh lại `ma-tran-truy-vet.md`, `ket-qua.json`, phần số của `dang-lam.md`.
