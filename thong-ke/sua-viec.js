#!/usr/bin/env node
// Sửa một dòng việc theo ID trong mọi dang-lam.md (gốc + ghi-chu/nhanh/**), rồi chạy lại thong-ke.js.
// Dùng: node thong-ke/sua-viec.js <ID> [ai=<giá trị>] [duyet=<giá trị>] [ghi_chu=<text>] [them_ghi_chu=<text>]
//   ai: chưa làm | đang làm | xong | chờ
//   duyet: ok | trả lại (hoặc "tra lai") | trống (hoặc "" / "trong")
//   ghi_chu: thay cả ô Ghi chú; them_ghi_chu: nối thêm vào Ghi chú, ngăn cách bằng "; "
// Các ô và nội dung file khác giữ nguyên từng byte, chỉ dòng được sửa bị đổi.
'use strict';
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const GOC = path.resolve(__dirname, '..');
const DANG_LAM = path.join(GOC, 'dang-lam.md');
const THU_MUC_NHANH = path.join(GOC, 'ghi-chu', 'nhanh');
const BO_QUA = new Set(['node_modules', '.git']);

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
const chuan = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/gi, 'd').toLowerCase().trim();
const tachO = (dong) => dong.trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map((o) => o.trim());

function loi(msg) {
  console.error('Lỗi: ' + msg);
  process.exit(1);
}

const AI_HOP_LE = ['chưa làm', 'đang làm', 'xong', 'chờ'];

function chuanHoaAi(giaTri) {
  const c = chuan(giaTri);
  const tim = AI_HOP_LE.find((x) => chuan(x) === c);
  if (!tim) loi(`ai="${giaTri}" không hợp lệ. Chỉ nhận: ${AI_HOP_LE.join(' / ')}`);
  return tim;
}

function chuanHoaDuyet(giaTri) {
  const c = chuan(giaTri);
  if (c === '' || c === 'trong') return '';
  if (c === 'ok' || c === '[ok]') return 'ok';
  if (c === 'tra lai' || c === '↩ tra lai' || c === '↩tra lai') return '↩ trả lại';
  return loi(`duyet="${giaTri}" không hợp lệ. Chỉ nhận: ok / ↩ trả lại (hoặc "tra lai") / trống (hoặc "trong")`);
}

function docThamSo(argv) {
  const [id, ...con] = argv;
  if (!id || id.includes('=')) loi('thiếu ID. Dùng: node thong-ke/sua-viec.js <ID> [ai=...] [duyet=...] [ghi_chu=...] [them_ghi_chu=...]');
  const ts = {};
  for (const a of con) {
    const i = a.indexOf('=');
    if (i === -1) loi(`tham số "${a}" sai dạng, cần khoá=giá trị`);
    const k = a.slice(0, i);
    const v = a.slice(i + 1);
    if (!['ai', 'duyet', 'ghi_chu', 'them_ghi_chu'].includes(k)) loi(`khoá "${k}" không được hỗ trợ (ai, duyet, ghi_chu, them_ghi_chu)`);
    ts[k] = v;
  }
  if (!Object.keys(ts).length) loi('không có gì để sửa: cần ít nhất một trong ai, duyet, ghi_chu, them_ghi_chu');
  if ('ghi_chu' in ts && 'them_ghi_chu' in ts) loi('không dùng ghi_chu và them_ghi_chu cùng lúc');
  if ('ai' in ts) ts.ai = chuanHoaAi(ts.ai);
  if ('duyet' in ts) ts.duyet = chuanHoaDuyet(ts.duyet);
  for (const k of ['ghi_chu', 'them_ghi_chu']) if (k in ts && /[\r\n]/.test(ts[k])) loi(`${k} không được chứa xuống dòng`);
  for (const k of ['ghi_chu', 'them_ghi_chu']) if (k in ts && ts[k].includes('|')) loi(`${k} không được chứa ký tự "|" (sẽ làm vỡ bảng)`);
  return { id, ts };
}

// tìm mọi dòng có ID khớp trong các bảng có cột ID, AI, Duyệt
function timViec(id) {
  const files = [DANG_LAM, ...duyet(THU_MUC_NHANH).filter((p) => path.basename(p) === 'dang-lam.md')].filter((p) => fs.existsSync(p));
  const kq = [];
  for (const file of files) {
    const nd = fs.readFileSync(file, 'utf8');
    const dongs = nd.split('\n'); // giữ \r ở cuối dòng nếu CRLF
    let cot = null;
    dongs.forEach((dong, i) => {
      if (!dong.trim().startsWith('|')) { cot = null; return; }
      const o = tachO(dong);
      if (o.every((x) => /^:?-{3,}:?$/.test(x))) return;
      if (!cot) {
        const ten = o.map(chuan);
        if (ten.includes('id') && ten.includes('ai') && ten.includes('duyet')) cot = Object.fromEntries(ten.map((t, j) => [t, j]));
        return;
      }
      if (o[cot.id] === id) kq.push({ file, dongs, i, cot, o, nd });
    });
  }
  return kq;
}

function chay() {
  const { id, ts } = docThamSo(process.argv.slice(2));
  const tim = timViec(id);
  if (!tim.length) loi(`không tìm thấy việc có ID "${id}"`);
  if (tim.length > 1) loi(`ID "${id}" xuất hiện ${tim.length} lần: ${tim.map((t) => `${tuongDoi(t.file)}:${t.i + 1}`).join(', ')}`);
  const { file, dongs, i, cot, o } = tim[0];
  if ((('ghi_chu' in ts) || ('them_ghi_chu' in ts)) && cot['ghi chu'] === undefined) loi('bảng này không có cột Ghi chú');

  const cu = dongs[i];
  const moi = o.slice();
  if ('ai' in ts) moi[cot.ai] = ts.ai;
  if ('duyet' in ts) moi[cot.duyet] = ts.duyet;
  if ('ghi_chu' in ts) moi[cot['ghi chu']] = ts.ghi_chu.trim();
  if ('them_ghi_chu' in ts) {
    const hienCo = moi[cot['ghi chu']] || '';
    moi[cot['ghi chu']] = hienCo ? `${hienCo}; ${ts.them_ghi_chu.trim()}` : ts.them_ghi_chu.trim();
  }
  const cr = cu.endsWith('\r') ? '\r' : '';
  const thuT = cu.match(/^\s*/)[0];
  const dongMoi = thuT + '|' + moi.map((x) => (x ? ' ' + x + ' ' : ' ')).join('|') + '|' + cr;
  dongs[i] = dongMoi;
  fs.writeFileSync(file, dongs.join('\n'));

  console.log(`${tuongDoi(file)}:${i + 1}`);
  console.log('Cũ: ' + cu.replace(/\r$/, ''));
  console.log('Mới: ' + dongMoi.replace(/\r$/, ''));
  console.log('');
  const kq = execFileSync(process.execPath, [path.join(__dirname, 'thong-ke.js')], { encoding: 'utf8' });
  process.stdout.write(kq);
}

chay();
