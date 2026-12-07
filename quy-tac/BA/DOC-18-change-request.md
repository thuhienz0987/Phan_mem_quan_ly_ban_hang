# Nguyên tắc DOC-18 — Sổ yêu cầu thay đổi (Change Request Register)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-11-30 | Review | BA-10 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-18-change-request.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- Ghi **mọi thay đổi sau khi tài liệu đã được chốt (baseline)**: ai muốn đổi, đổi gì, ảnh hưởng tới đâu, ai quyết định,
  đã làm xong chưa.
- Giữ cho phạm vi không "phình" âm thầm: thay đổi nào cũng có dấu vết, có người duyệt, có đánh giá chi phí và thời gian.
- Là **đơn vị công việc chính** ở chế độ maintain.

## 2. Khi nào làm, khi nào không
| Chế độ | DOC-18 |
|---|---|
| mvp | **Bắt buộc bản lõi kể từ thay đổi đầu tiên sau baseline** (hệ quả của quy ước C-06: sau baseline chỉ được đổi qua CR). |
| standard | Bắt buộc, đủ mục lõi + `▸ full`, mở ngay khi DOC-06 được baseline. |
| maintain | Bắt buộc. Mỗi việc là một CR. |

- **Tài liệu chưa baseline (phiên bản 0.x) thì sửa thẳng, không cần CR.**
- Tài liệu đã baseline (đã `ok`, phiên bản 1.0 trở lên) thì **không sửa thẳng**; mở CR trước.

## 3. Đầu vào và đầu ra
- **Đầu vào:** yêu cầu thay đổi từ stakeholder (email, biên bản), lỗi phát hiện trong tài liệu, thay đổi luật / chính sách,
  RACI của DOC-02 (ai được duyệt CR).
- **Đầu ra cho:**
  - Các tài liệu bị ảnh hưởng: phiên bản mới (1.0 → 1.1, hoặc 2.0).
  - Bảng việc: CR được duyệt sinh ra các việc cập nhật; các việc đã `ok` bị ảnh hưởng chuyển thành `↩ trả lại`.
  - DOC-16: danh sách ca kiểm thử phải chạy lại (regression).
  - DOC-14, DOC-15: điều chỉnh ước lượng, kế hoạch.

## 4. Các mục
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 1 | Tổng quan | lõi | Baseline hiện tại của từng tài liệu, ai duyệt CR (theo RACI) |
| 2 | Nhật ký CR | lõi | Mỗi CR một dòng |
| 3 | Chi tiết CR | lõi | Mỗi CR một khối: mô tả, tác động, quyết định, triển khai |
| 4 | Lịch sử baseline | lõi | Mỗi lần chốt phiên bản một dòng |
| 5 | Biên bản họp duyệt thay đổi | ▸ full | Khi có hội đồng duyệt (CCB) họp |
| 6 | Chỉ số | ▸ full | **Do script đếm**: số CR theo trạng thái, theo loại, theo người yêu cầu |

So với nguồn minipower:
- **Một bộ trạng thái duy nhất.** Nguồn có hai bộ trạng thái không khớp nhau.
- **Nối thẳng với bảng việc.** CR được duyệt thì sinh việc mới và trả lại các việc `ok` bị ảnh hưởng.
- **Phân tích tác động dựa trên truy vết** (script C-07), không dò tay.
- **Chỉ số do script đếm.**

## 5. ID và giá trị cố định
| Loại | Tên tiếng Anh | Dạng | Mức | Luật |
|---|---|---|---|---|
| CR | Change Request | `CR-001` | dự án | Mỗi CR một thay đổi về mặt ý nghĩa; không gộp nhiều yêu cầu không liên quan |
| BL | Baseline | `BL-<tài liệu>-<phiên bản>`, ví dụ `BL-DOC06-1.1` | dự án | Mỗi lần một tài liệu được chốt phiên bản |

**Trạng thái CR** (một bộ duy nhất, theo quy ước C-06):
```
Proposed (đề xuất) → Approved (duyệt) → Implemented (đã cập nhật xong)
                   ↘ Rejected (từ chối)
                   ↘ Deferred (hoãn — phải có ngày xem lại)
```

**Loại CR:**
| Loại | Nghĩa | Phiên bản tài liệu |
|---|---|---|
| Thêm | Thêm yêu cầu / quy tắc / màn hình mới | tăng số nhỏ: 1.0 → 1.1 |
| Sửa | Đổi nội dung yêu cầu đã có | tăng số nhỏ |
| Bỏ | Bỏ yêu cầu (giữ dòng, ghi `[HUỶ] CR-xxx`) | tăng số nhỏ |
| Biên tập | Sửa chữ, định dạng, không đổi ý nghĩa | tăng số nhỏ; được duyệt nhanh, không cần phân tích tác động |
| Lớn | Đổi mục tiêu, phạm vi, thêm / bỏ module | tăng số lớn: 1.x → 2.0 |

## 6. Quy tắc viết
1. **Không sửa thẳng tài liệu đã baseline.** Mở CR, chờ `Approved`, rồi mới sửa và tăng phiên bản.
2. **Mỗi CR ghi rõ ID bị ảnh hưởng** (`BRD`, `UC`, `FR`, `BR`, `NFR`, `SCR`, `AC`…), không chỉ ghi tên tài liệu.
3. **Phân tích tác động đi theo chuỗi truy vết**: từ ID bị đổi, lần xuôi tới mọi ID trỏ tới nó (BRD → UC → FR → AC → TC).
   Khi có script C-07 thì dùng script liệt kê, không dò tay.
4. **Tác động phải có con số**: thêm bao nhiêu ngày công, chi phí, lùi mốc nào; ảnh hưởng NFR nào.
5. **Người duyệt CR lấy từ RACI của DOC-02.** CR loại Lớn cần cả Sponsor.
6. **Deferred phải có ngày xem lại**; Rejected giữ lại dòng và lý do.
7. **CR được duyệt thì Claude:**
   - thêm các việc cập nhật vào bảng việc của nhánh liên quan (Ghi chú có mã CR);
   - đổi cột Duyệt của các việc đã `ok` bị ảnh hưởng thành `↩ trả lại`, lý do "CR-xxx";
   - báo người dùng danh sách việc bị trả lại.
8. **Implemented** chỉ khi mọi tài liệu bị ảnh hưởng đã có phiên bản mới và các ca kiểm thử hồi quy đã chạy.
9. **Bảng nào có ID thì cột đầu là ID**; liên kết ghi ở cột `Trace`.

## 7. Checklist duyệt
Claude tự kiểm trước khi đánh `xong` (cho mẫu này) và trước khi trình mỗi CR. Người dùng dùng lại khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | Bảng đầu có đủ: phiên bản, ngày, trạng thái, việc, chế độ | lõi |
| 2 | Mục tổng quan ghi baseline hiện tại của từng tài liệu và người duyệt CR | lõi |
| 3 | Mỗi CR có người yêu cầu (`SH`), lý do, loại, trạng thái hợp lệ | lõi |
| 4 | Mỗi CR liệt kê ID bị ảnh hưởng và tài liệu bị ảnh hưởng | lõi |
| 5 | Tác động có con số (ngày công / chi phí / mốc) | lõi |
| 6 | CR đã quyết định có người quyết, ngày, lý do; Deferred có ngày xem lại | lõi |
| 7 | CR Implemented có phiên bản mới của mọi tài liệu bị ảnh hưởng và kết quả hồi quy | lõi |
| 8 | Lịch sử baseline khớp với bảng đầu của từng tài liệu | lõi |
| 9 | Việc `ok` bị CR ảnh hưởng đã được trả lại trong bảng việc | lõi |
| 10 | ID đúng dạng, không trùng, không nhảy số | lõi |
| 11 | Biên bản họp có danh sách CR đã xét và kết luận | full |
| 12 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 8. Cổng sau tài liệu này
- DOC-18 (mẫu và nguyên tắc) được `ok` thì mở **BA-11 (checklist review chung cho tài liệu BA)**.
- Trong dự án: CR `Approved` là cổng để được sửa tài liệu đã baseline.

## 9. Phân công mô hình
- Haiku: ghi nhận CR từ email / biên bản vào nhật ký.
- Opus: phân tích tác động, đề xuất quyết định, chọn loại CR.
- Sonnet: script liệt kê ID bị ảnh hưởng theo truy vết và đếm chỉ số CR (nằm trong việc C-07).
