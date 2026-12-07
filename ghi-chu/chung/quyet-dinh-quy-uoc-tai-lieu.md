# Quyết định: quy ước tài liệu (C-04, C-05, C-06)

- Ngày: 2026-11-27 · Người soạn: Claude (Opus) · Trạng thái: **đã duyệt** (người dùng duyệt cả trong chat, 2026-11-27)
- Dựa trên: `tham-khao-minipower.md`, có sửa các chỗ chưa nhất quán của nguồn.
- Người dùng sửa: loại ID yêu cầu nghiệp vụ là `BRD` (nguồn dùng `BRQ`).
- Đổi quy ước này: phải có quyết định mới, ghi vào ghi chú này kèm ngày và lý do.

---

## C-04. Quy ước ID và chuỗi truy vết

### 1. Dạng ID

- **ID mức module**: `{MOD}-{LOẠI}-{NNN}`, ví dụ `BILL-FR-021`, `BILL-AC-005`.
- **ID mức dự án** (không có MOD): `{LOẠI}-{NNN}`, ví dụ `CR-003`, `ADR-002`.
- `MOD`: 2–6 chữ in hoa, khai báo trong bảng module của dự án (`ghi-chu/chung/module.md`). Không dùng MOD chưa khai báo.
  Dự án chỉ có một module thì được bỏ MOD.
- `NNN`: 3 chữ số, tăng dần trong từng (MOD, LOẠI).
- **Không tái sử dụng, không đánh lại số.** ID bị bỏ thì giữ dòng, ghi `[HUỶ] lý do`.
- ID trong tài liệu luôn 3 chữ số (`C-001`), khác ID việc trong `dang-lam.md` (`C-01`).

### 2. Bảng loại ID

| Loại | Tên tiếng Anh | Ý nghĩa | Tài liệu định nghĩa | Mức |
|---|---|---|---|---|
| G | Goal | Mục tiêu dự án | DOC-01 | dự án |
| SH | Stakeholder | Bên liên quan | DOC-02 | dự án |
| BO | Business Objective | Mục tiêu nghiệp vụ | DOC-03 | dự án |
| BRD | Business Requirement | Yêu cầu nghiệp vụ | DOC-03 | module |
| BR | Business Rule | Quy tắc nghiệp vụ | DOC-04 | module |
| ACT | Actor | Tác nhân | DOC-05 | dự án |
| UC | Use Case | Kịch bản sử dụng | DOC-05 | module |
| SCR | Screen | Màn hình | DOC-19 | module |
| FR | Functional Requirement | Yêu cầu chức năng | DOC-06 | module |
| NFR-P | Non-Functional Requirement – Performance | Phi chức năng: hiệu năng | DOC-13 | dự án |
| NFR-A | Non-Functional Requirement – Availability & Reliability | Phi chức năng: khả dụng, tin cậy | DOC-13 | dự án |
| NFR-S | Non-Functional Requirement – Security | Phi chức năng: bảo mật | DOC-13 | dự án |
| NFR-M | Non-Functional Requirement – Maintainability & Operability | Phi chức năng: bảo trì, vận hành | DOC-13 | dự án |
| NFR-SC | Non-Functional Requirement – Scalability | Phi chức năng: mở rộng | DOC-13 | dự án |
| NFR-C | Non-Functional Requirement – Compliance | Phi chức năng: tuân thủ, pháp lý | DOC-13 | dự án |
| NFR-U | Non-Functional Requirement – Usability & Accessibility | Phi chức năng: dễ dùng, tiếp cận | DOC-13 | dự án |
| AC | Acceptance Criteria | Tiêu chí chấp nhận | DOC-07 | module |
| AC-NFR | Acceptance Criteria – Non-Functional | Tiêu chí chấp nhận phi chức năng | DOC-07 | dự án |
| ADR | Architecture Decision Record | Quyết định kiến trúc | DOC-09 | dự án |
| INT | Integration | Điểm tích hợp | DOC-10 | dự án |
| EP | Epic | Nhóm tính năng lớn | DOC-14 | dự án |
| FE | Feature | Tính năng | DOC-14 | dự án |
| US | User Story | Câu chuyện người dùng | DOC-14 | dự án |
| TC | Test Case | Ca kiểm thử | DOC-16 | module |
| CR | Change Request | Yêu cầu thay đổi | DOC-18 | dự án |
| BL | Baseline | Mốc chốt phiên bản | DOC-18 | dự án |
| A | Assumption | Giả định | DOC-01, 03 | dự án |
| C | Constraint | Ràng buộc | DOC-01, 03 | dự án |
| R | Risk (business) | Rủi ro nghiệp vụ | DOC-01 | dự án |
| RK | Risk (project) | Rủi ro dự án | DOC-15 | dự án |

NFR đánh số 2 chữ số trong từng nhóm: `NFR-P01`, `NFR-A02`.
Sửa so với nguồn: `NFR-A02` chỉ dùng cho RTO, RPO đổi thành `NFR-A03`. DOC-19 được tính vào bộ tài liệu.

### 3. Chuỗi truy vết

```
BO → BRD → UC → FR → AC → TC
            ↑     ↑
           BR    SCR, INT, NFR(→ AC-NFR → TC)
US → FR, AC        CR → mọi ID bị ảnh hưởng
```

### 4. Luật truy vết (để script C-07 kiểm được)

| Luật | Khi bản nháp | Khi baseline |
|---|---|---|
| Mỗi FR có nguồn (UC hoặc BRD) | cảnh báo | lỗi |
| Mỗi FR mức Must có ít nhất 1 AC | cảnh báo | lỗi |
| Mỗi AC trỏ đúng 1 FR hoặc 1 NFR | lỗi | lỗi |
| Mỗi TC trỏ ít nhất 1 AC | cảnh báo | lỗi |
| ID trùng, ID trỏ tới ID không tồn tại, MOD chưa khai báo | lỗi | lỗi |

- **Cách ghi để máy đọc được**: mỗi tài liệu có bảng "Danh mục", cột đầu là ID. Liên kết ghi ở cột `Trace`, các ID cách nhau bằng dấu phẩy.

---

## C-05. Chế độ tài liệu

### 1. Ba chế độ

| Chế độ | Dùng khi | Điền gì |
|---|---|---|
| **mvp** | Dự án nhỏ, nội bộ, cần nhanh | Chỉ mục lõi |
| **standard** | Dự án theo hợp đồng, outsource, nhiều bên duyệt | Lõi + mục `▸ full` |
| **maintain** | Hệ thống đang chạy, làm theo yêu cầu thay đổi | CR (DOC-18) là đơn vị việc; chỉ cập nhật tài liệu bị ảnh hưởng |

### 2. Bộ tài liệu tối thiểu theo chế độ

| Chế độ | Bắt buộc |
|---|---|
| mvp | DOC-03, 05, 06 (mục FR), 07, 16 (lõi); thêm DOC-19 nếu có giao diện |
| standard | Tất cả 19 loại tài liệu áp dụng được cho dự án |
| maintain | DOC-18, cộng các tài liệu mà CR ảnh hưởng tới |

> Làm rõ (2026-11-30, theo BA-10, người dùng đã duyệt): ở mvp, DOC-18 bản lõi trở thành bắt buộc **kể từ thay đổi đầu tiên
> sau baseline**, vì C-06 quy định sau baseline chỉ được đổi qua CR.

### 3. Luật

- Chế độ khai báo một dòng trong `CLAUDE.md` của dự án: `Chế độ tài liệu: mvp`.
- Đổi chế độ phải có ghi chú quyết định (`ghi-chu/chung/quyet-dinh-*.md`).
- Bỏ mục `▸ full`: **giữ heading**, ghi `> Nợ tài liệu: <lý do>` ngay dưới, và thêm 1 dòng vào
  `ghi-chu/chung/no-tai-lieu.md`. Script đếm số nợ tài liệu bằng biến ánh xạ.
- Mặc định: **mvp**, nâng lên standard khi có bên ngoài cần ký duyệt.

### 4. Tổ chức thư mục tài liệu (bổ sung theo C-16, 2026-12-01, người dùng đã duyệt 2026-12-02)

Hai cách, chọn một và ghi trong `CLAUDE.md` của dự án: `Bố cục tài liệu: phẳng` hoặc `Bố cục tài liệu: theo tính năng`.

| Bố cục | Khi nào dùng | Cấu trúc |
|---|---|---|
| **phẳng** (mặc định) | Dự án nhỏ, ít hơn khoảng 5 tính năng hoặc mỗi DOC dưới vài trăm dòng | `tai-lieu/DOC-NN-*.md`, có thể chia thêm một cấp theo module: `tai-lieu/MOD/DOC-NN-*.md` |
| **theo tính năng** | Dự án lớn; muốn mỗi lần làm chỉ đọc bộ tài liệu của một tính năng | Tài liệu cấp dự án ở gốc; tài liệu theo tính năng ở `tai-lieu/MOD/ten-tinh-nang/` |

**Bố cục theo tính năng:**
```
tai-lieu/
  DOC-01, DOC-02, DOC-03, DOC-13, DOC-18, DOC-09-ADR-…, DOC-08, DOC-10, DOC-11, DOC-12, DOC-17   ← cấp dự án
  BILL/                    ← module (mã MOD)
    lap-hoa-don/           ← tính năng: chữ thường, nối gạch ngang
      DOC-04-…  DOC-05-…  DOC-06-…  DOC-07-…  (DOC-19-… nếu có giao diện)
    huy-hoa-don/
      DOC-05-…  DOC-06-…  DOC-07-…
```
- **Quy ước ID không đổi**: ID vẫn duy nhất toàn dự án (`BILL-FR-021`), không thêm tên tính năng vào ID. Chuyển một mục sang
  tính năng khác chỉ là chuyển dòng sang file khác, không đổi ID.
- **Chỉ tách theo tính năng các tài liệu gắn với một tính năng**: DOC-04, 05, 06, 07, 19 (và DOC-16 nếu muốn).
  Tài liệu xuyên suốt (01, 02, 03, 08, 09, 10, 11, 12, 13, 17, 18) giữ ở gốc.
- **`BR` dùng chung cho nhiều tính năng** vẫn đăng ký ở DOC-03 mục 7; chi tiết đặt ở DOC-04 của tính năng dùng nhiều nhất,
  các tính năng khác chỉ dẫn chiếu.
- **Dòng "Dựa trên"** trong tài liệu của tính năng dẫn tới tài liệu cùng thư mục trước (ví dụ DOC-07 dựa trên DOC-06 của chính
  tính năng đó).
- **Danh mục tính năng**: thêm cột "Thư mục tính năng" vào bảng module (DOC-03 mục 3.3 / `ghi-chu/chung/module.md`), hoặc một
  bảng riêng `| Tính năng | Thư mục | Module | BRD chính |`.
- **Đọc theo tính năng**: mở đúng thư mục của tính năng; với từng mục cụ thể vẫn ưu tiên `truy-vet.js xem <ID>`.
  Kiểm riêng một tính năng: `node thong-ke/truy-vet.js --thu-muc tai-lieu/MOD/ten-tinh-nang` (chỉ lọc phần báo cáo).
- **Mỗi thư mục tính năng phải đủ tài liệu theo chế độ** (mvp: DOC-05, 06, 07; thêm 19 nếu có giao diện). Script hiện chỉ
  kiểm đủ tài liệu ở mức cả dự án (A3), chưa kiểm từng tính năng, nên Claude kiểm phần này bằng mắt.
- Script tự nhận bố cục: dòng "Dựa trên" so với tài liệu **cùng thư mục** trước; ma trận truy vết có thêm cột "Thư mục".
- Chuyển từ phẳng sang theo tính năng giữa chừng: là thay đổi bố cục, không đổi nội dung; ghi quyết định, chạy lại `truy-vet.js`
  phải ra 0 lỗi mới như trước.

---

## C-06b. (người dùng quyết định 2026-12-03) Duyệt theo từng mục trong tài liệu
- Mọi bảng có ID (BO, BRD, BR, UC, FR, AC, TC, CR…) và bảng câu hỏi mở có **cột cuối `Duyệt`**.
- `ok` = người dùng đã chấp thuận mục đó: không hỏi lại, không trình lại, không làm lại.
- Trống = mới thêm, vừa sửa hoặc đang chờ. Người dùng ghi `ok` vào ô đó là chấp nhận (với CR: coi là `Approved`).
- Claude chỉ ghi `ok` cho mục **không đổi** so với bản người dùng đã duyệt, hoặc khi người dùng nói rõ trong chat.
- Claude sửa nội dung một mục đã `ok` thì phải xoá `ok` (về trống) và báo; sau baseline vẫn phải đi qua CR.
- Khi trình duyệt chỉ liệt kê các mục còn trống. Câu hỏi đã có trả lời thì không hỏi lại.

---

## C-06. Trạng thái tài liệu và quy trình duyệt

### 1. Trạng thái tài liệu gắn với bảng việc

| Trạng thái tài liệu | Cột AI | Cột Duyệt | Phiên bản |
|---|---|---|---|
| Draft | `đang làm` | trống | 0.x |
| Review | `xong` | trống | 0.x |
| Baseline | `xong` | `ok` | 1.0 |
| Bị trả lại | — | `↩ trả lại` | giữ nguyên, chờ sửa |
| Superseded | ghi ở Ghi chú: "thay bởi …" | — | — |

### 2. Luật

- Mỗi tài liệu có bảng đầu: `Phiên bản | Ngày | Trạng thái | Việc (BA-xx) | Chế độ`.
  Cột "Việc" nối tài liệu với dòng trong bảng việc để script đối chiếu.
- **Người duyệt trong khung là người dùng** (ghi `ok`). Người ký ngoài đời (Sponsor, Business Owner, Architect…)
  ghi ở mục "Phê duyệt" của tài liệu, không phải cổng của khung.
- **Việc sau chỉ được bắt đầu khi mọi việc cần trước đã `xong` và đã `ok`.**
- Trước khi đánh `xong`: Claude tự chạy checklist review (BA-11) và `thong-ke.js` không có lỗi truy vết.
- **Sau baseline**: không sửa thẳng tài liệu. Mở CR trong DOC-18, khi CR được duyệt thì tăng phiên bản
  (1.0 → 1.1; thay đổi lớn → 2.0).
- Các tài liệu phía sau trong chuỗi đã `ok` mà bị CR ảnh hưởng: Claude đổi Duyệt thành `↩ trả lại`, ghi lý do
  (script đã có cảnh báo này).
- **Một bộ trạng thái CR duy nhất** (sửa chỗ nguồn không khớp): `Proposed → Approved | Rejected | Deferred → Implemented`.
- **Ba cổng**:
  1. **Tiền đề**: hết câu hỏi mở về phạm vi, sau DOC-03.
  2. **Prototype**: DOC-19 `ok` thì mới viết SRS.
  3. **QC**: trước khi baseline, checklist review đạt và không có lỗi truy vết.
