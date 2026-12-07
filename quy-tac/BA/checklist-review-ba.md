# Checklist review tài liệu BA — Cổng QC

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-11-30 | Review | BA-11 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu biên bản: `mau/bien-ban-review-ba.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Checklist này để làm gì
- Mỗi loại tài liệu đã có **checklist riêng** (mục "Checklist duyệt" trong `quy-tac/BA/DOC-xx-*.md`). Checklist riêng chỉ nhìn
  từng tài liệu.
- Checklist này nhìn **cả bộ tài liệu BA cùng lúc**:
  - ID có khớp nhau giữa các tài liệu không;
  - chuỗi truy vết có đứt chỗ nào không;
  - con số và câu chữ có thống nhất không;
  - tài liệu có đang dẫn chiếu phiên bản cũ không.
- Kết quả là **cổng QC**: `ĐẠT` thì được chốt baseline; `CHẶN` thì phải sửa trước.

## 2. Khi nào chạy
| Lúc | Phạm vi review |
|---|---|
| Trước khi baseline lần đầu (1.0) một hoặc nhiều tài liệu BA | Toàn bộ tài liệu BA đang có |
| Sau mỗi CR ở trạng thái Implemented | Các ID bị CR ảnh hưởng và mọi thứ trỏ tới chúng (hồi quy truy vết) |
| Trước mỗi đợt phát hành / nghiệm thu | Toàn bộ tài liệu của đợt đó |

## 3. Ai làm
1. **Claude (Opus)** chạy checklist, ghi biên bản theo mẫu, đề xuất kết luận `ĐẠT` / `CHẶN`.
2. **Người dùng** đọc biên bản và duyệt (`ok` cho việc review trong bảng việc).
3. **Người ký ngoài đời** theo dòng "Cổng QC" trong RACI của DOC-02 (nếu dự án có).

Claude không tự sửa tài liệu trong lúc review. Mọi chỗ cần sửa ghi vào biên bản; sửa xong thì chạy lại các mục liên quan.

## 4. Mức độ phát hiện
| Mức | Nghĩa | Ảnh hưởng tới kết luận |
|---|---|---|
| Chặn | Sai làm hỏng truy vết, phạm vi hoặc nghiệm thu | Còn ít nhất 1 thì kết luận `CHẶN` |
| Cảnh báo | Thiếu sót nên sửa, không làm sai kết quả | Được qua cổng nếu người dùng chấp nhận và ghi lý do |
| Gợi ý | Cải thiện cách viết | Không ảnh hưởng |

## 5. Checklist liên tài liệu
Cột "Cách kiểm":
- `script`: kiểm bằng code (việc C-07). Chưa có script thì Claude kiểm tay và ghi rõ "kiểm tay".
- `đọc`: cần đọc và hiểu nội dung.

### A. Từng tài liệu
| # | Kiểm tra | Mức | Cách kiểm |
|---|---|---|---|
| A1 | Mỗi tài liệu trong phạm vi đã chạy checklist riêng của nó, và không còn mục lõi nào sai | Chặn | đọc |
| A2 | Mỗi tài liệu có bảng đầu đầy đủ (phiên bản, ngày, trạng thái, việc, chế độ) | Chặn | script |
| A3 | Tài liệu bắt buộc theo chế độ (C-05) đều có; mục full bị bỏ đều có dòng "Nợ tài liệu" | Chặn | script |

### B. ID
| # | Kiểm tra | Mức | Cách kiểm |
|---|---|---|---|
| B1 | Không có ID trùng trong toàn dự án | Chặn | script |
| B2 | Mọi ID được dẫn chiếu đều tồn tại (không trỏ vào ID không có) | Chặn | script |
| B3 | Mọi `MOD` dùng trong ID đều có trong danh mục module (DOC-03 mục 3.3 / `module.md`) | Chặn | script |
| B4 | `BR` ở DOC-04 dùng đúng ID đã đăng ký ở DOC-03 mục 7; `A`, `C` không trùng số giữa DOC-01 và DOC-03 | Chặn | script |
| B5 | ID bị huỷ vẫn giữ dòng với `[HUỶ]`, không bị dùng lại | Cảnh báo | script |

### C. Chuỗi truy vết và độ phủ
| # | Kiểm tra | Mức | Cách kiểm |
|---|---|---|---|
| C1 | Mỗi `BO` trỏ về một `G` (nếu có DOC-01) | Cảnh báo | script |
| C2 | Mỗi `BRD` trỏ về ít nhất một `BO` | Chặn | script |
| C3 | Mỗi `BRD` mức Must được UC hoặc FR phủ (hoặc có lý do ở bảng phủ của DOC-05) | Chặn | script |
| C4 | Mỗi bước của hệ thống trong UC mức Must có FR | Chặn | script |
| C5 | Mỗi FR có nguồn là `UC` hoặc `BRD` | Chặn | script |
| C6 | Mỗi FR mức Must có ít nhất 1 AC đúng và 1 AC sai | Chặn | script |
| C7 | Mỗi AC trỏ đúng 1 FR hoặc 1 NFR | Chặn | script |
| C8 | Mỗi `BR` mức Must có AC cho điều kiện đúng, sai, ngoại lệ; có mốc số thì có giá trị biên | Chặn | đọc |
| C9 | Mỗi NFR mức Must có `AC-NFR` | Chặn | script |
| C10 | Mỗi bước của tác nhân trong UC mức Must có `SCR`; không có màn hình mồ côi | Chặn | script |

### D. Nhất quán giữa các tài liệu
| # | Kiểm tra | Mức | Cách kiểm |
|---|---|---|---|
| D1 | Cùng một con số (ngưỡng, hạn, tỷ lệ) giống nhau ở `BR`, FR, màn hình, AC | Chặn | đọc |
| D2 | Thông báo trong AC khớp đúng chữ với DOC-19 | Cảnh báo | script |
| D3 | Cùng một thuật ngữ được dùng với cùng một nghĩa, khớp DOC-03 mục 11 | Cảnh báo | đọc |
| D4 | FR không có ưu tiên cao hơn nguồn của nó (BRD / UC) mà không ghi lý do | Cảnh báo | script |
| D5 | Không có FR nào nằm trong danh sách "Ngoài phạm vi" của DOC-03 | Chặn | đọc |
| D6 | Không có hai `BR` mâu thuẫn mà không ghi thứ tự ưu tiên | Chặn | đọc |

### E. Kiểm thử được và nguồn
| # | Kiểm tra | Mức | Cách kiểm |
|---|---|---|---|
| E1 | Không có từ mơ hồ trong danh sách cấm của DOC-06 (nhanh, dễ dùng, linh hoạt…) trong FR, NFR, AC | Chặn | script |
| E2 | Mỗi FR có cách kiểm; mỗi NFR có chỉ số, ngưỡng, điều kiện đo, cách đo | Chặn | script |
| E3 | Mỗi `BRD`, `BR`, NFR có nguồn; không có nguồn bịa | Chặn | đọc |
| E4 | Mọi `TBD` có câu hỏi mở tương ứng | Chặn | script |
| E5 | Không còn câu hỏi mở loại "phạm vi" chưa trả lời | Chặn | script |
| E6 | DOC-01, DOC-03 không nhảy sang giải pháp kỹ thuật | Cảnh báo | đọc |

### F. Phiên bản và thay đổi
| # | Kiểm tra | Mức | Cách kiểm |
|---|---|---|---|
| F1 | Dòng "Dựa trên: DOC-xx phiên bản …" của mỗi tài liệu khớp với phiên bản hiện tại của tài liệu đó | Chặn | script |
| F2 | Tài liệu đã baseline không bị sửa mà không có CR (so với lịch sử baseline ở DOC-18) | Chặn | đọc |
| F3 | Mỗi CR Implemented: mọi ID bị ảnh hưởng đã cập nhật, truy vết của chúng vẫn liền mạch | Chặn | script |
| F4 | Việc `ok` bị CR ảnh hưởng đã được trả lại trong bảng việc | Chặn | script |

### Tình trạng script (`thong-ke/truy-vet.js`, 2026-11-30)
- Đã tự động: A2, A3 (chưa kiểm dòng "Nợ tài liệu"), B1–B5, C1–C7, C9, C10, D4, E1, E2, E4, E5, F1.
  Thêm C11 (mỗi TC trỏ ít nhất 1 AC) và CR1 (trạng thái CR hợp lệ).
- Chỉ kiểm ở mức UC, chưa tới từng bước: C4, C10.
- Đánh dấu `script` nhưng chưa làm, Claude kiểm tay: D2, F3, F4.
- Mục `đọc` (C8, D1, D3, D5, D6, E3, E6, F2): Claude đọc và đánh giá.
- Mã lỗi trong kết quả script trùng với mã mục ở bảng trên (ví dụ `[C6]`).

## 6. Kết luận cổng QC
- `ĐẠT`: không còn phát hiện mức **Chặn**; mọi **Cảnh báo** còn lại đã được người dùng chấp nhận và ghi lý do.
- `CHẶN`: còn ít nhất một phát hiện mức Chặn.
- Sau khi `ĐẠT` và người dùng `ok`, thì:
  - các tài liệu trong phạm vi được chốt phiên bản (0.x → 1.0, hoặc tăng phiên bản theo CR);
  - ghi một dòng vào "Lịch sử baseline" của DOC-18.

## 7. Phân công mô hình
- Sonnet: script kiểm các mục `script` (nằm trong việc C-07).
- Haiku: gom kết quả script, liệt kê ID cần đọc lại.
- Opus: kiểm các mục `đọc`, viết biên bản, đề xuất kết luận.
