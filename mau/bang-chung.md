# Bằng chứng — [ID việc]: [tên việc]

| Việc | Quy trình | Ngày bắt đầu | Ngày xong | Mô hình đã dùng | Người duyệt |
|---|---|---|---|---|---|
| DEV-xx | viết tài liệu / lập trình / sửa lỗi | YYYY-MM-DD | YYYY-MM-DD | Haiku / Sonnet / Opus (bước nào mô hình nào) | người dùng (`ok` ở bảng việc) |

> Quy ước bằng chứng: `quy-tac/quy-trinh/README.md` mục 4. Quy trình: `quy-tac/quy-trinh/[file quy trình].md`.
> File này đặt ở `bang-chung/ID-việc/README.md`. File gốc (kết quả lệnh, ảnh, diff) đặt cùng thư mục, tên bắt đầu bằng số bước.
> Không ghi mật khẩu, khoá API, token, dữ liệu cá nhân thật. Ví dụ dùng dữ liệu giả.

## 1. Phạm vi
- ID liên quan (FR / AC / BR / DOC / CR / TC): [ ]
- Đầu vào đã `xong` và `ok`: [ID việc cần trước]
- Mức độ (chỉ việc sửa lỗi): Nghiêm trọng / Cao / Trung bình / Thấp

## 2. Kế hoạch (lập trình, sửa lỗi)
- File sẽ tạo / sửa: [ ]
- Test sẽ viết: [ ]
- Cần người dùng duyệt trước (thư viện mới, đổi dữ liệu, đổi API, lệch thiết kế): [không / có: ...]

## 3. Các bước
Mỗi bước bắt buộc của quy trình có một dòng. Bước bỏ qua: Kết quả ghi `bỏ qua` và lý do ở Ghi chú.

| Bước | Việc | Bằng chứng (file / link) | Kết quả (đạt / không) | Ghi chú |
|---|---|---|---|---|
| 1 | Đọc đầu vào theo ID | `01-xem-id.txt` | đạt | |
| 2 | | | | |
| 3 | | | | |

## 4. Bảng phủ (lập trình, sửa lỗi)
| AC | Test tự động | TC (DOC-16) | Kết quả |
|---|---|---|---|
| MOD-AC-001 | `test_MOD_AC_001_...` | MOD-TC-001 | đạt |

## 5. Nguyên nhân gốc (sửa lỗi)
- Vì sao sai: [ ]
- Từ khi nào / do thay đổi nào: [ ]
- Code sai hay tài liệu sai: [code / tài liệu → CR-xxx]
- Chỗ khác cùng kiểu lỗi: [không / việc mới DEV-xx]

## 6. Chưa làm được / rủi ro
| # | Nội dung | Vì sao | Đề xuất | Cần người dùng quyết? |
|---|---|---|---|---|
| 1 | | | | có / không |

## 7. Đủ bằng chứng chưa
- [ ] Mọi bước bắt buộc có dòng ở mục 3, có file bằng chứng hoặc lý do bỏ qua
- [ ] File bằng chứng là kết quả **nguyên văn** của **lần chạy cuối** (sửa sau khi chạy thì đã chạy lại)
- [ ] `truy-vet.js` 0 lỗi (file kết quả có trong thư mục)
- [ ] Lập trình / sửa lỗi: mọi AC trong phạm vi có test đạt, test đỏ trước khi sửa đã lưu
- [ ] Không có mật khẩu, khoá, token, dữ liệu cá nhân thật trong thư mục
- [ ] Mọi chỗ "Dừng chờ duyệt" của quy trình đã có câu trả lời của người dùng (ghi ngày ở Ghi chú)
- [ ] Ghi chú của việc trong bảng việc trỏ tới `bang-chung/ID-việc/`
