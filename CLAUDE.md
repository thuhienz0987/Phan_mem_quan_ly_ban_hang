# Dự án phần mềm quản lý bán hàng — quán HIÊN (Mang Yang)

Theo khung `D:/project_code/bo_su_dung` (đọc CLAUDE.md ở đó khi cần chi tiết: bảng việc, bộ nhớ, bàn giao, quy trình).

Chế độ tài liệu: mvp
Bố cục tài liệu: phẳng
Phân công mô hình: có (Haiku việc nhỏ, Sonnet làm, Opus phân tích sâu)

## Đọc đầu phiên
`dang-lam.md`, `ghi-chu/chung/tom-tat.md`, `ghi-chu/chung/muc-luc.md`, tóm tắt nhánh đang làm.

## Liên quan dự án quán
Kế hoạch quán nằm ở thư mục cha `D:/dự án/MangYang` (plan-v5.xlsx: sheet 06 Menu, 07 Công nghệ). Chỉ đọc, không sửa từ dự án này.

## Duyệt theo từng mục trong tài liệu
- Mọi bảng có ID (BO, BRD, BR, UC, FR, AC, TC, CR…) và bảng câu hỏi mở có **cột cuối `Duyệt`**.
- `ok` = người dùng đã chấp thuận mục đó: không hỏi lại, không trình lại, không làm lại.
- Trống = mục mới hoặc đang chờ duyệt lần đầu. Người dùng ghi `ok` vào ô đó là chấp nhận (với CR: coi là `Approved`).
- Claude chỉ ghi `ok` khi người dùng nói rõ trong chat.
- **Đã `ok` thì không bao giờ để trống lại**: giữ `ok` qua mọi phiên bản sau.
- Chỉ khi yêu cầu sau **ảnh hưởng tới mục đó** (xác định bằng `node thong-ke/truy-vet.js anh-huong <ID>`) mới đổi thành `hỏi lại` kèm lý do, và hỏi người dùng có duyệt `ok` lại không; sau baseline vẫn phải đi qua CR.
- **`ok` ở mục lớn** (ý chính, mục / bảng được đánh `ok` toàn bộ) là chấp nhận mọi mục con bên trong, không cần `ok` từng dòng; mục con bị ảnh hưởng thì riêng nó `hỏi lại`.
- Khi trình duyệt chỉ liệt kê mục trống (không thuộc mục lớn đã `ok`) và `hỏi lại`. Câu hỏi đã có trả lời thì không hỏi lại.

## Nhánh
BA (nghiệp vụ) · DEV · TEST · PM
