# Thuật ngữ & từ viết tắt (dành cho người mới)

| Phiên bản | Ngày | Trạng thái | Việc |
|---|---|---|---|
| 0.1 | 2026-11-30 | Review | C-08 |

Bảng này giải thích bằng lời thường mọi từ viết tắt và thuật ngữ dùng trong khung.
Người không làm phần mềm đọc cũng hiểu được.

- **Gặp từ viết tắt mới** trong `quy-tac/`, `mau/` hoặc tài liệu dự án: thêm vào đúng nhóm bên dưới trước khi đánh `xong`.
- Thuật ngữ **nghiệp vụ riêng của từng dự án** (ví dụ tên sản phẩm, quy trình nội bộ) ghi ở mục "Thuật ngữ"
của DOC-03 BRD của dự án đó, không ghi ở đây.

---

## 1. Cách đọc một mã ID

Ví dụ `BILL-FR-021`:

- `BILL`: tên ngắn của **module** (một phần của hệ thống), ở đây là phần "thanh toán".
- `FR`: **loại** mục, ở đây là "yêu cầu chức năng".
- `021`: **số thứ tự**, tức yêu cầu chức năng thứ 21 của module này.

Mã không có tên module (ví dụ `CR-003`) là mục dùng chung cho cả dự án.
Mã việc trong bảng việc (ví dụ `BA-01`, `C-01`) chỉ có 2 chữ số. Mã trong tài liệu luôn có 3 chữ số (`C-001`).

---

## 2. Vai trò (ai làm gì)

| Viết tắt | Tiếng Anh | Nghĩa dễ hiểu |
|---|---|---|
| BA | Business Analyst | Người phân tích nghiệp vụ: hỏi khách hàng cần gì rồi viết thành yêu cầu rõ ràng |
| DEV | Developer | Lập trình viên: người viết phần mềm |
| SA | Solution Architect | Kiến trúc sư giải pháp: người thiết kế "bộ khung" kỹ thuật của hệ thống |
| TL | Tech Lead | Trưởng nhóm kỹ thuật: dẫn dắt các lập trình viên |
| QA / TEST | Quality Assurance / Tester | Người kiểm thử: kiểm tra phần mềm có làm đúng yêu cầu không |
| PM | Project Manager | Quản lý dự án: lo kế hoạch, tiến độ, nguồn lực, rủi ro |
| PO | Product Owner | Người làm chủ sản phẩm: quyết định tính năng nào làm trước, làm sau |
| OPS / DevOps | Operations / Development + Operations | Người vận hành: đưa phần mềm lên máy chủ và giữ nó chạy ổn định |
| Sponsor | — | Nhà tài trợ: người bỏ tiền hoặc có quyền cao nhất quyết định dự án có làm hay không |
| Business Owner | — | Chủ nghiệp vụ: người chịu trách nhiệm về quy trình mà phần mềm phục vụ, thường là người duyệt yêu cầu |
| Stakeholder | — | Bên liên quan: bất kỳ ai bị dự án ảnh hưởng hoặc có thể ảnh hưởng tới dự án |
| CCB | Change Control Board | Hội đồng duyệt thay đổi: nhóm người quyết định có chấp nhận một thay đổi hay không |

---

## 3. Các loại tài liệu (DOC-xx)

| Mã | Tiếng Anh | Nghĩa dễ hiểu |
|---|---|---|
| DOC-01 | Vision & Business Case | Tầm nhìn và lý do kinh doanh: có nên làm dự án không, làm để được gì |
| DOC-02 | Stakeholder Analysis | Phân tích bên liên quan: ai liên quan, ai duyệt cái gì |
| DOC-03 | BRD — Business Requirements Document | Tài liệu yêu cầu nghiệp vụ: doanh nghiệp cần gì, chưa nói tới phần mềm làm thế nào |
| DOC-04 | Business Rules | Quy tắc nghiệp vụ: các luật lệ phải tuân theo, ví dụ "đơn trên 10 triệu phải có quản lý duyệt" |
| DOC-05 | Use Cases | Kịch bản sử dụng: từng bước người dùng làm gì với hệ thống và hệ thống phản hồi ra sao |
| DOC-06 | SRS — Software Requirements Specification | Đặc tả yêu cầu phần mềm: phần mềm phải làm chính xác những gì |
| DOC-07 | Acceptance Criteria | Tiêu chí chấp nhận: điều kiện để nói "tính năng này đạt" |
| DOC-08 | SAD — Solution Architecture Document | Tài liệu kiến trúc: hệ thống được chia thành những phần nào, chạy ở đâu |
| DOC-09 | ADR — Architecture Decision Record | Biên bản quyết định kỹ thuật: chọn phương án nào và vì sao |
| DOC-10 | Integration Specification | Đặc tả tích hợp: hệ thống nói chuyện với các hệ thống khác thế nào |
| DOC-11 | Data Model | Mô hình dữ liệu: hệ thống lưu những thông tin gì và chúng liên quan nhau ra sao |
| DOC-12 | API Specification | Đặc tả API: "cửa giao tiếp" để các phần mềm khác gọi vào hệ thống |
| DOC-13 | NFR — Non-Functional Requirements | Yêu cầu phi chức năng: nhanh cỡ nào, an toàn cỡ nào, chịu tải bao nhiêu |
| DOC-14 | WBS & Estimate | Chia nhỏ công việc và ước lượng công sức |
| DOC-15 | Project Plan | Kế hoạch dự án: lịch, mốc, người, ngân sách, rủi ro |
| DOC-16 | Test Strategy & Test Cases | Chiến lược kiểm thử và danh sách ca kiểm thử |
| DOC-17 | Deployment Guide | Hướng dẫn triển khai: các bước đưa phần mềm lên chạy thật và cách quay lại nếu lỗi |
| DOC-18 | Change Request Register | Sổ yêu cầu thay đổi: ghi mọi thay đổi sau khi tài liệu đã chốt |
| DOC-19 | Prototype / Wireframe | Bản phác giao diện: hình dung màn hình trước khi viết yêu cầu chi tiết |

---

## 4. Mã loại mục trong tài liệu

| Mã | Tiếng Anh | Nghĩa dễ hiểu | Nằm ở |
|---|---|---|---|
| G | Goal | Mục tiêu của dự án, đo được | DOC-01 |
| A | Assumption | Giả định: điều mình tạm coi là đúng nhưng cần kiểm chứng | DOC-01, 03 |
| C | Constraint | Ràng buộc: giới hạn bắt buộc phải theo (luật, ngân sách, thời hạn) | DOC-01, 03 |
| R | Risk (business) | Rủi ro nghiệp vụ: điều xấu có thể xảy ra | DOC-01 |
| SH | Stakeholder | Một bên liên quan | DOC-02 |
| BO | Business Objective | Mục tiêu nghiệp vụ, cụ thể hơn G | DOC-03 |
| BRD | Business Requirement | Một yêu cầu nghiệp vụ. **Lưu ý:** cùng chữ với tên tài liệu DOC-03 (BRD); nhìn dạng mã `BILL-BRD-001` để biết là một yêu cầu | DOC-03 |
| BR | Business Rule | Một quy tắc nghiệp vụ | DOC-04 |
| ACT | Actor | Tác nhân: vai trò tương tác với hệ thống (người dùng, hệ thống khác) | DOC-05 |
| UC | Use Case | Một kịch bản sử dụng | DOC-05 |
| AF / EF | Alternative Flow / Exception Flow | Luồng thay thế / luồng lỗi của kịch bản | DOC-05 |
| SCR | Screen | Một màn hình | DOC-19 |
| FR | Functional Requirement | Yêu cầu chức năng: phần mềm phải làm được việc gì | DOC-06 |
| NFR-P / A / S / M / SC / C / U | Non-Functional Requirement – Performance / Availability / Security / Maintainability / Scalability / Compliance / Usability | Yêu cầu phi chức năng theo nhóm: hiệu năng / luôn sẵn sàng / bảo mật / dễ bảo trì / mở rộng / tuân thủ luật / dễ dùng | DOC-13 |
| AC | Acceptance Criteria | Một tiêu chí chấp nhận | DOC-07 |
| ADR | Architecture Decision Record | Một quyết định kỹ thuật | DOC-09 |
| INT | Integration | Một điểm kết nối với hệ thống khác | DOC-10 |
| EP / FE / US | Epic / Feature / User Story | Nhóm việc lớn / tính năng / một mong muốn nhỏ của người dùng ("Là … tôi muốn … để …") | DOC-14 |
| TC | Test Case | Một ca kiểm thử: các bước thử và kết quả mong đợi | DOC-16 |
| CR | Change Request | Một yêu cầu thay đổi | DOC-18 |
| BL | Baseline | Một mốc chốt phiên bản | DOC-18 |
| RK | Risk (project) | Rủi ro dự án: trễ hạn, thiếu người, vượt ngân sách | DOC-15 |
| MOD | Module | Tên ngắn của một phần hệ thống, đứng đầu mã ID | mọi DOC |

---

## 5. Phân tích & quản lý

| Viết tắt / Thuật ngữ | Tiếng Anh | Nghĩa dễ hiểu |
|---|---|---|
| RACI | Responsible, Accountable, Consulted, Informed | Bảng phân vai cho từng việc: **R** người làm · **A** người duyệt và chịu trách nhiệm cuối (chỉ 1 người) · **C** người được hỏi ý kiến trước · **I** người được báo kết quả sau |
| KPI | Key Performance Indicator | Chỉ số đo thành công, ví dụ "thời gian xử lý đơn" |
| ROI | Return on Investment | Tỷ suất hoàn vốn: bỏ ra 1 đồng thì thu về bao nhiêu |
| SMART | Specific, Measurable, Achievable, Relevant, Time-bound | Cách viết mục tiêu: cụ thể, đo được, làm được, liên quan, có hạn |
| MoSCoW | Must, Should, Could, Won't | Mức ưu tiên: bắt buộc / nên có / có thì tốt / lần này không làm |
| TBD | To Be Determined | Chưa xác định, cần hỏi thêm. Mỗi TBD phải có một câu hỏi mở đi kèm |
| AS-IS / TO-BE | — | Hiện trạng (đang làm thế nào) / Tương lai (sẽ làm thế nào) |
| SOP | Standard Operating Procedure | Quy trình thao tác chuẩn của doanh nghiệp |
| WBS | Work Breakdown Structure | Cây chia nhỏ công việc từ lớn đến nhỏ |
| SP | Story Point | Điểm ước lượng độ khó của một user story (không phải số giờ) |
| Manage closely / Keep satisfied / Keep informed / Monitor | — | 4 cách đối xử với bên liên quan: quản lý sát / giữ hài lòng / báo đầy đủ / theo dõi |
| H / M / L | High / Medium / Low | Cao / Trung bình / Thấp |
| Proceed / Defer / Reject | — | Làm / Hoãn / Không làm |
| IF / THEN / UNLESS | — | Nếu / Thì / Trừ khi: khung viết một quy tắc nghiệp vụ |
| Phân tích tác động | Impact analysis | Xem một thay đổi kéo theo những gì phải sửa, tốn thêm bao nhiêu thời gian, tiền |
| Proposed / Approved / Rejected / Deferred / Implemented | — | Trạng thái yêu cầu thay đổi: đề xuất / được duyệt / bị từ chối / hoãn lại / đã làm xong |
| Phạm vi phình | Scope creep | Yêu cầu tăng dần không qua duyệt, làm dự án trễ và đội chi phí |
| Phiên bản số lớn / số nhỏ | Major / Minor version | 1.x → 2.0 khi đổi lớn (mục tiêu, phạm vi) / 1.0 → 1.1 khi đổi nhỏ |
| Validation / Calculation / Authorization / Inference / Timing | — | 5 loại quy tắc nghiệp vụ: kiểm tra dữ liệu hợp lệ / tính toán / phân quyền / suy luận ra kết luận / thời hạn |
| Bảng quyết định | Decision Table | Bảng liệt kê mọi tổ hợp điều kiện và kết quả tương ứng, dùng khi quy tắc có nhiều điều kiện |
| Hiệu lực | Effective date | Ngày quy tắc bắt đầu (và hết) được áp dụng |
| Trigger | — | Sự kiện kích hoạt: điều làm một use case bắt đầu |
| Precondition / Postcondition | — | Điều kiện trước: trạng thái phải có trước khi bắt đầu / Điều kiện sau: trạng thái sau khi kết thúc |
| Luồng chính / thay thế / ngoại lệ | Main / Alternative / Exception flow | Các bước khi mọi thứ suôn sẻ / khi người dùng chọn cách khác / khi có lỗi |
| Đầy đủ / Rút gọn | Fully Dressed / Casual | Hai cách viết use case: đủ mọi trường và luồng / một đoạn tóm tắt |
| Workshop | — | Buổi làm việc chung với khách hàng để thu thập hoặc chốt yêu cầu |

---

## 6. Kiểm thử & chất lượng

| Viết tắt / Thuật ngữ | Tiếng Anh | Nghĩa dễ hiểu |
|---|---|---|
| UAT | User Acceptance Testing | Kiểm thử chấp nhận: người dùng thật thử và đồng ý nhận phần mềm |
| QC | Quality Control | Kiểm soát chất lượng: soát lại sản phẩm (tài liệu, phần mềm) trước khi chốt. Khác QA là lo cả quy trình để ít lỗi ngay từ đầu |
| Review | — | Đọc soát một tài liệu hoặc một bộ tài liệu theo danh sách kiểm tra, ghi lại phát hiện |
| Chặn / Cảnh báo / Gợi ý | Blocker / Warning / Suggestion | 3 mức của một phát hiện khi review: phải sửa mới qua cổng / nên sửa / chỉ để cải thiện cách viết |
| ĐẠT / CHẶN | PASS / BLOCK | Kết luận của cổng QC: được chốt phiên bản / phải sửa trước |
| Hồi quy truy vết | Trace regression | Sau một thay đổi, kiểm lại xem chuỗi truy vết của những gì bị ảnh hưởng có còn liền mạch không |
| DoD | Definition of Done | Định nghĩa hoàn thành: danh sách điều kiện để coi một việc là xong |
| Gherkin / BDD | Behavior-Driven Development | Cách viết tiêu chí theo mẫu **Given** (cho trước) / **When** (khi) / **Then** (thì) |
| Regression test | — | Kiểm thử hồi quy: thử lại phần cũ để chắc thay đổi mới không làm hỏng nó |
| Smoke test | — | Kiểm tra nhanh các chức năng chính ngay sau khi triển khai |
| Happy / Unhappy path | — | Luồng chạy đúng như mong đợi / luồng có lỗi hoặc dữ liệu sai |
| Pass / Fail / Blocked / Skip | — | Đạt / Không đạt / Bị chặn chưa thử được / Bỏ qua |
| Test / Demonstration / Inspection / Analysis | — | 4 cách kiểm một yêu cầu: chạy thử / cho xem chạy thật / đọc tài liệu, cấu hình để xác nhận / tính toán, mô phỏng |
| Ma trận truy vết | Traceability Matrix | Bảng nối yêu cầu → use case → quy tắc → tiêu chí chấp nhận → ca kiểm thử, để thấy cái gì còn thiếu |
| "Hệ thống phải" | Shall | Cách mở đầu một yêu cầu bắt buộc, để không ai hiểu nhầm là "nên có" |
| Cho trước / Khi / Thì / Và | Given / When / Then / And | Từ khoá viết kịch bản chấp nhận: trạng thái ban đầu / hành động / kết quả phải thấy / nối thêm điều kiện |
| Giá trị biên | Boundary value | Giá trị ngay tại mốc của quy tắc (ví dụ đúng 10.000.000 và 10.000.001), nơi hay có lỗi nhất |
| Kịch bản đúng / sai | Positive / Negative scenario | Kịch bản mọi thứ hợp lệ / kịch bản cố tình sai để xem hệ thống có chặn đúng không |
| Kiểm thử tải | Load test | Cho nhiều người dùng giả cùng truy cập để đo tốc độ và độ chịu tải |
| p95 (phân vị 95) | 95th percentile | 95% số lần đo đạt mức này; tốt hơn số trung bình vì không che các lần rất chậm |
| Uptime | — | Phần trăm thời gian hệ thống chạy được, ví dụ 99,5% mỗi tháng (tức ngừng tối đa khoảng 3,6 giờ) |
| Thông lượng | Throughput | Số yêu cầu hệ thống xử lý được trong một giây / phút |
| Người dùng đồng thời | Concurrent users | Số người dùng thao tác cùng một lúc |
| Nhật ký kiểm toán | Audit log | Bản ghi ai đã làm gì, lúc nào, trên dữ liệu nào; không được sửa, xoá |
| Mã hoá khi lưu / khi truyền | Encryption at rest / in transit | Dữ liệu được mã hoá khi nằm trong ổ đĩa / khi gửi qua mạng |
| WCAG | Web Content Accessibility Guidelines | Chuẩn quốc tế giúp người khuyết tật (khiếm thị, khó vận động…) dùng được trang web |
| ISTQB | International Software Testing Qualifications Board | Tổ chức chuẩn quốc tế về kiểm thử phần mềm |

---

## 7. Kỹ thuật & kiến trúc (mức hiểu khái niệm)

| Viết tắt / Thuật ngữ | Tiếng Anh | Nghĩa dễ hiểu |
|---|---|---|
| API | Application Programming Interface | "Cửa giao tiếp" để phần mềm này gọi phần mềm kia |
| REST / OpenAPI | — | Kiểu thiết kế API phổ biến / chuẩn để mô tả API đó |
| ERD | Entity Relationship Diagram | Sơ đồ các loại dữ liệu và quan hệ giữa chúng |
| UML | Unified Modeling Language | Bộ ký hiệu chuẩn để vẽ sơ đồ phần mềm |
| Mermaid | — | Cách vẽ sơ đồ bằng chữ trong file văn bản; trình xem tài liệu tự vẽ thành hình |
| Thành phần | Component | Một khối của hệ thống có trách nhiệm riêng, ví dụ "Dịch vụ Đơn hàng", "Cơ sở dữ liệu" |
| Sơ đồ trình tự | Sequence diagram | Sơ đồ cho thấy các thành phần gửi gì cho nhau theo thứ tự thời gian |
| Đồng bộ / Bất đồng bộ | Synchronous / Asynchronous | Chờ kết quả ngay rồi mới làm tiếp / gửi đi rồi làm việc khác, kết quả về sau |
| Hàng đợi | Queue | Nơi xếp các việc chờ xử lý dần, giúp hệ thống không bị quá tải |
| Bộ nhớ đệm | Cache | Lưu tạm kết quả hay dùng để lần sau trả về nhanh hơn |
| Cân bằng tải | Load balancer | Bộ chia yêu cầu đều cho nhiều máy chủ |
| Vấn đề xuyên suốt | Cross-cutting concern | Việc mọi thành phần đều cần làm giống nhau: xác thực, ghi log, xử lý lỗi, cấu hình |
| Chiến thuật kiến trúc | Architecture tactic | Cách thiết kế cụ thể để đạt một NFR, ví dụ dùng bộ nhớ đệm để tăng tốc |
| Nợ kỹ thuật | Technical debt | Chỗ làm tạm để kịp tiến độ, sau này phải trả bằng công sức sửa lại |
| Production | — | Môi trường chạy thật, người dùng thật đang dùng |
| Proposed / Accepted / Deprecated / Superseded | — | Trạng thái quyết định kiến trúc: đề xuất / đã chấp nhận / không dùng nữa / bị quyết định mới thay |
| Proof of concept (PoC) | — | Bản làm thử nhỏ để kiểm chứng một ý tưởng kỹ thuật trước khi quyết định |
| Tích hợp vào / ra | Inbound / Outbound | Hệ thống ngoài gửi dữ liệu cho mình / mình gửi cho hệ thống ngoài |
| Webhook | — | Hệ thống bên kia tự gọi vào địa chỉ của mình khi có sự kiện, thay vì mình phải hỏi liên tục |
| Payload | — | Phần dữ liệu thật được gửi đi trong một lần trao đổi |
| ETL | Extract, Transform, Load | Lấy dữ liệu ra, biến đổi cho phù hợp, rồi nạp vào nơi khác (thường là kho báo cáo) |
| File theo lô | Batch file | Gom nhiều bản ghi vào một file và gửi định kỳ, ví dụ mỗi đêm |
| Timeout | — | Thời gian chờ tối đa; quá thời gian này thì coi như lỗi |
| Thử lại có giãn cách | Retry with backoff | Gọi lại khi lỗi, mỗi lần chờ lâu hơn lần trước để không dồn tải cho bên kia |
| Chống xử lý trùng | Idempotency | Gửi lại cùng một yêu cầu nhiều lần thì kết quả vẫn như gửi một lần (ví dụ không tạo hai hoá đơn) |
| Hàng đợi lỗi | Dead-letter queue | Nơi chứa các tin nhắn thử lại mãi vẫn lỗi, để người xem xét xử lý |
| Môi trường thử của đối tác | Sandbox | Bản hệ thống của đối tác dùng để thử, không ảnh hưởng dữ liệu thật |
| Kiểm thử hợp đồng | Contract test | Kiểm tra hai bên vẫn gửi / nhận đúng định dạng đã thoả thuận |
| API Gateway | — | Cổng vào chung cho các API: kiểm tra quyền, giới hạn số lần gọi, ghi log |
| Khoá API | API key | Chuỗi bí mật đối tác cấp để mình được gọi API của họ |
| Thực thể / Thuộc tính | Entity / Attribute | Một loại thông tin cần lưu (khách hàng, hoá đơn) / một trường của nó (tên, số tiền) |
| Khoá chính / Khoá ngoại | Primary key / Foreign key | Trường xác định duy nhất một bản ghi / trường trỏ sang bản ghi của bảng khác |
| Chỉ mục | Index | Cấu trúc giúp tìm dữ liệu nhanh, giống mục lục của sách; thêm nhiều sẽ làm ghi chậm hơn |
| Ràng buộc | Constraint | Luật cơ sở dữ liệu tự chặn dữ liệu sai: bắt buộc có, không trùng, nằm trong khoảng giá trị |
| Giá trị liệt kê | Enum | Danh sách cố định các giá trị được phép, ví dụ trạng thái Nháp / Đã phát hành / Đã huỷ |
| snake_case / PascalCase | — | Cách viết tên: chữ thường nối bằng gạch dưới (`invoice_line`) / viết hoa đầu mỗi từ (`InvoiceLine`) |
| UTC | Coordinated Universal Time | Giờ chuẩn quốc tế; lưu theo UTC để không lẫn múi giờ (Việt Nam là UTC+7) |
| decimal / float | — | Kiểu số thập phân chính xác (dùng cho tiền) / kiểu số thực có sai số làm tròn (không dùng cho tiền) |
| Xoá mềm | Soft delete | Không xoá bản ghi thật mà đánh dấu "đã xoá", để còn khôi phục hoặc tra cứu lịch sử |
| Thời gian lưu giữ | Retention | Dữ liệu được giữ bao lâu trước khi xoá hoặc ẩn danh |
| Che bớt / Ẩn danh | Masking / Anonymization | Chỉ hiện một phần dữ liệu (••••789) / xoá hẳn thông tin nhận ra được người đó |
| Đối chiếu | Reconciliation | So số liệu hai bên (số bản ghi, tổng tiền) để chắc không mất hoặc sai dữ liệu |
| Chạy thử | Dry-run | Chạy thử toàn bộ quy trình trên môi trường thử để phát hiện lỗi trước khi làm thật |
| Endpoint | — | Một "cửa" cụ thể của API, gồm phương thức và đường dẫn, ví dụ `POST /api/v1/invoices` |
| GET / POST / PUT / PATCH / DELETE | HTTP methods | Các phương thức gọi API: đọc / tạo mới / thay toàn bộ / sửa một phần / xoá |
| Mã trạng thái HTTP | HTTP status code | Số cho biết kết quả: 2xx thành công, 4xx bên gọi sai, 5xx hệ thống lỗi |
| JSON | JavaScript Object Notation | Định dạng chữ phổ biến để gửi dữ liệu giữa các phần mềm |
| Tham số truy vấn | Query parameter | Phần sau dấu `?` của đường dẫn, ví dụ `?page=2&size=20` |
| Phân trang | Pagination | Chia danh sách dài thành nhiều trang, mỗi lần chỉ lấy một trang |
| Token / JWT / Bearer | JSON Web Token | Chuỗi chứng nhận đã đăng nhập, gửi kèm mỗi lần gọi API thay cho mật khẩu |
| Giới hạn số lần gọi | Rate limit | Số lần một bên được gọi API trong một khoảng thời gian, để chống quá tải |
| Thay đổi phá vỡ tương thích | Breaking change | Thay đổi làm các bên đang gọi API bị lỗi nếu không sửa theo |
| Ngừng hỗ trợ | Deprecation | Báo trước một phiên bản / endpoint sẽ bị bỏ, để bên dùng kịp chuyển |
| Mã liên kết | Correlation / Trace ID | Mã gắn với một yêu cầu, xuất hiện trong mọi log liên quan, giúp dò lỗi xuyên các hệ thống |
| ISO 8601 | — | Chuẩn quốc tế viết ngày giờ, ví dụ `2026-12-01T09:30:00+07:00` |
| kebab-case / CHU_HOA_GACH_DUOI | kebab-case / UPPER_SNAKE_CASE | Cách viết tên: chữ thường nối gạch ngang (`invoice-lines`) / chữ hoa nối gạch dưới (`INVOICE_NOT_FOUND`) |
| openapi.yaml | — | File mô tả đầy đủ API theo chuẩn OpenAPI; từ file này có thể sinh tài liệu và code |
| Wireframe | — | Bản phác khung màn hình: vị trí trường, nút, nhãn; chưa có màu sắc, hình ảnh |
| Mockup | — | Bản thiết kế màn hình có màu sắc, phông chữ, gần giống thật nhưng chưa bấm được |
| Prototype | — | Bản mẫu bấm thử được, để người dùng trải nghiệm luồng trước khi lập trình |
| Low-fi / High-fi | Low-fidelity / High-fidelity | Bản phác đơn giản / bản thiết kế chi tiết, sát với sản phẩm thật |
| Luồng điều hướng | Navigation flow | Sơ đồ đi từ màn hình này sang màn hình khác bằng hành động gì |
| Màn hình mồ côi | Orphan screen | Màn hình không có đường nào đi tới, dấu hiệu bản vẽ bị sót |
| 4+1 view | — | Cách mô tả kiến trúc từ 5 góc nhìn: logic, tiến trình, phát triển, triển khai, kịch bản |
| SLA | Service Level Agreement | Cam kết chất lượng dịch vụ, ví dụ "hệ thống chạy 99,9% thời gian" |
| RTO / RPO | Recovery Time Objective / Recovery Point Objective | Sau sự cố: tối đa bao lâu phải chạy lại / tối đa mất bao nhiêu dữ liệu |
| RBAC / ABAC | Role-Based / Attribute-Based Access Control | Phân quyền theo vai trò / theo thuộc tính (phòng ban, giờ làm…) |
| OAuth2 / mTLS / TLS | — | Các cách xác thực và mã hoá khi các hệ thống nói chuyện với nhau |
| CI | Continuous Integration | Máy tự động kiểm tra mỗi lần có thay đổi code |
| Migration | — | Chuyển dữ liệu từ hệ thống cũ sang hệ thống mới |
| Master data | — | Dữ liệu gốc dùng chung, ví dụ danh sách khách hàng, sản phẩm |
| Rollback | — | Quay lại phiên bản trước khi triển khai bị lỗi |
| Runbook / Cutover | — | Sổ tay các bước vận hành / thời điểm chuyển hẳn sang hệ thống mới |
| Go / No-go | — | Quyết định "triển khai" hay "chưa triển khai" |
| Hypercare | — | Giai đoạn theo dõi sát ngay sau khi đưa vào dùng thật |

---

## 8. Tiêu chuẩn được tham chiếu

| Tên | Nghĩa dễ hiểu |
|---|---|
| BABOK | Bộ kiến thức chuẩn cho nghề phân tích nghiệp vụ (BA) |
| PMBOK / PMI | Bộ kiến thức chuẩn và tổ chức quốc tế về quản lý dự án |
| IEEE 830 / ISO/IEC/IEEE 29148 | Chuẩn quốc tế về cách viết đặc tả yêu cầu phần mềm (SRS) |
| IEEE 1058 | Chuẩn về kế hoạch quản lý dự án phần mềm |
| ISO/IEC 25010 | Chuẩn về các đặc tính chất lượng phần mềm (dùng cho NFR) |
| Cockburn (Fully Dressed / Casual) | Cách viết use case đầy đủ / rút gọn |

---

## 9. Từ ngữ riêng của khung mini-power

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Lõi | Phần bắt buộc ở mọi chế độ |
| `▸ full` | Phần chỉ bắt buộc ở chế độ standard |
| mvp / standard / maintain | Chế độ tài liệu: tối thiểu / đầy đủ / bảo trì hệ thống đang chạy |
| Nợ tài liệu | Phần cố ý bỏ qua, ghi lại để biết sau này còn thiếu gì |
| Draft / Review / Baseline | Bản nháp / chờ duyệt / đã chốt (phiên bản 1.0) |
| Cổng | Điểm dừng bắt buộc phải có người duyệt mới làm tiếp (Tiền đề, Prototype, QC) |
| Truy vết | Nối các mục với nhau để biết yêu cầu nào sinh ra tiêu chí nào và được kiểm thử bằng ca nào |
| `ok` / `↩ trả lại` | Người dùng đã duyệt / Claude trả lại vì bị ảnh hưởng bởi việc chưa xong |
| Chờ | Việc đã có nhưng chưa đến lúc làm |
| Bị chặn | Việc chưa làm được vì việc cần trước chưa xong hoặc chưa được duyệt |
| Haiku / Sonnet / Opus | Ba mô hình AI: nhanh, rẻ (đọc, việc đơn giản) / lập trình / phân tích sâu |
| Subagent | Một trợ lý Claude phụ được giao làm một việc riêng, chạy song song với phiên chính |
| Đợt việc | Nhóm việc làm được cùng lúc do `ke-hoach.js` chia; xong đợt phải được `ok` mới sang đợt sau |
| Bằng chứng | File chứng minh một bước đã làm thật và ra kết quả gì (kết quả lệnh, báo cáo test, ảnh chụp), đặt ở `bang-chung/ID-việc/` |
| Bố cục phẳng / theo tính năng | Cách xếp thư mục tài liệu: mọi DOC ở một chỗ / mỗi tính năng một thư mục chứa DOC-04, 05, 06, 07 riêng |

---

## 10. Lập trình & sửa lỗi

| Thuật ngữ | Tiếng Anh | Nghĩa dễ hiểu |
|---|---|---|
| Test tự động | Automated test | Đoạn code tự chạy để kiểm phần mềm đúng hay sai, không cần người bấm tay |
| Test đỏ / test xanh | Red / Green test | Test đang hỏng (chưa đạt) / test đã đạt |
| Viết test trước | Test-first, TDD | Viết test theo AC trước, thấy test hỏng, rồi mới viết code cho test đạt |
| Lint | — | Công cụ tự đọc code để bắt lỗi cách viết và lỗi dễ thấy, không cần chạy chương trình |
| Build | — | Bước dịch / đóng gói code thành chương trình chạy được; build hỏng nghĩa là code chưa chạy được |
| Diff | — | Bản liệt kê những gì đã thay đổi: file nào, bao nhiêu dòng thêm / bớt (ví dụ `git diff --stat`) |
| Log | — | Nhật ký chương trình tự ghi khi chạy, dùng để tìm lỗi |
| Tái hiện lỗi | Reproduce | Làm lại đúng các bước để lỗi xảy ra lần nữa, chứng tỏ lỗi có thật |
| Nguyên nhân gốc | Root cause | Lý do thật sự gây lỗi, không phải biểu hiện bên ngoài |
| Mức độ nghiêm trọng | Severity | Lỗi nặng tới đâu (Nghiêm trọng / Cao / Trung bình / Thấp), quyết định có phải dừng hỏi người dùng không |
| Cách đi vòng | Workaround | Cách người dùng vẫn làm được việc dù lỗi chưa sửa |
| Phụ thuộc / Thư viện | Dependency / Library | Code của bên khác mà dự án dùng lại; thêm mới phải hỏi người dùng |
| Commit / Push | — | Lưu một mốc thay đổi vào git / đẩy mốc đó lên kho chung |
| VietQR | — | Chuẩn mã QR chuyển khoản chung của các ngân hàng Việt Nam; mã có thể ghi sẵn số tiền và nội dung |
| PIN | Personal Identification Number | Mã số ngắn để nhân viên xác nhận mình là ai trên máy chung. Dự án quán HIÊN không dùng PIN: đăng nhập bằng tài khoản và mật khẩu (CR-011) |
| Đơn vị gốc | Base unit | Đơn vị nhỏ nhất dùng để cân, đo, đếm một nguyên liệu trong kho (ví dụ g, ml, cái) |
| Hệ số quy đổi | Conversion factor | Số dùng để đổi từ đơn vị mua về sang đơn vị gốc (ví dụ 1 kg = 1.000 g) |
| Lô | Batch | Một đợt nhập hàng hoặc một mẻ làm sẵn, có số lượng và ngày riêng |
| Tồn tính / Tồn đếm | Calculated stock / Counted stock | Tồn tính là số phần mềm tính ra từ các dòng nhập, xuất; tồn đếm là số thực tế người ta đếm được trên kệ |
| Mức cho phép | Tolerance | Mức chênh lệch giữa tồn đếm và tồn tính được coi là chấp nhận được; vượt mức thì phải ghi lý do (DOC-04 KHO-BR-002) |
| Ly 0đ | — | Ly làm miễn phí (ví dụ khách làm đổ, làm lại): vẫn trừ kho theo công thức, nhưng không tính tiền và không cộng điểm |
| Lỗi tạm thời | — | Trạng thái ghi nhận một ly hoặc đơn bị sai sót trong ca (ví dụ quên ghi đơn); phải được đóng bằng cách xử lý trước khi chốt ca |
| Trả sau | Pay later | Khách gọi món rồi thanh toán sau; đơn ghi là chưa trả cho đến khi thu tiền |
| Người chịu trách nhiệm | Responsible person | Người đứng tên chịu một thao tác (ví dụ người đếm kho, người ghi lỗi); không nhất thiết là người có quyền quản trị |
| QR | Quick Response code | Mã vạch hình vuông, quét bằng điện thoại để mở trang hoặc chuyển khoản |
| px | Pixel | Điểm ảnh, đơn vị đo bề rộng màn hình (ví dụ điện thoại khoảng 360 px, máy tính khoảng 1920 px) |
| MB | Megabyte | Đơn vị đo dung lượng file; 1 MB khoảng 1 triệu byte (một ảnh điện thoại thường 2–5 MB) |
| Sao lưu / Khôi phục | Backup / Restore | Chép dữ liệu ra nơi khác để giữ / lấy bản chép đó đưa lại vào máy khi máy hỏng hoặc mất dữ liệu |
| Đồng bộ dữ liệu | Data sync | Gửi các bản ghi làm lúc mất mạng lên nơi lưu chung khi có mạng lại, không mất và không nhân đôi |
| Topping | — | Phần thêm vào ly (trân châu, thạch…); theo DOC-05 câu 24 chỉ nguyên liệu topping mới được thay khi thiếu |
| Nhóm tuỳ chọn gia giảm | Modifier group | Các lựa chọn cho một món (ít đá, thêm sữa…), mỗi lựa chọn có thể đổi lượng nguyên liệu và cộng thêm tiền |
| Công thức thực | Actual recipe | Công thức của đúng ly đã bán: phiên bản lúc bán cộng gia giảm, thay, bỏ nguyên liệu |
