# Nguyên tắc DOC-08 — Tài liệu kiến trúc giải pháp (SAD — Solution Architecture Document)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-11-30 | Review | DEV-01 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-08-sad.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- Mô tả **hệ thống được chia thành những phần nào, các phần nói chuyện với nhau ra sao, chạy ở đâu**, và vì sao
  cách chia đó đáp ứng được yêu cầu (đặc biệt là NFR).
- Nhìn từ **4 góc + kịch bản (4+1 view)**:
  - Logic: các thành phần và trách nhiệm.
  - Tiến trình: chuyện gì xảy ra lúc chạy.
  - Phát triển: code được chia module thế nào.
  - Triển khai: máy chủ, mạng.
  - Kịch bản: đi qua vài use case quan trọng để chứng minh kiến trúc chạy đúng.
- Không ghi chi tiết lập trình (tên lớp, tên hàm). Phần đó thuộc về code.

## 2. Khi nào làm, khi nào không
| Chế độ | DOC-08 |
|---|---|
| mvp | Không bắt buộc. Nên có **bản rút gọn** (mục 1.4, 4.1, 4.4, 6) khi hệ thống có từ 2 thành phần chạy riêng trở lên hoặc có tích hợp hệ thống ngoài. |
| standard | Bắt buộc, đủ mục lõi + `▸ full`. |
| maintain | Cập nhật khi CR làm đổi thành phần, tích hợp hoặc hạ tầng. |

- Làm **sau khi DOC-06 (SRS) và DOC-13 (NFR) được `ok`**. Viết song song với các ADR (DOC-09); SAD chỉ tóm tắt
  quyết định, chi tiết nằm ở ADR.

## 3. Đầu vào và đầu ra
- **Đầu vào:** DOC-06 (FR, module), DOC-13 (NFR — động lực chính của kiến trúc), DOC-03 / DOC-01 (ràng buộc `C`:
  công nghệ bắt buộc, ngân sách, hạ tầng có sẵn), DOC-05 (UC quan trọng cho mục kịch bản), DOC-09 (ADR).
- **Đầu ra cho:**
  - DOC-10 (tích hợp), DOC-11 (dữ liệu), DOC-12 (API): chi tiết hoá các thành phần.
  - DOC-17 (triển khai): góc nhìn triển khai là đầu vào chính.
  - DOC-16 (kiểm thử): môi trường kiểm thử, kiểm thử hiệu năng / bảo mật.
  - Đội lập trình: cấu trúc module, quy ước chung.

## 4. Các mục
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 1 | Giới thiệu: mục đích, phạm vi, tham chiếu, **tổng quan kiến trúc** | lõi | 1.4 có một sơ đồ tổng thể + 5–10 câu |
| 2 | Động lực kiến trúc: NFR và ràng buộc → cách đáp ứng | ▸ full | Bảng NFR / `C` → chiến thuật → ADR |
| 3 | Bên liên quan & mối quan tâm | ▸ full | Ai quan tâm góc nhìn nào |
| 4.1 | Góc nhìn logic (thành phần) | lõi | Mỗi thành phần: trách nhiệm, module / FR phục vụ |
| 4.2 | Góc nhìn tiến trình (lúc chạy) | lõi | Đồng bộ / bất đồng bộ, hàng đợi, tác vụ nền |
| 4.3 | Góc nhìn phát triển (module, package) | lõi | Cách chia code, quy tắc phụ thuộc giữa module |
| 4.4 | Góc nhìn triển khai | lõi | Môi trường, máy chủ, mạng, vùng bảo mật |
| 4.5 | Kịch bản (+1) | lõi | Ít nhất 1 UC mức Must và 1 NFR mức Must đi qua các thành phần (sơ đồ trình tự) |
| 5 | Vấn đề xuyên suốt | ▸ full | Xác thực, phân quyền, ghi log, xử lý lỗi, cấu hình, đa ngôn ngữ, giám sát |
| 6 | Tóm tắt quyết định kiến trúc | lõi | Danh sách ADR, mỗi ADR một dòng |
| 7 | Rủi ro & nợ kỹ thuật | ▸ full | |
| 8 | Phê duyệt | ▸ full | Người ký theo RACI của DOC-02 (thường là Solution Architect, Tech Lead) |

So với nguồn minipower:
- **Không dùng mã `AG` riêng** cho mục tiêu kiến trúc. Mục 2 dẫn thẳng `NFR` và `C`, để không thêm loại ID ngoài quy ước C-04.
- **Kịch bản (4.5) bắt buộc có ít nhất 1 NFR mức Must**, không chỉ use case.
- **Có bản rút gọn cho mvp.**

## 5. ID dùng trong tài liệu
SAD **không định nghĩa ID mới**. SAD dẫn chiếu:
- `FR`, `UC` (thành phần phục vụ chức năng nào);
- `NFR`, `C` (động lực kiến trúc);
- `ADR` (quyết định);
- `INT` (tích hợp, chi tiết ở DOC-10).

Tên thành phần viết thống nhất trong mọi sơ đồ và bảng (ví dụ "Dịch vụ Đơn hàng"), không đổi tên giữa các mục.

## 6. Quy tắc viết
1. **Mỗi NFR mức Must phải có cách đáp ứng** ở mục 2 (chiến thuật kiến trúc: bộ nhớ đệm, nhân bản, hàng đợi, mã hoá…),
   và quyết định quan trọng có ADR. NFR không được kiến trúc đáp ứng là rủi ro, ghi ở mục 7.
2. **Mỗi thành phần có một câu trách nhiệm** và danh sách module / FR nó phục vụ. Thành phần không phục vụ FR hay NFR nào
   là thừa.
3. **Sơ đồ bằng mermaid** (hoặc ảnh có file nguồn), có chú thích ký hiệu. Mỗi sơ đồ đi kèm 3–5 câu giải thích.
4. **Quyết định có phương án khác thì viết ADR**, SAD chỉ ghi kết quả và dẫn `ADR-xxx`. Không tranh luận phương án trong SAD.
5. **Công nghệ ghi tên và phiên bản** khi đã có ADR chọn. Chưa chọn thì ghi `TBD` + câu hỏi mở.
6. **Ràng buộc bắt buộc của khách hàng** (`C`) phải hiện rõ ở mục 2 và được tôn trọng ở mọi góc nhìn.
7. **Bảo mật ở góc nhìn triển khai**: chỉ rõ vùng công khai / nội bộ, chỗ mã hoá khi truyền, chỗ lưu bí mật (mật khẩu, khoá).
8. **Không chép lại FR / NFR**, chỉ dẫn ID.

## 7. Checklist duyệt
Claude tự kiểm trước khi đánh `xong`. Người dùng dùng lại danh sách này khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | Bảng đầu có đủ: phiên bản, ngày, trạng thái, việc, chế độ; dòng "Dựa trên" ghi đúng phiên bản DOC-06, DOC-13 | lõi |
| 2 | Có sơ đồ tổng quan và đủ 4 góc nhìn + kịch bản (hoặc đúng các mục của bản rút gọn ở mvp) | lõi |
| 3 | Mỗi thành phần có trách nhiệm và FR / module phục vụ | lõi |
| 4 | Kịch bản 4.5 có ít nhất 1 UC mức Must và 1 NFR mức Must, có sơ đồ trình tự | lõi |
| 5 | Góc nhìn triển khai chỉ rõ môi trường, vùng mạng, chỗ mã hoá, chỗ lưu bí mật | lõi |
| 6 | Mục 6 liệt kê mọi ADR liên quan, khớp chỉ mục ADR (DOC-09) | lõi |
| 7 | Tên thành phần thống nhất giữa các sơ đồ và bảng | lõi |
| 8 | Mọi `TBD` có câu hỏi mở | lõi |
| 9 | Mỗi NFR mức Must có chiến thuật đáp ứng ở mục 2, hoặc được ghi là rủi ro ở mục 7 | full |
| 10 | Mọi ràng buộc `C` liên quan kỹ thuật xuất hiện ở mục 2 | full |
| 11 | Người ký ở mục 8 khớp với dòng DOC-08 trong RACI của DOC-02 | full |
| 12 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 8. Cổng sau tài liệu này
- DOC-08 được `ok` thì mở:
  - **DEV-03 / DOC-10 (Tích hợp)**;
  - **DEV-06 / DOC-17 (Triển khai)**, khi TEST-01 cũng đã `ok`.
- Sau baseline: đổi thành phần, tích hợp, hạ tầng phải qua CR, và thường kèm một ADR mới.

## 9. Phân công mô hình
- Haiku: gom ràng buộc `C`, NFR, danh sách FR theo module làm đầu vào.
- Opus: chia thành phần, chọn chiến thuật đáp ứng NFR, viết kịch bản, đánh giá rủi ro.
- Sonnet: dựng sơ đồ mermaid, kiểm tra cấu trúc module khớp với code khi đã có code.
