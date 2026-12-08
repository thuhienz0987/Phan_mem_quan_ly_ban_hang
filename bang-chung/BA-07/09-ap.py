import io
p='tai-lieu/DOC-07-acceptance-criteria.md'
L=io.open(p,encoding='utf-8',newline='').read().split('\n')
def rep(i,old,new):
    assert old in L[i-1],(i,L[i-1]); L[i-1]=L[i-1].replace(old,new)
SRC='Đã khớp ở DOC-06 0.9 / DOC-19 0.13 (chủ quán quyết sửa 2026-12-08)'
# AC 108, 109 (dòng 5317, 5337), 110, 111 (5346, 5355)
rep(5317,'Chỉ Quản trị được cấp quyền.','Chỉ Quản trị làm được việc này.')
rep(5337,'Chỉ Quản trị được cấp quyền.','Chỉ Quản trị làm được việc này.')
rep(5346,'Chỉ Quản trị được cấp quyền.','Chỉ Quản trị làm được việc này.')
rep(5355,'Chỉ Quản trị được cấp quyền.','Chỉ Quản trị làm được việc này.')
# DON-AC-140
rep(2728,'"Bạn không có quyền làm việc này." (chữ: chờ câu hỏi 9)','"Chỉ Quản trị làm được việc này." (DOC-06 DON-FR-054, CA-FR-034)')
# comments
rep(945,'  # DOC-06 mục 3 ghi chữ khác ("Số không hợp lệ."): câu hỏi 1','  # Chữ khớp DOC-06 0.9 MENU-FR-009, DOC-19 0.13: câu hỏi 1')
rep(1001,'  # Giả định: DOC-19 chưa có chữ cho trường hợp thiếu bước làm, câu hỏi 1','  # Chữ khớp DOC-06 0.9 MENU-FR-009, DOC-19 0.13: câu hỏi 1')
rep(1129,'  # Chữ theo DOC-06 mục 3 (nhắc "giá" dù nguyên liệu không có giá), DOC-19 chưa có: câu hỏi 5','  # Chữ khớp DOC-06 0.9 MENU-FR-012, DOC-19 0.13: câu hỏi 5')
rep(1230,'  # Chữ theo DOC-06 mục 3; DOC-19 màn Công thức món chưa có: câu hỏi 6','  # Chữ khớp DOC-06 0.9 MENU-FR-014, DOC-19 0.13: câu hỏi 6')
rep(1272,'  # DOC-19 màn Bán hàng ghi lệnh Báo hết chỉ "Người có quyền" thấy, trái CR-013: câu hỏi 4','  # Báo hết mọi người đăng nhập thấy (CR-013), khớp DOC-19 0.13: câu hỏi 4')
rep(1355,'  # DOC-06 mục 3 ghi chữ khác ("Bạn không có quyền làm việc này."); AC theo DOC-19: câu hỏi 2','  # Chữ khớp DOC-06 0.9 MENU-FR-018, DOC-19 0.13: câu hỏi 2')
# header
rep(5,'| 0.1 | 2026-12-08 | Draft | BA-07 | mvp |','| 0.2 | 2026-12-08 | Draft | BA-07 | mvp |')
L[4]='| 0.1 | 2026-12-08 | Draft | BA-07 | mvp |\n'+L[4].replace('0.1','0.2') if False else L[4]
io.open(p,'w',encoding='utf-8',newline='').write('\n'.join(L))
