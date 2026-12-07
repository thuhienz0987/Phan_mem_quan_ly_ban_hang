# Nguyên tắc DOC-13 — Yêu cầu phi chức năng (NFR — Non-Functional Requirements)

| Phiên bản | Ngày | Trạng thái | Việc | Áp dụng quy ước |
|---|---|---|---|---|
| 0.1 | 2026-11-30 | Review | BA-08 | `ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md` |

Mẫu để điền: `mau/DOC-13-nfr.md`. Từ viết tắt: `quy-tac/thuat-ngu-viet-tat.md`.

## 1. Tài liệu này để làm gì
- Nói hệ thống phải **tốt đến mức nào**: nhanh cỡ nào, chạy ổn định bao lâu, an toàn ra sao, chịu được bao nhiêu người,
  tuân thủ luật nào. FR nói hệ thống **làm gì**; NFR nói làm điều đó **đạt chất lượng nào**.
- Mỗi NFR phải **đo được bằng con số**, vì NFR không đo được thì không kiểm được và không ai chịu trách nhiệm.
- Phân nhóm theo chuẩn chất lượng ISO/IEC 25010.

## 2. Khi nào làm, khi nào không
| Chế độ | DOC-13 |
|---|---|
| mvp | Không bắt buộc. NFR tối thiểu (bảo mật, hiệu năng) ghi ở DOC-06 mục 5. |
| standard | Bắt buộc, đủ mục lõi + `▸ full`. |
| maintain | Thêm / sửa NFR qua CR. |

- Làm **sau khi DOC-06 được `ok`**, song song với DOC-07.
- Nâng từ mvp lên standard: **dùng lại đúng ID NFR đã có ở DOC-06 mục 5**, rồi chi tiết thêm ở đây.

## 3. Đầu vào và đầu ra
- **Đầu vào:** DOC-06 mục 5 (NFR tóm tắt), DOC-01 / DOC-03 (ràng buộc `C`: pháp lý, ngân sách), DOC-02 (ai quan tâm bảo mật,
  vận hành), số liệu hiện trạng (số người dùng, khối lượng dữ liệu), cam kết dịch vụ (SLA) với khách hàng.
- **Đầu ra cho:**
  - DOC-07: mỗi NFR mức Must có ít nhất một tiêu chí chấp nhận `AC-NFR`.
  - DOC-08, DOC-09 (DEV): kiến trúc và quyết định kỹ thuật phải đáp ứng NFR.
  - DOC-16 (TEST): kiểm thử hiệu năng, bảo mật, khả năng phục hồi.
  - DOC-17 (vận hành): giám sát, sao lưu, phục hồi.

## 4. Các mục
| # | Mục | Mức | Ghi chú |
|---|---|---|---|
| 1 | Giới thiệu | lõi (ngắn) | Phạm vi, dựa trên phiên bản tài liệu nào |
| 2 | Ma trận tóm tắt NFR | lõi | Mọi NFR, mỗi NFR một dòng, có con số |
| 3 | Chi tiết NFR theo nhóm | lõi cho NFR mức Must, ▸ full cho các mức khác | 7 nhóm, mỗi NFR một khối chi tiết |
| 4 | Truy vết | ▸ full | NFR → thiết kế → AC-NFR → kiểm thử → giám sát. Sinh bằng script khi có C-07 |
| 5 | Câu hỏi mở | lõi | Mọi `TBD` phải có câu hỏi ở đây |
| 6 | Phê duyệt | ▸ full | Người ký theo RACI của DOC-02 (thường là Architect, Security) |

So với nguồn minipower:
- Chi tiết bắt buộc theo mức ưu tiên.
- Thêm "Câu hỏi mở".
- Thêm danh sách câu hỏi gợi ý theo nhóm (mục 6) để không sót.
- Sửa lỗi trùng ID của nguồn: RTO là `NFR-A02`, RPO là `NFR-A03`.

## 5. ID dùng trong tài liệu
| Nhóm | Mã | Tên tiếng Anh | Nghĩa |
|---|---|---|---|
| Hiệu năng | `NFR-P01` | Performance | Thời gian phản hồi, số yêu cầu xử lý được, số người dùng cùng lúc |
| Khả dụng & tin cậy | `NFR-A01` | Availability & Reliability | Thời gian hệ thống chạy, phục hồi sau sự cố, sao lưu |
| Bảo mật | `NFR-S01` | Security | Xác thực, phân quyền, mã hoá, nhật ký kiểm toán, dữ liệu cá nhân |
| Bảo trì & vận hành | `NFR-M01` | Maintainability & Operability | Ghi log, giám sát, cấu hình, triển khai |
| Mở rộng | `NFR-SC01` | Scalability | Tăng người dùng, tăng dữ liệu |
| Tuân thủ | `NFR-C01` | Compliance | Luật, quy định, chuẩn ngành |
| Dễ dùng & tiếp cận | `NFR-U01` | Usability & Accessibility | Thiết bị, trình duyệt, ngôn ngữ, người khuyết tật |

- 2 chữ số trong từng nhóm, mức dự án (không có MOD). Không tái sử dụng, không đánh lại số.
- Quy ước cố định trong nhóm A: `NFR-A01` thời gian chạy (uptime), `NFR-A02` RTO, `NFR-A03` RPO.

## 6. Câu hỏi gợi ý theo nhóm (để không sót)
| Nhóm | Hỏi gì |
|---|---|
| P | Màn hình / chức năng nào cần nhanh nhất? Bao nhiêu người dùng cùng lúc vào giờ cao điểm? Báo cáo lớn chạy mất bao lâu là chấp nhận được? |
| A | Hệ thống được phép ngừng bao lâu mỗi tháng? Sự cố thì bao lâu phải chạy lại (RTO)? Được phép mất tối đa bao nhiêu phút dữ liệu (RPO)? Sao lưu bao lâu một lần, giữ bao lâu? |
| S | Đăng nhập thế nào? Ai được xem dữ liệu gì? Dữ liệu nào phải mã hoá? Có cần ghi lại ai đã làm gì (nhật ký kiểm toán)? Có dữ liệu cá nhân không? |
| M | Cần xem log và cảnh báo ở đâu? Ai vận hành? Cấu hình nào phải đổi được mà không cần sửa code? |
| SC | Sau 1 năm, 3 năm có bao nhiêu người dùng, bao nhiêu dữ liệu? |
| C | Luật hoặc quy định nào áp dụng (bảo vệ dữ liệu cá nhân, kế toán, ngành nghề)? Dữ liệu được lưu ở đâu? |
| U | Dùng trên thiết bị, trình duyệt nào? Ngôn ngữ nào? Có cần hỗ trợ người khuyết tật (chuẩn WCAG)? |

## 7. Quy tắc viết
1. **Mỗi NFR có đủ 4 phần:** chỉ số, ngưỡng (con số + đơn vị), điều kiện đo, cách đo.
   Đạt: "95% yêu cầu tra cứu đơn hàng trả về trong dưới 2 giây khi có 200 người dùng cùng lúc, đo bằng công cụ kiểm thử tải
   trên môi trường kiểm thử giống thật". Không đạt: "Hệ thống phải nhanh".
2. **Dùng phân vị, không dùng trung bình** cho thời gian phản hồi (ví dụ p95: 95% yêu cầu đạt). Trung bình che mất các lần rất chậm.
3. **Ghi rõ phạm vi áp dụng**: toàn hệ thống, một module, hay một FR cụ thể.
4. **Có nguồn**: ai yêu cầu (`SH`), hợp đồng / SLA, hay luật nào. Con số do mình đề xuất thì ghi là giả định `A` và hỏi lại.
5. **Không mâu thuẫn ngân sách**: NFR rất cao (ví dụ chạy 99,99%) thường rất tốn kém; ghi rõ nếu đã được người duyệt chấp nhận chi phí.
6. **Mỗi NFR mức Must có ít nhất một `AC-NFR`** ở DOC-07.
7. **Bảng nào có ID thì cột đầu là ID**; liên kết ghi ở cột `Trace`.

## 8. Checklist duyệt
Claude tự kiểm trước khi đánh `xong`. Người dùng dùng lại danh sách này khi duyệt.

| # | Kiểm tra | Lõi / full |
|---|---|---|
| 1 | Bảng đầu có đủ: phiên bản, ngày, trạng thái, việc, chế độ | lõi |
| 2 | Mọi NFR ở DOC-06 mục 5 có trong ma trận, cùng ID | lõi |
| 3 | Mỗi NFR có chỉ số, ngưỡng có đơn vị, điều kiện đo, cách đo | lõi |
| 4 | Thời gian phản hồi dùng phân vị, không dùng trung bình | lõi |
| 5 | Mỗi NFR có phạm vi áp dụng và nguồn | lõi |
| 6 | Đã đi qua đủ 7 nhóm câu hỏi gợi ý; nhóm không áp dụng ghi lý do | lõi |
| 7 | `NFR-A02` là RTO, `NFR-A03` là RPO (nếu có) | lõi |
| 8 | Mọi `TBD` có câu hỏi ở mục 5 | lõi |
| 9 | ID đúng dạng, không trùng, không nhảy số | lõi |
| 10 | Truy vết NFR → AC-NFR → kiểm thử → giám sát đầy đủ cho NFR mức Must | full |
| 11 | Người ký ở mục 6 khớp với dòng DOC-13 trong RACI của DOC-02 | full |
| 12 | Mục full bị bỏ thì vẫn giữ tiêu đề và có dòng `> Nợ tài liệu: <lý do>` | full |

## 9. Cổng sau tài liệu này
- DOC-13 được `ok` thì mở **DEV-01 (SAD)** và **DEV-02 (ADR)** khi đến lượt nhánh DEV.
- Sau baseline: đổi ngưỡng NFR phải qua CR, vì có thể kéo theo đổi kiến trúc và chi phí.

## 10. Phân công mô hình
- Haiku: gom số liệu hiện trạng (số người dùng, khối lượng dữ liệu), trích điều khoản luật liên quan.
- Opus: đặt ngưỡng hợp lý, phát hiện NFR mâu thuẫn hoặc quá tốn kém.
