# Nguyên tắc DOC-04 — Quy tắc nghiệp vụ (Business Rules)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-11-30 | Review | BA-04 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-04-business-rules.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- Ghi **chính xác các luật lệ nghiệp vụ** mà hệ thống phải tuân theo, dưới dạng điều kiện → hành động → ngoại lệ,
  để lập trình viên và người kiểm thử hiểu giống nhau.
- Ví dụ: "Đơn hàng trên 10.000.000 đ phải được Trưởng phòng duyệt trước khi xuất kho, trừ khách hàng VIP."
- Một DOC-04 cho mỗi module, hoặc một DOC-04 chung chia theo module.

## 2. Khi nào làm, khi nào không
| Chế độ | DOC-04 |
|---|---|
| mvp | Không bắt buộc. Quy tắc chỉ cần đăng ký ở DOC-03 mục 7. Nên làm chi tiết cho quy tắc **tính tiền, phân quyền, pháp lý**. |
| standard | Bắt buộc, đủ mục lõi + `▸ full`. |
| maintain | Chỉ thêm / sửa quy tắc qua CR (DOC-18). |

- Làm **sau khi DOC-03 được `ok` và qua cổng Tiền đề**, song song với DOC-05.

## 3. Đầu vào và đầu ra
- **Đầu vào:** DOC-03 mục 7 (danh sách `BR` đã đăng ký) và mục 6 (`BRD`), văn bản pháp lý, SOP, quy định nội bộ,
  trả lời của stakeholder.
- **Đầu ra cho:**
  - DOC-05: bước nào của use case áp dụng quy tắc nào.
  - DOC-19: thông báo lỗi, trạng thái nút trên màn hình.
  - DOC-06: FR dẫn chiếu `BR`.
  - DOC-07, DOC-16: mỗi quy tắc là ít nhất một tiêu chí chấp nhận và một ca kiểm thử (đủ điều kiện, sai điều kiện, ngoại lệ).
  - DOC-11: quy tắc ràng buộc dữ liệu.

## 4. Các mục
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 1 | Mục đích & phạm vi | lõi | Module nào, dựa trên DOC-03 phiên bản nào |
| 2 | Danh mục quy tắc | lõi | Bảng `BR`: loại, ưu tiên, nguồn, hiệu lực, trace |
| 3 | Chi tiết quy tắc | lõi cho `BR` mức Must, ▸ full cho các mức khác | Mỗi `BR` một khối IF / THEN / UNLESS |
| 4 | Bảng quyết định | ▸ full | Chỉ dùng khi một quy tắc có từ 3 điều kiện kết hợp trở lên |
| 5 | Câu hỏi mở | lõi | Mọi `TBD` phải có câu hỏi ở đây |
| 6 | Nhật ký thay đổi | ▸ full | Sau baseline, mỗi thay đổi ghi kèm mã `CR` |

So với nguồn minipower:
- Chi tiết bắt buộc theo mức ưu tiên.
- Thêm "Câu hỏi mở".
- Quy định rõ: dùng lại ID `BR` đã đăng ký ở DOC-03.
- Chỉ dùng bảng quyết định từ 3 điều kiện trở lên.

## 5. ID và giá trị cố định
| Loại | Tên tiếng Anh | Dạng | Luật |
|---|---|---|---|
| BR | Business Rule | `{MOD}-BR-001` | **Dùng lại đúng ID đã đăng ký ở DOC-03 mục 7.** Phát hiện quy tắc mới: lấy số tiếp theo, và thêm dòng vào DOC-03 mục 7 (qua CR nếu DOC-03 đã baseline) |

**Loại quy tắc:**
| Loại | Tiếng Anh | Nghĩa | Ví dụ |
|---|---|---|---|
| Kiểm tra | Validation | Dữ liệu thế nào là hợp lệ | Số điện thoại có đúng 10 chữ số |
| Tính toán | Calculation | Công thức ra một con số | Thuế = giá trước thuế × 10% |
| Phân quyền | Authorization | Ai được làm gì | Chỉ Trưởng phòng được duyệt đơn trên 10 triệu |
| Suy luận | Inference | Từ dữ kiện suy ra kết luận | Khách mua trên 100 triệu/năm thì là VIP |
| Thời hạn | Timing | Việc phải xảy ra trong khoảng thời gian nào | Đơn chưa thanh toán sau 24 giờ thì tự huỷ |

Loại "Thời hạn" là bổ sung so với nguồn (nguồn chỉ có 4 loại đầu).

## 6. Quy tắc viết
1. **Mỗi `BR` một quy tắc.** Có hai kết luận khác nhau thì tách làm hai.
2. **Viết theo khung IF / THEN / UNLESS** (Nếu / Thì / Trừ khi). Mỗi điều kiện kiểm tra được bằng có / không.
3. **Con số luôn có đơn vị và mốc rõ ràng**: "trên 10.000.000 đ" (không bao gồm 10.000.000), "trong 24 giờ kể từ lúc tạo đơn".
   Ghi rõ "lớn hơn" hay "lớn hơn hoặc bằng".
4. **Không viết theo màn hình.** Đạt: "Không cho phép xuất kho khi đơn chưa được duyệt". Không đạt: "Nút Xuất kho bị mờ".
   Cách hiện trên màn hình thuộc DOC-19.
5. **Nguồn bắt buộc**: số hiệu văn bản và điều khoản, tên SOP, hoặc `SH` đã nói. Không có nguồn thì `TBD` và đặt câu hỏi.
6. **Ngày hiệu lực**: quy tắc theo luật hoặc chính sách có thể đổi theo thời gian; ghi ngày bắt đầu áp dụng (và ngày hết hạn nếu biết).
7. **Trace** ít nhất tới một `BRD`. Cột Trace được bổ sung `UC`, `FR` khi làm DOC-05, DOC-06.
8. **Không mâu thuẫn**: hai quy tắc cho kết quả ngược nhau trên cùng điều kiện thì phải ghi thứ tự ưu tiên giữa chúng.

## 7. Checklist duyệt
Claude tự kiểm trước khi đánh `xong`. Người dùng dùng lại danh sách này khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | Bảng đầu có đủ: phiên bản, ngày, trạng thái, việc, chế độ | lõi |
| 2 | Mọi `BR` ở DOC-03 mục 7 đều có trong danh mục, cùng ID | lõi |
| 3 | Mỗi `BR` có loại, ưu tiên, nguồn, ngày hiệu lực, trace tới `BRD` | lõi |
| 4 | Mỗi `BR` mức Must có khối chi tiết IF / THEN / UNLESS | lõi |
| 5 | Mọi con số có đơn vị và nói rõ có bao gồm mốc hay không | lõi |
| 6 | Không có quy tắc nào mô tả giao diện | lõi |
| 7 | Không có hai quy tắc mâu thuẫn mà không ghi thứ tự ưu tiên | lõi |
| 8 | Mọi `TBD` có câu hỏi ở mục 5 | lõi |
| 9 | ID đúng dạng, không trùng, không nhảy số | lõi |
| 10 | Quy tắc có từ 3 điều kiện kết hợp có bảng quyết định, và bảng phủ hết mọi tổ hợp | full |
| 11 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 8. Cổng sau tài liệu này
- DOC-04 và DOC-05 cùng được `ok` thì mở **BA-06 / DOC-19 (Prototype)**.
- Sau baseline: thêm / sửa / bỏ `BR` phải qua CR. Các UC, FR, AC, TC có trace tới `BR` đó phải được xem lại
  (việc đã `ok` liên quan có thể bị trả lại).

## 9. Phân công mô hình
- Haiku: tìm và trích điều khoản trong văn bản pháp lý, SOP.
- Opus: viết IF / THEN / UNLESS, phát hiện mâu thuẫn, dựng bảng quyết định.
