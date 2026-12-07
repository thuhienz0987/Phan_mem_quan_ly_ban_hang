# Quy trình: lập trình một tính năng từ FR / AC

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-12-01 | Review | C-15 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Nguyên tắc chung và quy ước bằng chứng: `quy-tac/quy-trinh/README.md`. Mẫu bằng chứng: `mau/bang-chung.md`.

## 1. Quy trình này để làm gì
- Biến một hoặc vài FR đã chốt thành code chạy được, **mỗi AC có ít nhất một test tự động** chứng minh code làm đúng.
- Để lại bằng chứng: test chạy đạt, build đạt, AC nào được test nào phủ.

## 2. Khi nào dùng, khi nào không
| Dùng | Không dùng |
|---|---|
| Làm FR đã baseline (DOC-06 `ok`) và có AC (DOC-07 `ok`) | FR chưa có AC → viết AC trước (`viet-tai-lieu.md`) |
| Làm thay đổi theo CR đã `Approved` | Phần mềm chạy sai so với tài liệu → `sua-loi.md` |
| Làm script / công cụ nội bộ có FR rõ | Thử nghiệm kỹ thuật (PoC) → ghi kết quả vào ADR (DOC-09), không cần quy trình này |

## 3. Đầu vào
- Dòng việc (ví dụ `DEV-07`) ghi rõ FR nào; các việc "Cần trước" đã `xong` và `ok`.
- Đọc theo ID: `node thong-ke/truy-vet.js xem` cho FR, các AC của FR, `BR`, `SCR`, `NFR` liên quan.
- Thiết kế đã có: DOC-08 (kiến trúc), DOC-11 (dữ liệu), DOC-12 (API), ADR (DOC-09).
- Lệnh chạy test, lint, build của dự án (ghi trong `CLAUDE.md` dự án hoặc README code).

## 4. Các bước
| Bước | Làm gì | Ai / mô hình | Đầu ra | Bằng chứng bắt buộc | Dừng chờ duyệt? |
|---|---|---|---|---|---|
| 1 | Hiểu phạm vi: `xem` FR, AC, BR, SCR, API; liệt kê AC phải đạt | Haiku | Danh sách AC của việc | `01-xem-id.txt` (đầu ra lệnh) | không |
| 2 | Lập kế hoạch: file sẽ tạo / sửa, test sẽ viết (AC → tên test), thư viện cần dùng | Sonnet (Opus nếu đụng nhiều module) | Kế hoạch trong README bằng chứng | README: mục "Kế hoạch" + bảng AC → test | **có**, nếu kế hoạch lệch thiết kế hoặc cần việc ở mục 6 |
| 3 | Viết test từ AC **trước** (hoặc cùng lúc với code). Mỗi AC ≥ 1 test; tên test chứa ID AC | Sonnet | File test | `03-test-do.txt`: test chạy **chưa đạt** trước khi có code (chứng tỏ test thật sự kiểm) | không |
| 4 | Viết code cho tới khi test đạt | Sonnet | Code | Tóm tắt thay đổi `04-diff.txt` (`git diff --stat`) | không |
| 5 | Chạy toàn bộ test + lint + build | Sonnet | Tất cả đạt | `05-test.txt`, `05-lint.txt`, `05-build.txt` (nguyên văn) | không |
| 6 | Tự review so với AC và NFR: từng AC đạt chưa, NFR (bảo mật, hiệu năng, nhật ký kiểm toán) có bị bỏ sót không | Opus | Bảng review | `06-review.md`: bảng cột AC / NFR, Test hoặc cách kiểm, Kết quả | không |
| 7 | Có giao diện: chạy thật, chụp màn hình các AC chính, so với SCR (DOC-19) | Sonnet | Ảnh chụp | `07-*.png` (dữ liệu giả) | không |
| 8 | Cập nhật truy vết: dòng TC trong DOC-16 trỏ về AC, ghi tên test tự động; chạy `truy-vet.js` | Haiku | DOC-16 cập nhật, 0 lỗi truy vết | `08-truy-vet.txt` | không |
| 9 | Cập nhật bộ nhớ, đánh `xong` (README quy trình mục 6) | Haiku | Bảng việc cập nhật | Ghi chú việc trỏ `bang-chung/ID/` | **có**: chờ người dùng `ok` |

## 5. Ánh xạ AC → test → TC
- Tên test chứa ID AC để máy dò được, ví dụ `test_BILL_AC_005_tu_choi_hoa_don_am` hoặc `it("BILL-AC-005: từ chối…")`.
- Một AC có thể có nhiều test (đúng, sai, biên). Một test chỉ nên kiểm một AC chính.
- Mỗi TC ở DOC-16 ghi: AC được kiểm (cột `Trace`), loại (tự động / tay), tên test tự động.
- Bảng phủ trong README bằng chứng: `| AC | Test tự động | TC | Kết quả |`. **AC nào trống cột test thì việc chưa xong**,
  trừ khi AC đó chỉ kiểm được bằng tay (ghi lý do, kèm bằng chứng kiểm tay).

## 6. Việc phải hỏi người dùng trước (dừng lại)
| Tình huống | Làm gì |
|---|---|
| Phải làm khác thiết kế (DOC-08, ADR) | Dừng, trình lý do; cần thì ghi ADR mới |
| Thêm thư viện / phụ thuộc mới | Dừng, nêu tên, phiên bản, giấy phép, vì sao cần |
| Đổi cấu trúc cơ sở dữ liệu (bảng, cột, ràng buộc) | Theo DOC-11: nếu đã baseline thì qua CR, kèm kế hoạch chuyển dữ liệu (migration) |
| Đổi API làm hỏng bên gọi cũ (bỏ trường, đổi kiểu, đổi nghĩa) | Theo DOC-12 quy tắc 7 (tăng phiên bản đường dẫn) và qua CR |
| AC mâu thuẫn hoặc không làm được | Dừng, ghi câu hỏi; không tự đổi AC |
| Cần làm thêm ngoài FR được giao | Không làm; đề xuất việc mới hoặc CR |

## 7. Chia việc song song
- Chia theo **module hoặc theo file**, không chia theo tầng (giao diện / xử lý / dữ liệu) khi các tầng sửa chung file.
- Hai việc cùng sửa một file (file cấu hình, file định tuyến, migration) thì chạy lần lượt; ghi tên file vào Ghi chú việc
  để `ke-hoach.js` cảnh báo.
- Migration cơ sở dữ liệu luôn do **một** việc làm tại một thời điểm.
- Mỗi subagent chạy test của phần mình; việc cuối đợt chạy **toàn bộ** test một lần để bắt va chạm.

## 8. Định nghĩa "xong" (DoD) cho việc lập trình
- [ ] Mọi AC của việc có test tự động (hoặc kiểm tay có lý do) và **đạt**
- [ ] Test đỏ trước khi có code đã được lưu (bước 3)
- [ ] Toàn bộ test, lint, build đạt (file nguyên văn ở bước 5)
- [ ] Bảng review AC / NFR không còn dòng "không đạt"
- [ ] DOC-16 có TC trỏ AC; `truy-vet.js` 0 lỗi
- [ ] Không có mật khẩu, khoá, dữ liệu thật trong code, test, bằng chứng
- [ ] Không có thư viện mới / đổi dữ liệu / đổi API chưa được duyệt
- [ ] Chưa commit / push nếu người dùng chưa yêu cầu

## 9. Phân công mô hình
- Haiku: đọc ID, gom danh sách AC, chạy lệnh và lưu kết quả, cập nhật DOC-16 và bộ nhớ.
- Sonnet: lập kế hoạch file, viết test, viết code, chạy test / lint / build.
- Opus: tự review so với AC và NFR; kế hoạch khi việc đụng nhiều module; quyết định khi phải lệch thiết kế (trình người dùng).
