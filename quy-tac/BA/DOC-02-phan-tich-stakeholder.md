# Nguyên tắc DOC-02 — Phân tích stakeholder (Stakeholder Analysis)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-11-30 | Review | BA-02 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-02-phan-tich-stakeholder.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- Trả lời: **ai liên quan tới dự án, ai quyết định, ai duyệt tài liệu nào, và liên lạc với họ thế nào.**
- Phần quan trọng nhất là **bảng RACI duyệt tài liệu**: mỗi DOC và mỗi cổng có đúng một người chịu trách nhiệm
  duyệt (A). Mục "Phê duyệt" của các tài liệu sau lấy người ký từ bảng này.
- Mỗi dự án có một DOC-02, cập nhật khi có người mới hoặc đổi vai trò.

## 2. Khi nào làm, khi nào không
| Chế độ | DOC-02 |
|---|---|
| mvp | Không bắt buộc theo bộ tối thiểu, nhưng **nên làm bản lõi** (đăng ký + RACI duyệt), vì nó cho biết ai được ký. |
| standard | Bắt buộc, đủ mục lõi + `▸ full`. |
| maintain | Chỉ cập nhật khi đổi người hoặc đổi người duyệt. Ghi qua CR nếu tài liệu đã baseline. |

- Làm **sau DOC-01** (cần quyết định `Proceed`), **trước hoặc song song với DOC-03**.

## 3. Đầu vào và đầu ra
- **Đầu vào:** DOC-01 (Sponsor, Business Owner, các nhóm bị ảnh hưởng ở mục "Vấn đề"), sơ đồ tổ chức,
  danh sách người tham gia các buổi làm việc.
- **Đầu ra cho:**
  - DOC-03: cột "Nguồn" của yêu cầu nghiệp vụ `BRD` ghi `SH-xxx` là người cung cấp.
  - DOC-05: các nhóm người dùng là gợi ý cho tác nhân `ACT` (xem mục 6, quy tắc 4).
  - DOC-15: tổ chức dự án và kế hoạch truyền thông.
  - Mọi DOC: mục "Phê duyệt" lấy người ký theo bảng RACI.

## 4. Các mục
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 1 | Mục đích & phạm vi | lõi | Dự án / giai đoạn nào, tổ chức nào |
| 2 | Đăng ký stakeholder | lõi | Bảng `SH` |
| 3 | Bản đồ quyền lực × quan tâm | ▸ full | Xếp mỗi `SH` vào 1 trong 4 ô |
| 4 | RACI duyệt tài liệu & cổng | lõi | Mỗi dòng là một DOC hoặc một cổng; mỗi dòng đúng 1 `A` |
| 5 | Kế hoạch truyền thông | ▸ full | Gửi gì, cho ai, bao lâu một lần, qua kênh nào |
| 6 | Giả định & câu hỏi mở | lõi | Mọi `TBD` phải có câu hỏi ở đây |

So với nguồn minipower:
- RACI đổi thành **RACI theo tài liệu và cổng**, nối thẳng với quy trình duyệt của khung (nguồn chỉ có ví dụ hoạt động).
- Thêm bước duyệt và checklist (nguồn không có).
- Gộp câu hỏi mở vào mục 6.

## 5. ID dùng trong tài liệu
| Loại | Tên tiếng Anh | Dạng | Luật |
|---|---|---|---|
| SH | Stakeholder | `SH-001` | Một người hoặc một nhóm có cùng lợi ích. ID mức dự án, không có MOD |

Giá trị cố định trong bảng đăng ký:
- **Loại:** Nội bộ · Khách hàng · Người dùng cuối · Bên thứ ba · Cơ quan quản lý.
- **Quyền lực, Quan tâm:** H / M / L.
- **Chiến lược** (suy ra từ quyền lực và quan tâm, không chọn tuỳ ý):

| Quyền lực \ Quan tâm | H | M hoặc L |
|---|---|---|
| **H** | Manage closely (quản lý sát) | Keep satisfied (giữ hài lòng) |
| **M hoặc L** | Keep informed (thông báo đầy đủ) | Monitor (theo dõi) |

- **RACI:** `R` Responsible (người làm), `A` Accountable (người duyệt, chịu trách nhiệm cuối),
  `C` Consulted (được hỏi ý kiến), `I` Informed (được báo kết quả).

## 6. Quy tắc viết
1. **Không bịa người.** Chưa biết ai thì ghi vai trò (ví dụ "Trưởng phòng kế toán") và đặt câu hỏi ở mục 6.
2. **Mỗi DOC áp dụng cho dự án và mỗi cổng có đúng một `A`.** Không có `A` là chưa ai được quyền duyệt.
3. **Sponsor và Business Owner trong DOC-01 phải có trong bảng đăng ký**, cùng tên và vai trò.
4. **Stakeholder khác tác nhân.** `SH` là người có lợi ích với dự án; `ACT` (DOC-05) là vai trò tương tác với
   hệ thống. Một `SH` có thể là `ACT`, có thể không (ví dụ Sponsor thường không dùng hệ thống).
5. **Không ghi dữ liệu cá nhân nhạy cảm** (số điện thoại riêng, địa chỉ nhà). Chỉ ghi kênh liên hệ công việc.
6. **Bảng nào có ID thì cột đầu là ID**, để script đếm và kiểm được.

## 7. Checklist duyệt
Claude tự kiểm trước khi đánh `xong`. Người dùng dùng lại danh sách này khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | Bảng đầu có đủ: phiên bản, ngày, trạng thái, việc, chế độ | lõi |
| 2 | Sponsor và Business Owner của DOC-01 có trong bảng đăng ký | lõi |
| 3 | Mỗi `SH` có loại, quyền lực, quan tâm, chiến lược, và nguồn (ai cho biết thông tin này) | lõi |
| 4 | Chiến lược khớp với bảng quyền lực × quan tâm | lõi |
| 5 | Mỗi DOC áp dụng cho dự án và mỗi cổng có đúng 1 `A` | lõi |
| 6 | Mọi `SH` dùng trong RACI đều có trong bảng đăng ký | lõi |
| 7 | Mọi `TBD` có câu hỏi ở mục 6 | lõi |
| 8 | Không có dữ liệu cá nhân nhạy cảm | lõi |
| 9 | ID đúng dạng, không trùng, không nhảy số | lõi |
| 10 | Mỗi `SH` có chiến lược Manage closely hoặc Keep satisfied có dòng trong kế hoạch truyền thông | full |
| 11 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 8. Cổng sau tài liệu này
- DOC-01 và DOC-02 cùng được `ok` thì mở **BA-03 / DOC-03 (BRD)**.
- Khi một `A` trong RACI đổi người sau baseline: mở CR, và báo lại các tài liệu đang chờ người đó duyệt.

## 9. Phân công mô hình
- Haiku: gom danh sách người từ biên bản, email, sơ đồ tổ chức.
- Opus: phân loại quyền lực / quan tâm, dựng RACI duyệt.
