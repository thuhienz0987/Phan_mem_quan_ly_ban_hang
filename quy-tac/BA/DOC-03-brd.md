# Nguyên tắc DOC-03 — Tài liệu yêu cầu nghiệp vụ (BRD — Business Requirements Document)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-11-30 | Review | BA-03 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-03-brd.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- Trả lời: **doanh nghiệp cần gì, trong phạm vi nào**. Chưa nói phần mềm làm thế nào; phần đó thuộc SRS (DOC-06).
- Là **gốc của chuỗi truy vết**: mọi yêu cầu chức năng (FR) về sau phải lần ngược được về một yêu cầu nghiệp vụ `BRD`
  hoặc một use case.
- Là nơi **khai báo module** lần đầu. Mã module (`MOD`) dùng trong mọi ID về sau lấy từ đây.
- Mỗi dự án có một DOC-03. Dự án lớn có thể tách theo giai đoạn, nhưng ID không được trùng.

## 2. Khi nào làm, khi nào không
| Chế độ | DOC-03 |
|---|---|
| mvp | **Bắt buộc**, bản lõi. |
| standard | Bắt buộc, đủ mục lõi + `▸ full`. |
| maintain | Không viết lại. Yêu cầu mới hoặc thay đổi đi qua CR (DOC-18) và tăng phiên bản. |

- Làm **sau khi DOC-01 và DOC-02 được `ok`** (ở mvp không có DOC-01, DOC-02 thì làm đầu tiên và ghi Sponsor,
  Business Owner thẳng vào mục Phê duyệt).
- Sau DOC-03 là **cổng Tiền đề** (mục 8).

## 3. Đầu vào và đầu ra
- **Đầu vào:** DOC-01 (`G`, giả định `A`, ràng buộc `C`, rủi ro), DOC-02 (ai cung cấp yêu cầu, ai duyệt),
  biên bản phỏng vấn / workshop, quy trình hiện tại (SOP), văn bản pháp lý liên quan.
- **Đầu ra cho:**
  - DOC-04 Business Rules: chi tiết các `BR` đã đăng ký ở mục 7.
  - DOC-05 Use Cases: mỗi `BRD` mức Must phải có ít nhất một UC hoặc FR phủ (kiểm ở DOC-05, DOC-06).
  - DOC-06 SRS: cột "Nguồn" của FR trỏ về `BRD` hoặc UC.
  - DOC-14, DOC-15: phạm vi và ưu tiên để ước lượng, lập kế hoạch.
  - DOC-18: sau baseline, mọi thay đổi `BRD` và phạm vi phải qua CR.

## 4. Các mục
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 1 | Tóm tắt điều hành | lõi | Tối đa 5 câu |
| 2 | Mục tiêu nghiệp vụ | lõi | Bảng `BO`, mỗi BO trỏ về một `G` của DOC-01 |
| 3 | Phạm vi | lõi | 3.1 Trong phạm vi · 3.2 Ngoài phạm vi · 3.3 Danh mục module |
| 3.4 | Biên giới & giao diện | ▸ full | Hệ thống / bên ngoài nào trao đổi với hệ thống |
| 4 | Hiện trạng (AS-IS) | ▸ full | Đang làm thế nào, đau ở đâu |
| 5 | Tương lai (TO-BE) | ▸ full | Sẽ làm thế nào, khác gì hiện tại |
| 6 | Yêu cầu nghiệp vụ | lõi | Bảng `BRD`, phần chính của tài liệu |
| 7 | Quy tắc nghiệp vụ (đăng ký) | lõi | Bảng `BR` ngắn; chi tiết ở DOC-04 nếu có |
| 8 | Ràng buộc | lõi | Bảng `C` |
| 9 | Giả định | lõi | Bảng `A` |
| 10 | Phụ thuộc | ▸ full | Điều bên ngoài dự án phải xảy ra thì dự án mới làm được |
| 11 | Thuật ngữ dự án | lõi | Từ ngữ nghiệp vụ riêng của dự án này |
| 12 | Câu hỏi mở | lõi | Cột "Loại" phân biệt câu hỏi **phạm vi** với câu hỏi khác |
| 13 | Phê duyệt | ▸ full | Người ký lấy từ RACI của DOC-02 |

So với nguồn minipower:
- Bỏ mục "Kiểm soát tài liệu" riêng (đã có bảng đầu theo quy ước C-06).
- Thêm "Danh mục module" (3.3), vì ID có tiền tố module.
- Thêm "Câu hỏi mở" (12), dùng cho cổng Tiền đề.
- Mã yêu cầu nghiệp vụ là `BRD` (nguồn dùng `BRQ`), theo quyết định của người dùng.

## 5. ID dùng trong tài liệu
| Loại | Tên tiếng Anh | Dạng | Mức | Luật |
|---|---|---|---|---|
| BO | Business Objective | `BO-001` | dự án | Trỏ về đúng một `G` (DOC-01). Ở mvp không có DOC-01 thì để trống cột Trace |
| BRD | Business Requirement | `{MOD}-BRD-001` | module | Trỏ về ít nhất một `BO`; có Nguồn là `SH` hoặc tài liệu; có ưu tiên MoSCoW |
| BR | Business Rule | `{MOD}-BR-001` | module | Đăng ký lần đầu ở đây. DOC-04 dùng lại **đúng ID này**, không đánh số mới |
| C | Constraint | `C-001` | dự án | Dùng chung dãy số với DOC-01: dùng lại `C` đã có, thêm mới thì lấy số tiếp theo |
| A | Assumption | `A-001` | dự án | Như `C` |

- `MOD` khai báo ở mục 3.3. Claude chép bảng này sang `ghi-chu/chung/module.md` của dự án để script kiểm.
- Dự án chỉ có một module thì được bỏ MOD (`BRD-001`), nhưng phải ghi rõ ở mục 3.3.

## 6. Quy tắc viết
1. **Viết nhu cầu, không viết giải pháp.** Đạt: "Kế toán cần đối soát công nợ theo từng khách hàng hằng ngày".
   Không đạt: "Hệ thống có nút Đối soát trên màn hình công nợ" (đó là FR hoặc màn hình).
2. **Mỗi `BRD` một nhu cầu.** Có chữ "và" nối hai việc khác nhau thì tách thành hai `BRD`.
3. **Mỗi `BRD` có tiêu chí thành công nghiệp vụ**: làm sao biết nhu cầu đã được đáp ứng.
4. **Không bịa nguồn.** Mỗi `BRD` ghi ai yêu cầu (`SH`) hoặc tài liệu nào. Không rõ thì `TBD` và đặt câu hỏi ở mục 12.
5. **Ngoài phạm vi phải ghi rõ**, kể cả những thứ người dùng hay tưởng là có. Đây là chỗ chặn tranh cãi về sau.
6. **Ưu tiên MoSCoW**: Must / Should / Could / Won't. "Won't" nghĩa là lần này không làm, vẫn giữ dòng để biết đã cân nhắc.
7. **Thuật ngữ dự án** ở mục 11; từ viết tắt chung thì dùng bảng thuật ngữ của khung, không chép lại.
8. **Bảng nào có ID thì cột đầu là ID**; liên kết ghi ở cột `Trace`, các ID cách nhau bằng dấu phẩy.

## 7. Checklist duyệt
Claude tự kiểm trước khi đánh `xong`. Người dùng dùng lại danh sách này khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | Bảng đầu có đủ: phiên bản, ngày, trạng thái, việc, chế độ | lõi |
| 2 | Mỗi `BO` trỏ về một `G` của DOC-01 (nếu có DOC-01) | lõi |
| 3 | Có cả "Trong phạm vi" và "Ngoài phạm vi", mỗi phần ít nhất 1 dòng | lõi |
| 4 | Mọi `MOD` dùng trong ID đều có trong danh mục module (3.3) | lõi |
| 5 | Mỗi `BRD` có: Trace tới `BO`, Nguồn, ưu tiên MoSCoW, tiêu chí thành công | lõi |
| 6 | Không có `BRD` nào viết dưới dạng giải pháp kỹ thuật hoặc màn hình | lõi |
| 7 | Không có `BRD` nào gộp hai nhu cầu | lõi |
| 8 | `A`, `C` không trùng số với DOC-01 cho hai nội dung khác nhau | lõi |
| 9 | Mọi `TBD` có câu hỏi ở mục 12 | lõi |
| 10 | ID đúng dạng, không trùng, không nhảy số | lõi |
| 11 | AS-IS và TO-BE có cùng các bước chính để so sánh được | full |
| 12 | Người ký ở mục 13 khớp với dòng DOC-03 trong RACI của DOC-02 | full |
| 13 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 8. Cổng sau tài liệu này: cổng Tiền đề
- Điều kiện qua cổng:
  1. DOC-03 được `ok`.
  2. **Không còn câu hỏi mở loại "phạm vi"** chưa có trả lời ở mục 12.
  3. Mọi `BRD` mức Must có Nguồn và tiêu chí thành công.
- Qua cổng thì mở **BA-04 / DOC-04 (Business Rules)** và **BA-05 / DOC-05 (Use Cases)**.
- Không qua cổng: liệt kê điều kiện còn thiếu cho người dùng, không làm tiếp DOC-04, DOC-05.
- Sau khi baseline (1.0): thay đổi phạm vi hoặc `BRD` đều phải mở CR ở DOC-18.

## 9. Phân công mô hình
- Haiku: gom biên bản, tách các câu yêu cầu thô và người nói.
- Opus: viết `BRD`, phân phạm vi, so AS-IS / TO-BE, gắn ưu tiên.
