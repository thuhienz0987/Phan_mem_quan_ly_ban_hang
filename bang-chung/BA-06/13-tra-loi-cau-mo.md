# BA-06 bước 13 — Trả lời câu còn mở sau CR-026 (2026-12-08)

Nguồn: chủ quán trả lời trong chat 2026-12-07 (5 câu: DOC-04 câu 46–48, DOC-06 câu 19, 20).
Cách làm: script `13-ap.py` đọc bản sao lưu `13-truoc/` và ghi ra `tai-lieu/` (chạy lại được). Không chạy `bang-chung/BA-05/sinh-doc19.py`; DOC-19 và `prototype/index.html` sửa trực tiếp như `v11.py`. Không sửa plan thư mục cha, không commit.

## Trả lời (ghi vào bảng câu hỏi mở, Duyệt `ok`)

| Câu | Trả lời của chủ quán | Hệ quả |
|---|---|---|
| DOC-04 46a | "có": chênh khác 0 trong mức vẫn bắt lý do | KHO-BR-019 THEN; TT-UC-002 bước 5d; TT-FR-028 bỏ "đề xuất" |
| DOC-04 46b | "đúng": chỉ lấy số đếm mới nhất | KHO-BR-019, KHO-UC-004 AF-4, KHO-FR-055 bỏ "đề xuất" |
| DOC-04 46c | "không": không chấp nhận "vẫn cho đếm và chốt ca" | Còn món Chờ pha thì chặn đếm và chốt ca: KHO-BR-019 UNLESS, TT-UC-002 bước 2 + AF-6, TT-FR-030 (Should → Must), TT-SCR-002 |
| DOC-04 47 | "có": khoản chi, lệch quỹ, chuyển khoản cần kiểm vẫn cần việc 16 | TT-BR-006, TT-UC-004, TT-FR-025 bỏ "đề xuất" |
| DOC-04 48 | "có": KHO-UC-007 ở lại đợt 2 | Không đổi (KHO-UC-007, KHO-FR-050 đã ở đợt 2) |
| DOC-06 19 | "nếu ảnh hưởng thì phải tính lại, nhưng chỉ cho phép sửa khi phiếu đó sản phẩm chưa được sử dụng thôi" | Sửa tổng tiền dòng nhập chỉ khi lô chưa dùng, giá lô tính lại: KHO-BR-001, CA-BR-010, CA-BR-003; KHO-UC-001 AF-4, EF-2, EF-3 mới; KHO-FR-057, KHO-FR-010; KHO-SCR-001 |
| DOC-06 20 | "đúng": lô đang dùng tại giờ đếm | KHO-UC-004 bước 4, KHO-FR-056 |

## Phiên bản

| Tài liệu | Trước | Sau |
|---|---|---|
| DOC-04 | 0.9 | 0.10 |
| DOC-05 | 0.10 | 0.11 |
| DOC-06 | 0.7 | 0.8 |
| DOC-19 | 0.11 | 0.12 (md + prototype/index.html) |
| DOC-18 | 0.6 | 0.6 (mục 1 thêm dòng 2026-12-08; CR-026: "Câu hỏi còn mơ hồ", "ID đã cấp khi áp", "Trạng thái") |

## Duyệt

- Mục `ok` bị đổi: không có (không mục `ok` nào bị sửa nội dung; không mục `ok` nào thành trống).
- Mục đã `hỏi lại` (CR-026), nay thêm lý do: DOC-04 KHO-BR-001, CA-BR-003; DOC-05 TT-UC-002, KHO-UC-001, KHO-UC-004; DOC-06 KHO-FR-010; DOC-19 ý chính #4.
- Mục `hỏi lại` chỉ bỏ chữ "đề xuất" (lý do giữ): DOC-04 TT-BR-006; DOC-05 TT-UC-004; DOC-06 TT-FR-025.
- Mục Duyệt trống, sửa nội dung, giữ trống: DOC-04 KHO-BR-019, CA-BR-010; DOC-06 TT-FR-028, TT-FR-030, KHO-FR-055, 056, 057; DOC-19 KHO-SCR-001, TT-SCR-002 (mục 2).
- Mục mới: DOC-05 KHO-UC-001 EF-3 (luồng, không có cột Duyệt); dòng phủ KHO-UC-001 EF-3 ở DOC-06 3.2 và DOC-19 bảng phủ; dòng chi tiết TT-FR-030 ở DOC-06 3.3.
- Đã kiểm, không đổi: CA-FR-036 (ẩn tiền vốn; giá lô tính lại vẫn ẩn với người không có việc 14), KHO-FR-050, DOC-03 (KHO-BRD-009 không nói tới món Chờ pha).

## Số FR (DOC-06 3.1)

TT: Must 25 → 26, Should 2 → 1. Cộng: Must 173 → 174, Should 29 → 28, tổng 225 không đổi.

## Kiểm tra

- Trước: `13-thong-ke-truoc.txt`, `13-truy-vet-truoc.txt`: 3 lỗi, 174 cảnh báo.
- Sau: `13-thong-ke-sau.txt`, `13-truy-vet-sau.txt`: 3 lỗi (cũ: A3 DOC-07, A3 DOC-16, B4 DON-BR-004), 175 cảnh báo. Thêm 1 × C6 TT-FR-030 (FR Must chưa có AC, như mọi FR Must khác). Không thêm lỗi.
- Phân tích tác động: `13-anh-huong.txt` (TT-FR-030, KHO-BR-019, KHO-FR-057, KHO-BR-001).
- Prototype (server cục bộ `.claude/launch.json` "prototype", 2026-12-08), không lỗi console:
  - KHO-SCR-001, 1024 px và 390 px (vai nv, v14): phiếu 02/12 (đã dùng) nút "Sửa tổng tiền" khoá, hiện "Hàng của dòng này đã được dùng, không sửa được tổng tiền."; phiếu 06/12 (chưa dùng) sửa 312.000đ → 300.000đ: báo "Đã ghi dòng điều chỉnh tiền kèm lý do. Dòng cũ giữ nguyên. Giá lô đã tính lại.", đơn giá (chỉ v14/qt) 103đ/ml → 99đ/ml kèm "giá lô đã tính lại"; vai nv không thấy cột đơn giá. Không tràn ngang ở 390 px.
  - TT-SCR-002, 1024 px và 390 px: khung "Chưa đếm, chưa chốt ca được" hiện; ô số đếm và nút lý do khoá; bấm Chốt ca báo "Còn 2 món đang chờ pha. Pha xong hoặc huỷ món trước khi đếm và chốt ca."; bấm "Giả lập: đã pha xong hết" thì mở khoá, Chốt ca chuyển sang nhắc nguyên liệu chưa đếm như cũ. Không tràn ngang ở 390 px.

## Còn mơ hồ (ghi lại để hỏi chủ quán khi duyệt)

1. Câu 19 "phiếu đó sản phẩm chưa được sử dụng": tài liệu hiểu theo từng dòng nhập (mỗi dòng là một lô); dòng nào lô chưa bị trừ thì sửa được, dù dòng khác cùng phiếu đã dùng. Nếu chủ quán muốn khoá cả phiếu khi một dòng đã dùng thì đổi KHO-BR-001, KHO-FR-057, KHO-SCR-001.
2. "Đã dùng" hiểu là lô đã có bất kỳ dòng trừ nào (dùng theo công thức, ngoài công thức, hao hụt, huỷ, điều chỉnh đối soát).
3. Câu 46a: loại lý do "chênh số đếm khi chốt ca" vẫn để quản trị tắt được (mặc định bật) như đề xuất; chưa đưa vào nhóm luôn bắt buộc của CA-BR-005.
4. Câu 46c: chặn cả phần chốt quỹ (không chốt ca được) chứ không chỉ chặn bảng số lượng; kiểm ở bước 2 của TT-UC-002 cùng đơn chưa thu.
