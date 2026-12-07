# Bản 0.8 giao diện: icon đi kèm, nút gọn, bố cục sạch (chat 2026-12-07). Được v07.py exec ở cuối.
CSS += '''
:root{--g:#14532d;--g2:#e8f1ea;--line:#d5d9d0;--mut:#6b7168}
body{background:#eef0eb;color:#1c1f1a;font-size:14.5px}
nav{width:204px;background:#17301f;padding:8px 6px}
nav a{display:flex;align-items:center;gap:10px;border-radius:8px;color:#dfe9e0;padding:8px 10px;margin:1px 0}
nav a:hover{background:#24462e}nav a.on{background:#fff;color:var(--g);font-weight:600}
nav .g{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:#8fb09a;padding:12px 10px 4px}
section{border-radius:12px;border:1px solid var(--line);box-shadow:0 1px 3px rgba(0,0,0,.06);padding:14px}
h2{font-size:18px;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
h2 small{background:#eef0eb;border-radius:20px;padding:1px 9px;font-weight:400}
.who{margin:2px 0 8px}
button{border-radius:8px;border:1px solid var(--line);background:#fff;display:inline-flex;align-items:center;justify-content:center;gap:6px;padding:6px 12px;box-shadow:0 1px 0 rgba(0,0,0,.04)}
button:hover:not(:disabled){background:var(--g2);border-color:#9bb8a2}
button.p{background:var(--g);border-color:var(--g);color:#fff;font-weight:600}button.p:hover:not(:disabled){background:#0f3d21}
button.d{color:#a31621;border-color:#e7bfc2}button.d:hover:not(:disabled){background:#fdecee;border-color:#d99aa0}
.ic{width:17px;height:17px;flex:none;stroke:currentColor;fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
nav a .ic{width:18px;height:18px;opacity:.9}
.eye button{padding:6px 10px;color:var(--mut)}
.bar{gap:6px}.bar>.sp~button{font-size:13px}
.box span{border-radius:8px;border-color:var(--line);background:#fff}
.box input:checked+span{box-shadow:none;background:var(--g);border-color:var(--g)}
button.item{display:block;border-radius:12px;padding:6px;background:#fff}
button.item:hover:not(:disabled){border-color:var(--g)}
.item img,.item i{border-radius:8px}
input,select,textarea{border-radius:8px;border:1px solid #b9beb4}
input:focus,textarea:focus{outline:2px solid #86b494;outline-offset:0}
fieldset legend{color:var(--mut);font-size:12px;text-transform:uppercase;letter-spacing:.04em;margin-bottom:2px}
th{background:#f3f5f1;font-weight:600}td,th{border-color:#e1e4dc}
.bill{border-radius:12px;background:#fafbf9;border-color:var(--line)}
.cfg{border-radius:10px;background:#fafbf9}
.total{color:var(--g)}
.msg{display:flex;align-items:center;gap:6px}
main>section.pop.on{border-radius:14px;box-shadow:0 14px 44px rgba(0,0,0,.35)}
body.modal #back{background:rgba(15,30,20,.55)}
@media(max-width:820px){nav{width:auto}nav a{padding:10px}}
'''
ICONS = {
 'cart': '<circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M2 3h3l2.7 12.4a1 1 0 0 0 1 .8h8.6a1 1 0 0 0 1-.8L20 8H6"/>',
 'cup': '<path d="M5 8h12v6a5 5 0 0 1-5 5h-2a5 5 0 0 1-5-5z"/><path d="M17 9h2a2 2 0 0 1 0 5h-2M8 3v2M12 3v2"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'ban': '<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>',
 'key': '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M16 7l3 3"/>',
 'wallet': '<path d="M3 7a2 2 0 0 1 2-2h13v4"/><path d="M3 7v11a2 2 0 0 0 2 2h16V9H5a2 2 0 0 1-2-2z"/><circle cx="16.5" cy="14.5" r="1"/>',
 'lock': '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 'box': '<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>',
 'trash': '<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>',
 'clip': '<rect x="6" y="4" width="12" height="17" rx="2"/><path d="M9 4h6v3H9zM9 12h6M9 16h4"/>',
 'sliders': '<path d="M4 6h8M18 6h2M4 12h2M12 12h8M4 18h10M20 18h0"/><circle cx="15" cy="6" r="2"/><circle cx="9" cy="12" r="2"/><circle cx="17" cy="18" r="2"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 'list': '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
 'printer': '<path d="M6 9V3h12v6M6 18H4v-7a2 2 0 0 1 2-2h16a0 0 0 0 1 0 0v9h-2"/><rect x="6" y="14" width="12" height="7"/>',
 'chart': '<path d="M4 20V4M4 20h16M8 16v-5M13 16V8M18 16v-3"/>',
 'plus': '<path d="M12 5v14M5 12h14"/>',
 'x': '<path d="M6 6l12 12M18 6L6 18"/>',
 'edit': '<path d="M4 20h4L19 9l-4-4L4 16z"/>',
 'save': '<path d="M5 3h12l4 4v14H5z"/><path d="M8 3v6h8M8 21v-7h8v7"/>',
 'check': '<path d="M4 12l5 5L20 6"/>',
 'undo': '<path d="M9 14L4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-2"/>',
 'search': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 'bank': '<path d="M3 10l9-6 9 6M5 10v8M9 10v8M15 10v8M19 10v8M3 20h18"/>',
 'eye': '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'menu': '<path d="M4 6h16M4 12h16M4 18h16"/>',
 'grid': '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
 'warn': '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18h.01"/>',
}
import json
MAP = [('^Tổng quan', 'grid'), ('^Bán hàng', 'cart'), ('^(Hàng chờ pha|Chờ pha)', 'clock'), ('^(Báo hết|Mở bán lại)', 'ban'), ('^(Mở ca|Đổi mật khẩu|Mở khoá)', 'key'), ('^(Ghi khoản chi|Ghi chi|Thu tiền)', 'wallet'),
       ('^(Chốt ca|Khoá)', 'lock'), ('^(Nhập hàng)', 'box'), ('^Hao hụt', 'trash'), ('^(Đối soát|Báo cuối ngày|Xác nhận đối soát|Gửi báo cáo)', 'clip'), ('^(Món và giá|Công thức)', 'cup'),
       ('^Mức cho phép', 'sliders'), ('^(Tài khoản nhận)', 'bank'), ('^(Tài khoản|Phân quyền|Quyền)', 'user'), ('^(Lịch sử|Danh sách lý do)', 'list'), ('^(Mẫu phiếu|In )', 'printer'),
       ('^Báo cáo ngày', 'chart'), ('^(Huỷ|Xoá|Bỏ(?! qua| thay))', 'x'), ('^(Đóng|Thôi|Quay lại|Bỏ qua|Bỏ thay)', 'x'), ('^(Làm lại)', 'undo'), ('^(Thêm|Tạo tài khoản)', 'plus'),
       ('^Sửa', 'edit'), ('^Tìm', 'search'), ('^(Lưu|Cập nhật)', 'save'), ('^(Xong|Xác nhận|Báo ngay|Mở ca|Ghi công thức|Gửi)', 'check'), ('^(Menu)', 'menu'), ('^Ghi', 'check')]
JS += '''
const IC=%s,MAP=%s.map(m=>[new RegExp(m[0]),m[1]]);
const svg=n=>`<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">${IC[n]}</svg>`;
function decorate(){$$('nav a,#menu,main button:not(.item)').forEach(el=>{if(el.dataset.ic||el.closest('.eye'))return;el.dataset.ic=1;const t=el.textContent.replace(/^[☰✕ ]+/,'').trim(),m=MAP.find(x=>x[0].test(t));if(m)el.insertAdjacentHTML('afterbegin',svg(m[1]));if(/^(Huỷ|Xoá|Khoá|Bỏ(?! qua| thay))/.test(t))el.classList.add('d')});
$$('.eye button').forEach(b=>{if(!b.dataset.s){b.dataset.s=1;b.innerHTML=svg('eye')}});$$('#menu').forEach(b=>{if(!b.dataset.m){b.dataset.m=1;b.innerHTML=svg('menu')+' Menu'}})}
let dec=0;new MutationObserver(()=>{clearTimeout(dec);dec=setTimeout(decorate,30)}).observe(document.body,{childList:true,subtree:true});decorate();
''' % (json.dumps(ICONS, ensure_ascii=False), json.dumps(MAP, ensure_ascii=False))

exec(open('bang-chung/BA-05/v09.py', encoding='utf-8').read())
