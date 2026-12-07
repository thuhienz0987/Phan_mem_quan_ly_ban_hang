# Quy trình: viết / cập nhật tài liệu dự án (DOC-xx)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-12-01 | Review | C-15 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Nguyên tắc chung và quy ước bằng chứng: `quy-tac/quy-trinh/README.md`. Mẫu bằng chứng: `mau/bang-chung.md`.

## 1. Quy trình này để làm gì
- Viết một tài liệu dự án (`tai-lieu/DOC-NN-*.md`) đúng nguyên tắc, đúng mẫu, truy vết không lỗi.
- Để lại bằng chứng cho thấy tài liệu **đã được tự kiểm** trước khi người dùng duyệt.

## 2. Khi nào dùng, khi nào không
| Dùng | Không dùng |
|---|---|
| Viết mới một DOC-xx (bản nháp 0.x) | Sửa nguyên tắc / mẫu của khung (`quy-tac/`, `mau/`) → làm theo `CLAUDE.md` |
| Sửa tài liệu **chưa baseline** (chưa `ok`) | Sửa tài liệu **đã baseline** mà chưa có CR được duyệt → mở CR trước (mục 5) |
| Cập nhật tài liệu theo một CR đã `Approved` | Review cả bộ tài liệu BA ở cổng QC → dùng `quy-tac/BA/checklist-review-ba.md` |

## 3. Đầu vào
- Dòng việc trong bảng việc (ví dụ `BA-12`), các việc "Cần trước" đã `xong` và `ok`.
- Nguyên tắc của tài liệu: `quy-tac/NHANH/DOC-xx-*.md` (mục "Đầu vào", "Quy tắc viết", "Checklist duyệt").
- Mẫu: `mau/DOC-xx-*.md`.
- Các ID đầu vào, đọc bằng `node thong-ke/truy-vet.js xem ID`.
- Chế độ tài liệu (mvp / standard / maintain) và bố cục tài liệu ghi trong `CLAUDE.md` của dự án.

## 4. Các bước
| Bước | Làm gì | Ai / mô hình | Đầu ra | Bằng chứng bắt buộc | Dừng chờ duyệt? |
|---|---|---|---|---|---|
| 1 | Đọc nguyên tắc của tài liệu; ghi lại chế độ, mục lõi phải có, checklist sẽ dùng | Haiku | Danh sách mục phải viết | README bằng chứng: dòng bước 1 ghi tên file nguyên tắc và chế độ | không |
| 2 | Đọc đầu vào theo ID (`truy-vet.js xem ID…`); chỉ mở cả file khi thiếu | Haiku | Danh sách ID đầu vào và phiên bản tài liệu nguồn | `02-xem-id.txt` (đầu ra lệnh `xem`) | không |
| 3 | Thấy đầu vào mâu thuẫn, thiếu, hoặc cần quyết định phạm vi | Opus | Câu hỏi mở ghi trong tài liệu (mục "Câu hỏi mở") | README: danh sách câu hỏi | **có**, nếu câu hỏi chặn mục lõi |
| 4 | Viết bản nháp từ mẫu: giữ đúng thứ tự mục, bảng có ID thì cột đầu là ID, liên kết ở cột `Trace` | Opus (Haiku cho tài liệu chép bảng đơn giản) | `tai-lieu/DOC-NN-*.md` phiên bản 0.x | Tóm tắt thay đổi: `04-thay-doi.txt` (số ID thêm / sửa, hoặc `git diff --stat`) | không |
| 5 | Chạy checklist duyệt của tài liệu (trong nguyên tắc), từng mục ghi đạt / không và lý do | Opus | Bảng checklist có kết quả | `05-checklist.md`: bảng cột #, Kiểm tra, Kết quả, Ghi chú | không |
| 6 | Sửa các mục không đạt ở bước 5, chạy lại tới khi mục lõi đạt hết | Opus | Tài liệu đã sửa | `05-checklist.md` lần cuối | không |
| 7 | Chạy `node thong-ke/truy-vet.js` và `node thong-ke/thong-ke.js` | Haiku | 0 lỗi truy vết | `07-truy-vet.txt`, `07-thong-ke.txt` (đầu ra nguyên văn) | không |
| 8 | Từ viết tắt / thuật ngữ mới: thêm vào `quy-tac/thuat-ngu-viet-tat.md` với lời giải thích dễ hiểu | Haiku | Bảng thuật ngữ cập nhật | README: danh sách từ đã thêm (hoặc "không có từ mới") | không |
| 9 | Mục full bị bỏ: giữ tiêu đề, ghi dòng "Nợ tài liệu", thêm vào `ghi-chu/chung/no-tai-lieu.md` | Haiku | Nợ tài liệu được ghi | README: danh sách mục bỏ (hoặc "không bỏ mục nào") | không |
| 10 | Cập nhật bộ nhớ, đánh `xong` (README quy trình mục 6) | Haiku | Bảng việc cập nhật | Ghi chú việc có `bằng chứng: bang-chung/ID/` | **có**: chờ người dùng `ok` |

Bước 7 có **lỗi** thì không được đánh `xong`. **Cảnh báo** còn lại phải ghi lý do trong README bằng chứng
(ví dụ "FR chưa có AC: DOC-07 chưa viết, việc BA-09").

## 5. Sau baseline: đường CR
Tài liệu đã `ok` (baseline 1.0) thì **không sửa thẳng**. Thay vào đó:

| Bước | Làm gì | Ai / mô hình | Bằng chứng bắt buộc | Dừng chờ duyệt? |
|---|---|---|---|---|
| C1 | Mở CR trong DOC-18, trạng thái `Proposed`, ghi lý do và ID muốn đổi | Opus | Dòng CR trong DOC-18 | không |
| C2 | Phân tích tác động: `node thong-ke/truy-vet.js anh-huong ID…` | Haiku chạy, Opus đọc kết quả | `C2-anh-huong.txt` (nguyên văn) + tóm tắt trong CR | không |
| C3 | Trình CR cho người dùng | — | — | **có**: chỉ làm tiếp khi CR `Approved` |
| C4 | Sửa từng tài liệu bị ảnh hưởng theo bước 1–10 ở trên, tăng phiên bản (1.0 → 1.1; thay đổi lớn → 2.0) | Opus | Bằng chứng như mục 4 cho từng tài liệu | không |
| C5 | Tài liệu phía sau đã `ok` bị ảnh hưởng: đổi Duyệt thành `↩ trả lại`, ghi lý do | Haiku | Ghi chú các việc bị trả lại | không |
| C6 | Chạy lại `truy-vet.js` (0 lỗi), chuyển CR sang `Implemented`, chạy hồi quy truy vết theo checklist BA mục 2 | Opus | `C6-truy-vet.txt`, biên bản review phần bị ảnh hưởng | **có**: cổng QC |

## 6. Quy tắc
1. Viết **từ mẫu**, không tự đổi thứ tự mục hay tên cột (script đọc theo cột).
2. **Không bịa ID nguồn.** ID chưa có thì ghi `TBD` kèm câu hỏi mở, không tự đặt ID ở tài liệu khác.
3. Không viết dấu ngoặc nhọn trần ra ngoài cặp backtick (trình định dạng xoá như thẻ HTML).
4. Dữ liệu ví dụ trong tài liệu là dữ liệu giả.
5. Bằng chứng bước 5 là **bảng checklist có kết quả**, không phải câu "đã kiểm xong".

## 7. Checklist ngắn trước khi đánh `xong`
- [ ] Đã đọc nguyên tắc và đầu vào theo ID (bước 1, 2)
- [ ] Mục lõi đủ theo chế độ; mục full bỏ có "Nợ tài liệu"
- [ ] Checklist duyệt của tài liệu: mục lõi đạt hết (có file `05-checklist.md`)
- [ ] `truy-vet.js` 0 lỗi; cảnh báo còn lại có lý do
- [ ] Từ viết tắt mới đã vào bảng thuật ngữ
- [ ] README bằng chứng đủ dòng cho mọi bước; Ghi chú việc trỏ tới `bang-chung/ID/`

## 8. Phân công mô hình
- Haiku: đọc nguyên tắc, chạy `xem`, `truy-vet.js`, `thong-ke.js` và lưu kết quả; cập nhật thuật ngữ, nợ tài liệu, bộ nhớ.
- Opus: viết nội dung, chạy checklist duyệt và sửa, phân tích tác động CR.
- Sonnet: chỉ khi cần thêm biến ánh xạ hoặc sửa script kiểm (đó là việc riêng, có dòng riêng trong bảng việc).
