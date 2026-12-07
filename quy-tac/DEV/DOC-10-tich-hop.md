# Nguyên tắc DOC-10 — Đặc tả tích hợp (Integration Specification)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-12-01 | Review | DEV-03 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-10-tich-hop.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- Mô tả **mọi chỗ hệ thống trao đổi dữ liệu với hệ thống khác**: hệ thống nào, chiều nào, bằng cách gì, dữ liệu gì,
  bao lâu một lần, xác thực ra sao, và **khi bên kia lỗi thì làm gì**.
- Tích hợp là nơi dự án hay trễ nhất, vì phụ thuộc vào bên ngoài: tài liệu của đối tác thiếu, môi trường thử không có,
  dữ liệu không khớp. Tài liệu này giúp **lộ ra các rủi ro đó sớm**.

## 2. Khi nào làm, khi nào không
| Chế độ | DOC-10 |
|---|---|
| mvp | Không bắt buộc theo bộ tối thiểu. **Có tích hợp hệ thống ngoài thì bắt buộc bản lõi** (danh mục + chi tiết cho tích hợp mức Must). |
| standard | Bắt buộc khi có tích hợp, đủ mục lõi + `▸ full`. |
| maintain | Cập nhật khi CR thêm / đổi tích hợp, hoặc đối tác đổi phiên bản API. |

- Làm **sau khi DOC-08 (SAD) được `ok`**. Đây là phần bổ sung của SAD.
- Hệ thống không có tích hợp nào: không làm, ghi một dòng ở DOC-08 mục 1.4.

## 3. Đầu vào và đầu ra
- **Đầu vào:** DOC-03 mục 3.4 (biên giới & giao diện), DOC-08 (thành phần làm tích hợp), DOC-06 (FR cần dữ liệu từ ngoài),
  DOC-13 (NFR về thời gian phản hồi, khả dụng), tài liệu API của đối tác, ADR liên quan.
- **Đầu ra cho:**
  - DOC-11: ánh xạ dữ liệu giữa hai bên.
  - DOC-12: API mà hệ thống mình mở ra cho đối tác gọi.
  - DOC-16: kiểm thử tích hợp, kiểm thử hợp đồng với đối tác.
  - DOC-17: cấu hình địa chỉ, tường lửa, chứng chỉ, nơi lưu bí mật cho từng môi trường.

## 4. Các mục
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 1 | Tổng quan: bản đồ tích hợp + nguyên tắc chung | lõi | Sơ đồ mermaid tất cả hệ thống ngoài |
| 2 | Danh mục tích hợp | lõi | Bảng `INT`, mỗi tích hợp một dòng |
| 3 | Chi tiết tích hợp | lõi cho `INT` mức Must, ▸ full cho các mức khác | Mỗi `INT` một khối |
| 4 | Hợp đồng dữ liệu (payload) | lõi cho `INT` mức Must | Trường, kiểu, bắt buộc, ví dụ; ánh xạ chi tiết ở DOC-11 |
| 5 | Xử lý lỗi & phục hồi | lõi | Hết thời gian chờ, thử lại, chống trùng, khi đối tác ngừng thì người dùng thấy gì |
| 6 | Bảo mật | lõi | Xác thực, mã hoá, nơi lưu bí mật (không ghi bí mật vào tài liệu) |
| 7 | Giám sát & hỗ trợ | ▸ full | Chỉ số theo dõi, cảnh báo, đầu mối liên hệ hai bên |
| 8 | Câu hỏi mở cho đối tác | lõi | Mọi `TBD` phải có câu hỏi ở đây, kèm người hỏi và hạn |

So với nguồn minipower:
- **Xử lý lỗi** tách thành mục lõi riêng.
- Thêm **câu hỏi mở cho đối tác**, **môi trường thử của đối tác** và **phiên bản API của đối tác**.

## 5. ID và giá trị cố định
| Loại | Tên tiếng Anh | Dạng | Mức | Luật |
|---|---|---|---|---|
| INT | Integration | `INT-001` | dự án | Mỗi cặp (hệ thống ngoài, mục đích trao đổi) một `INT`. Trace tới FR / UC / ADR / NFR |

**Chiều:** Vào (hệ thống ngoài gọi mình / gửi cho mình) · Ra (mình gọi / gửi đi) · Hai chiều.

**Kiểu tích hợp:**
| Kiểu | Tiếng Anh | Khi nào dùng |
|---|---|---|
| Gọi API đồng bộ | Synchronous API | Cần kết quả ngay (tra cứu, kiểm tra) |
| Sự kiện / Webhook | Event / Webhook | Báo cho bên kia khi có thay đổi, không cần chờ |
| Hàng đợi tin nhắn | Message queue | Khối lượng lớn, cần chịu lỗi tốt |
| Trao đổi file theo lô | Batch file | Đối chiếu định kỳ, hệ thống cũ |
| Trích – chuyển – nạp dữ liệu | ETL | Đồng bộ dữ liệu sang kho báo cáo |

## 6. Quy tắc viết
1. **Mỗi hệ thống ngoài ở DOC-03 mục 3.4 có ít nhất một `INT`.** Hệ thống không còn tích hợp thì ghi lý do.
2. **Mỗi `INT` mức Must có đủ:** đối tác và đầu mối (`SH`), chiều, kiểu, giao thức, tần suất và khối lượng (con số),
   xác thực, dữ liệu trao đổi, SLA của đối tác, phiên bản API đối tác, môi trường thử của đối tác.
3. **Xử lý lỗi bắt buộc cụ thể:**
   - thời gian chờ tối đa (timeout);
   - thử lại mấy lần, cách nhau bao lâu;
   - chống xử lý trùng khi thử lại (idempotency);
   - tin nhắn lỗi mãi thì đi đâu;
   - **người dùng thấy gì** khi đối tác ngừng (dẫn FR / thông báo ở DOC-19).
4. **Không ghi bí mật** (mật khẩu, khoá API, chứng chỉ) vào tài liệu. Chỉ ghi **loại** xác thực và **nơi lưu**.
5. **Dữ liệu cá nhân gửi ra ngoài phải ghi rõ** trường nào, cơ sở pháp lý / thoả thuận, và có mã hoá không (dẫn NFR-C, NFR-S).
6. **Ví dụ payload dùng dữ liệu giả.**
7. **Ghi phiên bản API của đối tác** và đối tác báo trước bao lâu khi đổi phiên bản.
8. **Bảng nào có ID thì cột đầu là ID**; liên kết ghi ở cột `Trace`.

## 7. Checklist duyệt
Claude tự kiểm trước khi đánh `xong`. Người dùng dùng lại danh sách này khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | Bảng đầu đủ; dòng "Dựa trên" đúng phiên bản DOC-08, DOC-06 | lõi |
| 2 | Bản đồ tích hợp có mọi hệ thống ngoài; mỗi hệ thống ở DOC-03 mục 3.4 có `INT` hoặc lý do | lõi |
| 3 | Mỗi `INT` có chiều, kiểu, ưu tiên, trace tới FR / UC | lõi |
| 4 | Mỗi `INT` mức Must có đủ các trường ở quy tắc 2, có con số tần suất và khối lượng | lõi |
| 5 | Mỗi `INT` mức Must có xử lý lỗi: timeout, thử lại, chống trùng, nơi chứa lỗi, người dùng thấy gì | lõi |
| 6 | Không có bí mật trong tài liệu; nơi lưu bí mật được ghi | lõi |
| 7 | Dữ liệu cá nhân gửi ra ngoài được ghi rõ và có cơ sở | lõi |
| 8 | Payload ví dụ là dữ liệu giả | lõi |
| 9 | Mọi `TBD` có câu hỏi ở mục 8, có người hỏi và hạn | lõi |
| 10 | ID đúng dạng, không trùng, không nhảy số | lõi |
| 11 | Có chỉ số giám sát và cảnh báo cho mỗi `INT` mức Must | full |
| 12 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 8. Cổng sau tài liệu này
- DOC-10 được `ok` thì mở **DEV-04 / DOC-11 (Mô hình dữ liệu)**. Sau DOC-11 là **DEV-05 / DOC-12 (API)**.
- Đối tác đổi API / đổi SLA sau baseline: mở CR, chạy `node thong-ke/truy-vet.js anh-huong INT-xxx` để xem ảnh hưởng.

## 9. Phân công mô hình
- Haiku: đọc tài liệu API của đối tác, trích trường dữ liệu, giới hạn, mã lỗi.
- Opus: chọn kiểu tích hợp, thiết kế xử lý lỗi, đánh giá rủi ro phụ thuộc đối tác.
- Sonnet: viết thử gọi API đối tác (PoC), kiểm thử hợp đồng.
