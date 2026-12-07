# Bằng chứng BA-03 (DOC-04 quy tắc nghiệp vụ) — chờ CR đăng ký BR, chưa đánh xong

| Bước | Kết quả |
|---|---|
| 1 Nguyên tắc | quy-tac/BA/DOC-04-business-rules.md, chế độ mvp; mục lõi 1, 2, 3 (Must), 5; checklist mục 7 |
| 2 Đầu vào theo ID | 02-xem-id.txt (5 BR, 21 BRD của DOC-03 1.0 baseline); thêm khảo sát ghi-chu/chung/khao-sat-2026-12.md và ý tưởng gốc chủ quán |
| 3 Câu hỏi mở | DOC-04 mục 5: 17 câu. Không câu nào chặn mục lõi; câu 17 (CR đăng ký BR mới) chặn việc hết lỗi B4 |
| 4 Bản nháp | tai-lieu/DOC-04-business-rules.md 0.1: 36 BR (5 đã đăng ký, 31 mới), 22 khối chi tiết Must, 14 dòng gọn Should/Could, 2 bảng quyết định. Không có 04-thay-doi.txt riêng (tài liệu mới, số ID ở đây) |
| 5, 6 Checklist | 05-checklist.md (lần cuối, sửa 2 chỗ) |
| 7 Truy vết | 07-truy-vet.txt (lần cuối, đã có DOC-05 0.1 của BA-04 chạy song song): 34 lỗi, 12 cảnh báo. Gắn DOC-04: 31 lỗi B4 (BR mới chưa đăng ký ở DOC-03 mục 7), 0 cảnh báo. Còn lại 3 A3 (DOC-06/07/16 chưa viết); 12 cảnh báo C4 thuộc DOC-05 (chưa có FR). DOC-05 chỉ dẫn chiếu 5 BR đã đăng ký, không lỗi B2. Chạy qua `phanTichTruyVet` không ghi ma trận (giới hạn quyền ghi). Chưa chạy thong-ke.js (ghi thong-ke/ket-qua.json, ngoài phạm vi ghi) |
| 8 Thuật ngữ | Không thêm vào quy-tac (không được sửa). Từ đề nghị thêm: Đơn vị gốc, Hệ số quy đổi, Lô (trái cây), Tồn tính / Tồn đếm, Mức cho phép, Ly 0đ, Lỗi tạm thời, Trả sau, Người chịu trách nhiệm |
| 9 Nợ tài liệu | DOC-04 mục 3.2 (chi tiết Should/Could viết gọn), mục 6 (nhật ký thay đổi). Chưa ghi vào ghi-chu/chung/no-tai-lieu.md |
| 10 Bộ nhớ | Không làm (giao việc không cho sửa dang-lam, ghi-chu). Phiên chính cập nhật |

Vì sao chưa đủ điều kiện `xong`: còn 31 lỗi B4. Cách hết lỗi: mở CR (DOC-18) thêm 31 BR vào DOC-03 mục 7 (DOC-03 lên 1.1), hoặc người dùng chọn bỏ bớt BR mới.

Làm bởi subagent (Opus) theo giao việc của phiên chính, 2026-12-03.

## Lần 2 — DOC-04 0.2 (2026-12-03): áp phần chủ quán tự sửa + YC1–YC5

| Bước | Kết quả |
|---|---|
| Đầu vào | DOC-04-nguoi-dung-sua.md (bản chủ quán sửa, giữ nguyên chữ); YC1–YC5 trong chat; DOC-05 0.1 (chỉ đọc) |
| Bản nháp | tai-lieu/DOC-04-business-rules.md 0.2: thêm KHO-BR-015, MENU-BR-006, DON-BR-006, DON-BR-007, DON-BR-008, CA-BR-005; DON-BR-004 [HUỶ]; câu hỏi mới 18–27 |
| Thay đổi | 04-thay-doi-0.2.txt (chủ quán sửa gì, mâu thuẫn, Claude đổi gì, việc cho DOC-05, CR cho DOC-03) |
| Checklist | 05-checklist.md (thêm lần 0.2) |
| Truy vết | 07-truy-vet-0.2.txt: DOC-04 37 lỗi B4 (36 BR mới + DON-BR-004 [HUỶ] script vẫn đếm), 0 cảnh báo. Không ghi ma trận |

Vẫn chưa đủ điều kiện `xong`: còn lỗi B4 (chờ CR DOC-03) và câu hỏi 18–27.

## Lần 3 — DOC-04, DOC-05 0.3 và DOC-18 0.1: áp câu 18–27, cột Duyệt

Thay đổi: 04-thay-doi-0.3.txt. Truy vết: 07-truy-vet-truoc-0.3.txt, 07-truy-vet-0.3.txt (40 lỗi trước và sau). Tác động CR: 08-anh-huong-0.3.txt.
Checklist mục 7 của DOC-18 chưa đạt hết: tác động chỉ có ước lượng công sửa tài liệu; việc `ok` bị ảnh hưởng (BA-02) chưa trả lại trong bảng việc.
Vẫn chưa đủ điều kiện `xong`: CR-001 chưa áp vào DOC-03; câu hỏi 28–34 còn mở.

## Đóng việc (2026-12-04)
- Chủ quán yêu cầu đóng BA-03 trong chat. DOC-04 0.4, mọi quy tắc và câu hỏi đã ok.
- 05-checklist.md mục "Lần 0.4"; 07-truy-vet-dong.txt, 07-thong-ke-dong.txt.
- Thuật ngữ (bước 8): các từ đề nghị đã có trong quy-tac/thuat-ngu-viet-tat.md. Nợ tài liệu (bước 9): đã ghi.
- Lỗi còn lại, không do DOC-04: A3 x3 (DOC-06, 07, 16 chưa viết); B4 DON-BR-004 là quy tắc [HUỶ] mà script vẫn đếm.
- Cảnh báo: C4 (UC chưa có FR, chờ DOC-06).
