# DOC-07 phần ghép — Tiêu chí phi chức năng (AC-NFR)

> Nguồn: `partials/NFR.json` = DOC-06 0.8 mục 5 (16 NFR, đều `ok`; con số chủ quán đồng ý ở DOC-06 câu 8, câu 14).
> Mỗi AC-NFR trỏ đúng một NFR, không trỏ FR. Ngưỡng chép đúng từ NFR; cột "Kịch bản / Cách đo" chỉ nói cách đo, không thêm ngưỡng.
> Số lần lặp, dữ liệu thử trong cách đo là đề xuất cách làm (câu hỏi N1), không phải ngưỡng. Máy quầy chưa chọn (C-007): đo trên máy chốt ở DEV-01.
> Câu hỏi mở đánh số N1…; phiên chính đánh số lại khi ghép.

## 4. Tiêu chí phi chức năng

| ID | Kịch bản / Cách đo | Ngưỡng đạt (lấy từ NFR) | Môi trường đo | Trace (NFR) | Kết quả | Người kiểm | Ngày | Duyệt |
|---|---|---|---|---|---|---|---|---|
| AC-NFR-001 | Nạp sẵn dữ liệu giả 1 năm (khoảng 11.000 đơn, A-001). Trên màn bán hàng ghi đơn 1 cà phê sữa mang đi, chọn tiền mặt, bấm "Xác nhận đã thu"; đo thời gian từ lúc bấm tới lúc hiện mã đơn bằng quay màn hình (đếm khung hình) hoặc mốc giờ trong nhật ký. Lặp 20 lần, ghi lần chậm nhất. | Từ lúc bấm "Xác nhận đã thu" tới lúc hiện mã đơn ≤ 2 giây, ở mọi lần đo | Máy quầy (cấu hình chốt ở DEV-01), dữ liệu 1 năm khoảng 11.000 đơn | NFR-P01 | | | | |
| AC-NFR-002 | Nạp dữ liệu giả 1 năm (khoảng 11.000 đơn và nhật ký thao tác sinh ra từ các đơn đó). Tìm lịch sử thao tác theo một người trong khoảng 1 năm và theo một mã đơn; đo thời gian từ lúc bấm tìm tới lúc hiện xong kết quả. Lặp 10 lần mỗi kiểu tìm, ghi lần chậm nhất. | Tìm lịch sử thao tác ≤ 5 giây với 1 năm dữ liệu | Máy quầy, dữ liệu 1 năm | NFR-P02 | | | | |
| AC-NFR-003 | Cùng dữ liệu 1 năm. Chốt một ca có 40 đơn, 3 khoản chi; đo thời gian từ lúc bấm Chốt ca (sau khi đã đếm tiền và nguyên liệu) tới lúc hiện xong báo cáo ca. Lặp 10 lần trên các ca khác nhau, ghi lần chậm nhất. | Lập báo cáo ca ≤ 5 giây với 1 năm dữ liệu | Máy quầy, dữ liệu 1 năm | NFR-P02 | | | | |
| AC-NFR-004 | Ngắt hẳn internet của máy quầy (tắt wifi, rút cáp mạng). Chạy lại các kịch bản DOC-07 và ca kiểm thử DOC-16 của mọi FR đợt 1 và đợt 2, bỏ phần đồng bộ; ghi FR nào không làm được. Sau đó nối lại internet, kiểm phần đồng bộ chạy tiếp. | Mọi FR của đợt 1 và đợt 2 làm được khi không có internet, trừ đồng bộ | Máy quầy không có internet | NFR-A01 | | | | |
| AC-NFR-005 | Diễn tập hỏng máy: máy quầy A đang bán, bản sao lưu tự động gần nhất đã có ở nơi khác máy quầy. Tắt hẳn máy A, bấm giờ. Chủ quán cài phần mềm lên máy B theo hướng dẫn, khôi phục bản sao lưu, đăng nhập, mở ca, bán 1 đơn tiền mặt. Dừng giờ khi in hoặc hiện mã đơn đầu tiên trên máy B. | Máy quầy hỏng thì bán lại được trên máy khác trong ≤ 4 giờ | Máy B khác máy quầy, chưa cài phần mềm; bản sao lưu ở nơi khác máy quầy | NFR-A02 | | | | |
| AC-NFR-006 | Để phần mềm chạy bình thường 7 ngày bán liên tiếp, không ai bấm sao lưu tay. Mỗi ngày kiểm nơi sao lưu: có đúng 1 bản sao lưu mới của ngày đó, nằm ngoài máy quầy, mở và khôi phục thử được vào máy kiểm thử. | Tự sao lưu mỗi ngày 1 lần ra nơi khác máy quầy | Máy quầy và nơi sao lưu ngoài máy quầy (chốt ở DEV-01, câu hỏi N2) | NFR-A03 | | | | |
| AC-NFR-007 | Ghi đơn giả ngày D và ngày D+1. Cuối ngày D+1, trước lần sao lưu của ngày D+1, tắt hẳn máy quầy và coi như mất ổ đĩa. Khôi phục bản sao lưu gần nhất lên máy khác; so số đơn, dòng kho, khoản chi, ca đã có với danh sách đã ghi: liệt kê dữ liệu bị mất và ngày của chúng. | Mất tối đa dữ liệu của 1 ngày | Máy quầy, máy khôi phục, nơi sao lưu | NFR-A03 | | | | |
| AC-NFR-008 | Với từng thao tác lưu một bản ghi (thu tiền đơn, ghi khoản chi, ghi hao hụt, lưu mức cho phép, lưu món): làm thao tác rồi tắt cưỡng bức tiến trình hoặc rút điện ở giữa lúc lưu, 10 lần mỗi thao tác (bản dựng kiểm thử có điểm dừng để cắt đúng lúc). Bật lại, kiểm từng lần: bản ghi có đủ mọi phần hoặc không có gì. | Thao tác đó hoặc lưu đủ, hoặc không lưu gì; 0 bản ghi lưu dở | Máy quầy, bản dựng kiểm thử có điểm cắt điện giả lập | NFR-A04 | | | | |
| AC-NFR-009 | Với từng thao tác lưu nhiều dòng cùng lúc (phiếu nhập 5 dòng, đối soát 8 mặt hàng, chốt ca kèm bảng số lượng, lần báo cuối ngày có dòng dùng và dòng điều chỉnh, xác nhận tất cả số đếm): cắt điện giữa lúc lưu, 10 lần mỗi thao tác. Bật lại, đếm số dòng đã ghi của thao tác và so tồn tính trước và sau. | Thao tác đó hoặc lưu đủ, hoặc không lưu gì; 0 bản ghi lưu dở | Máy quầy, bản dựng kiểm thử có điểm cắt điện giả lập | NFR-A04 | | | | |
| AC-NFR-010 | Quản trị tạo tài khoản LAN01 với mật khẩu "hien2026quay". Mở tệp dữ liệu và bản sao lưu bằng công cụ đọc tệp bên ngoài phần mềm; tìm chuỗi "hien2026quay" và các dạng mã hoá đảo ngược được (base64, hex). | Mật khẩu không lưu ở dạng đọc được: 0 chỗ tìm thấy | Máy quầy, tệp dữ liệu và một bản sao lưu | NFR-S01 | | | | |
| AC-NFR-011 | Thử luật CA-BR-008 ở giá trị biên: tên 3, 4, 20, 21 ký tự; tên có dấu, có khoảng trắng; "lan01" phải lưu thành "LAN01"; tên trùng; mật khẩu 5, 6, 50, 51 ký tự; sai mật khẩu 5 lần liên tiếp rồi đăng nhập đúng ở phút thứ 14 và phút thứ 15; quản trị mở khoá sớm. | Luật tên và mật khẩu theo CA-BR-008 | Máy quầy | NFR-S01 | | | | |
| AC-NFR-012 | Lập danh sách mọi thao tác thuộc 17 việc của quản trị (CA-BR-003) và 6 việc riêng quản trị (CA-BR-007). Đăng nhập nhân viên HOA01 chưa được cấp việc nào; thử từng thao tác qua màn hình và qua đường gọi trực tiếp không qua nút (gõ địa chỉ màn, gọi lệnh của phần mềm). Mỗi lần ghi: có bị từ chối không, dữ liệu có đổi không. | 100% thao tác thuộc 17 việc của quản trị và 6 việc riêng quản trị được hệ thống kiểm quyền trước khi làm | Máy quầy, tài khoản nhân viên không có quyền | NFR-S02 | | | | |
| AC-NFR-013 | Cấp riêng việc 8 "nhập hàng" cho HOA01, lặp lại danh sách ở AC-NFR-012: việc 8 làm được, mọi thao tác của 16 việc còn lại và 6 việc riêng vẫn bị từ chối; thu hồi việc 8 rồi thử lại việc 8. | 100% thao tác thuộc 17 việc của quản trị và 6 việc riêng quản trị được hệ thống kiểm quyền trước khi làm | Máy quầy, tài khoản nhân viên được cấp 1 việc | NFR-S02 | | | | |
| AC-NFR-014 | Đăng nhập quản trị. Với mỗi loại: đơn, dòng kho, khoản chi, ca đã chốt, nhật ký — tìm trên mọi màn hình chức năng sửa hoặc xoá bản ghi đã lưu; thử sửa, xoá. Chụp nội dung bản ghi (mã băm từng dòng) trước và sau; kiểm cách sửa duy nhất là ghi thêm dòng điều chỉnh. | Đơn, dòng kho, khoản chi, ca đã chốt và nhật ký không sửa, không xoá được; chỉ ghi thêm dòng điều chỉnh | Máy quầy, tài khoản quản trị | NFR-S03 | | | | |
| AC-NFR-015 | Như AC-NFR-014 nhưng qua công cụ của phần mềm: cài đặt, sao lưu và khôi phục, cập nhật, nhập và xuất dữ liệu, lưu trữ và lấy lại đơn. So mã băm từng bản ghi của 5 loại trước và sau mỗi công cụ. | Không sửa, không xoá được kể cả qua công cụ của phần mềm | Máy quầy, tài khoản quản trị, mọi công cụ đi kèm phần mềm | NFR-S03 | | | | |
| AC-NFR-016 | Mở lần lượt mọi màn hình ở DOC-19 (bản hiện hành) ở bề rộng 320, 599, 600, 819, 820, 1366 và 1920 px. Mỗi lần: kiểm trang không có thanh cuộn ngang (bề rộng nội dung ≤ bề rộng khung nhìn), mọi trường và nút thấy và chạm được; ghi bố cục đang dùng và so với mốc đổi bố cục ở DOC-19. | Mọi màn hình dùng được ở bề rộng 320 px đến 1920 px, không phải cuộn ngang; đổi bố cục tại 820 px và 600 px theo DOC-19 | Trình duyệt của máy quầy, chế độ giả lập bề rộng; thêm 1 điện thoại thật bề rộng 360 px | NFR-U01 | | | | |
| AC-NFR-017 | Bắt đầu ở màn bán hàng, ca đang mở. Ghi đơn 1 cà phê đen mang đi, khách trả tiền mặt đúng số tiền; đếm mọi lần chạm màn hình (mỗi chạm, kể cả chạm phím số, tính 1) tới khi hiện mã đơn. Làm 5 lần do 2 người khác nhau. | Đơn 1 món mang đi trả tiền mặt xong trong ≤ 6 lần chạm từ màn hình bán hàng | Máy quầy cảm ứng hoặc chuột (chốt ở DEV-01) | NFR-U02 | | | | |
| AC-NFR-018 | Duyệt mọi màn hình, thông báo, phiếu in ở DOC-19; ghi mọi chữ hiển thị không phải tiếng Việt, trừ tên riêng và dữ liệu do người dùng nhập (tên món, tên khách). | Toàn bộ chữ trên màn hình bằng tiếng Việt | Máy quầy, dữ liệu giả có tên món tiếng Việt | NFR-U03 | | | | |
| AC-NFR-019 | Ở mọi chỗ hiện hoặc nhập tiền (giá món, đơn, thối, khoản chi, quỹ, phiếu nhập, báo cáo): nhập thử 25.000,5 và kiểm bị từ chối hoặc không gõ được; kiểm số tiền tính ra (chia đơn giá, chênh quy ra tiền, giá vốn) hiện không có phần lẻ. | Tiền là số nguyên đồng | Máy quầy | NFR-U03 | | | | |
| AC-NFR-020 | Ở mọi chỗ hiện hoặc nhập lượng và % (tồn, công thức, số đếm, mức cho phép, báo cuối ngày): nhập 12,5 và kiểm lưu, hiện lại 12,5; kiểm số tính ra (mức theo %, chênh, đã dùng tính) hiện đúng 1 chữ số sau dấu phẩy. | Lượng và % lấy 1 chữ số thập phân | Máy quầy | NFR-U03 | | | | |
| AC-NFR-021 | Trên bản đã cài, chủ quán đổi qua màn hình quản trị: thêm 1 lý do vào loại "dùng ngoài công thức", cấp và thu hồi việc 8 cho HOA01, đổi một ngưỡng (danh sách ngưỡng: câu hỏi N4), đổi mức cho phép nhóm sữa từ 5,0 sang 4,0. Mỗi thay đổi kiểm có hiệu lực ở thao tác kế tiếp; ghi có phải mở, sửa mã nguồn hay cài lại không. | Đổi danh sách lý do, quyền, ngưỡng, mức cho phép không cần sửa mã nguồn | Bản cài trên máy quầy, không có công cụ lập trình | NFR-M01 | | | | |
| AC-NFR-022 | Khi có đợt 3: chủ quán đổi cấu hình điểm (số tiền cho 1 điểm, điểm đổi quà) qua màn hình quản trị; kiểm đơn kế tiếp tích điểm theo cấu hình mới; ghi có phải sửa mã nguồn không. | Đổi cấu hình điểm không cần sửa mã nguồn | Bản cài đợt 3 trên máy quầy | NFR-M01 | | | | |
| AC-NFR-023 | Chủ quán một mình, chỉ dùng hướng dẫn viết sẵn, không ai khác giúp: cài mới phần mềm lên máy sạch; sau đó cập nhật lên bản mới hơn. Ghi từng bước làm theo được hay phải hỏi ngoài hướng dẫn; sau cập nhật kiểm dữ liệu cũ còn nguyên (số đơn, tồn). | Một người (chủ quán) tự cài, cập nhật theo hướng dẫn viết sẵn | Máy sạch chưa cài, bản cài và bản cập nhật, hướng dẫn in hoặc tệp | NFR-M02 | | | | |
| AC-NFR-024 | Chủ quán một mình, chỉ dùng hướng dẫn viết sẵn: sao lưu tay một lần, rồi khôi phục bản đó lên máy khác. Ghi từng bước làm theo được hay phải hỏi ngoài hướng dẫn; so số đơn, tồn, ca trước và sau khôi phục. | Một người (chủ quán) tự sao lưu và khôi phục theo hướng dẫn viết sẵn | Máy quầy, máy khôi phục, nơi sao lưu | NFR-M02 | | | | |
| AC-NFR-025 | Máy quầy 1 đã có dữ liệu 1 tháng. Cài phần mềm lên máy quầy 2, khai báo máy; ghi có sửa mã nguồn không. So mã băm dữ liệu cũ của máy 1 trước và sau. Hai máy cùng bán 20 đơn trong cùng ngày; kiểm mã đơn có phần phân biệt máy, không trùng mã nào (DON-BR-003). | Thêm máy quầy thứ 2 chỉ cần cài và khai báo máy, không sửa mã nguồn, không đổi dữ liệu đã có; mã đơn có phần phân biệt máy | Máy quầy 1 có dữ liệu, máy quầy 2 mới cài | NFR-SC01 | | | | |
| AC-NFR-026 | Xem xét mã nguồn và cấu hình: không có hằng hay cài đặt giới hạn số đơn mỗi ngày, độ dài số thứ tự trong mã đơn không chặn số đơn. Thử tạo 1.000 đơn giả trong 1 ngày bằng công cụ sinh dữ liệu; kiểm đơn thứ 1.000 vẫn ghi được, mã đơn không trùng. | Phần mềm không đặt giới hạn số đơn mỗi ngày | Máy kiểm thử, công cụ sinh dữ liệu | NFR-SC01 | | | | |
| AC-NFR-027 | Khi có đợt 3: khách không đồng ý thì không lưu gì (kiểm tệp dữ liệu không có tên, số điện thoại vừa đọc); khách đồng ý thì lưu kèm thời điểm và người ghi nhận đồng ý (KH-BR-001). | Dữ liệu khách theo KH-BR-001 | Bản cài đợt 3 trên máy quầy | NFR-C01 | | | | |
| AC-NFR-028 | Khi có đợt 3: khách yêu cầu xoá, quản trị xoá; kiểm tệp dữ liệu không còn tên, số điện thoại của khách, đơn cũ còn nhưng không gắn khách (KH-BR-004). Rà soát theo danh mục nghĩa vụ của luật bảo vệ dữ liệu cá nhân (danh mục: câu hỏi N6). | Dữ liệu khách theo KH-BR-004 và luật bảo vệ dữ liệu cá nhân | Bản cài đợt 3 trên máy quầy, tệp dữ liệu, bản sao lưu sau ngày xoá | NFR-C01 | | | | |

## Bảng phủ NFR → AC-NFR

| NFR | AC-NFR | Đủ? |
|---|---|---|
| NFR-P01 | AC-NFR-001 | ✅ |
| NFR-P02 | AC-NFR-002, AC-NFR-003 | ✅ |
| NFR-A01 | AC-NFR-004 | ✅ |
| NFR-A02 | AC-NFR-005 | ✅ |
| NFR-A03 | AC-NFR-006, AC-NFR-007 | ✅ |
| NFR-A04 | AC-NFR-008, AC-NFR-009 | ✅ |
| NFR-S01 | AC-NFR-010, AC-NFR-011 | ✅ |
| NFR-S02 | AC-NFR-012, AC-NFR-013 | ✅ |
| NFR-S03 | AC-NFR-014, AC-NFR-015 | ✅ |
| NFR-U01 | AC-NFR-016 | ✅ |
| NFR-U02 | AC-NFR-017 | ✅ |
| NFR-U03 | AC-NFR-018, AC-NFR-019, AC-NFR-020 | ✅ |
| NFR-M01 | AC-NFR-021, AC-NFR-022 | ✅ |
| NFR-M02 | AC-NFR-023, AC-NFR-024 | ✅ |
| NFR-SC01 | AC-NFR-025, AC-NFR-026 | ✅ |
| NFR-C01 | AC-NFR-027, AC-NFR-028 | ✅ |

## 7. Câu hỏi mở — AC-NFR

| # | Câu hỏi | Liên quan tới (AC / FR / BR) | Hỏi ai (SH) | Hạn | Trả lời | Duyệt |
|---|---|---|---|---|---|---|
| N1 | Số lần lặp và dữ liệu thử trong cách đo (20 lần cho thu tiền, 10 lần cho tìm và báo cáo ca, ca 40 đơn, 10 lần cắt điện mỗi thao tác, 7 ngày theo dõi sao lưu, 1.000 đơn một ngày) là đề xuất cách đo, không đổi ngưỡng. Ngưỡng "≤ 2 giây", "≤ 5 giây" hiểu là cho mọi lần đo (không lấy trung bình). Đồng ý không? | AC-NFR-001 … AC-NFR-003, AC-NFR-006, AC-NFR-008, AC-NFR-009, AC-NFR-026 | SH chủ quán | trước DEV-01 | | |
| N2 | "Nơi khác máy quầy" để sao lưu là gì (USB, máy khác trong quán, đám mây)? Cần biết để dựng môi trường đo. Đề xuất: chốt ở DEV-01 cùng lúc chọn máy quầy. | AC-NFR-005 … AC-NFR-007, AC-NFR-024 | SH chủ quán | DEV-01 | | |
| N3 | Đếm lần chạm khi trả tiền mặt: chạm phím số để nhập tiền khách đưa có tính không, và khách đưa tiền chẵn (cần nhập số tiền để thối) có thuộc phạm vi 6 lần chạm không? AC-NFR-017 đang đo với khách trả đúng số tiền, mỗi chạm tính 1. | AC-NFR-017 | SH chủ quán | trước DEV-01 | | |
| N4 | "Ngưỡng" ở NFR-M01 gồm những gì (ví dụ mức tối thiểu cảnh báo sắp hết, thời gian cảnh báo trước hạn bán thành phẩm, bật/tắt bắt buộc lý do)? Cần danh sách để AC-NFR-021 thử đủ. | AC-NFR-021 | SH chủ quán | trước DEV-01 | | |
| N5 | "Lưu trữ và lấy lại đơn" (việc 12, DON-BR-003) có được chuyển đơn ra khỏi dữ liệu đang dùng không? AC-NFR-015 đang coi lưu trữ rồi lấy lại phải giữ nguyên nội dung đơn (mã băm không đổi). | AC-NFR-015; DON-BR-003 | SH chủ quán | trước DEV-01 | | |
| N6 | NFR-C01 "theo luật bảo vệ dữ liệu cá nhân": ai lập danh mục nghĩa vụ để rà soát (Luật 91/2025/QH15, NĐ 356/2025)? Bản sao lưu cũ còn tên, số điện thoại của khách đã xoá thì xử lý thế nào? | AC-NFR-028; KH-BR-004 | SH chủ quán | trước đợt 3 | | |
| N7 | NFR-U03 tiếng Việt: có chữ nào được phép không phải tiếng Việt (ví dụ "QR", "VietQR", tên đơn vị "ml", "g")? AC-NFR-018 đang trừ tên riêng và dữ liệu người dùng nhập. | AC-NFR-018 | SH chủ quán | trước DEV-01 | | |
