# Checklist duyệt DOC-07 — BA-07 (2026-12-08)

Theo `quy-tac/BA/DOC-07-acceptance-criteria.md` mục 7. Chế độ mvp → chỉ mục lõi.

| # | Kiểm tra | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Bảng đầu có đủ: phiên bản, ngày, trạng thái, việc, chế độ | đạt | 0.1, 2026-12-08, Draft, BA-07, mvp |
| 2 | Mỗi AC trỏ đúng một FR (hoặc một NFR với AC-NFR) có thật | đạt | truy-vet 0 lỗi C7 |
| 3 | Bảng phủ: mọi FR mức Must có ít nhất 1 AC đúng và 1 AC sai | đạt | C6 = 0 (trước: 174) |
| 4 | Mọi BR mức Must được kiểm điều kiện đúng, sai, ngoại lệ; có mốc số thì có giá trị biên | một phần | Nhiều biên đã có; chỗ thiếu ghi câu hỏi mở mục 7 |
| 5 | Mọi kịch bản có dữ liệu cụ thể, chỉ một "Khi", "Thì" quan sát được | đạt (tự kiểm partial) | Subagent đã script-check từng module |
| 6 | Thông báo trong "Thì" khớp đúng chữ với DOC-19 | một phần | Chỗ lệch DOC-06/DOC-19 → câu hỏi mở |
| 7 | Mỗi NFR mức Must có AC-NFR với ngưỡng và cách đo giống NFR | đạt | 28 AC-NFR phủ 16 NFR; C9 không báo |
| 8 | Có DoD | đạt | Mục 6 |
| 9 | Mọi TBD có câu hỏi ở mục 7 | đạt | 118 câu hỏi mở; Duyệt trống |
| 10 | ID đúng dạng, không trùng, không nhảy số theo module | đạt | MENU 66, DON 188, TT 108, CA 118, KHO 143; AC-NFR 28 |
| 11 | AC mức Should / Could cũng có kịch bản | bỏ (full) | mvp |
| 12 | Người ký ở mục 8 khớp RACI DOC-02 | bỏ (full) | Có dòng nợ tài liệu |
| 13 | Mục full bị bỏ thì giữ tiêu đề + nợ tài liệu | đạt | Mục 8 |

## Truy vết sau khi viết
- Trước: 3 lỗi (A3 DOC-07, A3 DOC-16, B4), 175 cảnh báo (chủ yếu C6).
- Sau: 2 lỗi (A3 DOC-16, B4 DON-BR-004 — có từ trước), 1 cảnh báo E1 (DOC-06, có từ trước).
- Hết lỗi thiếu DOC-07. Hết cảnh báo C6 (FR Must thiếu AC).
