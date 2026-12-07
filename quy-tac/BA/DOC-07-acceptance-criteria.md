# Nguyên tắc DOC-07 — Tiêu chí chấp nhận (Acceptance Criteria)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-11-30 | Review | BA-09 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-07-acceptance-criteria.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- Định nghĩa **khi nào một yêu cầu được coi là đạt**, bằng các kịch bản cụ thể có dữ liệu thật,
  để khách hàng, lập trình viên và người kiểm thử cùng một cách hiểu.
- Là chỗ nối **yêu cầu (FR / NFR)** với **kiểm thử (TC)**: mỗi ca kiểm thử ở DOC-16 trỏ về một AC.
- Viết theo dạng **Cho trước / Khi / Thì** (chuẩn Gherkin: Given / When / Then).

## 2. Khi nào làm, khi nào không
| Chế độ | DOC-07 |
|---|---|
| mvp | **Bắt buộc**: AC cho mọi FR mức Must, AC-NFR cho các NFR ở DOC-06 mục 5. |
| standard | Bắt buộc, đủ mục lõi + `▸ full`. |
| maintain | Thêm / sửa AC theo CR; FR bị CR đổi thì AC của nó phải được xem lại. |

- Làm **sau khi DOC-06 được `ok`**, song song với DOC-13.
- Mốc **H5**: DOC-07 và DOC-16 (chiến lược kiểm thử) đi cùng nhau.

## 3. Đầu vào và đầu ra
- **Đầu vào:** DOC-06 (FR, NFR tóm tắt), DOC-13 (NFR chi tiết, nếu có), DOC-05 (luồng chính, thay thế, ngoại lệ),
  DOC-04 (`BR`: điều kiện, ngoại lệ), DOC-19 (thông báo hiển thị đúng chữ).
- **Đầu ra cho:**
  - DOC-16: mỗi ca kiểm thử `TC` trỏ ít nhất một `AC`.
  - DOC-14 (PM): mỗi user story có AC đi kèm.
  - Nghiệm thu với khách hàng (UAT): danh sách AC mức Must là danh sách nghiệm thu.

## 4. Các mục
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 1 | Mục đích & phạm vi | lõi (ngắn) | Module / đợt phát hành nào, dựa trên phiên bản SRS nào |
| 2 | Danh mục tiêu chí chấp nhận | lõi | Bảng `AC`, mỗi AC trỏ đúng một FR hoặc NFR |
| 3 | Kịch bản Cho trước / Khi / Thì | lõi cho AC mức Must, ▸ full cho các mức khác | Mỗi AC một kịch bản, có dữ liệu cụ thể |
| 4 | Tiêu chí phi chức năng | lõi nếu dự án có NFR | `AC-NFR`: cách đo và ngưỡng đạt |
| 5 | Bảng phủ FR → AC | lõi | Mọi FR mức Must có AC đúng và AC sai |
| 6 | Định nghĩa hoàn thành (DoD) | lõi | Điều kiện để một đợt phát hành được nghiệm thu |
| 7 | Câu hỏi mở | lõi | Mọi `TBD` phải có câu hỏi ở đây |
| 8 | Phê duyệt | ▸ full | Người ký theo RACI của DOC-02 (thường là PO / Business Owner) |

So với nguồn minipower:
- Thêm bảng phủ, với yêu cầu mỗi FR Must có cả kịch bản đúng lẫn kịch bản sai.
- Viết bằng từ khoá tiếng Việt cho người không rành đọc được.
- DoD và tiêu chí phi chức năng thành lõi.
- Thêm "Câu hỏi mở".

## 5. ID dùng trong tài liệu
| Loại | Tên tiếng Anh | Dạng | Mức | Luật |
|---|---|---|---|---|
| AC | Acceptance Criteria | `{MOD}-AC-001` | module | Trỏ **đúng một** FR |
| AC-NFR | Acceptance Criteria – Non-Functional | `AC-NFR-001` | dự án | Trỏ **đúng một** NFR |

- Gợi ý: AC sinh từ quy tắc nghiệp vụ thì ghi cả `BR` ở cột Trace (ngoài FR), để biết quy tắc nào đã được kiểm.

## 6. Quy tắc viết
1. **Mỗi FR mức Must có ít nhất 2 AC**: một kịch bản đúng (luồng chính) và ít nhất một kịch bản sai
   (từ luồng ngoại lệ của UC hoặc điều kiện sai / UNLESS của `BR`).
2. **Mỗi `BR` mức Must được kiểm đủ 3 phía**: điều kiện đúng, điều kiện sai, và ngoại lệ (UNLESS) nếu có.
   Có mốc số thì kiểm cả **giá trị biên**: ví dụ quy tắc "trên 10.000.000 đ" thì thử 10.000.000 và 10.000.001.
3. **Dữ liệu cụ thể, không viết chung chung**: "Cho trước đơn hàng DH-001 trị giá 12.000.000 đ ở trạng thái Chờ duyệt",
   không viết "Cho trước một đơn hàng hợp lệ". Dữ liệu là dữ liệu giả.
4. **Mỗi kịch bản một hành động "Khi"**. Có nhiều hành động là đang gộp nhiều kịch bản.
5. **"Thì" phải quan sát được**: trạng thái đổi thành gì, thông báo nào hiện ra (đúng chữ ở DOC-19), dữ liệu nào được lưu.
   Không viết "Thì hệ thống xử lý đúng".
6. **Không mô tả cách bấm** ("bấm nút xanh ở góc phải"); mô tả hành động nghiệp vụ ("Khi Trưởng phòng duyệt đơn").
7. **Từ khoá**: `Cho trước` (Given), `Khi` (When), `Thì` (Then), `Và` (And). Khi tự động hoá kiểm thử thì đổi sang
   từ khoá công cụ hỗ trợ, nội dung giữ nguyên.
8. **AC-NFR có ngưỡng và cách đo** lấy đúng từ NFR, không đặt ngưỡng mới.
9. **Bảng nào có ID thì cột đầu là ID**; liên kết ghi ở cột `Trace`.

## 7. Checklist duyệt
Claude tự kiểm trước khi đánh `xong`. Người dùng dùng lại danh sách này khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | Bảng đầu có đủ: phiên bản, ngày, trạng thái, việc, chế độ | lõi |
| 2 | Mỗi AC trỏ đúng một FR (hoặc một NFR với AC-NFR) có thật | lõi |
| 3 | Bảng phủ: mọi FR mức Must có ít nhất 1 AC đúng và 1 AC sai | lõi |
| 4 | Mọi `BR` mức Must được kiểm điều kiện đúng, sai, ngoại lệ; có mốc số thì có giá trị biên | lõi |
| 5 | Mọi kịch bản có dữ liệu cụ thể, chỉ một "Khi", "Thì" quan sát được | lõi |
| 6 | Thông báo trong "Thì" khớp đúng chữ với DOC-19 | lõi |
| 7 | Mỗi NFR mức Must có AC-NFR với ngưỡng và cách đo giống NFR | lõi |
| 8 | Có DoD | lõi |
| 9 | Mọi `TBD` có câu hỏi ở mục 7 | lõi |
| 10 | ID đúng dạng, không trùng, không nhảy số | lõi |
| 11 | AC mức Should / Could cũng có kịch bản | full |
| 12 | Người ký ở mục 8 khớp với dòng DOC-07 trong RACI của DOC-02 | full |
| 13 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 8. Cổng sau tài liệu này
- DOC-07 được `ok` thì mở:
  - **BA-10 / DOC-18 (Change Request)**: baseline DOC-01..07 đã đủ để quản lý thay đổi.
  - **TEST-01 / DOC-16** và **PM-01 / DOC-14** khi đến lượt các nhánh đó.
- Danh sách AC mức Must là danh sách nghiệm thu (UAT). Sau baseline: đổi AC phải qua CR.

## 9. Phân công mô hình
- Haiku: liệt kê luồng ngoại lệ, điều kiện `BR`, mốc số để dựng bảng phủ.
- Opus: viết kịch bản, chọn dữ liệu và giá trị biên, phát hiện FR thiếu kịch bản sai.
