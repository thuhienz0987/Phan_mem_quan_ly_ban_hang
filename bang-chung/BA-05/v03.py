# Bản 0.3: được sinh-doc19.py exec sau khi khai báo 18 màn. Ghi đè màn bán hàng, pha, món; thêm DON-SCR-004; dựng HTML.
POP = {'DON-SCR-002': 'DON-SCR-001', 'DON-SCR-003': 'DON-SCR-001', 'DON-SCR-004': 'DON-SCR-001', 'TT-SCR-001': 'DON-SCR-001',
       'TT-SCR-002': 'DON-SCR-001', 'MENU-SCR-003': 'DON-SCR-001', 'KHO-SCR-002': 'DON-SCR-001', 'KHO-SCR-005': 'DON-SCR-001',
       'MENU-SCR-002': 'MENU-SCR-001', 'CA-SCR-003': 'CA-SCR-002'}
WIDE = ['DON-SCR-003', 'MENU-SCR-002']
def get(i): return next(s for s in S if s['i'] == i)

def box(name, items, multi=False, on=(0,)):
    t = 'checkbox' if multi else 'radio'
    return '<span class="boxes">' + ''.join(
        f'<label class="box"><input type="{t}" name="{name}" value="{x}"{" checked" if k in on else ""}><span>{x}</span></label>' for k, x in enumerate(items)) + '</span>'
def grp(title, inner): return f'<fieldset><legend>{title}</legend>{inner}</fieldset>'

# ---- Bán hàng
s = get('DON-SCR-001')
s['body'] = ('<div class="bar">' + box('hinhthuc', ['Tại quán', 'Mang đi']) + '<span class="sp"></span>'
  + ''.join(f'<button onclick="go(\'{i}\')">{t}</button>' for i, t in [('DON-SCR-003', 'Chờ pha (2)'), ('MENU-SCR-003', 'Báo hết'), ('TT-SCR-001', 'Ghi chi'), ('KHO-SCR-002', 'Hao hụt'), ('KHO-SCR-005', 'Báo cuối ngày'), ('TT-SCR-002', 'Chốt ca')])
  + '</div><div id="ban">' + grp('Bàn', box('ban', list(range(1, 13)))) + '</div>'
  + '<div class="split"><div><div class="grid" id="menugrid"></div></div><div class="bill"><b>Đơn đang ghi</b> <small>(bấm dòng để sửa)</small><ul id="lines"></ul>'
  + '<div class="total">Phải trả <span class="sum">0đ</span></div><button class="p" onclick="pay()">Thu tiền</button><button onclick="say(this,\'Chọn lý do huỷ (bắt buộc).\',\'warn\')">Huỷ đơn</button></div></div>')
s['a'] = [('Bấm món / bấm dòng đơn', NV, 'Mở hộp chọn cho riêng món đó', 'DON-SCR-004'), ('Thu tiền', NV, 'Mở hộp thu tiền', 'DON-SCR-002'),
          ('Chờ pha', NV, 'Mở hộp hàng chờ', 'DON-SCR-003'), ('Báo hết', 'Người có quyền', 'Mở hộp', 'MENU-SCR-003'), ('Ghi chi', NV, 'Mở hộp', 'TT-SCR-001'),
          ('Hao hụt', NV, 'Mở hộp', 'KHO-SCR-002'), ('Báo cuối ngày', NV, 'Mở hộp', 'KHO-SCR-005'), ('Chốt ca', NV, 'Mở hộp', 'TT-SCR-002'), ('Huỷ đơn', NV, 'Chọn lý do, ghi Đã huỷ', 'DON-SCR-001')]

scr('DON-SCR-004', 'Chọn cho món', 'Chọn đường, đá, topping, ghi chú riêng cho từng món', NV, 'DON-UC-001',
 [('Đường, đá và nhóm khác', 'Ô chọn một, ô đã chọn tô nổi', 'Theo cấu hình món', 'Chỉ hiện nhóm quản trị đã bật cho món', 'MENU-BR-006'),
  ('Topping', 'Ô chọn nhiều', 'Không', 'Cộng giá và lượng nguyên liệu', 'MENU-BR-006'),
  ('Số lượng', 'Nút − / +', 'Có', 'Từ 1', 'MENU-BR-006'),
  ('Ghi chú món', 'Chữ', 'Không', '', 'MENU-BR-006'),
  ('Tặng', 'Ô loại tặng', 'Không', 'Giá 0đ, bắt buộc loại tặng', 'DON-BR-006')],
 [('Thêm vào đơn / Cập nhật', NV, 'Ghi dòng món với lựa chọn riêng', 'DON-SCR-001'), ('Xoá dòng', NV, 'Bỏ dòng đang sửa', 'DON-SCR-001')],
 [('Đã thêm', 'Đã thêm vào đơn.', 'thành công', 'MENU-BR-006')],
 '<div id="opt"></div><div class="bar"><b>Số lượng</b><button onclick="qty(-1)">−</button><b id="qty">1</b><button onclick="qty(1)">+</button></div>'
 + grp('Tặng', box('tang', ['Không tặng', 'Khách quen', 'Đền bù', 'Mời'])) + '<label>Ghi chú món<input id="note"></label>'
 + '<button class="p" id="addbtn" onclick="saveLine()"></button><button id="delbtn" onclick="delLine()">Xoá dòng</button><button onclick="go(\'DON-SCR-001\')">Đóng</button>')

get('DON-SCR-002')['body'] = ('<div class="total">Phải trả <span class="sum">0đ</span></div>' + grp('Cách trả', box('cachtra', ['Tiền mặt', 'Chuyển khoản (VietQR)', 'Kết hợp', 'Trả sau']))
  + '<label>Tiền khách đưa (đ)<input id="cash" inputmode="numeric" oninput="change()"></label><p id="chg">Tiền thối: —</p><button class="p" onclick="go(\'DON-SCR-003\')">Xác nhận đã thu</button><button onclick="go(\'DON-SCR-001\')">Quay lại</button>')

# ---- Chờ pha: trái danh sách, phải công thức
s = get('DON-SCR-003')
s['body'] = ('<div class="two"><div id="queue"></div><div id="recipe" class="bill"></div></div>'
  + '<button class="p" onclick="say(this,\'Đã xong.\',\'ok\')">Xong</button><button onclick="say(this,\'Chọn lý do làm lại.\',\'warn\')">Làm lại</button>'
  + '<button onclick="say(this,\'Chọn lý do huỷ (bắt buộc).\',\'warn\')">Huỷ món</button><button onclick="say(this,\'Chọn trường hợp lỗi.\',\'warn\')">Ghi lỗi tạm thời</button><button onclick="go(\'DON-SCR-001\')">Đóng</button>')
s['f'].insert(1, ('Cách pha', 'Khung phải, hiện cùng lúc với danh sách bên trái', '—', 'Công thức thực gồm tuỳ chọn của dòng món', 'MENU-BR-002, MENU-BR-006'))

# ---- Món và giá + ảnh
s = get('MENU-SCR-001')
s['body'] = (tbl(['Món', 'Tại quán', 'Mang đi', 'Trạng thái'], ['Cà phê sữa', '25.000đ', '22.000đ', 'Đang bán'], ['Trà đào', '30.000đ', '28.000đ', 'Đang bán'])
  + row(inp('Tên món', 'Cà phê sữa'), inp('Giá tại quán', '25000'), inp('Giá mang đi', '22000')) + grp('Nhóm', box('nhom', ['Cà phê', 'Trà', 'Nước ép']))
  + '<label>Ảnh món (lưu dưới 1 MB)<input type="file" accept="image/*" onchange="pick(this)"></label><img id="prev" alt="Ảnh xem trước" hidden><p id="imginfo"></p>'
  + btn('Lưu món', msg='Đã lưu.') + btn('Công thức và tuỳ chọn', 'MENU-SCR-002', p=False) + sub('Tạm ngừng', 'Món đã tạm ngừng.'))
s['f'].append(('Ảnh món', 'Tải file ảnh', 'Không', 'Lưu dưới 1 MB; ảnh lớn hơn được thu nhỏ trước khi lưu (đề xuất, câu 6)', 'MENU-BR-008'))
s['m'].append(('File không phải ảnh', 'Không đọc được ảnh.', 'lỗi', 'MENU-BR-008'))

# ---- Công thức và cấu hình tuỳ chọn
s = get('MENU-SCR-002')
s['body'] = ('<div class="two"><div><b>Công thức</b>' + box('ht2', ['Tại quán', 'Mang đi'])
  + tbl(['Nguyên liệu', 'Lượng', 'Đơn vị'], ['Cà phê bột', '<input value="20">', 'g'], ['Sữa đặc', '<input value="30">', 'ml'], ['Đá', '<input value="120">', 'g'])
  + '<label>Các bước<textarea rows="4">1. Ủ phin 5 phút.\n2. Thêm sữa.\n3. Thêm đá.</textarea></label></div>'
  + '<div><b>Tuỳ chọn khi bán món này</b>' + grp('Món áp dụng', '<span class="boxes" id="cfgmon"></span>') + '<div id="cfg"></div>'
  + '<div class="bar"><input id="newg" placeholder="Tên nhóm mới"><button onclick="addGroup()">Thêm nhóm</button></div></div></div>'
  + btn('Lưu phiên bản mới', 'MENU-SCR-001') + btn('Đóng', 'MENU-SCR-001', p=False))
s['f'][2] = ('Tuỳ chọn gia giảm', 'Quản trị bật / tắt từng nhóm theo món, thêm nhóm và lựa chọn', 'Không', 'Chọn một / chọn nhiều; đổi lượng + giá cộng thêm', 'MENU-BR-006')

# Đổi mọi hộp nổi còn lại có nút Đóng
for i in ['TT-SCR-001', 'TT-SCR-002', 'MENU-SCR-003', 'KHO-SCR-002', 'KHO-SCR-005', 'CA-SCR-003']:
    get(i)['body'] += f'<button onclick="go(\'{POP[i]}\')">Đóng</button>'
for s in S:
    if s['i'] in POP:
        s['md'] += f' (hộp nổi trên {POP[s["i"]]})'
S.sort(key=lambda x: (x['i'] != 'CA-SCR-001', x['i'].split('-')[0] != 'DON', x['i']))

# ---------- HTML
CSS = '''*{box-sizing:border-box}body{margin:0;font:14px/1.35 system-ui,sans-serif;color:#111;background:#f4f4f4;display:flex;min-height:100vh}
nav{width:160px;flex:none;background:#222;padding:4px}nav a,nav .g{display:block;color:#eee;padding:6px 8px;text-decoration:none}nav .g{color:#999;font-size:12px;padding-bottom:0}nav a.on{background:#fff;color:#111}
main{flex:1;padding:8px;min-width:0}section{display:none;background:#fff;border:1px solid #bbb;padding:10px;max-width:1500px;margin:0 auto}section.on{display:block}h2{margin:0;font-size:17px}h2 small,.who{color:#666;font-size:11px}.who{margin:0 0 4px}
label{display:block;margin:4px 0;flex:1}input,select,textarea{display:block;width:100%;min-width:0;min-height:34px;font:inherit;padding:4px 6px;border:1px solid #888}
button{min-height:36px;padding:4px 10px;margin:4px 4px 0 0;font:inherit;border:1px solid #333;background:#fff;color:#111;cursor:pointer}button.p{background:#14532d;border-color:#14532d;color:#fff}
.boxes{display:inline-flex;flex-wrap:wrap;gap:4px;vertical-align:middle}.box{margin:0;flex:none;position:relative}.box input{position:absolute;opacity:0;width:1px;min-height:1px}.box span{display:block;min-width:36px;min-height:36px;padding:8px 10px;border:1px solid #888;text-align:center;cursor:pointer}
.box input:checked+span{background:#14532d;border:1px solid #14532d;color:#fff;font-weight:600;box-shadow:inset 0 0 0 2px #fff}.box input:focus-visible+span{outline:3px solid #d97706}
fieldset{border:0;padding:0;margin:4px 0;min-width:0}legend{padding:0;font-weight:600}.row,.bar{display:flex;gap:6px;flex-wrap:wrap;align-items:center}.row>*{min-width:min(100%,140px)}.sp{flex:1}.bar input{width:auto;flex:1}
table{border-collapse:collapse;width:100%;margin:4px 0}td,th{border:1px solid #ccc;padding:3px 6px;text-align:left}td input{min-width:60px}.scroll{overflow-x:auto}
.split{display:flex;gap:8px;flex-wrap:wrap}.split>div{min-width:240px;flex:1}.split>div:first-child{flex:2}.two{display:grid;grid-template-columns:1fr 1fr;gap:8px}.two>*{min-width:0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(100px,1fr));gap:4px}.item{margin:0;padding:4px}.item img,.item i{display:block;width:100%;height:54px;object-fit:cover;background:#e5e5e5;font-style:normal;font-size:22px;line-height:54px}.item small{display:block}.off{color:#999;border-style:dashed}
.bill{border:1px solid #888;padding:8px}#lines{list-style:none;margin:4px 0;padding:0}#lines button,#queue button{display:block;width:100%;text-align:left;margin:0 0 3px}#queue button.on{background:#14532d;color:#fff}#lines small{display:block;color:#555}
.total{font-size:19px;font-weight:700;margin:4px 0}.msg{min-height:1.3em;margin:4px 0 0;font-weight:600}.msg.ok{color:#176b2c}.msg.warn{color:#8a5a00}.msg.err,.bad{color:#b00020}#prev{max-width:160px;max-height:120px}
.cfg{border:1px solid #ccc;padding:6px;margin-bottom:4px}
#menu,#back{display:none}
main>section.pop.on{position:fixed;z-index:3;left:50%;top:50%;transform:translate(-50%,-50%);width:min(520px,calc(100vw - 12px));max-height:calc(100dvh - 12px);overflow:auto}
main>section.pop.wide.on{width:min(940px,calc(100vw - 12px))}
body.modal{overflow:hidden}body.modal #back{display:block;position:fixed;inset:0;z-index:2;background:rgba(0,0,0,.5)}
@media(max-width:820px){body{display:block}main{padding:4px}nav{width:auto;position:sticky;top:0;z-index:1}#menu{display:block;width:100%;margin:0}nav .list{display:none;max-height:70dvh;overflow:auto}nav.open .list{display:block}}
@media(max-width:600px){.two{grid-template-columns:1fr}.split>div{min-width:100%}.scroll table,.scroll tbody,.scroll tr,.scroll td{display:block}.scroll tr:first-child{display:none}.scroll tr{border:1px solid #888;margin-bottom:6px}.scroll td{border:0;border-bottom:1px solid #ddd;display:flex;gap:6px;justify-content:space-between;align-items:center;flex-wrap:wrap}.scroll td[data-l]:before{content:attr(data-l);color:#666}}'''

JS = '''const $=s=>document.querySelector(s),$$=s=>document.querySelectorAll(s),f=v=>v.toLocaleString('vi-VN')+'đ';
const GROUPS={'Đường':{multi:false,items:[['Bình thường',0],['Ít',0],['Không',0]]},'Đá':{multi:false,items:[['Bình thường',0],['Ít',0],['Đá riêng',0],['Không',0]]},'Topping':{multi:true,items:[['Trân châu',5000],['Thạch',5000],['Kem muối',8000]]},'Cà phê':{multi:false,items:[['Thường',0],['Thêm shot',5000]]}};
const MON=[['Cà phê đen',20000,'☕',['Đường','Đá','Cà phê']],['Cà phê sữa',25000,'☕',['Đường','Đá','Cà phê']],['Bạc xỉu',28000,'🥛',['Đường','Đá']],['Trà đào',30000,'🍑',['Đường','Đá','Topping']],['Nước ép ổi',30000,'🍈',['Đường','Đá']],['Sữa chua đá',25000,'🍧',['Đá','Topping']]];
let lines=[],cur=null,edit=-1,q=1,cfgOf=0,n=0;
function box(name,v,type,on){return `<label class="box"><input type="${type}" name="${name}" value="${v}"${on?' checked':''}><span>${v}</span></label>`}
function esc(t){return t.replace(/[&<>"]/g,c=>'&#'+c.charCodeAt(0)+';')}
function menu(){$('#menugrid').innerHTML=MON.map((m,i)=>`<button class="item" onclick="openItem(${i})">${m[4]?`<img src="${m[4]}" alt="">`:`<i>${m[2]}</i>`}${m[0]}<small>${f(m[1])}</small></button>`).join('')+'<button class="item off" onclick="say(this,\\'Món đang báo hết.\\',\\'err\\')"><i>🍒</i>Trà vải<small>Hết</small></button>'}
function openItem(i,at){const l=at===undefined?null:lines[at];edit=l?at:-1;cur=l?l.mon:i;q=l?l.q:1;const m=MON[cur];
$('#opt').innerHTML=`<b>${m[0]}</b> — ${f(m[1])}`+m[3].map(g=>{const d=GROUPS[g];return `<fieldset data-g="${g}"><legend>${g}</legend><span class="boxes">`+d.items.map((it,k)=>box('o_'+g,it[0],d.multi?'checkbox':'radio',l?(l.sel[g]||[]).includes(it[0]):!d.multi&&k===0)).join('')+'</span></fieldset>'}).join('');
$('#note').value=l?l.note:'';$$('[name=tang]').forEach((e,k)=>e.checked=l?e.value===l.tang:k===0);$('#qty').textContent=q;$('#addbtn').textContent=l?'Cập nhật':'Thêm vào đơn';$('#delbtn').hidden=!l;go('DON-SCR-004')}
function qty(d){q=Math.max(1,q+d);$('#qty').textContent=q}
function saveLine(){const sel={};let extra=0;$$('#opt fieldset').forEach(fs=>{const g=fs.dataset.g;sel[g]=[...fs.querySelectorAll(':checked')].map(e=>e.value);sel[g].forEach(v=>extra+=(GROUPS[g].items.find(x=>x[0]===v)||[0,0])[1])});
const tang=$('[name=tang]:checked').value;const l={mon:cur,q,sel,note:$('#note').value,tang,gia:tang==='Không tặng'?(MON[cur][1]+extra)*q:0};if(edit<0)lines.push(l);else lines[edit]=l;draw();go('DON-SCR-001')}
function delLine(){lines.splice(edit,1);draw();go('DON-SCR-001')}
function draw(){n=lines.reduce((a,l)=>a+l.gia,0);$('#lines').innerHTML=lines.map((l,i)=>`<li><button onclick="openItem(0,${i})">${l.q} × ${MON[l.mon][0]} — ${f(l.gia)}<small>${esc([...Object.entries(l.sel).filter(e=>e[1].length).map(e=>e[0]+': '+e[1].join(', ')),l.tang==='Không tặng'?'':'Tặng: '+l.tang,l.note].filter(Boolean).join(' · '))}</small></button></li>`).join('');$$('.sum').forEach(e=>e.textContent=f(n))}
function pay(){if(!lines.length){say($('#lines'),'Đơn chưa có món.','warn');return}go('DON-SCR-002')}
const Q=[['Bàn 4 · 2 × Cà phê sữa','Đường: ít · Đá: riêng',['Cà phê bột 20 g','Sữa đặc 20 ml','Đá 120 g (để ly riêng)'],['Ủ phin 5 phút','Thêm sữa, khuấy','Đưa đá riêng']],['Mang đi · 1 × Trà đào','Đá: bình thường · Topping: thạch',['Trà ủ 150 ml','Syrup đào 20 ml','Đào 2 miếng','Thạch 30 g'],['Rót trà và syrup','Lắc với đá','Thêm đào, thạch']]];
function recipe(i){$$('#queue button').forEach((b,k)=>b.classList.toggle('on',k===i));const r=Q[i];$('#recipe').innerHTML=`<b>${r[0]}</b><p>${r[1]}</p><b>Nguyên liệu (1 ly)</b><ul>${r[2].map(x=>'<li>'+x+'</li>').join('')}</ul><b>Cách pha</b><ol>${r[3].map(x=>'<li>'+x+'</li>').join('')}</ol>`}
function cfg(){$('#cfgmon').innerHTML=MON.map((m,i)=>`<label class="box"><input type="radio" name="cm" ${i===cfgOf?'checked':''} onchange="cfgOf=${i};cfg()"><span>${m[0]}</span></label>`).join('');
const names=Object.keys(GROUPS);$('#cfg').innerHTML=names.map((g,k)=>{const d=GROUPS[g];return `<div class="cfg"><label class="box"><input type="checkbox" ${MON[cfgOf][3].includes(g)?'checked':''} onchange="toggle(${k},this.checked)"><span>${esc(g)}</span></label> <small>${d.multi?'chọn nhiều':'chọn một'}</small><div>${d.items.map((it,j)=>`<button onclick="delChoice(${k},${j})" title="Bỏ lựa chọn">${esc(it[0])}${it[1]?' +'+f(it[1]):''} ✕</button>`).join('')}</div><div class="bar"><input id="c${k}" placeholder="Lựa chọn mới"><input id="p${k}" inputmode="numeric" placeholder="Giá thêm"><button onclick="addChoice(${k})">Thêm</button></div></div>`}).join('')}
function toggle(k,on){const g=Object.keys(GROUPS)[k],a=MON[cfgOf][3];if(on)a.push(g);else a.splice(a.indexOf(g),1)}
function addChoice(k){const v=$('#c'+k).value.trim();if(!v)return;GROUPS[Object.keys(GROUPS)[k]].items.push([esc(v),+$('#p'+k).value.replace(/\\D/g,'')]);cfg()}
function delChoice(k,j){GROUPS[Object.keys(GROUPS)[k]].items.splice(j,1);cfg()}
function addGroup(){const v=$('#newg').value.trim();if(!v)return;GROUPS[esc(v)]={multi:true,items:[]};$('#newg').value='';cfg()}
async function pick(el){const file=el.files[0];if(!file)return;const info=$('#imginfo');let bmp;try{bmp=await createImageBitmap(file)}catch(e){info.textContent='Không đọc được ảnh.';return}
let side=1600,blob;const c=document.createElement('canvas');do{const s=Math.min(1,side/Math.max(bmp.width,bmp.height));c.width=Math.max(1,bmp.width*s);c.height=Math.max(1,bmp.height*s);const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.drawImage(bmp,0,0,c.width,c.height);blob=await new Promise(r=>c.toBlob(r,'image/jpeg',0.85));side*=0.75}while(blob.size>=1000000);
const url=URL.createObjectURL(blob);const img=$('#prev');img.src=url;img.hidden=false;MON[1][4]=url;menu();info.textContent=`Gốc ${(file.size/1e6).toFixed(2)} MB → lưu ${(blob.size/1e6).toFixed(2)} MB`}
$$('table').forEach(t=>{const h=[...t.rows[0].cells].map(c=>c.textContent);[...t.rows].slice(1).forEach(r=>[...r.cells].forEach((c,i)=>{if(h[i])c.dataset.l=h[i]}))});
function show(){const id=location.hash.slice(1)||'CA-SCR-001',el=document.getElementById(id);if(!el)return;const base=el.dataset.base;
$$('section').forEach(s=>s.classList.toggle('on',s.id===id||s.id===base));$$('nav a').forEach(a=>a.classList.toggle('on',a.hash==='#'+id));document.body.classList.toggle('modal',!!base);$('nav').classList.remove('open');
if(id==='DON-SCR-004'&&cur===null){openItem(1)}if(id==='MENU-SCR-002')cfg();if(!base)scrollTo(0,0)}
function go(id){if(location.hash==='#'+id)show();else location.hash=id}
function say(el,t,k){const m=el.closest('section').querySelector('.msg');m.textContent=t;m.className='msg '+k}
function change(){const v=+$('#cash').value.replace(/\\D/g,'');$('#chg').textContent=v<n?'Còn thiếu '+f(n-v):'Tiền thối: '+f(v-n)}
function close_(){const el=document.getElementById(location.hash.slice(1));if(el&&el.dataset.base)go(el.dataset.base)}
addEventListener('keydown',e=>{if(e.key==='Escape')close_()});
$$('[name=hinhthuc]').forEach(e=>e.onchange=()=>$('#ban').hidden=e.value==='Mang đi');
menu();$('#queue').innerHTML=Q.map((r,i)=>`<button onclick="recipe(${i})">${r[0]}<small> — ${r[1]}</small></button>`).join('');recipe(0);addEventListener('hashchange',show);show();'''

exec(open('bang-chung/BA-05/v04.py', encoding='utf-8').read())

by = {x['i']: x for x in S}
IDS = list(by)
nav = ''.join(f'<span class="g">{g}</span>' + ''.join(f'<a href="#{i}">{by[i]["ten"]}</a>' for i in l) for g, l in NHOM)
def sec(x):
    i = x['i']
    cls = (' class="pop wide"' if i in WIDE else ' class="pop"') if i in POP else ''
    base = f' data-base="{POP[i]}"' if i in POP else ''
    return f'<section id="{i}"{cls}{base}><h2>{x["ten"]} <small>{i}</small></h2><p class="who">Ai dùng: {x["ai"]}</p>{x["body"]}<p class="msg" role="status"></p></section>'
page = ('<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Prototype quán HIÊN</title><style>' + CSS
        + '</style></head><body><nav><button id="menu" onclick="this.parentNode.classList.toggle(\'open\')">☰ Menu</button><div class="list">' + nav + '</div></nav><main>' + ''.join(map(sec, S))
        + '</main><div id="back" onclick="close_()"></div><script>' + JS + '</script></body></html>')
open('tai-lieu/prototype/index.html', 'w', encoding='utf-8').write(page)
