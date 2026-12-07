# Nguyên tắc DOC-05 — Kịch bản sử dụng (Use Cases)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-11-30 | Review | BA-05 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-05-use-cases.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- Mô tả **từng mục tiêu người dùng đạt được với hệ thống, theo từng bước**: người làm gì, hệ thống đáp lại gì,
  khi sai thì sao.
- Là cầu nối giữa nhu cầu nghiệp vụ (`BRD`) và yêu cầu chức năng (`FR`): mỗi bước của hệ thống thường thành một hoặc vài FR.
- Một DOC-05 cho mỗi module, hoặc một DOC-05 chung chia theo module.

## 2. Khi nào làm, khi nào không
| Chế độ | DOC-05 |
|---|---|
| mvp | **Bắt buộc**, bản lõi. |
| standard | Bắt buộc, đủ mục lõi + `▸ full`. |
| maintain | Chỉ thêm / sửa use case qua CR (DOC-18). |

- Làm **sau khi DOC-03 được `ok` và qua cổng Tiền đề**, song song với DOC-04.

## 3. Đầu vào và đầu ra
- **Đầu vào:** DOC-03 (`BRD`, phạm vi, module, TO-BE), DOC-02 (nhóm người dùng → gợi ý tác nhân), DOC-04 (`BR`).
- **Đầu ra cho:**
  - DOC-19: luồng màn hình đi theo luồng chính và luồng thay thế.
  - DOC-06: FR có Nguồn là `UC`.
  - DOC-07, DOC-16: luồng chính → kịch bản đúng; luồng thay thế / ngoại lệ → kịch bản sai và biên.
  - DOC-08 (SAD): mục "Kịch bản" (+1 view) dùng các UC quan trọng nhất.

## 4. Các mục
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 1 | Danh mục tác nhân | lõi | Bảng `ACT` |
| 2 | Danh sách use case | lõi | Bảng `UC` + bảng phủ `BRD` |
| 3 | Sơ đồ use case | ▸ full | Sơ đồ mermaid, mỗi module một sơ đồ |
| 4 | Đặc tả use case | lõi | UC mức Must: đặc tả đầy đủ (Fully Dressed). UC mức Should / Could: được viết rút gọn (Casual) |
| 5 | Câu hỏi mở | lõi | Mọi `TBD` phải có câu hỏi ở đây |

So với nguồn minipower:
- Quy định rõ khi nào viết đầy đủ, khi nào viết rút gọn (theo mức ưu tiên).
- Thêm bảng phủ `BRD` để kiểm "Must không bị sót".
- Thêm "Câu hỏi mở".

## 5. ID dùng trong tài liệu
| Loại | Tên tiếng Anh | Dạng | Mức | Luật |
|---|---|---|---|---|
| ACT | Actor | `ACT-001` | dự án | Là một vai trò (Kế toán, Hệ thống ERP), không phải một người cụ thể. Ghi `SH` tương ứng nếu có |
| UC | Use Case | `{MOD}-UC-001` | module | Trace tới ít nhất một `BRD` |
| AF | Alternative Flow | `AF-1`, `AF-2` | trong UC | Đánh số lại từ 1 trong mỗi UC. Gọi từ nơi khác: `BILL-UC-003/AF-1` |
| EF | Exception Flow | `EF-1`, `EF-2` | trong UC | Như AF |

- Bước luồng chính đánh số `1, 2, 3…`. Luồng thay thế rẽ ra từ bước 2 ghi "Từ bước 2", quay về ghi "Quay lại bước 4" hoặc "Kết thúc".

## 6. Quy tắc viết
1. **Tên UC = động từ + danh từ**, theo mục tiêu người dùng: "Tạo đơn hàng", "Duyệt đơn hàng". Không đặt tên theo màn hình.
2. **Mỗi UC một mục tiêu** mà người dùng thấy có giá trị khi xong. Không tách quá nhỏ ("Nhập số lượng" không phải UC),
   không gộp quá to ("Quản lý bán hàng" không phải UC).
3. **Bước xen kẽ tác nhân / hệ thống**, mỗi bước một hành động, bắt đầu bằng chủ ngữ: "Kế toán chọn…", "Hệ thống kiểm tra…".
4. **Không mô tả giao diện**: không "bấm nút xanh", "chọn tab thứ hai". Ghi "Kế toán xác nhận đơn hàng". Giao diện thuộc DOC-19.
5. **Bước nào áp dụng quy tắc thì ghi `BR` ngay ở bước đó**, không chép lại nội dung quy tắc.
6. **Mỗi điều kiện có thể sai ở một bước phải có luồng thay thế hoặc ngoại lệ**: dữ liệu sai, không đủ quyền, hệ thống ngoài không trả lời.
7. **Điều kiện trước và sau đo được**: "Đơn hàng ở trạng thái Chờ duyệt", không viết "Đơn hàng sẵn sàng".
8. **Mọi `BRD` mức Must được ít nhất một UC phủ**; `BRD` không cần UC (ví dụ báo cáo đơn giản) thì ghi lý do ở bảng phủ.
9. **Bảng nào có ID thì cột đầu là ID**; liên kết ghi ở cột `Trace`.

## 7. Checklist duyệt
Claude tự kiểm trước khi đánh `xong`. Người dùng dùng lại danh sách này khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | Bảng đầu có đủ: phiên bản, ngày, trạng thái, việc, chế độ | lõi |
| 2 | Mỗi `ACT` là một vai trò, có mô tả, có `SH` tương ứng hoặc là hệ thống ngoài | lõi |
| 3 | Mỗi UC có tác nhân chính, ưu tiên, trace tới ít nhất một `BRD` | lõi |
| 4 | Mọi `BRD` mức Must có trong bảng phủ, được UC phủ hoặc có lý do | lõi |
| 5 | Mọi UC mức Must có đặc tả đầy đủ: kích hoạt, điều kiện trước, điều kiện sau (thành công / thất bại), luồng chính, luồng thay thế, ngoại lệ | lõi |
| 6 | Không có bước nào mô tả giao diện | lõi |
| 7 | Bước áp dụng quy tắc có ghi `BR`, và `BR` đó có trong DOC-03 / DOC-04 | lõi |
| 8 | Mỗi luồng thay thế / ngoại lệ ghi rõ rẽ từ bước nào và quay về đâu | lõi |
| 9 | Mọi `TBD` có câu hỏi ở mục 5 | lõi |
| 10 | ID đúng dạng, không trùng, không nhảy số | lõi |
| 11 | Có sơ đồ use case cho mỗi module, khớp với danh sách UC | full |
| 12 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 8. Cổng sau tài liệu này
- DOC-04 và DOC-05 cùng được `ok` thì mở **BA-06 / DOC-19 (Prototype)**.
- Sau baseline: thêm / sửa UC phải qua CR; FR, AC, TC trace tới UC đó phải được xem lại.

## 9. Phân công mô hình
- Haiku: gom các tình huống thực tế từ biên bản, email, quy trình.
- Opus: chia UC, viết luồng, tìm luồng thay thế / ngoại lệ còn thiếu.
