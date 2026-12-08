# Bản 0.9: vẽ lại DON-SCR-001 và DON-SCR-006 theo CR-024, CR-025. Sửa trực tiếp index.html (không chạy sinh-doc19.py).
import re
P = 'tai-lieu/prototype/index.html'
t = open(P, encoding='utf-8', newline='').read()
assert '\r\n' in t
t = t.replace('\r\n', '\n')

# 1. Ô chọn bàn: nhiều bàn (ghép bàn), thêm khung chọn nhóm khi bàn có khách
i = t.index('<div id="ban">'); j = t.index('</div>', i) + len('</div>')
boxes = ''.join(f'<label class="box"><input type="checkbox" name="ban" value="{k}"{" checked" if k == 2 else ""}><span>{k}</span></label>' for k in range(1, 13))
t = t[:i] + ('<div id="ban"><fieldset id="bancho"><legend>Bàn (chọn một hoặc nhiều bàn; nhóm đông ghép bàn)</legend><span class="boxes">' + boxes
             + '</span></fieldset><div id="nhom" class="bill" hidden></div></div>') + t[j:]

# 2. Màn Tổng quan quán
i = t.index('<section id="DON-SCR-006">'); j = t.index('</section>', i) + len('</section>')
t = t[:i] + ('<section id="DON-SCR-006"><h2>Tổng quan quán <small>DON-SCR-006</small></h2><p class="who">Ai dùng: ACT-001, ACT-002 · màn chỉ xem</p>'
  '<div class="stats" id="stats"></div><b>Bàn</b> <small>(bấm một bàn để xem nhóm và đơn)</small><div class="tables" id="tables"></div><div id="tbinfo" class="bill" hidden></div>'
  '<div class="two"><div><b>Đang chờ pha</b><ul id="wait"></ul></div><div><b>Đơn chưa thu</b><ul id="unpaid"></ul></div></div>'
  '<div class="two"><div><b>Món đang hết</b><ul id="outm"></ul></div><div><b>Nguyên liệu sắp hết</b><ul id="lowi"></ul></div></div>'
  '<button onclick="go(\'DON-SCR-003\')">Mở Chờ pha</button><button onclick="go(\'DON-SCR-001\')">Về Bán hàng</button><p class="msg" role="status"></p></section>') + t[j:]

# 3. CSS
css = '''.tables{grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}button.tbl{min-height:96px}#nhom{margin:8px 0}#nhom li{margin:4px 0}#nhom .box span{text-align:left}
.stat.low b{color:var(--mut);font-size:15px}.gone{color:var(--mut)}'''
k = t.index('</style>'); t = t[:k] + css + t[k:]

# 4. JS
a = t.index('const TB=['); b = t.index('overview();\n</script>')
js = r'''let GR=[{id:'A',b:[1],m:45,o:['2 × Cà phê sữa'],t:50000,u:0},{id:'B',b:[3],m:12,o:['1 × Trà đào','1 × Bạc xỉu'],t:58000,u:0},{id:'C',b:[4],m:95,o:['3 × Cà phê đen','1 × Sữa chua đá'],t:85000,u:30000},{id:'D',b:[4],m:20,o:['2 × Bạc xỉu'],t:56000,u:0},{id:'E',b:[6,7],m:25,o:['4 × Nước ép ổi'],t:120000,u:0}];
let tsel=-1,gseq=5;
const gOf=n=>GR.filter(g=>!g.gone&&g.b.includes(n)),tm=n=>{const a=gOf(n);return a.length?Math.max(...a.map(g=>g.m)):undefined},tt=n=>gOf(n).reduce((s,g)=>s+g.t,0),tu=n=>gOf(n).reduce((s,g)=>s+g.u,0);
const vao=m=>{const d=new Date(2026,11,7,9,30-m);return String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0')};
const msg6=(s,x,k)=>{const m=document.querySelector('#'+s+' .msg');m.textContent=x;m.className='msg '+k};
function overview(){const live=GR.filter(g=>!g.gone),occ=[1,2,3,4,5,6,7,8,9,10,11,12].filter(n=>tm(n)!==undefined).length,unp=live.filter(g=>g.u>0);
$('#stats').innerHTML=[['Bàn có khách',occ+' / 12'],['Chờ pha','2 đơn · 3 món'],['Chưa thu','1 đơn · '+f(unp.reduce((s,g)=>s+g.u,0))],['Ca đang mở','Nhân viên A · từ 07:30'],['Tiền mặt dự kiến','1.090.000đ'],['Món đang hết','1 món'],['Nguyên liệu sắp hết','—']].map(x=>`<div class="stat${x[0]==='Nguyên liệu sắp hết'?' low':''}"><small>${x[0]}</small><b>${x[1]}</b></div>`).join('');
$('#tables').innerHTML=[1,2,3,4,5,6,7,8,9,10,11,12].map(n=>{const m=tm(n),gs=gOf(n);return `<button class="tbl${m!==undefined?' occ':''}${n-1===tsel?' sel':''}" onclick="pickTb(${n-1})"><b>Bàn ${n}</b><small>${m!==undefined?'<span class="dot"></span>Có khách · '+gs.length+' nhóm':'Trống'}</small>${m!==undefined?`<small>Vào ${vao(m)} · ${m} phút</small><small>${f(tt(n))}${tu(n)?' (chưa thu '+f(tu(n))+')':''}</small>`:''}</button>`}).join('');
$('#wait').innerHTML=['Bàn 4 · 2 × Cà phê sữa (3 phút)','Mang đi · 1 × Trà đào (1 phút)'].map(x=>`<li>${x}</li>`).join('');
$('#unpaid').innerHTML=unp.length?unp.map(g=>`<li>Nhóm ${g.id} · bàn ${g.b.join(', ')} · còn ${f(g.u)} (trả sau)</li>`).join(''):'<li>Không có</li>';
$('#outm').innerHTML='<li>Trà vải</li>';$('#lowi').innerHTML='<li><small>(trống: chưa có cảnh báo sắp hết, KHO-UC-005 làm ở đợt 2)</small></li>';
const info=$('#tbinfo');if(tsel<0){info.hidden=true}else{const n=tsel+1,gs=gOf(n),off=GR.filter(g=>g.gone&&g.b.includes(n));info.hidden=false;
info.innerHTML=`<b>Bàn ${n}: ${gs.length?'có khách':'trống'}</b><ul>`+gs.map(g=>`<li><b>Nhóm ${g.id}</b> · bàn ${g.b.join(', ')} · vào ${vao(g.m)} · ${g.m} phút<br>${g.o.join(', ')} · ${f(g.t)}${g.u?' (chưa thu '+f(g.u)+')':''}<br><button onclick="gone(${GR.indexOf(g)},this)">Nhóm ${g.id} về</button>${g.u?`<button onclick="paid(${GR.indexOf(g)},this)">Đã thu nhóm ${g.id} (mẫu)</button>`:''}</li>`).join('')+off.map(g=>`<li class="gone">Nhóm ${g.id} đã về lúc ${g.ra} <button onclick="reopen(${GR.indexOf(g)},this)">Mở lại (cần quyền)</button></li>`).join('')+`</ul><button class="p" onclick="orderAt(${n})">Ghi đơn cho bàn ${n}</button>`}
banSel()}
function pickTb(i){tsel=tsel===i?-1:i;overview()}
function orderAt(n){$$('[name=ban]').forEach(e=>e.checked=+e.value===n);go('DON-SCR-001');banSel()}
function gone(i,el){const g=GR[i],s=el.closest('section').id;if(g.u>0){say(el,'Bàn còn đơn chưa thu tiền. Thu tiền trước khi đánh dấu trống.','warn');return}
g.gone=true;g.ra=vao(0);const free=g.b.filter(n=>tm(n)===undefined),still=g.b.filter(n=>tm(n)!==undefined);tsel=-1;overview();
msg6(s,(free.length?'Bàn '+free.join(', ')+' đã trống. Đã ghi giờ ra.':'Nhóm '+g.id+' đã về. Đã ghi giờ ra.')+(still.length?' Bàn '+still.join(', ')+' vẫn còn nhóm khác.':''),'ok')}
function paid(i,el){GR[i].u=0;const s=el.closest('section').id;overview();msg6(s,'Đã thu tiền của nhóm '+GR[i].id+'.','ok')}
function reopen(i,el){const g=GR[i];delete g.gone;overview();msg6('DON-SCR-006','Đã mở lại nhóm '+g.id+'; giờ ra cũ giữ trong nhật ký. (Mẫu: lý do theo danh sách đang chờ câu 37.)','warn')}
function banSel(){const s=[...$$('[name=ban]:checked')].map(e=>+e.value),occ=s.filter(n=>tm(n)!==undefined),p=$('#nhom');
if(!occ.length||$('[name=hinhthuc]:checked').value==='Mang đi'){p.hidden=true;p.innerHTML='';paintBan();return}
const gs=[...new Set(occ.flatMap(gOf))];p.hidden=false;
p.innerHTML=`<b>Bàn đang có khách. Chọn nhóm cho đơn này:</b><br><span class="boxes">`+gs.map(g=>`<label class="box"><input type="radio" name="nhomkhach" value="${GR.indexOf(g)}"${gs.length===1?' checked':''}><span>Gọi thêm cho nhóm ${g.id} · bàn ${g.b.join(', ')} · vào ${vao(g.m)} · ${g.m} phút</span></label>`).join('')+`<label class="box"><input type="radio" name="nhomkhach" value="moi"><span>Nhóm mới ngồi chung (giờ vào riêng)</span></label></span><ul>`+gs.map(g=>`<li>Nhóm ${g.id}: ${g.o.join(', ')} · ${f(g.t)}${g.u?' (chưa thu '+f(g.u)+')':''} <button onclick="gone(${GR.indexOf(g)},this)">Nhóm ${g.id} về</button></li>`).join('')+'</ul>';paintBan()}
function paintBan(){$$('#bancho .box').forEach((l,i)=>{const s=l.querySelector('span'),m=tm(i+1);s.classList.toggle('occ',m!==undefined);s.title=m!==undefined?'Có khách '+m+' phút':'Trống';let sm=s.querySelector('small');if(m!==undefined){if(!sm){sm=document.createElement('small');s.append(sm)}sm.textContent=m+' phút'}else if(sm)sm.remove()})}
$('#ban').addEventListener('change',e=>{if(e.target.name==='ban')banSel()});$$('[name=hinhthuc]').forEach(e=>e.addEventListener('change',banSel));
const pay0=pay;pay=function(){if(lines.length&&$('[name=hinhthuc]:checked').value==='Tại quán'){const s=[...$$('[name=ban]:checked')].map(e=>+e.value);
if(!s.length){say($('#lines'),'Chọn ít nhất một bàn.','warn');return}
const occ=s.filter(n=>tm(n)!==undefined);let mode=null;
if(occ.length){const c=$('[name=nhomkhach]:checked');if(!c){say($('#lines'),'Bàn đang có khách. Chọn gọi thêm cho một nhóm hoặc nhóm mới ngồi chung.','warn');return}mode=c.value}
const o=lines.map(l=>l.q+' × '+MON[l.mon][0]);
if(mode!==null&&mode!=='moi'){const g=GR[+mode];g.o.push(...o);g.t+=n}else GR.push({id:String.fromCharCode(65+gseq++),b:s,m:0,o,t:n,u:0});
overview()}pay0()};
'''
t = t[:a] + js + t[b:]
open(P, 'w', encoding='utf-8', newline='').write(t.replace('\n', '\r\n'))
print('ok', len(t))
