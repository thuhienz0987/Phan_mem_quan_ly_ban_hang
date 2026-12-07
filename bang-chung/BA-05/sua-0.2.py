# Sửa sinh-doc19.py lên bản 0.2: hộp nổi thu tiền, co giãn mọi cỡ màn hình. Chạy một lần.
import shutil
shutil.copy('tai-lieu/DOC-19-prototype.md', 'bang-chung/BA-05/DOC-19-0.1.md')
shutil.copy('tai-lieu/prototype/index.html', 'bang-chung/BA-05/prototype-0.1.html')
p = 'bang-chung/BA-05/sinh-doc19.py'
s = open(p, encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)

rep("@media(max-width:720px){body{display:block}nav{width:auto;display:flex;overflow-x:auto}nav a{white-space:nowrap}nav .g{display:none}}",
    """main>section{max-width:1280px;margin:0 auto}input,select,textarea{min-width:0}.row>*{min-width:min(100%,160px)}fieldset{min-width:0}h2 small{white-space:nowrap}td input,td select{min-width:70px}
#menu,#back{display:none}
main>section#DON-SCR-002.on{position:fixed;z-index:3;left:50%;top:50%;transform:translate(-50%,-50%);width:min(480px,calc(100vw - 16px));max-height:calc(100dvh - 16px);overflow:auto;margin:0}
body.modal{overflow:hidden}body.modal #back{display:block;position:fixed;inset:0;z-index:2;background:rgba(0,0,0,.5)}
@media(max-width:820px){body{display:block}main{padding:8px}section{padding:12px}nav{width:auto;position:sticky;top:0;z-index:1}#menu{display:block;width:100%;margin:0}nav .list{display:none;max-height:70dvh;overflow:auto}nav.open .list{display:block}}
@media(max-width:600px){.scroll table,.scroll tbody,.scroll tr,.scroll td{display:block}.scroll tr:first-child{display:none}.scroll tr{border:1px solid #888;margin-bottom:8px}.scroll td{border:0;border-bottom:1px solid #ddd;display:flex;gap:8px;justify-content:space-between;align-items:center;flex-wrap:wrap}.scroll td[data-l]:before{content:attr(data-l);color:#666;font-size:13px}.split>div{min-width:100%}}""")
rep("const f=v=>", """const $$=s=>document.querySelectorAll(s);$$('table').forEach(t=>{const h=[...t.rows[0].cells].map(c=>c.textContent);[...t.rows].slice(1).forEach(r=>[...r.cells].forEach((c,i)=>{if(h[i])c.dataset.l=h[i]}))});
addEventListener('keydown',e=>{if(e.key==='Escape'&&location.hash==='#DON-SCR-002')go('DON-SCR-001')});
const f=v=>""")
rep("s.classList.toggle('on',s.id===id)", "s.classList.toggle('on',s.id===id||(id==='DON-SCR-002'&&s.id==='DON-SCR-001'))")
rep(";scrollTo(0,0)}", ";document.body.classList.toggle('modal',id==='DON-SCR-002');document.querySelector('nav').classList.remove('open');if(id!=='DON-SCR-002')scrollTo(0,0)}")
rep("<nav>{nav}</nav><main>{secs}</main>", '''<nav><button id="menu" onclick="this.parentNode.classList.toggle('open')">☰ Menu</button><div class="list">{nav}</div></nav><main>{secs}</main><div id="back" onclick="go('DON-SCR-001')"></div>''')

rep("'0.1', '2026-12-04', 'Draft', 'BA-05'", "'0.2', '2026-12-04', 'Draft', 'BA-05'")
rep("'Menu cố định bên trái; màn ngang, nút cao để dùng chuột hoặc chạm'", "'Dùng được trên mọi cỡ màn hình; màn rộng có menu bên trái, màn hẹp có nút Menu; thu tiền là hộp nổi'")
rep("dữ liệu giả.\\n", "dữ liệu giả.\\n- Yêu cầu của chủ quán (chat 2026-12-04, CR-009): giao diện co giãn theo mọi cỡ màn hình, thử từ rộng 320 px đến 1920 px. Rộng hơn 820 px: menu bên trái; từ 820 px trở xuống (gồm mốc): nút Menu; từ 600 px trở xuống (gồm mốc): bảng xếp thành thẻ.\\n- DON-SCR-002 là hộp nổi trên DON-SCR-001; đóng bằng Quay lại, phím Esc hoặc bấm ra ngoài.\\n")
rep("'Thu tiền', 'Thu tiền mặt", "'Thu tiền (hộp nổi)', 'Thu tiền mặt")
rep("'Máy quầy là laptop, máy cảm ứng hay máy tính bảng? Đề xuất: thiết kế cho màn ngang từ 1024 px, nút cao 44 px', 'Mọi SCR', 'Không', 'Chủ quán', 'DEV-01', '', ''",
    "'Máy quầy là laptop, máy cảm ứng hay máy tính bảng?', 'Mọi SCR', 'Không', 'Chủ quán', 'DEV-01', 'Loại máy chưa chọn; giao diện phải co giãn mọi cỡ (chat 2026-12-04)', ''")
rep("'Chủ quán', 'Trước khi chốt', '', ''],\n    [3,", "'Chủ quán', 'Trước khi chốt', 'Hộp nổi (chat 2026-12-04)', 'ok'],\n    [3,")
open(p, 'w', encoding='utf-8').write(s)
print('xong')
