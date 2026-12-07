# Bản 0.7 (CR-012): mật khẩu 6–50, khoá sau 5 lần, nút con mắt, tự đổi mật khẩu, ngưỡng tự chi, 4 ảnh. Được v05.py exec ở cuối.
PWF = '<input id="{0}" type="password" maxlength="50" oninput="guard()">'

scr('CA-SCR-006', 'Đổi mật khẩu', 'Người dùng tự đổi mật khẩu của mình', NV, 'CA-UC-001',
 [('Mật khẩu cũ', 'Ẩn ký tự, có nút con mắt', 'Có', 'Phải đúng (đề xuất)', 'CA-BR-009'),
  ('Mật khẩu mới, nhập lại', 'Ẩn ký tự, có nút con mắt', 'Có', '6–50 ký tự (gồm mốc), hai lần khớp', 'CA-BR-008, CA-BR-009')],
 [('Đổi mật khẩu', NV, 'Lưu mật khẩu mới', 'DON-SCR-001')],
 [('Mật khẩu cũ sai', 'Mật khẩu cũ không đúng.', 'lỗi', 'CA-BR-009'), ('Đổi xong', 'Đã đổi mật khẩu.', 'thành công', 'CA-BR-009')],
 lab('Mật khẩu cũ', PWF.format('op')) + lab('Mật khẩu mới (6–50 ký tự)', PWF.format('cp')) + lab('Nhập lại mật khẩu mới', PWF.format('cp2'))
 + '<button class="p" onclick="say(this,\'Đã đổi mật khẩu.\',\'ok\')">Đổi mật khẩu</button><button onclick="go(\'DON-SCR-001\')">Đóng</button>')
get('CA-SCR-006')['md'] += ' (hộp nổi trên DON-SCR-001)'
POP['CA-SCR-006'] = 'DON-SCR-001'
S.sort(key=lambda x: (x['i'] != 'CA-SCR-001', x['i'].split('-')[0] != 'DON', x['i']))

s = get('DON-SCR-001')
swap('DON-SCR-001', '</div><div id="ban">', '<button onclick="go(\'CA-SCR-006\')">Đổi mật khẩu</button></div><div id="ban">')
s['a'].append(('Đổi mật khẩu', NV, 'Mở hộp', 'CA-SCR-006'))

# đăng nhập
s = get('CA-SCR-001')
s['body'] = s['body'].replace('<input id="pw" type="password"', '<input id="pw" type="password" maxlength="50"')
s['body'] = s['body'].replace('Mật khẩu (ít nhất 6 ký tự)', 'Mật khẩu (6–50 ký tự)')
s['f'][0] = ('Tên tài khoản', 'Chữ không dấu và số, tự viết hoa', 'Có', '4–20 ký tự (gồm mốc), không khoảng trắng', 'CA-BR-008')
s['f'][1] = ('Mật khẩu', 'Ẩn ký tự, nút con mắt để xem / ẩn', 'Có', '6–50 ký tự (gồm mốc)', 'CA-BR-008')
s['m'].append(('Sai lần thứ 5', 'Sai 5 lần. Tài khoản bị khoá 15 phút.', 'lỗi', 'CA-BR-008'))
swap('CA-SCR-001', 'Xem báo lỗi mẫu', 'Xem báo lỗi mẫu')

# tài khoản
s = get('CA-SCR-002')
for a, b in [('<input id="np" type="password"', '<input id="np" type="password" maxlength="50"'), ('<input id="np2" type="password"', '<input id="np2" type="password" maxlength="50"'),
             ('Mật khẩu (từ 6 ký tự)', 'Mật khẩu (6–50 ký tự)')]:
    swap('CA-SCR-002', a, b)
swap('CA-SCR-002', '</table></div>', '</table></div><p>NHANVIENB: khoá do sai mật khẩu 5 lần ' + sub('Mở khoá', 'Đã mở khoá.') + '</p>')
s['body'] += ('<fieldset><legend>Ngưỡng nhân viên được tự chi (mỗi khoản)</legend><div class="bar"><input id="nguong" inputmode="numeric" value="10000000">'
              '<button onclick="saveLimit(this)">Lưu ngưỡng</button></div></fieldset>')
s['f'][0] = ('Tên tài khoản', 'Chữ không dấu và số, tự viết hoa', 'Có', '4–20 ký tự (gồm mốc), không khoảng trắng, không trùng', 'CA-BR-008')
s['f'][3] = ('Mật khẩu, nhập lại', 'Ẩn ký tự, nút con mắt (quản trị nhập)', 'Có', '6–50 ký tự (gồm mốc), hai lần khớp', 'CA-BR-008')
s['f'].append(('Ngưỡng tự chi', 'Số tiền (đ)', 'Có', 'Mặc định 10.000.000đ, tính theo từng khoản', 'TT-BR-005'))
s['a'] += [('Mở khoá', 'ACT-001', 'Cho đăng nhập lại trước 15 phút', 'CA-SCR-002'), ('Lưu ngưỡng', 'ACT-001', 'Ghi người, giờ', 'CA-SCR-002')]
s['m'][0] = ('Sai quy tắc', 'Tên 4–20 chữ không dấu hoặc số; mật khẩu 6–50 ký tự và hai lần phải khớp.', 'lỗi', 'CA-BR-008')

# ghi chi: vượt ngưỡng thì hiện ô duyệt
s = get('TT-SCR-001')
s['body'], n = re.subn(r'<input type="text" value="50000">', '<input id="chi" inputmode="numeric" value="50000" oninput="guard()">', s['body'])
assert n == 1
swap('TT-SCR-001', '<button', '<div id="duyet" class="cfg" hidden><b>Vượt ngưỡng tự chi: cần người duyệt</b>' + lab('Tên tài khoản người duyệt', USER.format('au')) + lab('Mật khẩu', PWF.format('ap')) + '</div><button')
s['f'][0] = ('Số tiền', 'Số tiền (đ)', 'Có', 'Lớn hơn 0, không quá tiền mặt phải có; lớn hơn ngưỡng tự chi thì cần duyệt', 'TT-BR-004, TT-BR-005')
s['m'] = [('Vượt ngưỡng', 'Cần người có quyền nhập tài khoản và mật khẩu để duyệt.', 'cảnh báo', 'TT-BR-005') if m[0] == 'Vượt ngưỡng' else m for m in s['m']]

# ảnh món: tối đa 4
swap('MENU-SCR-001', 'Ảnh món (lưu dưới 1 MB)<input type="file" accept="image/*"', 'Ảnh món (tối đa 4, mỗi ảnh lưu dưới 1 MB)<input type="file" multiple accept="image/*"')
swap('MENU-SCR-001', '<img id="prev" alt="Ảnh xem trước" hidden>', '<div id="prevs" class="bar"></div>')
s = get('MENU-SCR-001')
s['f'] = [('Ảnh món', 'Tải file ảnh, chọn nhiều', 'Không', 'Tối đa 4 ảnh; mỗi ảnh dưới 1 MB, ảnh lớn tự thu nhỏ', 'MENU-BR-008') if f[0] == 'Ảnh món' else f for f in s['f']]
s['m'].append(('Quá 4 ảnh', 'Mỗi món tối đa 4 ảnh.', 'lỗi', 'MENU-BR-008'))

CSS += '''#prevs img{width:96px;height:72px;object-fit:cover}#prevs button{margin:0;display:block;width:96px}.eye{display:flex;gap:4px}.eye input{flex:1}.eye button{margin:0;flex:none}'''

a = JS.index('async function pick(el)'); b = JS.index("$$('table').forEach", a)
JS = JS[:a] + '''let pics=[];
async function pick(el){const info=$('#imginfo'),notes=[];for(const file of [...el.files]){if(pics.length>=4){notes.push('Mỗi món tối đa 4 ảnh.');break}let bmp;try{bmp=await createImageBitmap(file)}catch(e){notes.push('Không đọc được ảnh.');continue}
let side=1600,blob;const c=document.createElement('canvas');do{const s=Math.min(1,side/Math.max(bmp.width,bmp.height));c.width=Math.max(1,bmp.width*s);c.height=Math.max(1,bmp.height*s);const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.drawImage(bmp,0,0,c.width,c.height);blob=await new Promise(r=>c.toBlob(r,'image/jpeg',0.85));side*=0.75}while(blob.size>=1000000);
pics.push(URL.createObjectURL(blob));notes.push(`Gốc ${(file.size/1e6).toFixed(2)} MB → lưu ${(blob.size/1e6).toFixed(2)} MB`)}el.value='';showPics();info.textContent=notes.join(' · ')}
function showPics(){$('#prevs').innerHTML=pics.map((u,i)=>`<span><img src="${u}" alt="Ảnh ${i+1}"><button onclick="delPic(${i})">Bỏ ✕</button></span>`).join('');MON[1][4]=pics[0];menu()}
function delPic(i){pics.splice(i,1);showPics()}
''' + JS[b:]

JS = JS.replace("e.value=e.value.toUpperCase();e.setSelectionRange(p,p)", "e.value=e.value.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/[đĐ]/g,'D').toUpperCase().replace(/[^A-Z0-9]/g,'');e.setSelectionRange(p,p)")
assert 'NFD' in JS
JS += '''
let limit=10000000;
function saveLimit(b){const v=+$('#nguong').value.replace(/\\D/g,'');if(!v){say(b,'Nhập số tiền lớn hơn 0.','err');return}limit=v;say(b,'Đã lưu ngưỡng '+f(v)+'.','ok');guard()}
const guard1=guard;guard=function(){guard1();const v=i=>document.getElementById(i).value,over=+v('chi').replace(/\\D/g,'')>limit;$('#duyet').hidden=!over;
const t=document.querySelector('#TT-SCR-001>button.p');if(over&&!(v('au').length>=4&&v('ap').length>=6))t.disabled=true;
document.querySelector('#CA-SCR-006>button.p').disabled=!(v('op').length>=6&&v('cp').length>=6&&v('cp')===v('cp2'))};
$$('input[type=password]').forEach(i=>{const w=document.createElement('span');w.className='eye';i.before(w);const b=document.createElement('button');b.type='button';b.textContent='👁';b.setAttribute('aria-label','Xem hoặc ẩn mật khẩu');b.onclick=e=>{e.preventDefault();i.type=i.type==='password'?'text':'password'};w.append(i,b)});
guard();'''

exec(open('bang-chung/BA-05/v07.py', encoding='utf-8').read())
