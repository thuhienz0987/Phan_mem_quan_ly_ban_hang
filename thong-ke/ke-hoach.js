#!/usr/bin/env node
// Lập kế hoạch các đợt việc từ cột "Cần trước". Chạy: node thong-ke/ke-hoach.js [--json] [--nhanh BA,DEV]
// Định nghĩa: XONG = AI xong VÀ Duyệt ok · CHỜ DUYỆT = AI xong, Duyệt trống · TRẢ LẠI = Duyệt "↩ trả lại" (làm lại)
//   MỞ = mọi việc chưa XONG. Đợt 1 = việc chưa làm / trả lại mà mọi việc cần trước đã XONG.
//   Các đợt sau: xếp tầng giả định mọi việc rồi sẽ XONG (việc chờ duyệt coi như xong sau khi duyệt).
// Dùng lại phanTichViec của thong-ke.js (không lặp logic đọc bảng). Gốc dự án lấy từ vị trí file này.
'use strict';
const path = require('path');

const GOC = path.resolve(__dirname, '..');
const MO_HINH = ['Haiku', 'Sonnet', 'Opus'];
const RE_FILE = /(?<![\w./-])(?:[\w.-]+\/)*[\w.-]+\.(?:md|js|json|yaml|yml)(?![\w-])/g;

const laXong = (v) => v.ai === 'xong' && v.duyet === 'ok';
const laChoDuyet = (v) => v.ai === 'xong' && v.duyet === 'chua_duyet';
const laTraLai = (v) => v.duyet === 'tra_lai';
const cat = (s, n) => (s.length > n ? s.slice(0, n - 1).trimEnd() + '…' : s);

function moHinh(v) {
  const t = `${v.ghi_chu} ${v.viec}`;
  const co = MO_HINH.filter((m) => new RegExp(m, 'i').test(t));
  return co.length ? co.join('/') : 'chưa ghi';
}

function duongDan(v) {
  const kq = new Set();
  for (const m of `${v.ghi_chu} ${v.viec}`.matchAll(RE_FILE)) kq.add(m[0].replace(/^\.\//, ''));
  return [...kq];
}

const coDir = (p) => p.includes('/');
const base = (p) => p.split('/').pop();
// hai đường dẫn trùng nhau: bằng nhau, hoặc một bên không có thư mục và trùng tên file
const trung = (a, b) => a === b || ((!coDir(a) || !coDir(b)) && base(a) === base(b));

// gốc: thư mục gốc dự án (ghi lại trong kết quả); tatCa: danh sách việc (bỏ trống thì đọc bằng phanTichViec)
function lapKeHoach(goc, tatCa) {
  if (!tatCa) tatCa = require('./thong-ke.js').phanTichViec().tatCa;
  const theoId = {};
  for (const v of tatCa) if (!theoId[v.id]) theoId[v.id] = v;
  const loi = [];

  // --- kiểm tra: thiếu ID cần trước, vòng phụ thuộc ---
  const loai = new Set();
  for (const v of tatCa) {
    for (const d of v.can_truoc) if (!theoId[d]) { loi.push(`${v.id}: "Cần trước" trỏ tới ${d} không tồn tại`); loai.add(v.id); }
  }
  const mau = {}; // 1 = đang duyệt, 2 = xong
  const ngan = [];
  const dfs = (id) => {
    mau[id] = 1; ngan.push(id);
    for (const d of theoId[id].can_truoc) {
      if (!theoId[d]) continue;
      if (mau[d] === 1) {
        const chu = ngan.slice(ngan.indexOf(d)).concat(d);
        loi.push(`Vòng phụ thuộc: ${chu.join(' → ')}`);
        for (const x of chu) loai.add(x);
      } else if (!mau[d]) dfs(d);
    }
    ngan.pop(); mau[id] = 2;
  };
  for (const id of Object.keys(theoId)) if (!mau[id]) dfs(id);

  // việc phụ thuộc (gián tiếp) vào việc lỗi cũng không xếp được
  const biLoai = (id, thay = new Set()) => {
    if (loai.has(id)) return true;
    if (thay.has(id)) return false;
    thay.add(id);
    return theoId[id].can_truoc.some((d) => theoId[d] && biLoai(d, thay));
  };

  const mo = tatCa.filter((v) => !laXong(v));
  const khongXep = mo.filter((v) => biLoai(v.id));
  for (const v of khongXep) if (!loai.has(v.id)) loi.push(`${v.id}: không xếp được vì phụ thuộc vào việc bị lỗi ở trên`);
  const xep = mo.filter((v) => !biLoai(v.id));

  // --- tầng ---
  const sanSang = (v) => v.can_truoc.every((d) => laXong(theoId[d]));
  const tang = {};
  const tinh = (v) => {
    if (tang[v.id] !== undefined) return tang[v.id];
    if (laChoDuyet(v)) return (tang[v.id] = 0); // coi như xong sau khi duyệt
    let t;
    if (sanSang(v)) t = 1;
    else {
      const m = Math.max(...v.can_truoc.map((d) => (laXong(theoId[d]) ? 0 : tinh(theoId[d]))));
      t = Math.max(2, m + 1);
    }
    return (tang[v.id] = t);
  };
  for (const v of xep) tinh(v);

  const thongTin = (v) => ({
    id: v.id, nhanh: v.nhanh, ai: v.ai, duyet: v.duyet, viec: v.viec, mo_hinh: moHinh(v),
    can_truoc_chua_xong: v.can_truoc.filter((d) => !laXong(theoId[d])), ghi_chu: v.ghi_chu,
  });

  const dangLam = xep.filter((v) => v.ai === 'dang_lam' && !laChoDuyet(v)).map(thongTin);
  const dot1 = xep.filter((v) => sanSang(v) && !laChoDuyet(v) && v.ai !== 'dang_lam' && (v.ai === 'chua_lam' || laTraLai(v))).map(thongTin);
  const sanSangCho = xep.filter((v) => v.ai === 'cho' && !laTraLai(v) && sanSang(v)).map((v) => ({ ...thongTin(v), dieu_kien: v.ghi_chu }));

  const choDuyet = tatCa.filter(laChoDuyet).map((v) => {
    const mo2 = new Set();
    const lan = (id) => {
      for (const w of tatCa) if (!mo2.has(w.id) && !laXong(w) && w.can_truoc.includes(id)) { mo2.add(w.id); lan(w.id); }
    };
    lan(v.id);
    return { ...thongTin(v), mo_khoa: [...mo2].sort((x, y) => x.localeCompare(y, 'en', { numeric: true })) };
  }).sort((a, b) => b.mo_khoa.length - a.mo_khoa.length || a.id.localeCompare(b.id));

  const soTang = Math.max(1, ...xep.filter((v) => !laChoDuyet(v)).map((v) => tang[v.id]));
  const cacDot = [];
  for (let k = 2; k <= soTang; k++) {
    const ds = xep.filter((v) => !laChoDuyet(v) && tang[v.id] === k).map((v) => ({
      ...thongTin(v), cho: v.ai === 'cho', cho_viec: v.can_truoc.filter((d) => !laXong(theoId[d])),
    }));
    if (ds.length) cacDot.push({ dot: k, viec: ds });
  }

  // --- cảnh báo cùng sửa một file trong một đợt ---
  const canhBao = [];
  const nhomDot = [{ dot: 1, ids: xep.filter((v) => tang[v.id] === 1 && !laChoDuyet(v)).map((v) => v.id) }];
  for (const d of cacDot) nhomDot.push({ dot: d.dot, ids: d.viec.map((v) => v.id) });
  for (const g of nhomDot) {
    const dp = g.ids.map((id) => ({ id, p: duongDan(theoId[id]) })).filter((x) => x.p.length);
    const thay = new Set();
    for (const x of dp) for (const p of x.p) {
      const ids = dp.filter((y) => y.p.some((q) => trung(p, q))).map((y) => y.id);
      if (ids.length < 2) continue;
      const khoa = ids.join(',');
      if (thay.has(khoa)) continue;
      thay.add(khoa);
      const chung = [...new Set(dp.filter((y) => ids.includes(y.id)).flatMap((y) => y.p).filter((q) => trung(p, q)))];
      const ten = chung.sort((a, b) => b.length - a.length)[0];
      canhBao.push({ dot: g.dot, viec: ids, duong_dan: ten, thong_bao: `nên chạy tuần tự: ${ids.join(', ')} (cùng sửa ${ten})` });
    }
  }

  return { goc, loi, dang_lam: dangLam, dot1, san_sang_cho: sanSangCho, cho_duyet: choDuyet, cac_dot: cacDot, canh_bao: canhBao, khong_xep: khongXep.map((v) => v.id) };
}

function loc(kq, nhanh) {
  if (!nhanh) return kq;
  const co = (v) => nhanh.includes(String(v.nhanh).toUpperCase());
  const ids = new Set();
  const out = { ...kq };
  out.dang_lam = kq.dang_lam.filter(co);
  out.dot1 = kq.dot1.filter(co);
  out.san_sang_cho = kq.san_sang_cho.filter(co);
  out.cho_duyet = kq.cho_duyet.filter(co);
  out.cac_dot = kq.cac_dot.map((d) => ({ dot: d.dot, viec: d.viec.filter(co) })).filter((d) => d.viec.length);
  for (const l of [out.dang_lam, out.dot1, out.san_sang_cho, ...out.cac_dot.map((d) => d.viec)]) for (const v of l) ids.add(v.id);
  out.canh_bao = kq.canh_bao.filter((c) => c.viec.some((i) => ids.has(i)));
  return out;
}

function inKetQua(kq) {
  const dong = (v, them = '') => `  ${v.id.padEnd(8)} ${('[' + v.nhanh + ']').padEnd(8)} ${('mô hình: ' + v.mo_hinh).padEnd(21)} ${cat(v.viec, 80)}${them}`;
  const kqLoi = kq.loi;
  if (kqLoi.length) {
    console.log('LỖI');
    for (const l of kqLoi) console.log(`  ✗ ${l}`);
    console.log('');
  }
  console.log(`ĐANG LÀM (${kq.dang_lam.length})`);
  if (!kq.dang_lam.length) console.log('  không có');
  for (const v of kq.dang_lam) console.log(dong(v));
  console.log('');
  console.log(`ĐỢT 1 — LÀM ĐƯỢC NGAY (${kq.dot1.length})`);
  if (!kq.dot1.length) console.log('  không có');
  for (const v of kq.dot1) console.log(dong(v, v.duyet === 'tra_lai' ? '  (↩ trả lại, làm lại)' : ''));
  console.log('');
  console.log(`SẴN SÀNG NHƯNG ĐANG ĐỂ CHỜ (${kq.san_sang_cho.length}) — cần người dùng cho làm`);
  if (!kq.san_sang_cho.length) console.log('  không có');
  for (const v of kq.san_sang_cho) console.log(`${dong(v)}\n${' '.repeat(11)}điều kiện: ${cat(v.dieu_kien || 'chưa ghi', 90)}`);
  console.log('');
  console.log(`CHỜ NGƯỜI DÙNG DUYỆT (${kq.cho_duyet.length})`);
  if (!kq.cho_duyet.length) console.log('  không có');
  for (const v of kq.cho_duyet) console.log(`  Duyệt ${v.id} mở khoá ${v.mo_khoa.length} việc${v.mo_khoa.length ? ': ' + v.mo_khoa.join(', ') : ''}`);
  console.log('');
  console.log('DỰ KIẾN CÁC ĐỢT SAU (giả định mọi việc ở đợt trước xong và được duyệt)');
  if (!kq.cac_dot.length) console.log('  không có');
  for (const d of kq.cac_dot) {
    console.log(`  Đợt ${d.dot}:`);
    for (const v of d.viec) console.log(`    ${v.id}${v.cho ? ' (chờ)' : ''} [${v.nhanh}] — đợi ${v.cho_viec.join(', ')}`);
  }
  console.log('');
  console.log(`CẢNH BÁO CHẠY TUẦN TỰ (${kq.canh_bao.length})`);
  if (!kq.canh_bao.length) console.log('  không có');
  for (const c of kq.canh_bao) console.log(`  ⚠ Đợt ${c.dot}: ${c.thong_bao}`);
}

function chay() {
  const argv = process.argv.slice(2);
  const json = argv.includes('--json');
  const i = argv.indexOf('--nhanh');
  if (i !== -1 && !argv[i + 1]) { console.error('Lỗi: --nhanh cần danh sách, ví dụ --nhanh BA,DEV'); process.exit(1); }
  const nhanh = i !== -1 ? argv[i + 1].split(',').map((s) => s.trim().toUpperCase()).filter(Boolean) : null;
  const kq = loc(lapKeHoach(GOC), nhanh);
  if (json) console.log(JSON.stringify(kq, null, 2));
  else inKetQua(kq);
}

module.exports = { lapKeHoach };
if (require.main === module) chay();
