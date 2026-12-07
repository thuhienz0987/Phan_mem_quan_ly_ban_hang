# Bằng chứng BA-04 (DOC-05) — chờ phiên chính đánh dấu

| Bước | Kết quả |
|---|---|
| 1 Nguyên tắc | quy-tac/BA/DOC-05-use-cases.md, mẫu mau/DOC-05-use-cases.md, chế độ mvp (CLAUDE.md dự án). Mục lõi: 1, 2 (+ bảng phủ), 4, 5; mục 3 là full |
| 2 Đầu vào theo ID | 02-xem-id.txt: 24 BRD, 5 BR, C-002, C-003 đều ở DOC-03 phiên bản 1.0 (baseline). Đọc thêm khảo sát ghi-chu/chung/khao-sat-2026-12.md |
| 3 Câu hỏi mở | DOC-05 mục 5, 11 câu. Không câu nào chặn mục lõi (mỗi câu đã có cách viết tạm hoặc đề xuất) |
| 4 Bản nháp | tai-lieu/DOC-05-use-cases.md 0.1 Draft: thêm 4 ACT, 25 UC (12 Must đầy đủ, 13 Should/Could rút gọn), bảng phủ 24 BRD. Tài liệu mới nên không có 04-thay-doi.txt riêng (người giao việc chỉ cho ghi README, 02, 05, 07) |
| 5, 6 Checklist | 05-checklist.md: mục lõi đạt hết |
| 7 Truy vết | 07-truy-vet.txt. Gọi phanTichTruyVet qua thư viện để không ghi đè tai-lieu/ma-tran-truy-vet.md (ngoài phạm vi được ghi). 0 lỗi do DOC-05. 34 lỗi còn lại: 3 lỗi A3 (DOC-06, 07, 16 chưa viết) và 31 lỗi B4 ở DOC-04 (BA-03 đang viết, BR mới chưa đăng ký ở DOC-03). 12 cảnh báo C4: UC Must chưa có FR vì DOC-06 chưa viết (BA-06). Chưa chạy thong-ke.js vì nó ghi dang-lam.md (không được sửa) |
| 8 Thuật ngữ | Không có từ viết tắt mới (ACT, UC, AF, EF, VietQR, PIN, TBD đã có trong quy-tac/thuat-ngu-viet-tat.md) |
| 9 Nợ tài liệu | Bỏ mục 3 "Sơ đồ use case ▸ full" (chế độ mvp). Cần phiên chính thêm vào ghi-chu/chung/no-tai-lieu.md (việc này không được sửa ghi-chu) |
| 10 Bộ nhớ, xong | Không làm trong subagent: phiên chính cập nhật dang-lam, ghi-chu; người dùng đặt ok |

Làm bởi subagent (Opus) theo giao việc của phiên chính, 2026-12-03.
