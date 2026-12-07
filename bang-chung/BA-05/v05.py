# Bản 0.5: đăng nhập bằng tài khoản + mật khẩu (CR-011). Được v04.py exec ở cuối.
USER = '<input id="{0}" class="user" maxlength="20" autocomplete="off" autocapitalize="characters" oninput="upper(this)">'
PW = '<input id="{0}" type="password" autocomplete="new-password" oninput="guard()">'
def lab(t, h): return f'<label>{t}{h}</label>'

s = get('CA-SCR-001')
s['md'] = 'Đăng nhập bằng tài khoản, mật khẩu và mở ca'
s['body'], n = re.subn(r'<label>Mã PIN<input[^>]*></label>', lambda m: lab('Tên tài khoản (4–20 ký tự)', USER.format('u')) + lab('Mật khẩu (ít nhất 6 ký tự)', PW.format('pw')), s['body'])
assert n == 1
s['body'] = s['body'].replace('Mã PIN không đúng.', 'Sai tên tài khoản hoặc mật khẩu.')
s['f'][0:1] = [('Tên tài khoản', 'Chữ, tự viết hoa', 'Có', '4–20 ký tự (gồm mốc)', 'CA-BR-008'), ('Mật khẩu', 'Ẩn ký tự', 'Có', 'Từ 6 ký tự (gồm mốc)', 'CA-BR-008')]
s['m'][0] = ('Sai tài khoản hoặc mật khẩu', 'Sai tên tài khoản hoặc mật khẩu.', 'lỗi', 'CA-BR-008')

s = get('CA-SCR-002')
s['md'] = 'Quản trị tạo, khoá tài khoản, đặt lại mật khẩu (hộp nổi: không)'.replace(' (hộp nổi: không)', '')
s['body'] = (tbl(['Tài khoản', 'Tên', 'Vai trò', 'Trạng thái', ''], ['CHUQUAN', 'Chủ quán', 'Quản trị', 'Hoạt động', ''],
        ['NHANVIENA', 'Nhân viên A', 'Nhân viên', 'Hoạt động', btn('Phân quyền', 'CA-SCR-003', p=False) + sub('Đặt lại mật khẩu', 'Nhập mật khẩu mới ở ô bên dưới.') + sub('Khoá', 'Đã khoá.')])
    + row(lab('Tên tài khoản (4–20)', USER.format('nu')), inp('Tên hiển thị'), sel('Vai trò', 'Nhân viên', 'Quản trị'))
    + row(lab('Mật khẩu (từ 6 ký tự)', PW.format('np')), lab('Nhập lại mật khẩu', PW.format('np2')))
    + '<button class="p" onclick="say(this,\'Đã tạo tài khoản.\',\'ok\')">Tạo tài khoản</button>')
s['f'] = [('Tên tài khoản', 'Chữ, tự viết hoa', 'Có', '4–20 ký tự (gồm mốc), không trùng', 'CA-BR-008'),
          ('Tên hiển thị', 'Chữ', 'Không', '', 'CA-BR-001'),
          ('Vai trò', 'Quản trị / Nhân viên', 'Có', 'Luôn còn ít nhất 1 Quản trị', 'CA-BR-003'),
          ('Mật khẩu, nhập lại', 'Ẩn ký tự (quản trị nhập)', 'Có', 'Từ 6 ký tự (gồm mốc), hai lần khớp', 'CA-BR-008')]
s['a'][0] = ('Tạo tài khoản', 'ACT-001', 'Tài khoản Hoạt động', 'CA-SCR-002')
s['a'].append(('Đặt lại mật khẩu', 'ACT-001', 'Đặt mật khẩu mới', 'CA-SCR-002'))
s['m'][0] = ('Sai quy tắc', 'Tên tài khoản 4–20 ký tự; mật khẩu từ 6 ký tự và hai lần phải khớp.', 'lỗi', 'CA-BR-008')

s = get('TT-SCR-001')
s['m'] = [(a, b.replace('nhập PIN', 'nhập tài khoản và mật khẩu'), c, d) for a, b, c, d in s['m']]

JS += '''
function upper(e){const p=e.selectionStart;e.value=e.value.toUpperCase();e.setSelectionRange(p,p);guard()}
const guard0=guard;guard=function(){guard0();const v=i=>document.getElementById(i).value,ok=(u,p)=>v(u).trim().length>=4&&v(p).length>=6;
const a=document.querySelector('#CA-SCR-001>button.p');a.disabled=a.disabled||!ok('u','pw');document.querySelector('#CA-SCR-002>button.p').disabled=!(ok('nu','np')&&v('np')===v('np2'))};
guard();'''

# ô tích cũ (class chk) đổi thành ô bấm tô nổi
for s in S:
    s['body'] = re.sub(r'<label class="chk"><input type="checkbox"( checked)?>(.*?)</label>',
                       lambda m: f'<label class="box"><input type="checkbox"{m[1] or ""}><span>{m[2]}</span></label> ', s['body'])

exec(open('bang-chung/BA-05/v06.py', encoding='utf-8').read())
