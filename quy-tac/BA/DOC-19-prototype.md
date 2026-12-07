# Nguyên tắc DOC-19 — Bản phác giao diện (Prototype / Wireframe)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-11-30 | Review | BA-06 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-19-prototype.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- **Chốt hình hài màn hình và đường đi giữa các màn hình trước khi viết yêu cầu chức năng chi tiết (SRS).**
  Sửa một bản vẽ rẻ hơn nhiều so với sửa SRS hay sửa code.
- Cho khách hàng **thấy** hệ thống sẽ trông thế nào, để phát hiện sớm chỗ hiểu sai yêu cầu.
- Là **cổng Prototype**: chưa chốt thì chưa viết SRS.

## 2. Khi nào làm, khi nào không
| Chế độ | DOC-19 |
|---|---|
| mvp | **Bắt buộc nếu hệ thống có giao diện người dùng.** Hệ thống chỉ có API / chạy nền thì bỏ, ghi lý do ở DOC-06. |
| standard | Bắt buộc, đủ mục lõi + `▸ full`. |
| maintain | Chỉ vẽ màn hình mới hoặc màn hình bị CR thay đổi. |

- Làm **sau khi DOC-04 và DOC-05 được `ok`**, trước DOC-06.

## 3. Đầu vào và đầu ra
- **Đầu vào:** DOC-05 (UC: luồng chính → các màn hình chính, luồng thay thế / ngoại lệ → thông báo, màn hình phụ),
  DOC-04 (`BR` → thông báo lỗi, trường bắt buộc, quyền nhìn thấy), DOC-03 (thuật ngữ dự án → nhãn trên màn hình).
- **Đầu ra cho:**
  - DOC-06: mục "Giao diện người dùng" và các FR liên quan màn hình trỏ tới `SCR`.
  - DOC-07, DOC-16: kịch bản kiểm thử theo màn hình.
  - DEV: thiết kế giao diện chi tiết, cắt giao diện.

## 4. Các mục
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 1 | Phạm vi prototype | lõi | Bao những UC nào, mức độ chi tiết, công cụ vẽ |
| 2 | Danh sách màn hình | lõi | Bảng `SCR` + bảng phủ UC |
| 3 | Wireframe | lõi | Ít nhất bản phác đơn giản cho mọi màn hình mức Must |
| 4 | Luồng điều hướng | lõi | Sơ đồ mermaid: màn hình nào đi tới màn hình nào, bằng hành động gì |
| 5 | Chi tiết màn hình | lõi cho màn hình mức Must, ▸ full cho các mức khác | Trường dữ liệu, hành động, thông báo |
| 6 | Trạng thái màn hình | ▸ full | Trống, đang tải, lỗi, không có quyền |
| 7 | Câu hỏi mở | lõi | Mọi `TBD` phải có câu hỏi ở đây |
| 8 | Cổng chốt Prototype | lõi | Ai chốt, ngày nào, phiên bản bản vẽ nào |

So với nguồn minipower:
- Thêm bảng phủ UC → màn hình.
- Thêm "Chi tiết màn hình": trường dữ liệu, hành động, thông báo gắn với `BR`.
- Thêm "Trạng thái màn hình".
- Cổng chốt ghi vào chính tài liệu và bảng việc, thay cho file nhật ký quyết định riêng.

## 5. ID dùng trong tài liệu
| Loại | Tên tiếng Anh | Dạng | Mức | Luật |
|---|---|---|---|---|
| SCR | Screen | `{MOD}-SCR-001` | module | Trace tới ít nhất một `UC` (và bước của UC nếu cần, ví dụ `BILL-UC-003#2`) |

- Hộp thoại, cửa sổ bật lên quan trọng cũng là một `SCR`. Thông báo ngắn thì ghi trong mục 5 của màn hình chứa nó.
- File bản vẽ đặt tên theo ID: `{MOD}-SCR-001-ten-ngan.png` (hoặc `.html`, link công cụ thiết kế).
  Lưu trong `tai-lieu/prototype/` của dự án.

## 6. Quy tắc viết
1. **Mỗi bước của tác nhân trong luồng chính của UC mức Must phải rơi vào một màn hình.** Kiểm bằng bảng phủ UC.
2. **Không có màn hình mồ côi**: mọi `SCR` có ít nhất một đường vào trong luồng điều hướng (trừ màn hình bắt đầu).
3. **Không tự đặt quy tắc mới trên màn hình.** Trường bắt buộc, giới hạn, thông báo lỗi phải trỏ tới `BR` có sẵn.
   Thấy cần quy tắc mới thì thêm vào DOC-04 (và DOC-03 mục 7), không chỉ vẽ lên màn hình.
4. **Bản phác đơn giản là đủ** (khung, nhãn, nút, không màu thương hiệu), trừ khi dự án yêu cầu thiết kế chi tiết.
   Mục tiêu là chốt **cái gì và ở đâu**, chưa phải **đẹp thế nào**.
5. **Nhãn và thông báo viết đúng chữ sẽ hiển thị thật**, dùng thuật ngữ dự án ở DOC-03 mục 11.
6. **Dữ liệu ví dụ phải là dữ liệu giả**, không dùng tên, số điện thoại, số tài khoản thật.
7. **Ghi rõ ai thấy màn hình / nút nào** khi có phân quyền, trỏ tới `BR` loại Phân quyền.
8. **Bảng nào có ID thì cột đầu là ID**; liên kết ghi ở cột `Trace`.

## 7. Checklist duyệt
Claude tự kiểm trước khi đánh `xong`. Người dùng dùng lại danh sách này khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | Bảng đầu có đủ: phiên bản, ngày, trạng thái, việc, chế độ | lõi |
| 2 | Mọi UC mức Must có trong bảng phủ, mọi bước của tác nhân trong luồng chính có màn hình | lõi |
| 3 | Mỗi `SCR` có wireframe (file hoặc link) đặt tên theo ID | lõi |
| 4 | Luồng điều hướng không có màn hình mồ côi, mọi mũi tên có tên hành động | lõi |
| 5 | Màn hình mức Must có chi tiết: trường dữ liệu, hành động, thông báo | lõi |
| 6 | Mọi trường bắt buộc, giới hạn, thông báo lỗi trỏ tới một `BR` có thật | lõi |
| 7 | Không dùng dữ liệu thật trong bản vẽ | lõi |
| 8 | Mọi `TBD` có câu hỏi ở mục 7 | lõi |
| 9 | ID đúng dạng, không trùng, không nhảy số | lõi |
| 10 | Mục 8 (cổng chốt) đã điền người chốt, ngày, phiên bản bản vẽ | lõi |
| 11 | Màn hình mức Must có đủ 4 trạng thái: trống, đang tải, lỗi, không có quyền | full |
| 12 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 8. Cổng sau tài liệu này: cổng Prototype
- Điều kiện qua cổng:
  1. DOC-19 được `ok`.
  2. Mục 8 ghi rõ người chốt (theo RACI của DOC-02), ngày, phiên bản bản vẽ được chốt.
  3. Không còn câu hỏi mở nào làm thay đổi danh sách màn hình hoặc luồng điều hướng.
- Qua cổng thì mở **BA-07 / DOC-06 (SRS)**.
- Sau khi chốt: đổi màn hình thì tăng phiên bản bản vẽ. Nếu SRS đã baseline thì phải qua CR.

## 9. Phân công mô hình
- Haiku: liệt kê các bước của tác nhân trong UC để dựng bảng phủ.
- Opus: chia màn hình, dựng luồng điều hướng, gắn thông báo với `BR`.
- Sonnet: dựng wireframe dạng HTML khi dự án cần bản phác bấm thử được.

## 10. Nguồn tham khảo giao diện
- Danh sách nguồn (mẫu nút bấm, bảng giá, chân trang, phông chữ, hiệu ứng chuyển động):
  `ghi-chu/chung/tham-khao-giao-dien.md`.
- Chỉ dùng khi dự án cần thiết kế chi tiết hoặc bản HTML bấm thử; bản phác thường vẫn theo quy tắc 4 ở mục 6.
