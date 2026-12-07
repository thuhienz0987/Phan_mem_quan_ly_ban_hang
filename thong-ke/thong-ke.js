#!/usr/bin/env node
// Thống kê từ dữ liệu thật, không đếm thủ công. Chạy: node thong-ke/thong-ke.js
// 1. Bảng việc: đọc mọi dang-lam.md (gốc + ghi-chu/nhanh/**), cột ID | Việc | AI | Duyệt | Cần trước | Ghi chú
//    → đếm theo nhánh, tìm việc bị chặn, cảnh báo việc [ok] nên trả lại.
//    Quy tắc phụ thuộc: một việc trong "Cần trước" chỉ được coi là đã xong khi AI = xong VÀ Duyệt = ok
//    (xong nhưng chưa duyệt hoặc ↩ trả lại vẫn chặn việc phụ thuộc).
// 2. Biến ánh xạ: thong-ke/anh-xa.json, mỗi biến = { ten, mo_ta, nguon (glob), dem (regex theo dòng) }
// Kết quả: thong-ke/ket-qua.json + bảng tổng hợp trong dang-lam.md gốc.
'use strict';
const fs = require('fs');
const path = require('path');
const { phanTichTruyVet, ghiMaTran } = require('./truy-vet.js');
const { lapKeHoach } = require('./ke-hoach.js');

const GOC = path.resolve(__dirname, '..');
const ANH_XA = path.join(__dirname, 'anh-xa.json');
const KET_QUA = path.join(__dirname, 'ket-qua.json');
const DANG_LAM = path.join(GOC, 'dang-lam.md');
const THU_MUC_NHANH = path.join(GOC, 'ghi-chu', 'nhanh');
const BO_QUA = new Set(['node_modules', '.git']);
const DAU_DAU = '<!-- thong-ke:bat-dau -->';
const DAU_CUOI = '<!-- thong-ke:ket-thuc -->';

// ---------- tiện ích ----------
function duyet(thuMuc) {
  if (!fs.existsSync(thuMuc)) return [];
  const kq = [];
  for (const muc of fs.readdirSync(thuMuc, { withFileTypes: true })) {
    if (BO_QUA.has(muc.name)) continue;
    const p = path.join(thuMuc, muc.name);
    if (muc.isDirectory()) kq.push(...duyet(p));
    else kq.push(p);
  }
  return kq;
}
const tuongDoi = (p) => path.relative(GOC, p).split(path.sep).join('/');
const docFile = (p) => fs.readFileSync(p, 'utf8');
// bỏ dấu, chữ thường: "Đang làm" -> "dang lam"
const chuan = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/gi, 'd').toLowerCase().trim();

function globSangRegex(glob) {
  let s = '';
  for (let i = 0; i < glob.length; i++) {
    const c = glob[i];
    if (c === '*') {
      if (glob[i + 1] === '*') {
        i++;
        if (glob[i + 1] === '/') { i++; s += '(?:.*/)?'; } else s += '.*';
      } else s += '[^/]*';
    } else if (c === '?') s += '[^/]';
    else s += c.replace(/[.+^${}()|[\]\\]/g, '\\$&');
  }
  return new RegExp('^' + s + '$');
}

// ---------- 1. bảng việc ----------
const TRANG_THAI_AI = { 'chua lam': 'chua_lam', 'chua': 'chua_lam', '': 'chua_lam', 'dang lam': 'dang_lam', 'dang': 'dang_lam', 'xong': 'xong', 'cho': 'cho' };

function trangThaiDuyet(s) {
  const c = chuan(s);
  if (c === '') return 'chua_duyet';
  if (c === 'ok' || c === '[ok]') return 'ok';
  if (c.includes('tra lai') || s.includes('↩')) return 'tra_lai';
  return null;
}

function nhanhCuaFile(p) {
  if (path.resolve(p) === DANG_LAM) return 'chung';
  return path.relative(THU_MUC_NHANH, p).split(path.sep)[0];
}

const tachO = (dong) => dong.trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map((o) => o.trim());

function docBangViec(file, canhBao) {
  const viec = [];
  let cot = null;
  docFile(file).split(/\r?\n/).forEach((dong, i) => {
    if (!dong.trim().startsWith('|')) { cot = null; return; }
    const o = tachO(dong);
    if (o.every((x) => /^:?-{3,}:?$/.test(x))) return; // dòng kẻ
    if (!cot) {
      const ten = o.map(chuan);
      if (ten.includes('id') && ten.includes('ai') && ten.includes('duyet')) cot = Object.fromEntries(ten.map((t, j) => [t, j]));
      return;
    }
    const lay = (k) => (cot[k] !== undefined ? o[cot[k]] || '' : '');
    const id = lay('id');
    if (!id) return;
    const viTri = `${tuongDoi(file)}:${i + 1}`;
    const ai = TRANG_THAI_AI[chuan(lay('ai'))];
    const duyetTT = trangThaiDuyet(lay('duyet'));
    if (!ai) canhBao.push(`${id} (${viTri}): cột AI "${lay('ai')}" không hợp lệ (chưa làm / đang làm / xong / chờ)`);
    if (!duyetTT) canhBao.push(`${id} (${viTri}): cột Duyệt "${lay('duyet')}" không hợp lệ (trống / ok / ↩ trả lại)`);
    viec.push({
      id, viec: lay('viec'), ai: ai || 'chua_lam', duyet: duyetTT || 'chua_duyet',
      can_truoc: lay('can truoc').split(/[,\s]+/).filter(Boolean),
      ghi_chu: lay('ghi chu'), nhanh: nhanhCuaFile(file), vi_tri: viTri,
    });
  });
  return viec;
}

function phanTichViec() {
  const canhBao = [];
  const files = [DANG_LAM, ...duyet(THU_MUC_NHANH).filter((p) => path.basename(p) === 'dang-lam.md')].filter((p) => fs.existsSync(p));
  const tatCa = files.flatMap((f) => docBangViec(f, canhBao));

  const theoId = {};
  for (const v of tatCa) {
    if (theoId[v.id]) canhBao.push(`${v.id}: trùng ID (${theoId[v.id].vi_tri} và ${v.vi_tri})`);
    else theoId[v.id] = v;
  }
  for (const v of tatCa) {
    v.cho_viec = []; // các việc cần trước chưa xong
    for (const dep of v.can_truoc) {
      const d = theoId[dep];
      if (!d) { canhBao.push(`${v.id}: "Cần trước" trỏ tới ${dep} không tồn tại`); continue; }
      if (d.ai !== 'xong' || d.duyet !== 'ok') v.cho_viec.push(dep);
    }
    v.bi_chan = v.ai !== 'xong' && v.cho_viec.length > 0;
    if (v.duyet === 'ok' && v.ai !== 'xong') canhBao.push(`${v.id}: đã ok nhưng AI chưa đánh "xong"`);
    if (v.duyet === 'ok' && v.cho_viec.length) canhBao.push(`${v.id}: đã ok nhưng việc cần trước chưa được duyệt ok (${v.cho_viec.join(', ')}) → nên trả lại cho người dùng, nêu lý do`);
  }
  return { tatCa, canhBao };
}

function demTheoNhanh(tatCa) {
  const nhanh = { chung: null };
  if (fs.existsSync(THU_MUC_NHANH)) {
    for (const m of fs.readdirSync(THU_MUC_NHANH, { withFileTypes: true })) if (m.isDirectory()) nhanh[m.name] = null;
  }
  const rong = () => ({ tong: 0, chua_lam: 0, dang_lam: 0, cho: 0, xong_cho_duyet: 0, ok: 0, tra_lai: 0, bi_chan: 0 });
  for (const k of Object.keys(nhanh)) nhanh[k] = rong();
  for (const v of tatCa) {
    const s = (nhanh[v.nhanh] ||= rong());
    s.tong++;
    if (v.duyet === 'ok') s.ok++;
    else if (v.duyet === 'tra_lai') s.tra_lai++;
    else if (v.ai === 'xong') s.xong_cho_duyet++;
    else s[v.ai]++;
    if (v.bi_chan) s.bi_chan++;
  }
  return nhanh;
}

// ---------- 2. biến ánh xạ ----------
function tinhBien(tatCaFile, m) {
  const re = globSangRegex(m.nguon);
  const files = tatCaFile.filter((p) => re.test(tuongDoi(p)));
  const mau = new RegExp(m.dem, 'gm');
  let tong = 0;
  const chiTiet = {};
  for (const f of files) {
    const n = (docFile(f).match(mau) || []).length;
    if (n) chiTiet[tuongDoi(f)] = n;
    tong += n;
  }
  return { gia_tri: tong, mo_ta: m.mo_ta || '', nguon: m.nguon, so_file: files.length, chi_tiet: chiTiet, canh_bao: files.length ? null : `không có file nào khớp "${m.nguon}"` };
}

// ---------- ghi kết quả ----------
function capNhatDangLam(nhanh, tatCa, canhBao, truyVet, lamNgay) {
  if (!fs.existsSync(DANG_LAM)) return false;
  const lienKet = (ten) => (ten === 'chung' ? '#việc-chung' : `ghi-chu/nhanh/${ten}/dang-lam.md`);
  const d = [
    '| Nhánh | Chưa làm | Đang làm | Chờ | Xong, chờ duyệt | Đã ok | Trả lại | Bị chặn |',
    '|---|---:|---:|---:|---:|---:|---:|---:|',
  ];
  for (const [ten, s] of Object.entries(nhanh)) d.push(`| [${ten}](${lienKet(ten)}) | ${s.chua_lam} | ${s.dang_lam} | ${s.cho} | ${s.xong_cho_duyet} | ${s.ok} | ${s.tra_lai} | ${s.bi_chan} |`);
  const choDuyet = tatCa.filter((v) => v.ai === 'xong' && v.duyet === 'chua_duyet').map((v) => v.id);
  const biChan = tatCa.filter((v) => v.bi_chan).map((v) => `${v.id} (chờ ${v.cho_viec.join(', ')})`);
  d.push('', `**Chờ người dùng duyệt:** ${choDuyet.join(', ') || 'không có'}`);
  d.push(`**Bị chặn:** ${biChan.join('; ') || 'không có'}`);
  d.push(`**Làm được ngay:** ${lamNgay.join(', ') || 'không có'}`);
  d.push(truyVet.co_tai_lieu
    ? `**Truy vết:** ${truyVet.loi.length} lỗi, ${truyVet.canh_bao.length} cảnh báo — xem ${truyVet.thu_muc}/ma-tran-truy-vet.md`
    : `**Truy vết:** chưa có tài liệu dự án (${truyVet.thu_muc}/)`);
  d.push(`**Cảnh báo:** ${canhBao.length ? '' : 'không có'}`);
  for (const c of canhBao) d.push(`- ⚠ ${c}`);
  const kq = ghepBang(docFile(DANG_LAM), d);
  fs.writeFileSync(DANG_LAM, kq.noiDung);
  if (kq.lyDo) console.log(`Đã phục hồi bảng tổng hợp trong dang-lam.md (${kq.lyDo})`);
  return true;
}

// Ghép khối tổng hợp vào nội dung dang-lam.md. Chuẩn (đúng 1 cặp dấu): thay trong cặp.
// Mất/lệch/trùng dấu: tự phục hồi quanh tiêu đề "## Tổng hợp", không đụng phần ngoài vùng thay.
function ghepBang(nd, dongBang) {
  const crlf = (nd.match(/\r\n/g) || []).length;
  const lf = (nd.match(/\n/g) || []).length;
  const eol = crlf * 2 > lf ? '\r\n' : '\n';
  const bang = `${DAU_DAU}${eol}${dongBang.join(eol)}${eol}${DAU_CUOI}`;
  const TIEU_DE = '## Tổng hợp (thong-ke.js tự điền, không sửa tay)';
  const dong = nd.match(/[^\n]*\n|[^\n]+$/g) || [];
  const reDau = /^\s*<!--\s*thong-ke:bat-dau\s*-->\s*$/;
  const reCuoi = /^\s*<!--\s*thong-ke:ket-thuc\s*-->\s*$/;
  const cap = []; // cặp [dòng đầu, dòng cuối]
  const le = []; // dấu lẻ
  let mo = null, nDau = 0, nCuoi = 0;
  dong.forEach((l, i) => {
    if (reDau.test(l)) { nDau++; if (mo !== null) le.push(mo); mo = i; }
    else if (reCuoi.test(l)) { nCuoi++; if (mo !== null) { cap.push([mo, i]); mo = null; } else le.push(i); }
  });
  if (mo !== null) le.push(mo);
  const h = dong.findIndex((l) => /^##\s+Tổng hợp/.test(l.trim().normalize('NFC')));
  let z = dong.length; // hết vùng dưới tiêu đề
  if (h !== -1) for (let i = h + 1; i < dong.length; i++) if (/^#{1,2}\s/.test(dong[i].trim())) { z = i; break; }
  let giu = null; // cặp giữ lại
  if (h !== -1) {
    let k = h + 1;
    while (k < z && dong[k].trim() === '') k++;
    giu = cap.find((c) => c[0] === k) || null;
  } else giu = cap[0] || null;
  const a = nd.indexOf(DAU_DAU);
  const b = nd.indexOf(DAU_CUOI);
  if (a !== -1 && b > a && nd.indexOf(DAU_DAU, a + 1) === -1 && nd.indexOf(DAU_CUOI, b + 1) === -1 && (h === -1 || giu)) {
    return { noiDung: nd.slice(0, a) + bang + nd.slice(b + DAU_CUOI.length), lyDo: null };
  }
  let lyDo;
  if (nDau === 0 && nCuoi === 0) lyDo = h === -1 ? 'chưa có mục Tổng hợp, thêm mới' : 'mất cả hai dấu';
  else if (nDau === 0) lyDo = 'mất dấu bắt đầu';
  else if (nCuoi === 0) lyDo = 'mất dấu kết thúc';
  else if (!cap.length) lyDo = 'hai dấu sai thứ tự';
  else if (cap.length > 1 || le.length) lyDo = 'có nhiều cặp dấu';
  else if (!giu) lyDo = 'bảng nằm sai chỗ so với tiêu đề Tổng hợp';
  else lyDo = 'dấu bị đổi dạng';
  if (h === -1 && !giu) return { noiDung: nd.trimEnd() + eol + eol + TIEU_DE + eol + bang + eol, lyDo };
  const xoa = new Set(le);
  for (const c of cap) if (c !== giu) for (let i = c[0]; i <= c[1]; i++) xoa.add(i);
  const ra = [];
  if (giu) {
    const cuoiCap = dong[giu[1]].match(/\r?\n$/);
    for (let i = 0; i < dong.length; i++) {
      if (i === giu[0]) ra.push(bang + (cuoiCap ? cuoiCap[0] : ''));
      if (i >= giu[0] && i <= giu[1]) continue;
      if (!xoa.has(i)) ra.push(dong[i]);
    }
  } else {
    for (let i = 0; i < dong.length; i++) {
      if (i > h && i < z) continue;
      if (!xoa.has(i)) ra.push(dong[i]);
      if (i === h) {
        if (!dong[i].endsWith('\n')) ra[ra.length - 1] += eol;
        ra.push(eol + bang + eol + (z < dong.length ? eol : ''));
      }
    }
  }
  return { noiDung: ra.join('').replace(/\s+$/, '') + eol, lyDo };
}

function chay() {
  const { tatCa, canhBao } = phanTichViec();
  const nhanh = demTheoNhanh(tatCa);
  const anhXa = JSON.parse(docFile(ANH_XA));
  const tatCaFile = duyet(GOC);
  const bien = {};
  for (const m of anhXa.bien) bien[m.ten] = tinhBien(tatCaFile, m);

  const truyVet = phanTichTruyVet(GOC);
  ghiMaTran(GOC, truyVet);

  fs.writeFileSync(KET_QUA, JSON.stringify({ cap_nhat: new Date().toISOString(), nhanh, canh_bao: canhBao, viec: tatCa, bien, truy_vet: truyVet }, null, 2) + '\n');
  const daCapNhat = capNhatDangLam(nhanh, tatCa, canhBao, truyVet, lapKeHoach(GOC, tatCa).dot1.map((v) => v.id));

  console.log('NHÁNH       chưa làm / đang làm / chờ / xong-chờ-duyệt / ok / trả lại / bị chặn');
  for (const [ten, s] of Object.entries(nhanh)) console.log(`  ${ten.padEnd(9)} ${[s.chua_lam, s.dang_lam, s.cho, s.xong_cho_duyet, s.ok, s.tra_lai, s.bi_chan].join(' / ')}`);
  console.log('BIẾN');
  for (const [ten, v] of Object.entries(bien)) console.log(`  ${ten} = ${v.gia_tri}${v.canh_bao ? '  ⚠ ' + v.canh_bao : ''}`);
  console.log(`CẢNH BÁO: ${canhBao.length}`);
  for (const c of canhBao) console.log(`  ⚠ ${c}`);
  if (truyVet.co_tai_lieu) {
    console.log(`TRUY VẾT: ${truyVet.loi.length} lỗi, ${truyVet.canh_bao.length} cảnh báo (chi tiết: node thong-ke/truy-vet.js)`);
    for (const l of truyVet.loi) console.log(`  ✗ [${l.ma}]${l.id ? ' ' + l.id : ''}: ${l.thong_bao}`);
  } else console.log(`TRUY VẾT: chưa có tài liệu dự án (${truyVet.thu_muc}/)`);
  console.log(`Đã ghi ${tuongDoi(KET_QUA)}${daCapNhat ? ' và cập nhật dang-lam.md' : ''}`);
}

if (require.main === module) chay();
module.exports = { GOC, phanTichViec, demTheoNhanh, chuan };
