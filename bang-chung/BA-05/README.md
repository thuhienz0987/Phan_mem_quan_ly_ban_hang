# Bằng chứng BA-05 (DOC-19 prototype)

| Bước | Kết quả |
|---|---|
| 1 Nguyên tắc | quy-tac/BA/DOC-19-prototype.md (ở khung chuẩn), chế độ mvp |
| 2 Đầu vào | DOC-05 0.4 (luồng chính, AF / EF của UC Must), DOC-04 0.4; đọc bằng script trích, không dùng `truy-vet.js xem` |
| 3 Câu hỏi | DOC-19 mục 7: 5 câu; câu 2, 3, 4 có thể đổi danh sách màn hình |
| 4 Bản nháp | tai-lieu/DOC-19-prototype.md 0.1, tai-lieu/prototype/index.html; sinh bằng sinh-doc19.py (18 SCR mới) |
| 5, 6 Checklist | 05-checklist.md |
| 7 Truy vết | 07-truy-vet.txt, 07-thong-ke.txt. 4 lỗi có từ trước (A3 DOC-06/07/16; B4 DON-BR-004 đã huỷ) |
| 8 Thuật ngữ | Không có từ mới |
| 9 Nợ tài liệu | Mục 6 |
| Xem thử | Trình duyệt rộng 1024 px: mở màn bán hàng, thu tiền, tính tiền thối đúng; không màn nào tràn ngang; không lỗi console. Chưa thử cỡ điện thoại, chưa bấm hết mọi nút |

Phiên chính (Sonnet) tự làm, không giao subagent Opus.

## Bản 0.2 (2026-12-04)
- Hộp nổi thu tiền, co giãn mọi cỡ; bản 0.1 lưu ở DOC-19-0.1.md, prototype-0.1.html.
- Thử rộng 320, 768, 1024, 1920 px: không màn nào tràn ngang; hộp nổi ở 320 px nằm trong khung (8..312). Ảnh chụp khi giả lập cỡ bị cắt nên 320 px kiểm bằng số đo, chưa nhìn bằng mắt; chưa thử máy thật.

## Bản 0.3 (2026-12-04)
- Theo chat: ô chọn tô nổi, hộp chọn riêng từng món (DON-SCR-004), cấu hình tuỳ chọn theo món, hộp nổi, hàng chờ và cách pha hai khung, ảnh món. v03.py, sua-0.3.py; bản 0.2 lưu DOC-19-0.2.md, prototype-0.2.html.
- Thử: thêm 2 món với lựa chọn khác nhau ra 60.000đ, mở lại dòng giữ đúng lựa chọn; ảnh 16,06 MB lưu thành 0,80 MB; file hỏng báo lỗi; 19 màn không tràn ngang ở 320, 768, 1024 px; không lỗi console.
- Chưa thử: 1920 px, máy thật, thêm / bỏ nhóm tuỳ chọn bằng tay. Ảnh chỉ giữ trong trình duyệt, tải lại là mất.

## Bản 0.4 (2026-12-04)
- Ô chọn lý do + ô Khác, nút mở khi đủ; danh sách theo CA-SCR-005 (theo CA-BR-005, không thêm quy tắc). v04.py; bản 0.3 lưu DOC-19-0.3.md, prototype-0.3.html.
- Thử: làm lại (Khác chưa nhập thì nút mờ), lệch quỹ, tặng (thiếu lý do không thêm được), thêm lý do mới hiện ở màn ghi chi, trả sau; 19 màn không tràn ở 320 px; không lỗi console. Chưa bấm thử huỷ đơn, tiền đầu ca, đối soát, thiếu nguyên liệu.

## Bản 0.5 (2026-12-04)
- Đăng nhập tài khoản + mật khẩu thay PIN (CR-011, Proposed). v05.py; bản 0.4 lưu DOC-19-0.4.md, prototype-0.4.html; DOC-04, 05, 18 trước sửa ở truoc-cr011/.
- Đánh hỏi lại: CA-BR-002, CA-BR-007 (DOC-04); CA-UC-001, 002, 003, TT-UC-001 (DOC-05).
- Thử: nút mở ca và tạo tài khoản chỉ mở khi đủ độ dài; tên tự viết hoa; 19 màn không tràn ở 320 px; không lỗi console. Sửa lỗi ô tích bị phóng to (có từ 0.3).

## Áp CR-009, 010, 011 (2026-12-04)
- Chủ quán "Duyệt cả 3". DOC-03 1.4 (C-008, MENU-BRD-007, MENU-BR-008, CA-BR-008); DOC-04, DOC-05 0.5; 6 mục hỏi lại trở về ok; DOC-19 0.6. ap-cr.py; bản trước: truoc-ap-cr009-011/.
- truy-vet: 4 lỗi có từ trước. Không chạy lại checklist đọc cho DOC-03/04/05.

## Rà trả lời của chủ quán (2026-12-04)
- Câu 2–8 ok; câu 1, ý chính 1–4, 19 dòng màn hình, cổng chốt còn trống. Bản đã trả lời: DOC-19-chu-quan-tra-loi.md. CR-012 Proposed (them-cr012.py). Prototype chưa vẽ theo câu 5–8.

## Bản 0.7, CR-012 (2026-12-04)
- ap-cr012.py, v06.py, sua-0.7.py; bản trước: truoc-cr012/, prototype-0.6.html. Mục 7–8 DOC-19 giữ nguyên (đã so).
- Thử: tên "đỗ lan 1" thành DOLAN1; nút con mắt; chi 10.000.000 không đòi duyệt, 10.000.001 đòi duyệt; 5 ảnh chỉ nhận 4; 20 màn không tràn ở 320 px. Lỗi JS do ô duyệt trùng class "ask" đã sửa, bản v=8 không có lỗi mới.
- Chưa thử: máy thật; khoá 15 phút và mở khoá chỉ là thông báo mẫu. truy-vet: 4 lỗi có từ trước. Không chạy lại checklist đọc.

## Chốt (2026-12-04)
- "Chốt DOC-19": ghi mục 8, ý chính 1–4 và câu 1 ok. Bản chốt: DOC-19-0.7-da-chot.md, prototype-0.7-da-chot.html (chot.py).

## Bản 0.8, CR-013..023 (2026-12-07)
- v07.py, sua-0.8.py; bản trước: truoc-0.8/. 23 màn (thêm DON-SCR-005 mẫu phiếu, TT-SCR-003 báo cáo ngày, TT-SCR-004 tài khoản nhận). Mục 7–8 và dấu ok ý chính giữ nguyên.
- Thử: mẫu phiếu xem trước đổi theo chữ; tài khoản nhận nhận đủ 3, từ chối thứ 4, trùng, trống; báo cáo ngày 3 trạng thái; chọn chuyển khoản mới hiện tài khoản nhận; lý do làm lại bị khoá; 23 màn không tràn ở 320 px; không lỗi console. Chưa thử máy thật, in thật.
- Cần chốt lại 0.8 (cổng mục 8 đang ghi bản 0.7).

## Giao diện gọn hơn, có icon (2026-12-07)
- v08.py: icon nét mảnh cho menu và nút, nút bo góc, nút xoá màu đỏ, thẻ và hộp nổi có bóng; bản trước: prototype-0.8a.html. Không đổi chức năng, không đổi danh sách màn.
- Thử: 1024 px và 390 px nhìn bằng mắt, 23 màn không tràn ngang ở 390 px, không lỗi console. Chưa thử 320 px lại, máy thật.

## Màn Tổng quan quán (2026-12-07)
- v09.py, them-cr025.py. DON-SCR-006: 12 bàn trống / có khách, số phút, tiền; số liệu nhanh; cần chú ý; bấm bàn để ghi thêm đơn hoặc đánh dấu trống. Màn Bán hàng tô màu bàn có khách. Ưu tiên đang Should, đề xuất Must (CR-025).
- Thử: đánh dấu trống giảm số bàn; thu tiền ở bàn trống thì bàn thành có khách; 24 màn không tràn ở 390 px; không lỗi console. Dữ liệu bàn là dữ liệu giả.

## Bản 0.9, CR-024, CR-025 (2026-12-07)
- v10.py (index.html) và v10-doc.py (DOC-19) sửa trực tiếp, không chạy sinh-doc19.py; bản trước: truoc-0.9/ (DOC-19, index.html, DOC-18). Số màn vẫn 24.
- DON-SCR-001: chọn nhiều bàn (ghép bàn), bàn có khách tô màu + số phút, khung chọn nhóm khi bàn có khách (gọi thêm / nhóm mới ngồi chung), nút "Nhóm X về", nút Tổng quan. DON-SCR-006: Must, màn chỉ xem (12 bàn, chờ pha, chưa thu, ca và tiền mặt dự kiến, món hết, nguyên liệu sắp hết để trống), bấm bàn xem nhóm, ghi đơn, nhóm về, mở lại (mẫu).
- Đổi `hỏi lại` (DOC-19): Duyệt ý chính #1 (mục 2) và #4 (mục 5). Giữ ok: #2, #3, câu hỏi 1–8.
- Thử trong trình duyệt: chưa chọn nhóm khi bàn có khách thì chặn sang thu tiền; chọn nhóm mới thì bàn 4, 5 ghép một nhóm; nhóm còn đơn chưa thu bấm về thì báo chặn; nhóm về, bàn thành trống, bàn còn nhóm khác vẫn Có khách; 390 px không tràn ngang cả 2 màn; không lỗi trang (lỗi console chỉ do xem thử từ file, không phải lỗi của trang). Chưa thử máy thật, 320 px.
- truy-vet: 3 lỗi (không đổi), cảnh báo 168 → 165 (hết C10 DON-UC-007, hết 2 F1 của DOC-19; sửa thêm DOC-06 mục 1 "Dựa trên DOC-19 0.9"). Kết quả: 09-truy-vet-truoc/sau.txt, 09-thong-ke-truoc/sau.txt.

## Bản 0.11, CR-026 (2026-12-07)
- v11.py (index.html) và v11-doc.py (DOC-19, tham chiếu ở DOC-06, trạng thái CR-026 ở DOC-18) sửa trực tiếp, không chạy sinh-doc19.py; bản trước: truoc-0.11/ (DOC-19, index.html, DOC-06, DOC-18, tom-tat.md, README.md). Số màn vẫn 24.
- Prototype: công tắc vai (Nhân viên / Nhân viên có việc 14 / Quản trị) ở đầu menu; mở thẳng bằng `index.html?vai=nv|v14|qt#ID`. Vai Nhân viên không thấy đơn giá nhập, cột giá trị, chênh quy ra tiền (lớp `.tien`); báo cáo ngày chỉ đủ khi vai Quản trị.
- Màn đổi: CA-SCR-003 (việc 14 "xem tiền vốn", mặc định không tích), KHO-SCR-001 (thêm dòng nhập, xem phiếu cũ, sửa tổng tiền bằng dòng điều chỉnh + lý do), KHO-SCR-002 (bảng đã ghi, cột giá trị), KHO-SCR-003 (danh sách số đếm chờ xác nhận), TT-SCR-002 (bảng số lượng, nhắc chưa đếm, nhắc Chờ pha, xem trước báo cáo ca), TT-SCR-003 (theo vai), DON-SCR-006 (chữ mục 5). Thêm loại lý do "Chênh số đếm khi chốt ca" (CA-SCR-005).
- Đổi `hỏi lại` (DOC-19): ý chính #4. Giữ ok: #1, #2, #3, câu hỏi 1–8.
- Thử trong trình duyệt (máy chủ cục bộ, 1024 px và 390 px): 3 vai × 7 màn không tràn ngang; vai Nhân viên không có phần tử tiền vốn nào hiển thị; thêm dòng nhập, xem phiếu cũ, sửa tổng tiền (nút ghi mờ tới khi chọn lý do), xác nhận số đếm (thiếu lý do thì báo lỗi), nhắc chưa đếm khi Chốt ca (không chặn), báo cáo ngày theo vai; không lỗi console. Chưa thử: 320 px, máy thật.
- truy-vet: 3 lỗi (không đổi), cảnh báo 176 → 174 (hết 2 F1 của DOC-19). Kết quả: 11-truy-vet-truoc/sau.txt, 11-thong-ke-truoc/sau.txt.
