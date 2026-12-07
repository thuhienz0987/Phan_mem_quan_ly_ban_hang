# Bản 0.4: lý do là ô chọn theo danh sách cấu hình, "Khác" thì nhập; nút xác nhận mở khi đủ. Được v03.py exec.
import re

def why(t, extra=''): return f'<div class="why" data-type="{t}"{extra}></div>'
def drop(body, legend, new):
    out, n = re.subn(rf'<fieldset><legend>{legend}</legend>.*?</fieldset>', lambda m: new, body, count=1)
    assert n == 1, legend
    return out
def swap(i, a, b):
    s = get(i); assert a in s['body'], (i, a); s['body'] = s['body'].replace(a, b, 1)

# nút thao tác mở khung chọn lý do ngay trong màn
def ask_btn(i, label, t):
    s = get(i)
    s['body'], n = re.subn(rf'<button[^>]*>{label}</button>', f'<button onclick="ask(this,\'{t}\',\'{label}\')">{label}</button>', s['body'], count=1)
    assert n == 1, (i, label)
ask_btn('DON-SCR-001', 'Huỷ đơn', 'Huỷ đơn hoặc món')
ask_btn('DON-SCR-003', 'Làm lại', 'Làm lại')
ask_btn('DON-SCR-003', 'Huỷ món', 'Huỷ đơn hoặc món')
ask_btn('DON-SCR-003', 'Ghi lỗi tạm thời', 'Lỗi tạm thời')

get('TT-SCR-001')['body'] = drop(get('TT-SCR-001')['body'], 'Mục đích', why('Khoản chi'))
get('KHO-SCR-002')['body'] = drop(get('KHO-SCR-002')['body'], 'Lý do', why('Dùng ngoài công thức'))
get('TT-SCR-002')['body'] = drop(get('TT-SCR-002')['body'], 'Lý do lệch', why('Lệch quỹ', ' id="why-quy" hidden'))
swap('TT-SCR-002', '<input type="text" value="1080000">', '<input id="dem" inputmode="numeric" value="1080000" oninput="lech()">')
swap('TT-SCR-002', '<button', '<p id="lechtxt"></p><button')
swap('CA-SCR-001', '<input type="text" value="500000">', '<input id="dauca" inputmode="numeric" value="500000" oninput="dauCa()">')
swap('CA-SCR-001', '<button', '<p>Ca trước đếm còn 500.000đ</p>' + why('Tiền đầu ca khác ca trước', ' id="why-dau" hidden') + '<button')
swap('DON-SCR-002', '<label>Tiền khách đưa', why('Trả sau', ' id="why-sau" hidden') + '<label>Tiền khách đưa')
get('DON-SCR-004')['body'] = drop(get('DON-SCR-004')['body'], 'Tặng', '<label class="box"><input type="checkbox" id="gift" onchange="gift()"><span>Tặng món này</span></label>' + why('Tặng', ' id="why-tang" hidden'))
swap('DON-SCR-004', '<label>Ghi chú món', '<div id="why-thieu-wrap"><label class="box"><input type="checkbox" onchange="document.getElementById(\'why-thieu\').hidden=!this.checked"><span>Thiếu / thay nguyên liệu</span></label>' + why('Thay, bỏ nguyên liệu', ' id="why-thieu" hidden') + '</div><label>Ghi chú món')
s = get('KHO-SCR-003')
s['body'], n = re.subn(r'<span class="boxes"><label class="box"><input type="checkbox"><span>Đổ vỡ</span>.*?</label></span>', '(chọn bên dưới)', s['body'], count=1)
assert n == 1
swap('KHO-SCR-003', '<button', '<b>Lý do chênh: Sữa đặc −200 ml</b>' + why('Chênh lệch đối soát') + '<button')

get('CA-SCR-005')['body'] = ('<fieldset><legend>Loại thao tác</legend><span class="boxes" id="types"></span></fieldset>'
    '<label class="box"><input type="checkbox" id="req" onchange="setReq(this.checked)"><span>Bắt buộc chọn lý do</span></label> <small id="locked"></small>'
    '<fieldset><legend>Lý do (bấm ✕ để ngừng dùng)</legend><div id="rlist"></div></fieldset>'
    '<div class="bar"><input id="newr" placeholder="Lý do mới"><button class="p" onclick="addReason()">Thêm</button></div>')

CSS += '''[hidden]{display:none!important}.why,.ask{margin:4px 0}.ask{border:2px solid #14532d;padding:8px}.why input.other{margin-top:4px}button:disabled{opacity:.4;cursor:not-allowed}.bar button,.ask button{flex:0 1 auto}'''

JS = JS.replace("const tang=$('[name=tang]:checked').value;", "const tang=$('#gift').checked?value($('#why-tang'))||'(không ghi lý do)':'Không tặng';if($('#gift').checked&&!valid($('#why-tang'))){say($('#gift'),'Chọn lý do tặng.','err');return}")
JS = JS.replace("$$('[name=tang]').forEach((e,k)=>e.checked=l?e.value===l.tang:k===0);", "$('#gift').checked=!!l&&l.tang!=='Không tặng';render($('#why-tang'),$('#gift').checked?l.tang:'');gift();render($('#why-thieu'));$('#why-thieu').hidden=true;$('#why-thieu-wrap input').checked=false;")
assert "$('#gift')" in JS
JS = '''const REASONS={'Huỷ đơn hoặc món':{lock:true,list:['Khách đổi ý','Ghi nhầm','Hết nguyên liệu']},'Làm lại':{list:['Pha sai','Làm đổ','Khách làm đổ']},'Tặng':{list:['Khách quen','Đền bù','Mời']},'Trả sau':{list:['Khách quen','Người nhà']},'Thay, bỏ nguyên liệu':{list:['Hết hàng','Khách yêu cầu']},'Dùng ngoài công thức':{list:['Đổ vỡ','Hết hạn','Pha thử']},'Huỷ bán thành phẩm':{list:['Hết hạn','Hỏng']},'Điều chỉnh kho':{lock:true,list:['Nhập sai','Đếm sai']},'Chênh lệch đối soát':{lock:true,list:['Đổ vỡ','Hao khi pha','Đếm sai']},'Lỗi tạm thời':{list:['Thu rồi quên làm','Làm rồi quên ghi đơn']},'Khoản chi':{list:['Mua đá','Mua đồ lặt vặt','Trả tiền hàng']},'Lệch quỹ':{lock:true,list:['Thối nhầm','Quên ghi khoản chi']},'Tiền đầu ca khác ca trước':{list:['Quản trị rút tiền','Bỏ thêm tiền lẻ']}};
let rtype='Huỷ đơn hoặc món';
const need=t=>REASONS[t].lock||REASONS[t].req!==false;
function render(el,sel){const t=el.dataset.type,r=REASONS[t],name='r'+(el.id||t),items=[...r.list,'Khác'],other=sel&&!items.includes(sel);
el.innerHTML=`<fieldset><legend>Lý do${need(t)?' *':''}</legend><span class="boxes">${items.map(v=>`<label class="box"><input type="radio" name="${name}" value="${v}"${v===sel||(other&&v==='Khác')?' checked':''}><span>${v}</span></label>`).join('')}</span><input class="other" placeholder="Nhập lý do khác"${other?'':' hidden'}></fieldset>`;
const box=el.querySelector('.other');if(other)box.value=sel;el.onchange=()=>{const c=el.querySelector(':checked');box.hidden=!c||c.value!=='Khác';if(!box.hidden)box.focus();guard()};el.oninput=guard}
function value(el){const c=el.querySelector(':checked');if(!c)return'';return c.value==='Khác'?esc(el.querySelector('.other').value.trim()):c.value}
function valid(el){const c=el.querySelector(':checked');if(!c)return !need(el.dataset.type);return !!value(el)}
function guard(){$$('section').forEach(s=>{const w=[...s.querySelectorAll('.why')].filter(e=>!e.hidden&&!e.closest('.ask')&&!['why-tang','why-thieu'].includes(e.id));const b=s.querySelector(':scope>button.p');if(b)b.disabled=w.some(e=>!valid(e))});$$('.ask').forEach(a=>a.querySelector('button.p').disabled=!valid(a.querySelector('.why')))}
function ask(btn,t,label){const s=btn.closest('section');s.querySelectorAll('.ask').forEach(e=>e.remove());const a=document.createElement('div');a.className='ask';a.innerHTML=`<b>${label}</b><div class="why" data-type="${t}"></div><button class="p">Xác nhận ${label.toLowerCase()}</button><button>Thôi</button>`;s.insertBefore(a,s.querySelector('.msg'));render(a.querySelector('.why'));const [ok,no]=a.querySelectorAll(':scope>button');ok.onclick=()=>{const v=value(a.querySelector('.why'));say(a,label+': đã ghi'+(v?' — '+a.querySelector('.why :checked').value:'')+'.','ok');a.remove()};no.onclick=()=>a.remove();guard();a.scrollIntoView({block:'nearest'})}
function gift(){$('#why-tang').hidden=!$('#gift').checked}
function lech(){const d=+$('#dem').value.replace(/\\D/g,'')-1090000;$('#why-quy').hidden=!d;$('#lechtxt').textContent=d?'Lệch '+f(d):'Khớp quỹ';guard()}
function dauCa(){$('#why-dau').hidden=+$('#dauca').value.replace(/\\D/g,'')===500000;guard()}
function cfgR(){const r=REASONS[rtype];$('#types').innerHTML=Object.keys(REASONS).map(t=>`<label class="box"><input type="radio" name="rt" value="${t}"${t===rtype?' checked':''}><span>${t}</span></label>`).join('');$$('[name=rt]').forEach(e=>e.onchange=()=>{rtype=e.value;cfgR()});
$('#req').checked=need(rtype);$('#req').disabled=!!r.lock;$('#locked').textContent=r.lock?'Loại này luôn bắt buộc':'';$('#rlist').innerHTML=r.list.map((v,i)=>`<button onclick="delReason(${i})">${v} ✕</button>`).join('')+' <small>+ Khác (luôn có, phải nhập)</small>'}
function setReq(on){REASONS[rtype].req=on;renderAll()}
function addReason(){const v=esc($('#newr').value.trim()),r=REASONS[rtype];if(!v||v==='Khác'||r.list.includes(v)){say($('#newr'),'Tên lý do trống hoặc đã có.','err');return}r.list.push(v);$('#newr').value='';cfgR();renderAll()}
function delReason(i){REASONS[rtype].list.splice(i,1);cfgR();renderAll()}
function renderAll(){$$('.why').forEach(e=>render(e));guard()}
''' + JS
JS += '''
renderAll();cfgR();lech();$$('[name=cachtra]').forEach(e=>e.onchange=()=>{$('#why-sau').hidden=e.value!=='Trả sau';$('#cash').closest('label').hidden=$('#chg').hidden=!['Tiền mặt','Kết hợp'].includes(e.value);guard()});'''

# tài liệu
for i in ['CA-SCR-001', 'DON-SCR-001', 'DON-SCR-002', 'DON-SCR-003', 'DON-SCR-004', 'TT-SCR-001', 'TT-SCR-002', 'KHO-SCR-002', 'KHO-SCR-003']:
    get(i)['f'].append(('Ô chọn lý do', 'Ô chọn theo danh sách cấu hình, thêm ô Khác; chọn Khác thì hiện ô nhập', 'Theo cài đặt từng loại', 'Khác: phải nhập; chưa đủ thì nút xác nhận mờ', 'CA-BR-005'))

exec(open('bang-chung/BA-05/v05.py', encoding='utf-8').read())
