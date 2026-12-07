# Nguyên tắc DOC-01 — Tầm nhìn & Business case (Vision & Business Case)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-11-27 | Review | BA-01 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-01-tam-nhin-business-case.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- Trả lời một câu: **có nên làm dự án này không, và để đạt được gì.**
- Kết quả là một quyết định `Proceed` (làm), `Defer` (hoãn) hoặc `Reject` (không làm), kèm lý do.
- Mỗi dự án có một DOC-01. Một giai đoạn lớn có mục tiêu khác thì làm DOC-01 riêng cho giai đoạn đó.

## 2. Khi nào làm, khi nào không
| Chế độ | DOC-01 |
|---|---|
| mvp | Không bắt buộc. Nên làm bản lõi (khoảng 1 trang) nếu có người cần quyết định chi tiền. |
| standard | Bắt buộc, đủ mục lõi + `▸ full`. |
| maintain | Không làm. Chỉ cập nhật khi một CR làm đổi mục tiêu dự án. |

- Làm **đầu tiên**, trước DOC-02 và DOC-03.
- Chỉ khi quyết định là `Proceed` thì mới mở DOC-02, DOC-03.

## 3. Đầu vào và đầu ra
- **Đầu vào:** yêu cầu ban đầu (email, hợp đồng, biên bản), phỏng vấn Sponsor / Business Owner, số liệu hiện trạng nếu có.
- **Đầu ra cho:**
  - DOC-02: Sponsor, Business Owner là các stakeholder đầu tiên.
  - DOC-03: mỗi mục tiêu nghiệp vụ `BO` phải trỏ về một `G`.
  - DOC-15: mục tiêu dự án; rủi ro `R` là gợi ý cho rủi ro dự án `RK`.

## 4. Các mục
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 1 | Tóm tắt điều hành | lõi | Tối đa 5 câu: vấn đề, mục tiêu, giải pháp, chi phí ước tính, khuyến nghị |
| 2 | Tuyên bố tầm nhìn | lõi | 1–2 câu, không nêu công nghệ |
| 3 | Vấn đề nghiệp vụ | lõi | Ai bị ảnh hưởng, mức độ, bằng chứng |
| 4 | Mục tiêu & chỉ số thành công | lõi | Bảng `G` |
| 5 | Giải pháp đề xuất (tổng quan) | lõi | Mức "làm gì", không phải "làm bằng gì" |
| 6 | Business case: lợi ích, chi phí, ROI | ▸ full | Số tiền phải có nguồn hoặc giả định `A` |
| 7 | Giả định & ràng buộc | ▸ full | Bảng `A`, `C` |
| 8 | Rủi ro cấp cao | lõi | Bảng `R` |
| 9 | Câu hỏi mở | lõi | Mọi `TBD` trong tài liệu phải có ở đây |
| 10 | Khuyến nghị & quyết định | lõi | Proceed / Defer / Reject + lý do |
| 11 | Phê duyệt | ▸ full | Người ký ngoài đời: Sponsor, Business Owner |

So với nguồn minipower: thêm mục 9 "Câu hỏi mở" để không bịa số liệu; đánh dấu rõ mục lõi và mục full.

## 5. ID dùng trong tài liệu
| Loại | Tên tiếng Anh | Dạng | Luật |
|---|---|---|---|
| G | Goal | `G-001` | Mỗi G có ít nhất 1 chỉ số đo được (hiện tại, đích, hạn, cách đo) |
| A | Assumption | `A-001` | Mỗi giả định ghi cách kiểm chứng |
| C | Constraint | `C-001` | Ghi loại: pháp lý, ngân sách, thời gian, công nghệ |
| R | Risk (business) | `R-001` | Có mức H/M/L và hướng xử lý |

ID mức dự án, không có MOD. Không tái sử dụng, không đánh lại số.

## 6. Quy tắc viết
1. **Không bịa.** Thiếu số liệu thì ghi `TBD` và thêm câu hỏi vào mục 9.
2. **Không nhảy sang giải pháp kỹ thuật.** Không nêu framework, cơ sở dữ liệu, kiến trúc.
3. **Mọi con số có nguồn** (tài liệu, người cung cấp, ngày) hoặc được ghi là giả định `A`.
4. **Mục tiêu theo SMART:** cụ thể, đo được, có hạn. "Tăng hiệu quả" là không đạt; "giảm thời gian xử lý đơn từ 2 ngày xuống 4 giờ trước 2027-06" là đạt.
5. **Ngôn ngữ nghiệp vụ**, người không làm kỹ thuật đọc hiểu được.
6. **Bảng nào có ID thì cột đầu là ID**, để script đếm và kiểm được.

## 7. Checklist duyệt
Claude tự kiểm trước khi đánh `xong`. Người dùng dùng lại danh sách này khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | Bảng đầu có đủ: phiên bản, ngày, trạng thái, việc, chế độ | lõi |
| 2 | Vấn đề nêu rõ ai bị ảnh hưởng, mức độ, và bằng chứng hoặc nguồn | lõi |
| 3 | Mỗi `G` có chỉ số với giá trị hiện tại, đích, hạn, cách đo | lõi |
| 4 | Giải pháp chỉ ở mức tổng quan, không có chi tiết kỹ thuật | lõi |
| 5 | Mỗi rủi ro `R` có mức H/M/L và hướng xử lý | lõi |
| 6 | Mọi `TBD` đều có câu hỏi tương ứng ở mục 9 | lõi |
| 7 | Có quyết định Proceed / Defer / Reject kèm lý do | lõi |
| 8 | ID đúng dạng, không trùng, không nhảy số | lõi |
| 9 | Mọi con số tiền có nguồn hoặc giả định `A` | full |
| 10 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 8. Cổng sau tài liệu này
- Quyết định `Proceed` và tài liệu được `ok` thì mở **BA-02 / DOC-02** và **BA-03 / DOC-03**.
- `Defer` hoặc `Reject`: dừng, ghi quyết định vào ghi chú, không làm DOC-02, DOC-03.

## 9. Phân công mô hình
- Haiku: gom tài liệu đầu vào, trích số liệu có nguồn.
- Opus: viết vấn đề, mục tiêu, rủi ro, khuyến nghị.
