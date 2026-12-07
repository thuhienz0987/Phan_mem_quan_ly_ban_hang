# Bản 0.8: màn Tổng quan quán, bàn nào có khách (chat 2026-12-07; đề xuất CR-025). Được v08.py exec ở cuối.
scr('DON-SCR-006', 'Tổng quan quán', 'Xem cùng lúc: 12 bàn có khách hay trống, đơn chờ pha, đơn chưa thu, ca, quỹ, món và nguyên liệu cần chú ý',
 NV, 'DON-UC-003',
 [('Bàn 1–12', 'Ô bấm, tô màu theo trạng thái: Trống / Có khách', '—', 'Hiện giờ vào, thời gian ngồi, số tiền các đơn của bàn; chỉ trong phần mềm của quán', 'DON-BR-003'),
  ('Số liệu nhanh', 'Chỉ xem', '—', 'Đơn chờ pha, đơn chưa thu, ca đang mở, tiền mặt dự kiến, món đang hết, nguyên liệu sắp hết', 'DON-BR-002, MENU-BR-007'),
  ('Cần chú ý', 'Danh sách', '—', 'Món hết, nguyên liệu sắp hết, chưa báo cuối ngày, đơn trả sau chưa thu', 'KHO-BR-017')],
 [('Bấm một bàn', NV, 'Hiện đơn của bàn', 'DON-SCR-006'), ('Ghi đơn cho bàn', NV, 'Mở màn Bán hàng với bàn đã chọn', 'DON-SCR-001'),
  ('Khách về, bàn trống', NV, 'Đánh dấu trống, ghi giờ ra', 'DON-SCR-006'), ('Mở Chờ pha', NV, 'Mở hộp hàng chờ', 'DON-SCR-003')],
 [('Bàn trống', 'Bàn (số) trống.', 'thành công', 'DON-UC-003'), ('Đánh dấu trống', 'Bàn (số) đã trống. Đã ghi giờ ra.', 'thành công', 'DON-UC-003'),
  ('Bàn chưa thu', 'Bàn còn đơn chưa thu tiền. Thu tiền trước khi đánh dấu trống.', 'cảnh báo', 'DON-BR-002')],
 '<div class="stats" id="stats"></div><b>Bàn</b><div class="tables" id="tables"></div><div id="tbinfo" class="bill" hidden></div>'
 '<div class="two"><div><b>Cần chú ý</b><ul id="notes"></ul></div><div><b>Đang chờ pha</b><ul id="wait"></ul></div></div>'
 '<button onclick="go(\'DON-SCR-001\')">Về Bán hàng</button>')
get('DON-SCR-006')['mo'] = 'Should (đề xuất nâng Must, CR-025)'
S.sort(key=lambda x: (x['i'] != 'CA-SCR-001', x['i'].split('-')[0] != 'DON', x['i']))
for g, l in NHOM:
    if g == 'Bán hàng': l.insert(1, 'DON-SCR-006')
s = get('DON-SCR-001')
a = '<button onclick="go(\'DON-SCR-003\')">Chờ pha (2)</button>'
assert a in s['body']
s['body'] = s['body'].replace(a, '<button onclick="go(\'DON-SCR-006\')">Tổng quan</button>' + a)
s['a'].append(('Tổng quan', NV, 'Mở màn Tổng quan quán', 'DON-SCR-006'))
s['f'].append(('Ô bàn', 'Ô chọn; bàn đang có khách được tô màu và ghi số phút', '—', 'Cùng dữ liệu với DON-SCR-006', 'DON-BR-003'))

CSS += '''.stats{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;margin:6px 0 10px}.stat{border:1px solid var(--line);border-radius:10px;padding:8px 10px;background:#fafbf9}.stat small{display:block;color:var(--mut)}.stat b{font-size:19px}
.tables{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:8px;margin:6px 0}button.tbl{display:block;text-align:left;padding:8px 10px;border-radius:10px;margin:0;min-height:74px}button.tbl small{display:block;color:var(--mut)}button.tbl b{font-size:15px}
button.tbl.occ{background:#fff4df;border-color:#e0a44a}button.tbl.sel{outline:3px solid var(--g)}.dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:#d97706;margin-right:4px}
.box span.occ{border-color:#e0a44a;background:#fff4df}#ban small{display:block;font-size:10px;color:var(--mut)}'''
JS += '''
const TB=[{n:1,m:45,o:['2 × Cà phê sữa'],t:50000},{n:2},{n:3,m:12,o:['1 × Trà đào','1 × Bạc xỉu'],t:58000},{n:4,m:95,o:['3 × Cà phê đen','1 × Sữa chua đá'],t:85000},{n:5},{n:6,m:25,o:['1 × Nước ép ổi'],t:30000},{n:7},{n:8},{n:9},{n:10},{n:11},{n:12}];
let tsel=-1;
function overview(){const occ=TB.filter(t=>t.m!==undefined).length;
$('#stats').innerHTML=[['Bàn có khách',occ+' / 12'],['Chờ pha','2 món'],['Chưa thu (trả sau)','1 đơn'],['Ca đang mở','Nhân viên A · từ 07:30'],['Tiền mặt dự kiến','1.090.000đ'],['Doanh thu ca','640.000đ'],['Món đang hết','1 (Trà vải)'],['Nguyên liệu sắp hết','2']].map(x=>`<div class="stat"><small>${x[0]}</small><b>${x[1]}</b></div>`).join('');
$('#tables').innerHTML=TB.map((t,i)=>`<button class="tbl${t.m!==undefined?' occ':''}${i===tsel?' sel':''}" onclick="pickTb(${i})"><b>Bàn ${t.n}</b><small>${t.m!==undefined?'<span class="dot"></span>Có khách':'Trống'}</small><small>${t.m!==undefined?t.m+' phút · '+f(t.t):''}</small></button>`).join('');
$('#notes').innerHTML=['Trà vải đang báo hết','Sữa tươi, đá viên sắp hết','Chưa báo cuối ngày kể từ hôm qua','1 đơn trả sau chưa thu'].map(x=>`<li>${x}</li>`).join('');
$('#wait').innerHTML=['Bàn 4 · 2 × Cà phê sữa (3 phút)','Mang đi · 1 × Trà đào (1 phút)'].map(x=>`<li>${x}</li>`).join('');
const info=$('#tbinfo');if(tsel<0){info.hidden=true}else{const t=TB[tsel];info.hidden=false;
info.innerHTML=t.m===undefined?`<b>Bàn ${t.n}: trống</b><br><button class="p" onclick="orderAt(${tsel})">Ghi đơn cho bàn này</button>`:`<b>Bàn ${t.n}: có khách</b><p>Vào lúc ${vao(t.m)} · đã ngồi ${t.m} phút</p><ul>${t.o.map(x=>`<li>${x}</li>`).join('')}</ul><div class="total">${f(t.t)}</div><button class="p" onclick="orderAt(${tsel})">Ghi thêm đơn</button><button onclick="freeTb(this)">Khách về, bàn trống</button>`}
paintBan()}
const vao=m=>{const d=new Date(2026,11,7,9,30-m);return String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0')};
function pickTb(i){tsel=tsel===i?-1:i;overview()}
function orderAt(i){const e=$$('[name=ban]')[i];if(e){e.checked=true}go('DON-SCR-001')}
function freeTb(b){const t=TB[tsel];if(t.unpaid){say(b,'Bàn còn đơn chưa thu tiền. Thu tiền trước khi đánh dấu trống.','warn');return}delete t.m;delete t.o;delete t.t;say(b,'Bàn '+t.n+' đã trống. Đã ghi giờ ra.','ok');tsel=-1;overview();document.getElementById('DON-SCR-006').querySelector('.msg').textContent='Bàn '+t.n+' đã trống. Đã ghi giờ ra.'}
function paintBan(){$$('#ban .box span').forEach((s,i)=>{const t=TB[i];if(!t)return;s.classList.toggle('occ',t.m!==undefined);s.title=t.m!==undefined?'Có khách '+t.m+' phút':'Trống';let sm=s.querySelector('small');if(t.m!==undefined){if(!sm){sm=document.createElement('small');s.append(sm)}sm.textContent=t.m+' phút'}else if(sm)sm.remove()})}
const pay0=pay;pay=function(){if(lines.length&&$('[name=hinhthuc]:checked').value==='Tại quán'){const i=+$('[name=ban]:checked').value-1,t=TB[i];if(t&&t.m===undefined){t.m=0;t.o=lines.map(l=>l.q+' × '+MON[l.mon][0]);t.t=n;overview()}}pay0()};
overview();
'''
