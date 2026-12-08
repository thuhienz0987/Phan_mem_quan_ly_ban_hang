# BA-06 lượt 18 — Sửa DOC-06, DOC-19 cho khớp DOC-07 (2026-12-08)

Nguồn: chủ quán quyết sửa trong chat 2026-12-08: "quyết sửa doc 6 và 19". DOC-07 0.1 đã duyệt toàn bộ (BA-07). Danh sách lệch: `bang-chung/BA-07/08-ok-doc07.md`, DOC-07 mục 7.
Không mở CR (chủ quán đã quyết; DOC-06/19 chưa baseline). Mục `ok` bị đổi chữ giữ `ok` (chữ chỉ khớp tài liệu đã duyệt).

## Phiên bản
- DOC-06 0.8 → 0.9 (dựa trên DOC-19 0.13). DOC-19 0.12 → 0.13 (dựa trên DOC-06 0.9). DOC-07 chỉ đổi dòng "Dựa trên" + một dòng ghi chú, không đổi AC. DOC-18: thêm một dòng nhật ký mục 1.
- Cách sửa: `18-ap.py` (sửa trực tiếp, không chạy sinh-doc19.py). Bản trước: `18-truoc/` (DOC-06, DOC-19, index.html).

## Đã sửa theo câu DOC-07 mục 7
| Câu | DOC-06 (mục 3.3, trừ ghi khác) | DOC-19 mục 5 | Prototype |
|---|---|---|---|
| 4 | — (MENU-FR-015 đã đúng CR-013) | DON-SCR-001 Báo hết: mọi người đăng nhập; Mở bán lại trong hộp chỉ người có quyền | MENU-SCR-003: nút Mở bán lại chỉ hiện ở vai Quản trị; vai nhân viên thấy "Mở bán lại cần quyền (nhờ quản trị)" |
| 1 | MENU-FR-009: "Lượng phải lớn hơn 0 và đủ cho từng hình thức bán.", "Thiếu bước làm.", "Nguyên liệu chưa có trong danh mục." | MENU-SCR-002 thêm 2 dòng | Lưu phiên bản mới kiểm lượng, bước làm |
| 2 | MENU-FR-018: "Bạn không có quyền mở bán lại. Nhờ quản trị." | MENU-SCR-003 ghi rõ khi nào | — |
| 5 | MENU-FR-012: tên trùng/trống "Tên đã có hoặc giá không hợp lệ."; chưa chọn đơn vị gốc ô tô đỏ (AC không có chữ); đã có dòng kho thì khoá | MENU-SCR-002 trường tên, đơn vị gốc + dòng báo | Khai nguyên liệu: chọn đơn vị gốc, nút Lưu nguyên liệu |
| 6 | MENU-FR-014 giữ "Số không hợp lệ." | MENU-SCR-002 thêm dòng | — |
| 52 | TT-FR-004: "Khoản chi chưa được duyệt, không lưu.", "Không tự duyệt khoản chi của mình." | TT-SCR-001 trường người duyệt + 2 dòng | Đồng ý / Không đồng ý; tự duyệt (NHANVIENA) |
| 61 | TT-FR-025 (3.1 và 3.3): ẩn số đơn, tổng giá niêm yết món tặng, khoản chi, lệch quỹ, chuyển khoản cần kiểm | TT-SCR-003 đã đúng, thêm nguồn TT-AC-081 | đã đúng, không sửa |
| 68 | CA-FR-001, CA-FR-006: trống mật khẩu / không có người chịu trách nhiệm thì nút mờ, không chữ, không tính lần sai | CA-SCR-001 hai trường | Nút Mở ca mờ khi bỏ hết người chịu trách nhiệm |
| 71 | CA-FR-009: "Mật khẩu 6–50 ký tự và hai lần phải khớp."; được trùng mật khẩu cũ | CA-SCR-006 | Nút Đổi mật khẩu chỉ mờ khi còn ô trống; bấm thì báo chữ |
| 77 | CA-FR-034: cấp, thu hồi quyền "Chỉ Quản trị được cấp quyền."; việc riêng QT khác "Chỉ Quản trị làm được việc này."; DON-FR-054 theo | CA-SCR-002, DON-SCR-005, TT-SCR-004 thêm dòng; CA-SCR-003 giữ chữ cũ | 4 màn chỉ QT hiện dòng từ chối khi xem ở vai nhân viên |
| 88 | KHO-FR-005, 014, 020 đã có "Số không hợp lệ." | KHO-SCR-001 (hệ số), 002 (số lượng), 003 (số đếm) thêm dòng | Khai hệ số (Siro đào), Ghi hao hụt, ô đếm thực |
| 91 | KHO-FR-010: thiếu lý do thì nút ghi mờ, không hiện chữ (AC KHO-AC-031 chỉ ghi nút mờ) | KHO-SCR-001 ô lý do sửa tổng tiền | đã có |

## Chưa sửa, cần chủ quán
- Câu 18: MENU-FR-001 "Món không còn → Không có bản ghi." DOC-07 chưa có AC, chưa chốt cách → không tự quyết.
- DOC-05 TT-UC-004 AF-3 vẫn chỉ nêu ẩn khoản chi, lệch quỹ, chuyển khoản cần kiểm (không nêu số đơn, món tặng). Không sửa DOC-05 lượt này.
- CA-AC-108 (ví dụ tạo/khoá tài khoản, đặt lại mật khẩu, đổi vai trò, xoá dữ liệu khách, khai tài khoản nhận, sửa mẫu phiếu) và CA-AC-109 (đánh dấu "đã xem") còn chữ "Chỉ Quản trị được cấp quyền.", nay khác DOC-06 0.9 / DOC-19 0.13 (câu 77 đã ghi "CA-AC-108, 109 đang theo DOC-06"). Không đổi AC theo yêu cầu; cần chủ quán cho sửa DOC-07.
- Một số kịch bản DOC-07 còn chú thích "# DOC-06 mục 3 ghi chữ khác…" (MENU-AC-026, 066, KHO-AC-017…): nay là lịch sử; đã ghi chú ở đầu DOC-07.

## Kiểm
- Thống kê, truy vết trước/sau: 2 lỗi (A3, B4), 1 cảnh báo (E1) — không thêm (`18-thong-ke-*.txt`, `18-truy-vet-*.txt`).
- Prototype (khung trình duyệt, 1024 px và 390 px): vai nv, v14 — Báo hết hiện ở màn Bán hàng và trong hộp, Mở bán lại ẩn, có dòng "cần quyền"; vai qt — Mở bán lại hiện. Chữ thử: "Mật khẩu 6–50 ký tự và hai lần phải khớp.", "Khoản chi chưa được duyệt, không lưu.", "Không tự duyệt khoản chi của mình.", "Tên đã có hoặc giá không hợp lệ.", "Lượng phải lớn hơn 0 và đủ cho từng hình thức bán.", "Thiếu bước làm.", "Số không hợp lệ."; nút Mở ca mờ khi trống mật khẩu / bỏ hết người. Không có lỗi script (chỉ lỗi điều hướng data: của khung xem thử). 390 px không tràn ngang.
