# Bản 0.11: vẽ lại prototype theo CR-026. Sửa trực tiếp index.html (không chạy sinh-doc19.py).
# Màn đổi: CA-SCR-003, KHO-SCR-001, 002, 003, TT-SCR-002, 003; thêm công tắc vai (nhân viên / có việc 14 / quản trị).
P = 'tai-lieu/prototype/index.html'
t = open(P, encoding='utf-8', newline='').read()
crlf = '\r\n' in t
t = t.replace('\r\n', '\n')


def rep(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:70])
    t = t.replace(a, b)


def sec(id_, new):
    global t
    i = t.index(f'<section id="{id_}"')
    j = t.index('</section>', i) + len('</section>')
    t = t[:i] + new + t[j:]


# ---------- 1. Công tắc vai trong menu ----------
vai = ('<div id="vai"><span class="g">Vai đang xem (bản phác)</span><span class="boxes">'
       '<label class="box"><input type="radio" name="vai" value="nv" checked><span>Nhân viên</span></label>'
       '<label class="box"><input type="radio" name="vai" value="v14"><span>Nhân viên có việc 14</span></label>'
       '<label class="box"><input type="radio" name="vai" value="qt"><span>Quản trị</span></label></span>'
       '<small id="vaihint"></small></div>')
rep('<div class="list"><span class="g">Bán hàng</span>', '<div class="list">' + vai + '<span class="g">Bán hàng</span>')

# ---------- 2. CSS ----------
css = '''
body[data-vai=nv] .tien{display:none!important}
#vai{padding:4px 4px 6px;border-bottom:1px solid #2c4a35;margin-bottom:4px}#vai .g{padding:8px 6px 4px}#vai .boxes{display:flex;flex-direction:column;gap:3px;width:100%}#vai .box span{text-align:left;padding:5px 10px;font-size:13px;min-height:30px}#vai small{display:block;color:#9fbfa9;font-size:11px;padding:6px 4px 0}
.vt{color:var(--g);font-weight:600}
.slin{width:96px}.num{text-align:right;white-space:nowrap}details{margin:6px 0}summary{cursor:pointer;font-weight:600;padding:6px 0}
.cfg.warnb{border-color:#e0a44a;background:#fff4df}.scroll td select{min-width:130px}#chocx{margin-bottom:10px}#slnl,#slmon{margin-bottom:6px}
@media(max-width:820px){#vai .boxes{flex-direction:row;flex-wrap:wrap}}
@media(max-width:600px){.slin{width:100%}td.num{text-align:left}}
'''
rep('.stat.low b{color:var(--mut);font-size:15px}.gone{color:var(--mut)}</style>',
    '.stat.low b{color:var(--mut);font-size:15px}.gone{color:var(--mut)}' + css + '</style>')

# ---------- 3. REASONS: loại lý do mới ----------
rep("'Tiền đầu ca khác ca trước':{list:['Quản trị rút tiền','Bỏ thêm tiền lẻ']}};",
    "'Tiền đầu ca khác ca trước':{list:['Quản trị rút tiền','Bỏ thêm tiền lẻ']},'Chênh số đếm khi chốt ca':{list:['Đổ vỡ','Hao khi pha','Đếm sai','Quên ghi hao hụt']}};")
rep("['why-tang','why-thieu']", "['why-tang','why-thieu','why-nl']")

# ---------- 4. CA-SCR-003 ----------
sec('CA-SCR-003', '''<section id="CA-SCR-003" class="pop" data-base="CA-SCR-002"><h2>Quyền của nhân viên <small>CA-SCR-003</small></h2><p class="who">Ai dùng: ACT-001</p><p><b>Nhân viên A</b> <small>(mặc định chưa có quyền nào, CA-BR-006)</small></p><label class="box"><input type="checkbox"><span>Sửa món và giá</span></label> <label class="box"><input type="checkbox"><span>Sửa công thức</span></label> <label class="box"><input type="checkbox"><span>Mở bán lại</span></label> <label class="box"><input type="checkbox"><span>Nhập hàng (việc 8)</span></label> <label class="box"><input type="checkbox"><span>Đối soát kho (việc 9)</span></label> <label class="box"><input type="checkbox"><span>Xem lịch sử</span></label> <label class="box"><input type="checkbox"><span>Cấu hình lý do</span></label>
<div class="cfg"><label class="box"><input type="checkbox" id="q14" onchange="document.getElementById('q14w').hidden=!this.checked"><span>Xem tiền vốn (việc 14)</span></label><p><small>Giá nhập đã lưu (đơn giá, giá lô, tiền phiếu nhập cũ), giá vốn món, lãi gộp, tiền nguyên liệu, chênh đối soát quy ra tiền, báo cáo tiền vốn. Mặc định không ai có; người được cấp thấy toàn bộ tiền vốn ở mọi màn (CA-BR-010).</small></p><p class="cfg warnb" id="q14w" hidden>Nhân viên A sẽ thấy giá nhập, giá vốn, lãi gộp và mọi số tiền vốn ở mọi màn.</p></div>
<button class="p" onclick="go(&#x27;CA-SCR-002&#x27;)">Lưu quyền</button><button onclick="go('CA-SCR-002')">Đóng</button><p class="msg" role="status"></p></section>''')

# ---------- 5. KHO-SCR-001 ----------
sec('KHO-SCR-001', '''<section id="KHO-SCR-001"><h2>Nhập hàng <small>KHO-SCR-001</small></h2><p class="who">Ai dùng: ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006) · chỉ nhập số lượng và tổng tiền; đơn giá chỉ hiện với quản trị và người có việc 14</p>
<div class="row"><label>Ngày<input type="date" value="2026-12-04"></label><label>Nơi mua<input type="text" value="Chợ huyện"></label></div>
<div class="cfg"><b>Thêm dòng nhập</b><fieldset><legend>Mặt hàng</legend><span class="boxes" id="nhmat"></span></fieldset>
<div class="row"><label>Số lượng (<span id="nhdv"></span>)<input id="nhsl" inputmode="decimal" oninput="nhPrev()"></label><label id="nhtrai" hidden>Tổng kg (trái cây)<input id="nhkg" inputmode="decimal"></label><label>Tổng tiền đã trả (đ)<input id="nhtien" inputmode="numeric" oninput="nhPrev()"></label></div>
<p id="nhqd"></p><p class="tien" id="nhgia"></p><button onclick="addNhap(this)">Thêm dòng</button></div>
<div class="scroll" id="nhlist"></div>
<button class="p" onclick="say(this,'Đã ghi phiếu nhập.','ok')">Xác nhận phiếu</button><button onclick="togglePhieuCu()">Xem phiếu cũ</button>
<div id="phieucu" class="cfg" hidden><b>Phiếu nhập cũ</b> <small>(chỉ ghi thêm: sửa tổng tiền bằng dòng điều chỉnh kèm lý do, không sửa dòng cũ)</small><div class="body"></div></div>
<div id="nhsua" class="ask" hidden><b id="suatit"></b><label>Tổng tiền mới (đ)<input id="nhmoi" inputmode="numeric"></label><div class="why" id="why-sua" data-type="Điều chỉnh kho"></div><button class="p" onclick="xnSua(this)">Ghi dòng điều chỉnh</button><button onclick="document.getElementById('nhsua').hidden=true">Thôi</button></div>
<p class="msg" role="status"></p></section>''')

# ---------- 6. KHO-SCR-002: thêm bảng đã ghi, cột giá trị chỉ việc 14 ----------
rep('''<div class="why" data-type="Dùng ngoài công thức"></div><button class="p" onclick="say(this,&#x27;Đã ghi.&#x27;,&#x27;ok&#x27;)">Ghi</button>''',
    '''<div class="why" data-type="Dùng ngoài công thức"></div><p class="tien">Giá trị dòng đang ghi (theo lô đang dùng): 4.500đ</p><button class="p" onclick="say(this,&#x27;Đã ghi.&#x27;,&#x27;ok&#x27;)">Ghi</button>''')
rep('''<button onclick="go('DON-SCR-001')">Đóng</button><p class="msg" role="status"></p></section><section id="KHO-SCR-003">''',
    '''<button onclick="go('DON-SCR-001')">Đóng</button><b>Đã ghi trong ca</b><div class="scroll"><table><tr><th>Nguyên liệu</th><th>Lượng</th><th>Lý do</th><th class="tien">Giá trị</th></tr><tr><td>Sữa tươi</td><td>100 ml</td><td>Đổ vỡ</td><td class="tien">4.500đ</td></tr><tr><td>Cà phê bột</td><td>30 g</td><td>Pha thử</td><td class="tien">5.400đ</td></tr></table></div><p class="tien"><b>Tổng giá trị trong ca: 9.900đ</b></p><p class="msg" role="status"></p></section><section id="KHO-SCR-003">''')
# who của KHO-SCR-002
rep('<section id="KHO-SCR-002" class="pop" data-base="DON-SCR-001"><h2>Hao hụt, dùng thêm <small>KHO-SCR-002</small></h2><p class="who">Ai dùng: ACT-001, ACT-002</p>',
    '<section id="KHO-SCR-002" class="pop" data-base="DON-SCR-001"><h2>Hao hụt, dùng thêm <small>KHO-SCR-002</small></h2><p class="who">Ai dùng: ACT-001, ACT-002 · giá trị chỉ hiện với quản trị và người có việc 14</p>')

# ---------- 7. KHO-SCR-003 ----------
sec('KHO-SCR-003', '''<section id="KHO-SCR-003"><h2>Đối soát <small>KHO-SCR-003</small></h2><p class="who">Ai dùng: ACT-001 hoặc nhân viên được cấp quyền đối soát (việc 9, CA-BR-006) · chênh quy ra tiền chỉ hiện với quản trị và người có việc 14</p>
<b>Số đếm khi chốt ca, chờ xác nhận</b> <small>(mỗi nguyên liệu lấy số đếm mới nhất; chưa xác nhận thì tồn chưa đổi; số đếm cũ hơn của cùng nguyên liệu chỉ lưu)</small><div class="scroll" id="chocx"></div>
<b>Đối soát theo lịch (đếm riêng)</b><div class="scroll"><table><tr><th>Mặt hàng</th><th>Tồn tính</th><th>Đếm thực</th><th>Lệch</th><th class="tien">Chênh quy ra tiền</th><th>Lý do</th></tr><tr><td>Cà phê bột</td><td>760 g</td><td><input value="750"></td><td>−10 g</td><td class="tien">−1.800đ</td><td>Trong mức</td></tr><tr><td>Sữa đặc</td><td>900 ml</td><td><input value="700"></td><td><b class="bad">−200 ml</b></td><td class="tien">−8.000đ</td><td>(chọn bên dưới)</td></tr></table></div><b>Lý do chênh: Sữa đặc −200 ml</b><div class="why" data-type="Chênh lệch đối soát"></div><button class="p" onclick="say(this,&#x27;Còn mặt hàng vượt mức chưa có lý do.&#x27;,&#x27;err&#x27;)">Xác nhận đối soát</button><p class="msg" role="status"></p></section>''')

# ---------- 8. TT-SCR-002 ----------
sec('TT-SCR-002', '''<section id="TT-SCR-002" class="pop wide" data-base="DON-SCR-001"><h2>Chốt ca <small>TT-SCR-002</small></h2><p class="who">Ai dùng: ACT-001, ACT-002 · bảng số lượng không có số tiền nào</p><div class="scroll"><table><tr><th>Mục</th><th>Số tiền</th></tr><tr><td>Đầu ca</td><td>500.000đ</td></tr><tr><td>Thu tiền mặt</td><td>640.000đ</td></tr><tr><td>Chi</td><td>50.000đ</td></tr><tr><td><b>Phải có</b></td><td><b>1.090.000đ</b></td></tr></table></div><label>Tiền đếm thực (đ)<input id="dem" inputmode="numeric" value="1080000" oninput="lech()"></label><div class="why" data-type="Lệch quỹ" id="why-quy" hidden></div><p id="lechtxt"></p>
<div class="cfg" id="slbox"><b>Bảng số lượng của ca</b> <small>Đếm mọi nguyên liệu và nhập số còn. Chênh = số đếm − còn lại theo hệ thống.</small>
<div class="cfg warnb" id="nhacpha"><b>Nhắc (không chặn chốt ca)</b><p>Còn 2 món đang chờ pha. Pha xong hoặc huỷ trước khi đếm vì tồn tính chưa trừ hết. Vẫn đếm và chốt ca được.</p><button onclick="go('DON-SCR-003')">Mở Chờ pha</button><button onclick="document.getElementById('nhacpha').hidden=true">Bỏ qua</button></div>
<b>Bán ra theo món</b><div class="scroll" id="slmon"></div>
<b>Nguyên liệu</b><div class="scroll" id="slnl"></div><p id="slsum"></p>
<b id="nltit" hidden></b><div class="why" id="why-nl" data-type="Chênh số đếm khi chốt ca" hidden></div></div>
<div class="cfg warnb" id="nhacdem" hidden><b>Nhắc (không chặn chốt ca)</b><p id="nhacdemtxt"></p><button onclick="slTiep()">Đếm tiếp</button><button onclick="go('CA-SCR-001')">Vẫn chốt ca</button></div>
<div class="cfg" id="nhac"><b>Nhắc (không chặn chốt ca)</b><p>Còn nguyên liệu chưa báo cuối ngày kể từ lần báo trước.</p><button onclick="go('KHO-SCR-005')">Báo ngay</button><button onclick="document.getElementById('nhac').hidden=true">Bỏ qua</button></div>
<details id="bcca"><summary>Xem trước báo cáo ca (lập khi chốt)</summary><div id="bccabody"></div></details>
<button class="p" onclick="chotCa()">Chốt ca</button><button class="" onclick="say(this,&#x27;Còn lỗi tạm thời chưa đóng.&#x27;,&#x27;err&#x27;)">Xem báo lỗi mẫu</button><button onclick="go('DON-SCR-001')">Đóng</button><p class="msg" role="status"></p></section>''')

# ---------- 9. TT-SCR-003: who ----------
rep('<section id="TT-SCR-003"><h2>Báo cáo ngày <small>TT-SCR-003</small></h2><p class="who">Ai dùng: ACT-001 hoặc nhân viên được cấp quyền (CA-BR-006)</p>',
    '<section id="TT-SCR-003"><h2>Báo cáo ngày <small>TT-SCR-003</small></h2><p class="who">Ai dùng: mọi người đăng nhập (số lượng đã bán, doanh thu); ACT-001 hoặc người được cấp việc 16 (phần còn lại)</p>')

# rep() của báo cáo ngày
a = t.index('function rep(){'); b = t.index("$$('[name=ngay]').forEach(e=>e.onchange=rep);rep();")
newrep = '''function rep(){const i=[...$$('[name=ngay]')].findIndex(e=>e.checked),R=$('#rep'),qt=document.body.dataset.vai==='qt';
const sl=['Số lượng đã bán theo món','Cà phê sữa 15 ly · Trà đào 9 ly · Bạc xỉu 6 ly · …'],dt=['Doanh thu','1.240.000đ'],hh=['Theo hình thức','Tại quán 910.000đ · Mang đi 330.000đ'],ct=['Theo cách trả','Tiền mặt 760.000đ · Chuyển khoản 480.000đ'],mon=['Doanh thu theo món','Cà phê sữa 375.000đ · Trà đào 270.000đ · …'];
const all=qt?tb([['Số đơn','38'],sl,dt,hh,ct,mon,['Tổng giá niêm yết món tặng','45.000đ'],['Khoản chi','120.000đ'],['Lệch quỹ','−10.000đ'],['Chuyển khoản cần kiểm','1 khoản']]):tb([sl,dt,hh,ct,mon]);
const mo=qt?tb([['Số đơn','12'],['Số lượng đã bán theo món','Cà phê sữa 5 ly · Trà đào 3 ly · …'],['Doanh thu','360.000đ'],['Khoản chi','0đ'],['Lệch quỹ','0đ']]):tb([['Số lượng đã bán theo món','Cà phê sữa 5 ly · Trà đào 3 ly · …'],['Doanh thu','360.000đ']]);
R.innerHTML=i===0?all+'<small>Cộng từ 2 ca đã chốt.</small>':i===1?'<p><b>Không có ca (quán nghỉ).</b></p>':'<p><b>Ca 2 chưa chốt, không cộng vào báo cáo.</b></p>'+mo+'<small>Chỉ cộng ca 1 đã chốt.</small>';
const m=document.querySelector('#TT-SCR-003 .msg');m.textContent=qt?'':'Bạn chỉ xem số lượng đã bán và doanh thu. Khoản chi, lệch quỹ, chuyển khoản cần kiểm cần quyền xem báo cáo mọi ca (việc 16).';m.className='msg warn'}
'''
t = t[:a] + newrep + t[b:]

# ---------- 10. JS mới ----------
js = r'''
/* ===== CR-026 (bản 0.11) ===== */
const nu=n=>(+n).toLocaleString('vi-VN',{maximumFractionDigits:1}),gia=(tn,q)=>Math.round(tn/q).toLocaleString('vi-VN')+'đ',sg=(v,u)=>(v<0?'−':v>0?'+':'')+nu(Math.abs(v))+' '+u,sgd=v=>(v<0?'−':v>0?'+':'')+f(Math.abs(v)),num=s=>{s=String(s).trim().replace(',','.');return /^\d+(\.\d)?$/.test(s)?parseFloat(s):NaN};
/* vai */
const VAIN={nv:'Nhân viên',v14:'Nhân viên có việc 14',qt:'Quản trị'},VAIH={nv:'Không thấy tiền vốn (đơn giá nhập, giá trị, chênh quy ra tiền). Báo cáo ngày chỉ có số lượng đã bán và doanh thu.',v14:'Thấy tiền vốn. Báo cáo ngày vẫn chỉ có số lượng đã bán và doanh thu (chưa có việc 16).',qt:'Thấy tất cả, kể cả báo cáo ngày đầy đủ.'};
function setVai(v){document.body.dataset.vai=v;try{sessionStorage.vai=v}catch(e){}$$('[name=vai]').forEach(e=>e.checked=e.value===v);$('#vaihint').textContent=VAIH[v];
$$('.who').forEach(w=>{let s=w.querySelector('.vt');if(!s){s=document.createElement('span');s.className='vt';w.append(s)}s.textContent=' · Vai đang xem: '+VAIN[v]});
rep();try{const u=new URL(location.href);u.searchParams.set('vai',v);history.replaceState(null,'',u)}catch(e){}}
$$('[name=vai]').forEach(e=>e.onchange=()=>setVai(e.value));
/* KHO-SCR-001 nhập hàng */
const NH={'Cà phê bột':{dv:'túi',hs:500,g:'g'},'Sữa đặc':{dv:'lon',hs:380,g:'ml'},'Ổi':{dv:'trái',hs:1,g:'trái',trai:1},'Đá viên':{dv:'bao',hs:1,g:'bao'},'Siro đào':{dv:'chai',g:'ml'}};
let nhSel='Cà phê bột',NHL=[{m:'Cà phê bột',sl:2,qd:1000,tien:180000},{m:'Ổi',sl:20,kg:4.5,qd:20,tien:90000}],OLD=[{id:'Phiếu 02/12 · Chợ huyện',d:[{m:'Sữa đặc',sl:6,qd:2280,tien:156000},{m:'Đá viên',sl:10,qd:10,tien:120000}]}],ADJ=[],suaP=0,suaL=0;
function nhPick(){$('#nhmat').innerHTML=Object.keys(NH).map(k=>`<label class="box"><input type="radio" name="nhm" value="${k}"${k===nhSel?' checked':''}><span>${k}</span></label>`).join('');$$('[name=nhm]').forEach(e=>e.onchange=()=>{nhSel=e.value;nhPrev()});nhPrev()}
function nhPrev(){const d=NH[nhSel],sl=num($('#nhsl').value)||0,tn=+$('#nhtien').value.replace(/\D/g,'');$('#nhdv').textContent=d.dv;$('#nhtrai').hidden=!d.trai;$('#nhqd').textContent=d.hs?'Quy đổi: '+nu(sl*d.hs)+' '+d.g:'Chưa khai quy đổi cho đơn vị này.';$('#nhgia').textContent=d.hs&&sl&&tn?'Đơn giá theo đơn vị gốc: '+gia(tn,sl*d.hs)+'/'+d.g:''}
function addNhap(b){const d=NH[nhSel],sl=num($('#nhsl').value),tn=+$('#nhtien').value.replace(/\D/g,'');
if(!(sl>0)||!(tn>0)){say(b,'Số lượng và tiền phải lớn hơn 0.','err');return}if(!d.hs){say(b,'Chưa khai quy đổi cho đơn vị này.','warn');return}
NHL.push({m:nhSel,sl,kg:d.trai?(num($('#nhkg').value)||0):0,qd:sl*d.hs,tien:tn});$('#nhsl').value=$('#nhtien').value=$('#nhkg').value='';nhDraw();nhPrev();say(b,'Đã thêm dòng. Bấm Xác nhận phiếu để ghi.','ok')}
function nhDraw(){$('#nhlist').innerHTML='<table><tr><th>Mặt hàng</th><th>Mua</th><th>Quy đổi</th><th>Tổng tiền</th><th class="tien">Đơn giá (đơn vị gốc)</th></tr>'+NHL.map(l=>{const d=NH[l.m];return `<tr><td data-l="Mặt hàng">${l.m}</td><td data-l="Mua">${nu(l.sl)} ${d.dv}${l.kg?' · '+nu(l.kg)+' kg':''}</td><td data-l="Quy đổi">${nu(l.qd)} ${d.g}</td><td data-l="Tổng tiền">${f(l.tien)}</td><td class="tien" data-l="Đơn giá (đơn vị gốc)">${gia(l.tien,l.qd)}/${d.g}</td></tr>`}).join('')+'</table>'}
function pcDraw(){$('#phieucu .body').innerHTML=OLD.map((p,pi)=>`<b>${p.id}</b><div class="scroll"><table><tr><th>Mặt hàng</th><th>Mua</th><th>Tổng tiền đã trả</th><th class="tien">Đơn giá (đơn vị gốc)</th><th></th></tr>`+p.d.map((l,li)=>{const d=NH[l.m],aj=ADJ.filter(a=>a.p===pi&&a.l===li),cur=aj.length?aj[aj.length-1].moi:l.tien;return `<tr><td data-l="Mặt hàng">${l.m}</td><td data-l="Mua">${nu(l.sl)} ${d.dv}</td><td data-l="Tổng tiền đã trả">${f(l.tien)}${aj.map(a=>`<br><small>Dòng điều chỉnh → ${f(a.moi)} · ${a.ly}</small>`).join('')}</td><td class="tien" data-l="Đơn giá (đơn vị gốc)">${gia(cur,l.qd)}/${d.g}</td><td><button onclick="suaTien(${pi},${li})">Sửa tổng tiền</button></td></tr>`}).join('')+'</table></div>').join('')}
function togglePhieuCu(){const e=$('#phieucu');e.hidden=!e.hidden;if(!e.hidden)pcDraw();else $('#nhsua').hidden=true}
function suaTien(pi,li){suaP=pi;suaL=li;const l=OLD[pi].d[li],aj=ADJ.filter(a=>a.p===pi&&a.l===li);$('#suatit').textContent='Sửa tổng tiền: '+l.m+' ('+OLD[pi].id+')';$('#nhmoi').value=aj.length?aj[aj.length-1].moi:l.tien;render($('#why-sua'));$('#nhsua').hidden=false;guard();$('#nhsua').scrollIntoView({block:'nearest'})}
function xnSua(b){const tn=+$('#nhmoi').value.replace(/\D/g,''),ly=value($('#why-sua'));if(!(tn>0)){say(b,'Số lượng và tiền phải lớn hơn 0.','err');return}ADJ.push({p:suaP,l:suaL,moi:tn,ly});$('#nhsua').hidden=true;pcDraw();say(b,'Đã ghi dòng điều chỉnh tiền kèm lý do. Dòng cũ giữ nguyên.','ok')}
/* KHO-SCR-003: số đếm khi chốt ca chờ xác nhận */
const PEND=[{nl:'Sữa đặc',u:'ml',ca:'Ca 1 (07:30–12:00)',gio:'12:05',ng:'Nhân viên A',con:900,dem:700,gia:40,ly:'Đổ vỡ',mm:50},{nl:'Cà phê bột',u:'g',ca:'Ca 1 (07:30–12:00)',gio:'12:05',ng:'Nhân viên A',con:760,dem:750,gia:180,ly:'Hao khi pha',mm:20},{nl:'Đá viên',u:'bao',ca:'Ca 1 (07:30–12:00)',gio:'12:06',ng:'Nhân viên A',con:2,dem:2.5,gia:12000,ly:'Đếm sai',mm:0.5}];
function pendDraw(){const ls=REASONS['Chênh số đếm khi chốt ca'].list,rows=PEND.map((p,i)=>{const ch=Math.round((p.dem-p.con)*10)/10,vuot=Math.abs(ch)>p.mm,L=(k,v)=>`data-l="${k}"`;
return `<tr${p.done?' class="gone"':''}><td ${L('Nguyên liệu')}><b>${p.nl}</b></td><td ${L('Ca, giờ đếm, người đếm')}>${p.ca} · ${p.gio} · ${p.ng}</td><td ${L('Còn theo hệ thống')} class="num">${nu(p.con)} ${p.u}</td><td ${L('Số đếm')} class="num">${nu(p.dem)} ${p.u}</td><td ${L('Chênh')} class="num">${vuot?'<b class="bad">'+sg(ch,p.u)+' (vượt mức)</b>':sg(ch,p.u)}</td><td class="tien num" ${L('Chênh quy ra tiền')}>${sgd(Math.round(ch*p.gia))}</td><td ${L('Lý do')}>${p.done?p.ly:`<select aria-label="Lý do ${p.nl}" onchange="PEND[${i}].ly=this.value"><option value="">(chọn lý do)</option>${ls.map(x=>`<option${x===p.ly?' selected':''}>${x}</option>`).join('')}</select>`}</td><td>${p.done?'Đã xác nhận: đã ghi điều chỉnh tồn':`<button onclick="xnPend(${i})">Xác nhận</button><button onclick="say($('#chocx'),'Đếm lại: nhập số mới ở bảng đối soát bên dưới (mẫu).','warn')">Đếm lại</button>`}</td></tr>`}).join('');
$('#chocx').innerHTML='<table><tr><th>Nguyên liệu</th><th>Ca, giờ đếm, người đếm</th><th>Còn theo hệ thống</th><th>Số đếm</th><th>Chênh</th><th class="tien">Chênh quy ra tiền</th><th>Lý do (nhân viên chọn)</th><th></th></tr>'+rows+'</table><button class="p" onclick="xnPend(-1)">Xác nhận tất cả</button>'+(PEND.every(p=>p.done)?' <b>Không còn số đếm chờ xác nhận.</b>':'')}
function xnPend(i){const ds=i<0?PEND.map((p,k)=>k).filter(k=>!PEND[k].done):[i];const bad=ds.find(k=>!PEND[k].ly);if(bad!==undefined){say($('#chocx'),Math.abs(PEND[bad].dem-PEND[bad].con)>PEND[bad].mm?'Còn mặt hàng vượt mức chưa có lý do.':'Chọn lý do.','err');return}
ds.forEach(k=>PEND[k].done=true);pendDraw();say($('#chocx'),ds.length?'Đã xác nhận số đếm của '+ds.map(k=>PEND[k].nl).join(', ')+'. Đã ghi điều chỉnh tồn.':'Không có số đếm nào chờ xác nhận.','ok')}
/* TT-SCR-002: bảng số lượng khi chốt ca */
const SLM=[['Cà phê sữa',15,1],['Trà đào',9,1],['Bạc xỉu',6,0],['Cà phê đen',8,0]],SL=[{n:'Cà phê bột',u:'g',used:380,con:620,mm:20,d:'620',ly:''},{n:'Sữa đặc',u:'ml',used:700,con:900,mm:50,d:'700',ly:''},{n:'Sữa tươi',u:'ml',used:1200,con:2800,mm:100,d:'',ly:''},{n:'Đá viên',u:'bao',used:3,con:2,mm:0.5,d:'',ly:'',tk:1},{n:'Trà ủ',u:'ml',used:1500,con:2500,mm:100,d:'',ly:'',tk:1}];let slAct=-1;
function slInfo(r){const s=r.d.trim();if(!s)return{st:'chua'};const v=num(s);if(isNaN(v))return{st:'sai'};const ch=Math.round((v-r.con)*10)/10,vuot=Math.abs(ch)>r.mm;return{st:ch!==0&&!r.ly?'ly':'luu',ch,v,vuot}}
function slCh(r,i){const x=slInfo(r);return x.st==='chua'?'—':x.st==='sai'?'<span class="bad">Số không hợp lệ.</span>':(x.vuot?'<b class="bad">'+sg(x.ch,r.u)+' (vượt mức)</b>':sg(x.ch,r.u))}
function slLy(r,i){const x=slInfo(r);if(x.st==='chua'||x.st==='sai'||x.ch===0)return '—';return `<button onclick="slWhy(${i})"${x.st==='ly'?' class="d"':''}>${r.ly||'Chọn lý do'}</button>`+(x.st==='ly'?' <span class="bad">Chọn lý do.</span>':'')}
function slDraw(){$('#slmon').innerHTML='<ul>'+SLM.map(m=>`<li>${m[0]}: <b>${m[1]} ly</b>${m[2]?' (trong đó tặng '+m[2]+')':''}</li>`).join('')+`</ul><b>Cộng ${SLM.reduce((s,m)=>s+m[1],0)} ly</b> (tặng ${SLM.reduce((s,m)=>s+m[2],0)} ly)`;
$('#slnl').innerHTML='<table><tr><th>Nguyên liệu</th><th>Đã dùng trong ca</th><th>Còn lại (hệ thống)</th><th>Số đếm</th><th>Chênh</th><th>Lý do</th></tr>'+SL.map((r,i)=>`<tr><td data-l="Nguyên liệu"><b>${r.n}</b>${r.tk?' <small>(tự kiểm soát)</small>':''}</td><td data-l="Đã dùng trong ca" class="num">${nu(r.used)} ${r.u}</td><td data-l="Còn lại (hệ thống)" class="num">${nu(r.con)} ${r.u}</td><td data-l="Số đếm"><input class="slin" inputmode="decimal" id="slin${i}" value="${r.d}" aria-label="Số đếm ${r.n} (${r.u})" oninput="slIn(${i},this.value)"></td><td data-l="Chênh" class="num" id="slc${i}">${slCh(r,i)}</td><td data-l="Lý do" id="sll${i}">${slLy(r,i)}</td></tr>`).join('')+'</table>';slSum();repCa()}
function slIn(i,v){SL[i].d=v;$('#slc'+i).innerHTML=slCh(SL[i],i);$('#sll'+i).innerHTML=slLy(SL[i],i);if(slAct===i)slWhy(i,1);slSum();repCa()}
function slWhy(i,keep){const r=SL[i],x=slInfo(r);slAct=i;if(x.st==='chua'||x.st==='sai'||x.ch===0){$('#why-nl').hidden=$('#nltit').hidden=true;slAct=-1;return}$('#nltit').hidden=$('#why-nl').hidden=false;$('#nltit').textContent='Lý do chênh: '+r.n+' '+sg(x.ch,r.u)+(x.vuot?' (vượt mức, bắt buộc)':'');if(!keep)render($('#why-nl'),r.ly||'');guard()}
$('#why-nl').addEventListener('change',()=>{if(slAct<0)return;SL[slAct].ly=value($('#why-nl'));$('#sll'+slAct).innerHTML=slLy(SL[slAct],slAct);slSum();repCa()});
$('#why-nl').addEventListener('input',()=>{if(slAct<0)return;SL[slAct].ly=value($('#why-nl'));$('#sll'+slAct).innerHTML=slLy(SL[slAct],slAct);slSum();repCa()});
const slChua=()=>SL.filter(r=>{const x=slInfo(r);return x.st!=='luu'});
function slSum(){const c=slChua();$('#slsum').innerHTML='Đã lưu số đếm '+(SL.length-c.length)+' / '+SL.length+' nguyên liệu.'+(c.length?' Chưa đếm hoặc chưa lưu: '+c.map(r=>r.n).join(', ')+'.':'');if(!c.length)$('#nhacdem').hidden=true}
function slTiep(){$('#nhacdem').hidden=true;const k=SL.findIndex(r=>slInfo(r).st!=='luu');if(k>=0)$('#slin'+k).focus()}
function chotCa(){const c=slChua();if(c.length&&$('#nhacdem').hidden){$('#nhacdemtxt').textContent='Còn '+c.length+' nguyên liệu chưa đếm: '+c.map(r=>r.n).join(', ')+'. Chưa đếm thì không có số đếm và tồn không đổi. Đếm tiếp hoặc vẫn chốt ca.';$('#nhacdem').hidden=false;$('#nhacdem').scrollIntoView({block:'nearest'});return}go('CA-SCR-001')}
function repCa(){const lt=$('#lechtxt').textContent||'Khớp quỹ';$('#bccabody').innerHTML=tb([['Số đơn','24'],['Doanh thu','918.000đ'],['Theo hình thức','Tại quán 650.000đ · Mang đi 268.000đ'],['Theo cách trả','Tiền mặt 640.000đ · Chuyển khoản 278.000đ'],['Khoản chi','50.000đ'],['Lệch quỹ',lt]])+'<b>Phần số lượng</b> <small>(không có tiền vốn)</small>'+tb([['Bán ra theo món',SLM.map(m=>m[0]+' '+m[1]+' ly').join(' · ')]])+'<div class="scroll"><table><tr><th>Nguyên liệu</th><th>Đã dùng</th><th>Còn lại</th><th>Số đếm</th><th>Chênh</th><th>Lý do</th></tr>'+SL.map(r=>{const x=slInfo(r);return `<tr><td data-l="Nguyên liệu">${r.n}</td><td data-l="Đã dùng">${nu(r.used)} ${r.u}</td><td data-l="Còn lại">${nu(r.con)} ${r.u}</td><td data-l="Số đếm">${x.st==='luu'?nu(x.v)+' '+r.u:'chưa đếm'}</td><td data-l="Chênh">${x.st==='luu'?sg(x.ch,r.u):'—'}</td><td data-l="Lý do">${x.st==='luu'&&x.ch!==0?r.ly:'—'}</td></tr>`}).join('')+'</table></div>'}
const lech0=lech;lech=function(){lech0();repCa()};
nhPick();nhDraw();pendDraw();slDraw();
setVai((new URLSearchParams(location.search).get('vai'))||(()=>{try{return sessionStorage.vai}catch(e){}})()||'nv');
'''
rep('overview();\n</script></body></html>', 'overview();' + js + '</script></body></html>')

# Giá gốc đổi tên đã làm trong rep(); kiểm không còn
assert 'Giá gốc' not in t
open(P, 'w', encoding='utf-8', newline='').write(t.replace('\n', '\r\n') if crlf else t)
print('ok', len(t))
