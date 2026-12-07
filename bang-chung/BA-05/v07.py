# Bản 0.8 (CR-013..023): báo hết / mở bán lại, in phiếu, mẫu phiếu, báo cáo ngày, tài khoản nhận, công thức tạm, topping, nhắc. Được v06.py exec ở cuối.
def addrows(i, f=(), a=(), m=()):
    s = get(i); s['f'] += list(f); s['a'] += list(a); s['m'] += list(m)

# CR-013: ai cũng báo hết, mở bán lại cần quyền
s = get('MENU-SCR-003')
s['ai'] = 'Báo hết: mọi người đăng nhập; mở bán lại: quản trị hoặc người có quyền (CA-BR-006)'
s['body'] = (tbl(['Tên', 'Loại', 'Trạng thái', ''], ['Trà vải', 'Món', 'Hết', btn('Mở bán lại', msg='Đã mở bán lại.', p=False) + sub('Mở bán lại (chưa có quyền)', 'Bạn không có quyền mở bán lại. Nhờ quản trị.', 'err')],
             ['Sữa tươi', 'Nguyên liệu', 'Còn', btn('Báo hết', msg='Đã báo hết.')]) + '<button onclick="go(\'DON-SCR-001\')">Đóng</button>')
s['f'] = [('Món hoặc nguyên liệu', 'Chọn', 'Có', 'Ai đăng nhập cũng báo hết được', 'MENU-BR-007')]
s['a'] = [('Báo hết', 'Mọi người đăng nhập', 'Ghi người, giờ', 'MENU-SCR-003'), ('Mở bán lại', 'Quản trị hoặc người có quyền', 'Bỏ trạng thái hết', 'MENU-SCR-003')]
s['m'] = [('Đã báo', 'Đã báo hết.', 'thành công', 'MENU-BR-007'), ('Không có quyền mở bán lại', 'Bạn không có quyền mở bán lại. Nhờ quản trị.', 'lỗi', 'MENU-UC-005 EF-1')]
s = get('CA-SCR-003')
assert 'Báo hết món' in s['body']
s['body'] = s['body'].replace('Báo hết món', 'Mở bán lại')

# CR-015: làm lại luôn bắt buộc lý do
JS = JS.replace("'Làm lại':{list:", "'Làm lại':{lock:true,list:")
assert "'Làm lại':{lock:true" in JS

# CR-019, CR-018: thu tiền có tài khoản nhận, in hoá đơn
swap('DON-SCR-002', '<label>Tiền khách đưa', '<fieldset id="acc" hidden><legend>Tài khoản nhận</legend>' + box('tknhan', ['Vietcombank •••7890', 'MB •••4321']) + '</fieldset><label>Tiền khách đưa')
swap('DON-SCR-002', '<button class="p" onclick="go(\'DON-SCR-003\')">', btn('In hoá đơn', msg='Đã gửi hoá đơn tới máy in.', p=False) + sub('In lại', 'Đã gửi hoá đơn có chữ In lại tới máy in.', 'ok')
     + sub('Thử khi máy in lỗi', 'Không in được: máy in không trả lời. Đơn vẫn lưu.', 'err') + '<button class="p" onclick="go(\'DON-SCR-003\')">')
addrows('DON-SCR-002', f=[('Tài khoản nhận', 'Ô chọn một', 'Khi chuyển khoản', 'Trong tối đa 3 tài khoản quản trị đã khai', 'TT-BR-002'),
                          ('In hoá đơn, In lại', 'Nút', 'Không', 'In theo mẫu; in lại có chữ "In lại"; in cả khi mất internet', 'DON-BR-009')],
        a=[('In hoá đơn', NV, 'Gửi máy in', 'DON-SCR-002'), ('In lại', NV, 'In lại có chữ In lại', 'DON-SCR-002')],
        m=[('Máy in không trả lời', 'Không in được: máy in không trả lời. Đơn vẫn lưu.', 'lỗi', 'DON-BR-009')])

# CR-016, CR-019: hàng chờ pha có in phiếu và công thức tạm
swap('DON-SCR-003', '<button class="p" onclick="say(this,\'Đã xong.\',\'ok\')">Xong</button>',
     '<div class="cfg"><b>Món thiếu công thức: ghi công thức tạm cho riêng dòng này</b>' + box('tamnl', ['Cà phê bột', 'Sữa đặc', 'Đá'], multi=True, on=())
     + '<input id="tamluong" inputmode="numeric" placeholder="Lượng (g hoặc ml)"><button onclick="say(this,\'Đã ghi công thức tạm cho dòng này. Không thêm vào menu.\',\'ok\')">Ghi công thức tạm</button></div>'
     + '<button onclick="say(this,\'Đã gửi phiếu pha tới máy in.\',\'ok\')">In phiếu pha</button><button class="p" onclick="say(this,\'Đã xong.\',\'ok\')">Xong</button>')
addrows('DON-SCR-003', f=[('Công thức tạm', 'Chọn nguyên liệu, nhập lượng', 'Khi món thiếu công thức', 'Chỉ cho dòng món này, không thêm vào menu', 'MENU-BR-002, KHO-BR-008'),
                          ('In phiếu pha', 'Nút', 'Không', 'In theo mẫu; máy in lỗi thì món vẫn ở hàng chờ', 'DON-BR-009')],
        a=[('Ghi công thức tạm', NV, 'Công thức dùng cho dòng này', 'DON-SCR-003'), ('In phiếu pha', NV, 'Gửi máy in', 'DON-SCR-003')],
        m=[('Máy in không trả lời', 'Không in được. Món vẫn ở hàng chờ.', 'lỗi', 'DON-BR-009')])

# CR-022: topping
swap('MENU-SCR-002', '<label>Các bước', '<fieldset class="cfg"><legend>Khai nguyên liệu</legend><div class="bar"><input placeholder="Tên nguyên liệu"><label class="box"><input type="checkbox"><span>Là topping (được thay khi thiếu)</span></label></div></fieldset><label>Các bước')
addrows('MENU-SCR-002', f=[('Dấu topping', 'Ô tích khi khai nguyên liệu', 'Không', 'Chỉ nguyên liệu có dấu mới được thay khi thiếu', 'DON-BR-008, KHO-BR-003')])

# CR-014: nhắc khi chốt ca, không chặn
swap('TT-SCR-002', '<p id="lechtxt">', '<div class="cfg" id="nhac"><b>Nhắc (không chặn chốt ca)</b><p>Còn nguyên liệu chưa báo cuối ngày kể từ lần báo trước.</p>'
     + '<button onclick="go(\'KHO-SCR-005\')">Báo ngay</button><button onclick="document.getElementById(\'nhac\').hidden=true">Bỏ qua</button></div><p id="lechtxt">')
addrows('TT-SCR-002', f=[('Nhắc báo cuối ngày, đối soát', 'Dòng nhắc; nút Báo ngay, Bỏ qua', '—', 'Không chặn chốt ca, không theo mốc ngày', 'KHO-BR-017')],
        m=[('Chưa báo cuối ngày', 'Còn nguyên liệu chưa báo kể từ lần báo trước. Báo ngay hoặc bỏ qua.', 'cảnh báo', 'KHO-BR-017')])
s = get('KHO-SCR-005')
s['body'] = '<p><b>Chưa báo kể từ lần báo trước: hôm qua.</b></p>' + s['body']

# TT-UC-005 (CR-018): tài khoản nhận chuyển khoản
scr('TT-SCR-004', 'Tài khoản nhận chuyển khoản', 'Khai tối đa 3 tài khoản nhận tiền (hộp nổi trên CA-SCR-002)', 'ACT-001', 'TT-UC-005',
 [('Ngân hàng', 'Chữ', 'Có', 'Không trống', 'TT-BR-002'), ('Số tài khoản', 'Số', 'Có', 'Không trống, không trùng', 'TT-BR-002'), ('Tên chủ tài khoản', 'Chữ', 'Có', 'Không trống', 'TT-BR-002')],
 [('Lưu', 'ACT-001', 'Ghi người, giờ, nội dung trước và sau', 'TT-SCR-004'), ('Sửa', 'ACT-001', 'Đưa dòng lên ô nhập', 'TT-SCR-004'), ('Bỏ tài khoản', 'ACT-001', 'Bỏ khỏi danh sách chọn (đề xuất)', 'TT-SCR-004'), ('Đóng', 'ACT-001', 'Về Tài khoản', 'CA-SCR-002')],
 [('Trống hoặc trùng', 'Ô trống hoặc tài khoản đã có.', 'lỗi', 'TT-UC-005 EF-2'), ('Đủ 3 tài khoản', 'Đã đủ 3 tài khoản. Hãy bỏ một tài khoản trước.', 'lỗi', 'TT-BR-002'), ('Lưu xong', 'Đã lưu tài khoản nhận.', 'thành công', 'TT-BR-002')],
 '<div id="acclist"></div>' + row(lab('Ngân hàng', '<input id="bk">'), lab('Số tài khoản', '<input id="stk" inputmode="numeric">'), lab('Tên chủ tài khoản', '<input id="ctk">'))
 + '<button class="p" onclick="saveAcc(this)">Lưu</button><button onclick="go(\'CA-SCR-002\')">Đóng</button>')
POP['TT-SCR-004'] = 'CA-SCR-002'
get('TT-SCR-004')['md'] += ' (hộp nổi trên CA-SCR-002)'
s = get('CA-SCR-002')
s['body'] += btn('Tài khoản nhận chuyển khoản', 'TT-SCR-004', p=False)
s['a'].append(('Tài khoản nhận chuyển khoản', 'ACT-001', 'Mở hộp khai tài khoản nhận', 'TT-SCR-004'))

# DON-UC-006 (CR-019): mẫu phiếu
scr('DON-SCR-005', 'Mẫu phiếu in', 'Sửa chữ cố định của hoá đơn và phiếu pha', 'ACT-001', 'DON-UC-006',
 [('Mẫu', 'Ô chọn một: Hoá đơn / Phiếu pha', 'Có', '', 'DON-BR-009'), ('Dòng chữ cố định', 'Chữ nhiều dòng', 'Không', 'Chỉ sửa chữ cố định, không sửa phần số liệu', 'DON-BR-009'), ('Xem trước', 'Khung khổ 80 mm', '—', 'Hiện lại khi sửa', 'DON-BR-009')],
 [('Lưu mẫu', 'ACT-001', 'Ghi người, giờ, nội dung trước và sau; áp cho phiếu in sau giờ lưu', 'DON-SCR-005'), ('Bỏ thay đổi', 'ACT-001', 'Giữ mẫu cũ', 'DON-SCR-005')],
 [('Lưu xong', 'Đã lưu mẫu. Áp cho phiếu in từ bây giờ.', 'thành công', 'DON-BR-009')],
 grp('Mẫu', box('mau', ['Hoá đơn', 'Phiếu pha'])) + '<div class="two"><div><label>Dòng chữ cố định (đầu phiếu)<textarea id="mautxt" rows="8" oninput="preview()"></textarea></label></div>'
 + '<div><b>Xem trước (khổ 80 mm)</b><pre id="mauview" class="paper"></pre></div></div>'
 + '<button class="p" onclick="saveTpl(this)">Lưu mẫu</button><button onclick="loadTpl()">Bỏ thay đổi</button>')

# TT-UC-004 (CR-017): báo cáo ngày
scr('TT-SCR-003', 'Báo cáo ngày', 'Xem số liệu cả ngày, gộp các ca đã chốt', AD, 'TT-UC-004',
 [('Ngày', 'Ô chọn một', 'Có', 'Chỉ các ca đã chốt có giờ mở trong ngày', 'TT-BR-006'), ('Số liệu', 'Chỉ xem', '—', 'Cộng từ báo cáo các ca', 'TT-BR-006')],
 [('Chọn ngày', AD, 'Hiện báo cáo ngày', 'TT-SCR-003')],
 [('Quán nghỉ', 'Không có ca (quán nghỉ).', 'cảnh báo', 'TT-UC-004 AF-1'), ('Còn ca mở', 'Ca chưa chốt, không cộng vào báo cáo.', 'cảnh báo', 'TT-UC-004 AF-2')],
 grp('Ngày', box('ngay', ['Hôm qua (2 ca)', 'Hôm kia (quán nghỉ)', 'Hôm nay (ca còn mở)'])) + '<div id="rep"></div>')

S.sort(key=lambda x: (x['i'] != 'CA-SCR-001', x['i'].split('-')[0] != 'DON', x['i']))
for g, l in NHOM:
    if g == 'Quản trị': l += ['DON-SCR-005', 'TT-SCR-003']

CSS += '''.paper{width:min(100%,302px);background:#fff;border:1px dashed #888;padding:8px;white-space:pre-wrap;font:12px/1.3 monospace;margin:4px 0}'''
JS += '''
let accs=[['Vietcombank','1234567890','Quán HIÊN'],['MB','0987654321','Quán HIÊN']];
function drawAcc(){$('#acclist').innerHTML='<div class="scroll"><table><tr><th>Ngân hàng</th><th>Số tài khoản</th><th>Chủ</th><th></th></tr>'+accs.map((a,i)=>`<tr><td data-l="Ngân hàng">${a[0]}</td><td data-l="Số tài khoản">${a[1]}</td><td data-l="Chủ">${a[2]}</td><td><button onclick="editAcc(${i})">Sửa</button><button onclick="delAcc(${i})">Bỏ</button></td></tr>`).join('')+'</table></div><small>Tối đa 3 tài khoản.</small>'}
function saveAcc(b){const v=i=>esc($(i).value.trim()),a=[v('#bk'),v('#stk'),v('#ctk')];if(a.some(x=>!x)||accs.some(x=>x[1]===a[1])){say(b,'Ô trống hoặc tài khoản đã có.','err');return}if(accs.length>=3){say(b,'Đã đủ 3 tài khoản. Hãy bỏ một tài khoản trước.','err');return}accs.push(a);['#bk','#stk','#ctk'].forEach(i=>$(i).value='');drawAcc();say(b,'Đã lưu tài khoản nhận.','ok')}
function editAcc(i){const a=accs.splice(i,1)[0];$('#bk').value=a[0];$('#stk').value=a[1];$('#ctk').value=a[2];drawAcc()}
function delAcc(i){accs.splice(i,1);drawAcc()}
const TPL={'Hoá đơn':'QUÁN HIÊN\\nMang Yang, Gia Lai\\nĐT: 09xx xxx xxx\\nCảm ơn quý khách!','Phiếu pha':'PHIẾU PHA\\nGhi chú: làm đúng công thức'};
const SYS={'Hoá đơn':'\\n--------------------\\n[Mã đơn, giờ, bàn]\\n[Các món, thành tiền]\\n[Tổng, cách trả, tiền thối]','Phiếu pha':'\\n--------------------\\n[Mã đơn, bàn hoặc mang đi]\\n[Món, lựa chọn, ghi chú]'};
const curT=()=>$('[name=mau]:checked').value;
function preview(){$('#mauview').textContent=$('#mautxt').value+SYS[curT()]}
function loadTpl(){$('#mautxt').value=TPL[curT()];preview()}
function saveTpl(b){TPL[curT()]=$('#mautxt').value;say(b,'Đã lưu mẫu. Áp cho phiếu in từ bây giờ.','ok')}
$$('[name=mau]').forEach(e=>e.onchange=loadTpl);loadTpl();drawAcc();
$$('[name=cachtra]').forEach(e=>e.addEventListener('change',()=>{const c=$('[name=cachtra]:checked').value;$('#acc').hidden=!['Chuyển khoản (VietQR)','Kết hợp'].includes(c)}));
const tb=r=>'<div class="scroll"><table><tr><th>Mục</th><th>Số liệu</th></tr>'+r.map(x=>`<tr><td data-l="Mục">${x[0]}</td><td data-l="Số liệu">${x[1]}</td></tr>`).join('')+'</table></div>';
function rep(){const i=[...$$('[name=ngay]')].findIndex(e=>e.checked),R=$('#rep');
const all=tb([['Số đơn','38'],['Doanh thu','1.240.000đ'],['Theo hình thức','Tại quán 910.000đ · Mang đi 330.000đ'],['Theo cách trả','Tiền mặt 760.000đ · Chuyển khoản 480.000đ'],['Doanh thu theo món','Cà phê sữa 15 ly 375.000đ · Trà đào 9 ly 270.000đ · …'],['Giá gốc món tặng','45.000đ'],['Khoản chi','120.000đ'],['Lệch quỹ','−10.000đ'],['Chuyển khoản cần kiểm','1 khoản']]);
R.innerHTML=i===0?all+'<small>Cộng từ 2 ca đã chốt.</small>':i===1?'<p><b>Không có ca (quán nghỉ).</b></p>':'<p><b>Ca 2 chưa chốt, không cộng vào báo cáo.</b></p>'+tb([['Số đơn','12'],['Doanh thu','360.000đ'],['Khoản chi','0đ'],['Lệch quỹ','0đ']])+'<small>Chỉ cộng ca 1 đã chốt.</small>'}
$$('[name=ngay]').forEach(e=>e.onchange=rep);rep();
guard();'''

exec(open('bang-chung/BA-05/v08.py', encoding='utf-8').read())
