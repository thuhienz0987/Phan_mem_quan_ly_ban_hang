# Nguyên tắc DOC-06 — Đặc tả yêu cầu phần mềm (SRS — Software Requirements Specification)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-11-30 | Review | BA-07 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-06-srs.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- Nói **chính xác phần mềm phải làm gì**, đủ rõ để lập trình viên làm và người kiểm thử kiểm mà không phải đoán.
- Là **hợp đồng phạm vi** giữa khách hàng và đội làm: sau khi baseline (1.0), mọi thay đổi phải qua CR (DOC-18).
- **Không phải bảng việc.** Ai làm FR nào, khi nào xong thì theo dõi ở bảng việc hoặc công cụ quản lý việc, không ghi ở đây.

## 2. Khi nào làm, khi nào không
| Chế độ | DOC-06 |
|---|---|
| mvp | **Bắt buộc**: mục lõi (phạm vi, yêu cầu chức năng, phi chức năng tối thiểu, câu hỏi mở). |
| standard | Bắt buộc, đủ mục lõi + `▸ full`. |
| maintain | Không viết lại. Thêm / sửa FR qua CR, tăng phiên bản. |

- Làm **sau khi DOC-19 được `ok` và qua cổng Prototype** (hệ thống không có giao diện: sau DOC-04, DOC-05).
- Hai mốc:
  - **H2:** SRS và NFR (DOC-13) có bản nháp.
  - **H3:** mọi FR mức Must viết xong và đủ chi tiết. Khi `ok` thì thành baseline 1.0.

## 3. Đầu vào và đầu ra
- **Đầu vào:** DOC-03 (`BRD`, phạm vi, module), DOC-04 (`BR`), DOC-05 (UC: mỗi bước của hệ thống → FR), DOC-19 (`SCR`).
- **Đầu ra cho:**
  - DOC-07: mỗi FR mức Must có ít nhất một AC.
  - DOC-13: các yêu cầu phi chức năng tóm tắt ở mục 5 được chi tiết ở DOC-13.
  - DOC-08, 10, 11, 12 (DEV): thiết kế dựa trên FR.
  - DOC-14 (PM): ước lượng theo FR.
  - DOC-16 (TEST): ca kiểm thử trỏ về AC → FR.
  - DOC-18: baseline SRS là mốc để quản lý thay đổi.

## 4. Các mục
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 1 | Giới thiệu & phạm vi | lõi (ngắn) | Module nào, dựa trên phiên bản tài liệu nào; định nghĩa, tham chiếu là full |
| 2 | Mô tả tổng quan | ▸ full | Bối cảnh, nhóm người dùng, môi trường vận hành, ràng buộc thiết kế |
| 3 | Yêu cầu chức năng | **lõi** | Bảng `FR` + chi tiết FR mức Must + bảng phủ UC → FR |
| 4 | Giao diện bên ngoài | ▸ full | Người dùng (trỏ DOC-19), phần cứng, phần mềm (trỏ DOC-10, 12), truyền thông |
| 5 | Yêu cầu phi chức năng (tóm tắt) | lõi | mvp: ghi ở đây các NFR tối thiểu. standard: chỉ tóm tắt, chi tiết ở DOC-13 |
| 6 | Ma trận truy vết | ▸ full | **Do script sinh** (việc C-07). Chưa có script thì lập tay |
| 7 | Câu hỏi mở | lõi | Mọi `TBD` phải có câu hỏi ở đây |
| 8 | Phê duyệt / Baseline | ▸ full | Người ký theo RACI của DOC-02 |

So với nguồn minipower:
- Thêm bảng phủ UC → FR và "Câu hỏi mở".
- Mục phi chức năng thành lõi, để mvp (không có DOC-13) vẫn có yêu cầu bảo mật và hiệu năng tối thiểu.
- Ma trận truy vết sinh bằng script, không đếm tay.

## 5. ID và giá trị cố định
| Loại | Tên tiếng Anh | Dạng | Mức | Luật |
|---|---|---|---|---|
| FR | Functional Requirement | `{MOD}-FR-001` | module | Có Nguồn là `UC` hoặc `BRD` (bắt buộc). Trỏ `BR`, `SCR` nếu có |
| NFR | Non-Functional Requirement | `NFR-P01`… | dự án | Theo nhóm P / A / S / M / SC / C / U. Ở mvp đăng ký ở mục 5; ở standard đăng ký ở DOC-13 |

**Cách kiểm chứng FR** (cột "Kiểm bằng"):
| Cách | Tiếng Anh | Nghĩa |
|---|---|---|
| Kiểm thử | Test | Chạy thử với dữ liệu, so kết quả (cách mặc định) |
| Trình diễn | Demonstration | Cho xem chạy thật, không cần đo |
| Xem xét | Inspection | Đọc tài liệu / cấu hình / code để xác nhận |
| Phân tích | Analysis | Tính toán, mô phỏng (thường cho yêu cầu khó thử trực tiếp) |

## 6. Quy tắc viết
1. **Mỗi FR bắt đầu bằng "Hệ thống phải …"** và mô tả **một** hành vi kiểm được. Có chữ "và" nối hai hành vi thì tách.
2. **Nguồn bắt buộc**: mỗi FR trỏ về `UC` (thường là một bước của hệ thống, ví dụ `BILL-UC-003#4`) hoặc `BRD`.
   FR không có nguồn là FR tự nghĩ ra: bỏ, hoặc hỏi lại để bổ sung `BRD`.
3. **Mọi bước của hệ thống trong luồng chính, thay thế, ngoại lệ của UC mức Must có ít nhất một FR.** Kiểm bằng bảng phủ.
4. **Không dùng từ mơ hồ**: "nhanh", "dễ dùng", "thân thiện", "linh hoạt", "phù hợp", "tối ưu", "đầy đủ", "v.v.", "và/hoặc", "một số".
   Cần đo thì đưa thành NFR có con số.
5. **Không viết giải pháp kỹ thuật**: không tên bảng dữ liệu, ngôn ngữ, framework. Ngoại lệ: ràng buộc khách hàng bắt buộc
   (ghi ở mục 2.5 hoặc `C` của DOC-03).
6. **Quy tắc thì dẫn chiếu, không chép lại**: ghi `BR`, nội dung quy tắc nằm ở DOC-04 / DOC-03.
7. **Màn hình thì dẫn chiếu `SCR`**, không mô tả lại giao diện.
8. **Xử lý lỗi phải cụ thể**: điều kiện lỗi → hệ thống làm gì → người dùng thấy gì (thông báo trỏ về DOC-19).
9. **Bảng nào có ID thì cột đầu là ID**; liên kết ghi ở cột `Trace`.

## 7. Checklist duyệt
Claude tự kiểm trước khi đánh `xong`. Người dùng dùng lại danh sách này khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | Bảng đầu có đủ: phiên bản, ngày, trạng thái, việc, chế độ | lõi |
| 2 | Mỗi FR bắt đầu bằng "Hệ thống phải", một hành vi, có ưu tiên và cách kiểm | lõi |
| 3 | Mỗi FR có Nguồn là `UC` hoặc `BRD` có thật | lõi |
| 4 | Bảng phủ: mọi bước của hệ thống trong UC mức Must có FR | lõi |
| 5 | Mọi FR mức Must có chi tiết: đầu vào, xử lý, đầu ra, điều kiện trước / sau, xử lý lỗi | lõi |
| 6 | Không có từ mơ hồ trong danh sách cấm (quy tắc 4) | lõi |
| 7 | Không có chi tiết kỹ thuật ngoài ràng buộc đã ghi | lõi |
| 8 | `BR`, `SCR` được dẫn chiếu tồn tại trong DOC-04 / DOC-03 / DOC-19 | lõi |
| 9 | Mục 5 có ít nhất NFR bảo mật và hiệu năng cho chức năng Must (mvp), hoặc trỏ đúng sang DOC-13 (standard) | lõi |
| 10 | Mọi `TBD` có câu hỏi ở mục 7 | lõi |
| 11 | ID đúng dạng, không trùng, không nhảy số | lõi |
| 12 | Ma trận truy vết khớp FR → UC → BR → AC → TC (sinh bằng script khi có C-07) | full |
| 13 | Người ký ở mục 8 khớp với dòng DOC-06 trong RACI của DOC-02 | full |
| 14 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 8. Cổng sau tài liệu này
- DOC-06 được `ok` thì thành **baseline 1.0** và mở:
  - **BA-08 / DOC-13 (NFR)**
  - **BA-09 / DOC-07 (Acceptance Criteria)**
  - các việc DEV / PM phụ thuộc SRS (khi đến lượt).
- Sau baseline: thêm / sửa / bỏ FR phải qua CR (DOC-18), tăng phiên bản 1.0 → 1.1. Các AC, TC, thiết kế trỏ tới FR đó phải được xem lại.

## 9. Phân công mô hình
- Haiku: tách các bước của hệ thống trong UC để dựng bảng phủ; quét từ mơ hồ.
- Opus: viết FR, chi tiết xử lý và lỗi, phát hiện FR thiếu nguồn hoặc trùng.
- Sonnet: script sinh ma trận truy vết (việc C-07).
