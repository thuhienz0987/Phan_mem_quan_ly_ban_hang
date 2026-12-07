# Nguyên tắc DOC-09 — Biên bản quyết định kiến trúc (ADR — Architecture Decision Record)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-11-30 | Review | DEV-02 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-09-adr.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- Ghi lại **một quyết định kỹ thuật quan trọng**: bối cảnh lúc đó, đã cân nhắc những phương án nào, chọn phương án nào,
  vì sao, và phải chấp nhận đánh đổi gì.
- Sáu tháng sau, người mới vào (hoặc chính mình) đọc ADR là hiểu **vì sao hệ thống như thế này**, không phải đoán
  hay làm lại cuộc tranh luận cũ.
- **Mỗi quyết định một file.** Theo cách viết của Michael Nygard: bối cảnh, quyết định, trạng thái, hệ quả.

## 2. Khi nào viết ADR, khi nào không
Viết ADR khi quyết định có **ít nhất một** đặc điểm sau:
- Khó đảo ngược hoặc tốn kém nếu đổi sau này (chọn cơ sở dữ liệu, kiểu kiến trúc, nhà cung cấp đám mây).
- Ảnh hưởng tới NFR mức Must (hiệu năng, bảo mật, khả dụng).
- Có ít nhất 2 phương án thật sự khả thi, và người trong nhóm có ý kiến khác nhau.
- Ảnh hưởng nhiều thành phần hoặc nhiều nhóm.
- Đi ngược một ràng buộc / thói quen chung (cần giải thích).

Không cần ADR cho: quy ước đặt tên, chọn thư viện nhỏ dễ thay, chi tiết bên trong một hàm.

| Chế độ | DOC-09 |
|---|---|
| mvp | Không bắt buộc theo bộ tối thiểu, nhưng **nên viết** cho mọi quyết định thoả điều kiện trên (một ADR chỉ khoảng nửa trang). |
| standard | Bắt buộc cho mọi quyết định thoả điều kiện trên. |
| maintain | Bắt buộc khi CR dẫn tới quyết định kỹ thuật mới. |

## 3. Đầu vào và đầu ra
- **Đầu vào:** NFR (DOC-13 / DOC-06 mục 5), ràng buộc `C`, FR liên quan, kết quả thử nghiệm / so sánh (nếu có).
- **Đầu ra cho:**
  - DOC-08: mục 2 (chiến thuật đáp ứng NFR) và mục 6 (tóm tắt ADR).
  - DOC-10, 11, 12, 17: chi tiết theo quyết định đã chọn.
  - Đội lập trình: quy tắc phải theo.

## 4. Cách tổ chức file
- Mỗi ADR một file: `tai-lieu/DOC-09-ADR-001-ten-ngan.md` (tên bắt đầu `DOC-09` để script truy vết đọc được).
- Một file chỉ mục `tai-lieu/DOC-09-chi-muc-adr.md`: bảng có cột đầu là `ADR` (không phải `ID`), mỗi ADR một dòng
  (mã, tiêu đề, trạng thái, ngày, thay bởi). Chỉ mục chỉ dẫn chiếu; nơi định nghĩa ADR là file của chính nó.

## 5. Các mục của một ADR
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 0 | Bảng đầu tài liệu + bảng định nghĩa ADR | lõi | Mã, trạng thái, ngày, người quyết định, người được hỏi, người được báo, trace |
| 1 | Bối cảnh | lõi | Vấn đề gì, ràng buộc nào, NFR nào đang ép |
| 2 | Quyết định | lõi | Một câu chủ động: "Chúng ta dùng …" |
| 3 | Lý do | lõi | Vì sao phương án này thắng, gắn với NFR / ràng buộc |
| 4 | Các phương án đã xem xét | lõi | Ít nhất 2 (kể cả phương án được chọn), có ưu / nhược |
| 5 | Hệ quả | lõi | Tích cực · Tiêu cực / đánh đổi · Rủi ro |
| 6 | Tuân thủ & tác động NFR | ▸ full | NFR nào được cải thiện / bị ảnh hưởng, kiểm chứng thế nào |
| 7 | Câu hỏi mở | lõi | Mọi `TBD` phải có câu hỏi ở đây |

So với nguồn minipower:
- Thêm tiêu chí khi nào cần viết ADR.
- Bắt buộc ít nhất 2 phương án.
- Thêm "Câu hỏi mở".
- Chỉ mục tách thành file riêng, có cột đầu `ADR` để script không coi là định nghĩa trùng.

## 6. ID và trạng thái
| Loại | Tên tiếng Anh | Dạng | Mức | Luật |
|---|---|---|---|---|
| ADR | Architecture Decision Record | `ADR-001` | dự án | Không tái sử dụng, không đánh lại số |

**Trạng thái ADR** và cách khớp với khung:
| Trạng thái ADR | Nghĩa | Cột AI / Duyệt của việc | Phiên bản file |
|---|---|---|---|
| Proposed (đề xuất) | Đang chờ quyết | `xong` / trống | 0.x |
| Accepted (chấp nhận) | Đã quyết, phải theo | `xong` / `ok` | 1.0 |
| Deprecated (không dùng nữa) | Không còn áp dụng, không có quyết định thay | — | giữ nguyên, chỉ đổi trạng thái |
| Superseded by ADR-xxx (bị thay) | Có quyết định mới thay | — | giữ nguyên, chỉ đổi trạng thái và ghi ADR thay |

- **ADR đã Accepted không được sửa nội dung.** Đổi quyết định thì viết ADR mới, rồi đổi ADR cũ thành
  "Superseded by ADR-xxx". Đây là thay đổi duy nhất được phép trên ADR cũ.
- ADR mới mà làm đổi FR / NFR / tài liệu đã baseline thì vẫn phải có CR (DOC-18).

## 7. Quy tắc viết
1. **Một ADR một quyết định.** Có chữ "và" nối hai quyết định độc lập thì tách thành hai ADR.
2. **Bối cảnh viết như lúc ra quyết định**, kể cả thông tin còn thiếu, để người đọc sau hiểu vì sao chọn như vậy.
3. **Mỗi phương án có ưu và nhược thật**, không viết phương án "bù nhìn" chỉ để bị loại.
4. **Lý do phải dẫn NFR, ràng buộc `C`, chi phí, hoặc số liệu thử nghiệm**. "Vì quen dùng" không phải lý do đủ, trừ khi
   ghi rõ là ràng buộc về năng lực đội.
5. **Hệ quả tiêu cực bắt buộc có.** Quyết định nào cũng có đánh đổi; không có là chưa nghĩ kỹ.
6. **Người quyết định ghi theo vai trò và `SH`** (thường là Architect, Tech Lead), theo RACI của DOC-02.
7. **Trace** ít nhất tới một NFR, `C` hoặc FR là lý do phải quyết định.

## 8. Checklist duyệt
Claude tự kiểm trước khi đánh `xong`. Người dùng dùng lại danh sách này khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | File đặt tên `DOC-09-ADR-NNN-*.md`, có bảng đầu tài liệu và bảng định nghĩa ADR | lõi |
| 2 | Quyết định thoả ít nhất một tiêu chí "khi nào viết ADR" | lõi |
| 3 | Quyết định viết thành một câu chủ động, chỉ một quyết định | lõi |
| 4 | Có ít nhất 2 phương án, mỗi phương án có ưu và nhược | lõi |
| 5 | Lý do dẫn NFR / `C` / chi phí / số liệu | lõi |
| 6 | Có hệ quả tiêu cực hoặc đánh đổi | lõi |
| 7 | Trạng thái hợp lệ; Superseded ghi rõ ADR thay; ADR Accepted không bị sửa nội dung | lõi |
| 8 | Chỉ mục ADR có dòng cho ADR này, cùng trạng thái | lõi |
| 9 | Mọi `TBD` có câu hỏi mở | lõi |
| 10 | Mục 6 nói rõ NFR nào bị ảnh hưởng và cách kiểm chứng | full |
| 11 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 9. Cổng sau tài liệu này
- ADR không mở việc mới, nhưng **DOC-08 mục 6** phải liệt kê mọi ADR Accepted.
- Quyết định Accepted là luật cho DOC-10, 11, 12, 17 và cho code.

## 10. Phân công mô hình
- Haiku: tìm tài liệu, số liệu so sánh các phương án (giá, giới hạn, giấy phép).
- Opus: đánh giá phương án, viết lý do và hệ quả.
- Sonnet: làm thử nghiệm nhỏ (proof of concept) khi cần số liệu cho quyết định.
