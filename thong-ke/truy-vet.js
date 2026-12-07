#!/usr/bin/env node
// Kiểm truy vết trên tài liệu dự án thật (việc C-07). Quy ước: ghi-chu/chung/quyet-dinh-quy-uoc-tai-lieu.md (C-04), checklist: quy-tac/BA/checklist-review-ba.md.
// Chạy:  node thong-ke/truy-vet.js                      → kiểm, in tóm tắt, ghi tai-lieu/ma-tran-truy-vet.md
//        node thong-ke/truy-vet.js anh-huong <ID> [ID…] → phân tích ảnh hưởng (mọi ID trỏ tới các ID đã cho, theo tầng; kèm tài liệu chỉ nhắc tới) dùng cho CR
//        node thong-ke/truy-vet.js xem <ID> [ID…] [--json] → lát cắt một ID: định nghĩa, khối chi tiết, dẫn chiếu đi/đến, chỗ nhắc tới (C-13)
// Dùng như thư viện: const { phanTichTruyVet, ghiMaTran, anhHuong, xem } = require('./truy-vet.js');
// Chỉ đọc tai-lieu/**/DOC-NN*.md. Bảng "định nghĩa" = bảng có ô tiêu đề đầu là `ID`; bảng có ô tiêu đề đầu là tên loại (BRD, UC, FR…) = bảng phủ.
'use strict';
const fs = require('fs');
const path = require('path');

const GOC_MAC_DINH = path.resolve(__dirname, '..');
const BO_QUA = new Set(['node_modules', '.git']);
const TEN_MA_TRAN = 'ma-tran-truy-vet.md';
const chuan = (s) => String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/gi, 'd').toLowerCase().trim().replace(/\s+/g, ' ');

// ---------- ID ----------
// Thứ tự lựa chọn quan trọng: AC-NFR trước (để không bị hiểu thành MOD=AC), rồi NFR, BL, ID mức module (MOD tuỳ chọn), ID mức dự án.
// ID việc (BA-01, C-01: 2 chữ số) không khớp vì ID tài liệu luôn 3 chữ số; NFR dùng 2 chữ số nhưng bắt buộc có tiền tố NFR-.
const MAU_ID = [
  'AC-NFR-\\d{3}',
  'NFR-(?:SC|P|A|S|M|C|U)\\d{2}',
  'BL-DOC\\d{2}-\\d+\\.\\d+',
  '(?:[A-Z]{2,6}-)?(?:BRD|BR|UC|SCR|FR|AC|TC)-\\d{3}',
  '(?:SH|ACT|ADR|INT|EP|FE|US|CR|RK|BO|G|A|C|R)-\\d{3}',
].join('|');
// không đứng ngay sau chữ/số/gạch (tránh cắt giữa ID dài), không đứng ngay trước chữ/số (ID#2, ID/AF-1 vẫn khớp phần ID)
const taoReQuet = () => new RegExp(`(?<![A-Za-z0-9_-])(?:${MAU_ID})(?![A-Za-z0-9_])`, 'g');
const RE_ID_TRON = new RegExp(`^(?:${MAU_ID})$`);
const timIds = (text) => String(text).match(taoReQuet()) || [];

const phanLoaiBoNho = new Map();
function phanLoai(id) {
  if (phanLoaiBoNho.has(id)) return phanLoaiBoNho.get(id);
  let kq;
  let m;
  if (/^AC-NFR-\d{3}$/.test(id)) kq = { loai: 'AC-NFR', mod: null };
  else if (/^NFR-/.test(id)) kq = { loai: 'NFR', mod: null };
  else if (/^BL-/.test(id)) kq = { loai: 'BL', mod: null };
  else if ((m = /^(?:([A-Z]{2,6})-)?(BRD|BR|UC|SCR|FR|AC|TC)-\d{3}$/.exec(id))) kq = { loai: m[2], mod: m[1] || null };
  else if ((m = /^([A-Z]+)-\d{3}$/.exec(id))) kq = { loai: m[1], mod: null };
  else kq = { loai: '?', mod: null };
  phanLoaiBoNho.set(id, kq);
  return kq;
}
const loaiCua = (id) => phanLoai(id).loai;

// Tài liệu được phép định nghĩa từng loại ID (C-04 mục 2)
const HOP_LE = {
  G: [1], SH: [2], BO: [3], BRD: [3], BR: [3, 4], A: [1, 3], C: [1, 3], R: [1], ACT: [5], UC: [5], SCR: [19], FR: [6],
  NFR: [6, 13], AC: [7], 'AC-NFR': [7], ADR: [9], INT: [10], EP: [14], FE: [14], US: [14], RK: [15], TC: [16], CR: [18], BL: [18],
};
// Thứ hạng trong chuỗi truy vết, dùng để định hướng cạnh trong bảng phủ (bên "sau" trỏ về bên "trước")
const HANG = {
  G: 0, SH: 0, A: 0, C: 0, R: 0, RK: 0, BO: 1, EP: 2.1, FE: 2.2, BRD: 2, BR: 2.5, US: 2.6, ACT: 3, UC: 3, INT: 3.5, SCR: 4, ADR: 5,
  FR: 5, NFR: 5, AC: 6, 'AC-NFR': 6, TC: 7, CR: 8, BL: 8,
};
const hangCua = (id) => (HANG[loaiCua(id)] !== undefined ? HANG[loaiCua(id)] : 5);
const TEN_LOAI_BANG_PHU = new Set(['G', 'SH', 'BO', 'BRD', 'BR', 'ACT', 'UC', 'SCR', 'FR', 'NFR', 'AC', 'AC-NFR', 'ADR', 'INT', 'EP', 'FE', 'US', 'TC', 'CR']);
const THU_TU_LOAI = ['G', 'SH', 'A', 'C', 'R', 'BO', 'BRD', 'BR', 'ACT', 'UC', 'SCR', 'FR', 'NFR', 'AC', 'AC-NFR', 'ADR', 'INT', 'EP', 'FE', 'US', 'RK', 'TC', 'CR', 'BL'];

const CHUA_HO_TRO = ['C8', 'D1', 'D2', 'D3', 'D5', 'D6', 'E3', 'E6', 'F2', 'F3', 'F4'];
const GHI_CHU_KQ = [
  'C4 chỉ kiểm mức UC (UC Must có FR trỏ tới), chưa kiểm từng bước của hệ thống',
  'C10 chỉ kiểm mức UC (UC Must có SCR trỏ tới) và SCR có trong sơ đồ mermaid, chưa kiểm từng bước của tác nhân',
  'A3 chưa kiểm dòng "Nợ tài liệu" cho mục full bị bỏ',
  `${CHUA_HO_TRO.join(', ')}: kiểm bằng cách đọc, script chưa làm`,
];

const TU_MO_HO = ['nhanh', 'dễ dùng', 'thân thiện', 'linh hoạt', 'phù hợp', 'tối ưu', 'đầy đủ', 'v.v.', 'và/hoặc', 'một số'];
const RE_MO_HO = new RegExp(`(?<![\\p{L}\\p{N}_])(?:${TU_MO_HO.map((t) => t.normalize('NFC').replace(/[.*+?^${}()|[\]\\/]/g, '\\$&').replace(/ /g, '\\s+')).join('|')})(?![\\p{L}\\p{N}_])`, 'giu');
const timTuMoHo = (text) => [...new Set((String(text).normalize('NFC').match(RE_MO_HO) || []).map((t) => t.toLowerCase()))];

const UU_TIEN = { must: 4, should: 3, could: 2, won: 1 };
function hangUuTien(text) {
  const m = /(must|should|could|won)/.exec(chuan(text || ''));
  return m ? UU_TIEN[m[1]] : null;
}
const TRANG_THAI_CR = { proposed: 'Proposed', approved: 'Approved', rejected: 'Rejected', deferred: 'Deferred', implemented: 'Implemented' };
const LOAI_CR = { them: 'Thêm', sua: 'Sửa', bo: 'Bỏ', 'bien tap': 'Biên tập', lon: 'Lớn' };

// ---------- đọc file / bảng ----------
function duyetThuMuc(thuMuc) {
  if (!fs.existsSync(thuMuc)) return [];
  const kq = [];
  for (const muc of fs.readdirSync(thuMuc, { withFileTypes: true }).sort((a, b) => (a.name < b.name ? -1 : 1))) {
    if (BO_QUA.has(muc.name)) continue;
    const p = path.join(thuMuc, muc.name);
    if (muc.isDirectory()) kq.push(...duyetThuMuc(p));
    else kq.push(p);
  }
  return kq;
}
const tachO = (dong) => dong.trim().replace(/^\|/, '').replace(/\|$/, '').split(/(?<!\\)\|/).map((o) => o.replace(/\\\|/g, '|').trim());
const laDongKe = (o) => o.length > 0 && o.every((x) => /^:?-+:?$/.test(x));
const boDinhDang = (s) => s.replace(/[*`~_]/g, '').trim();
const idToanBo = (o) => { const s = boDinhDang(o || ''); return RE_ID_TRON.test(s) ? s : null; };
// Bố cục theo tính năng (tuỳ chọn): tai-lieu/<MOD>/<tinh-nang>/DOC-NN*.md — nhiều file có thể cùng số DOC
const thuMucCua = (file) => path.posix.dirname(file);
const coBoCucTinhNang = (kq) => kq.tai_lieu.some((t) => thuMucCua(t.file).split('/').length > kq.thu_muc.split('/').length + 1);
// Trong các file cùng số DOC, chọn file gần `file` nhất: cùng thư mục, rồi thư mục cha…; không có thì lấy tất cả
function ganNhat(file, ds) {
  if (ds.length < 2) return ds;
  for (let d = thuMucCua(file); d !== '.' && d !== '/'; d = thuMucCua(d)) {
    const c = ds.filter((x) => thuMucCua(x.file) === d);
    if (c.length) return c;
  }
  return ds;
}
const laTrong = (s) => s === null || s === undefined || s.replace(/[\s\-–—]/g, '') === '';
const soPhienBan = (s) => { const m = /^v?(\d+)\.(\d+)/.exec(String(s || '').trim()); return m ? [Number(m[1]), Number(m[2])] : null; };
const cungPhienBan = (a, b) => { const x = soPhienBan(a); const y = soPhienBan(b); return !!x && !!y && x[0] === y[0] && x[1] === y[1]; };

function docCauHinh(goc) {
  let thuMuc = 'tai-lieu';
  try {
    const j = JSON.parse(fs.readFileSync(path.join(goc, 'thong-ke', 'anh-xa.json'), 'utf8'));
    if (j.truy_vet && j.truy_vet.thu_muc) thuMuc = j.truy_vet.thu_muc;
  } catch (e) { /* dùng mặc định */ }
  return { thu_muc: thuMuc };
}

// Giá trị ô theo tiền tố tên cột (đã bỏ dấu). null = bảng không có cột đó; '' = có cột nhưng ô trống.
function lay(d, tienTo) {
  const j = d.cot.findIndex((k) => k.startsWith(tienTo));
  return j === -1 ? null : (d.o[j] || '').trim();
}

// ---------- phân tích một file ----------
function phanTichFile(noiDung, rel, soDoc, ctx) {
  const tl = {
    file: rel, doc: soDoc, phien_ban: null, trang_thai: null, nhap: true, dau_bang: null, tbd: false,
    cau_hoi_mo: [], dua_tren: [], gherkin: [],
  };
  ctx.tl.push(tl);
  const dong = noiDung.normalize('NFC').split(/\r?\n/);
  tl.tbd = /(?<![A-Za-z0-9_])TBD(?![A-Za-z0-9_])/.test(noiDung);

  const nhac = (id, soDong, tu, huyDong) => ctx.nhac.push({ id, file: rel, doc: soDoc, dong: soDong, tu: tu || null, huy_dong: !!huyDong });
  const canh = (tu, den, soDong, kieu) => { if (tu && den && tu !== den) ctx.canh.push({ tu, den, file: rel, dong: soDong, kieu }); };

  let tieuDe = '';
  let chuDe = null;
  let i = 0;
  while (i < dong.length) {
    const t = dong[i].trim();
    const rao = /^(`{3,}|~{3,})\s*([\w-]*)/.exec(t);
    if (rao) {
      const ngon = rao[2].toLowerCase();
      const batDau = i + 1;
      const noi = [];
      i++;
      while (i < dong.length && !dong[i].trim().startsWith(rao[1])) { noi.push(dong[i]); i++; }
      i++; // dòng đóng rào
      const van = noi.join('\n');
      for (const id of timIds(van)) {
        nhac(id, batDau + 1, null);
        if (ngon === 'mermaid' && soDoc === 19) ctx.mermaid.add(id);
      }
      if (soDoc === 7 && (ngon === 'gherkin' || ngon === 'feature')) tl.gherkin.push({ van, dong: batDau + 1, chu_de: chuDe });
      continue;
    }
    if (t.startsWith('|')) {
      const batDau = i;
      const khoi = [];
      while (i < dong.length && dong[i].trim().startsWith('|')) { khoi.push(dong[i]); i++; }
      xuLyBang(khoi, batDau + 1);
      continue;
    }
    const h = /^(#{1,6})\s+(.*)$/.exec(t);
    if (h) {
      tieuDe = h[2];
      const ids = timIds(h[2]);
      const m = new RegExp(`^(?:\\d+(?:\\.\\d+)*\\.?\\s+)?(${MAU_ID})(?![A-Za-z0-9_])`).exec(h[2]);
      chuDe = m ? m[1] : null;
      ids.forEach((id, k) => {
        nhac(id, i + 1, null);
        if (chuDe && k > 0) canh(chuDe, id, i + 1, 'tieu_de');
      });
      i++;
      continue;
    }
    for (const id of timIds(t)) nhac(id, i + 1, null);
    if (/Dựa trên/i.test(t)) {
      const re = /DOC-(\d{2})\s*(?:phiên bản\s*)?[[(]?\s*v?(\d+\.\d+)\s*[\])]?/giu;
      let m;
      while ((m = re.exec(t))) tl.dua_tren.push({ doc: Number(m[1]), ban: m[2], dong: i + 1 });
    }
    i++;
  }

  function xuLyBang(khoi, dongDau) {
    if (khoi.length < 2) { khoi.forEach((d, k) => timIds(d).forEach((id) => nhac(id, dongDau + k, null))); return; }
    const hdr = tachO(khoi[0]);
    if (!laDongKe(tachO(khoi[1]))) { khoi.forEach((d, k) => timIds(d).forEach((id) => nhac(id, dongDau + k, null))); return; }
    const cot = hdr.map(chuan);
    const hdr0 = boDinhDang(hdr[0]);
    const k0 = chuan(hdr0);
    const hang = khoi.slice(2).map((d, k) => ({ o: tachO(d), dong: dongDau + 2 + k }));

    if (k0 === 'phien ban' && !tl.dau_bang) {
      const r = hang[0];
      tl.dau_bang = { cot, o: r ? r.o : [], dong: dongDau };
      const g = (tt) => { const j = cot.findIndex((c) => c.startsWith(tt)); return j === -1 || !r ? null : (r.o[j] || '').trim(); };
      tl.phien_ban = g('phien ban');
      tl.trang_thai = g('trang thai');
      const v = soPhienBan(tl.phien_ban);
      tl.nhap = !(v && v[0] >= 1);
    }
    if (k0 === 'ma mod') for (const r of hang) { const c = boDinhDang(r.o[0] || ''); if (/^[A-Z]{2,6}$/.test(c)) ctx.modTrongDoc3.add(c); }
    if (chuan(tieuDe).includes('cau hoi mo')) tl.cau_hoi_mo.push({ cot, hang });

    const loaiBang = k0 === 'id' ? 'dn' : TEN_LOAI_BANG_PHU.has(hdr0.toUpperCase()) ? 'phu' : 'khac';
    for (const r of hang) {
      const huyDong = chuan(r.o.join(' ')).includes('[huy]');
      const id0 = idToanBo(r.o[0]);
      if (loaiBang === 'dn' && id0) {
        nhac(id0, r.dong, id0, huyDong);
        ctx.dinh_nghia.push({ id: id0, file: rel, doc: soDoc, dong: r.dong, cot, hdr, o: r.o, huy: huyDong });
        r.o.slice(1).forEach((c) => timIds(c).forEach((id) => { nhac(id, r.dong, id0, huyDong); canh(id0, id, r.dong, 'dn'); }));
      } else if (loaiBang === 'phu' && id0) {
        nhac(id0, r.dong, null, huyDong);
        r.o.slice(1).forEach((c, j) => {
          timIds(c).forEach((id) => {
            nhac(id, r.dong, null, huyDong);
            if (hangCua(id) >= hangCua(id0)) canh(id, id0, r.dong, 'phu'); else canh(id0, id, r.dong, 'phu');
          });
          if (cot[j + 1] && cot[j + 1].startsWith('ly do') && !laTrong(c)) ctx.mien_phu.add(id0);
        });
      } else {
        r.o.forEach((c) => timIds(c).forEach((id) => { nhac(id, r.dong, chuDe, huyDong); canh(chuDe, id, r.dong, 'khac'); }));
      }
    }
  }
  return tl;
}

// ---------- phân tích toàn bộ ----------
function phanTichTruyVet(goc = GOC_MAC_DINH) {
  const cauHinh = docCauHinh(goc);
  const thuMuc = path.join(goc, cauHinh.thu_muc);
  const kq = {
    co_tai_lieu: false, thu_muc: cauHinh.thu_muc, che_do: null, tai_lieu: [], so_id_theo_loai: {}, loi: [], canh_bao: [],
    chua_ho_tro: CHUA_HO_TRO.slice(), cr: { theo_trang_thai: {}, theo_loai: {} }, ma_tran: [], ghi_chu: GHI_CHU_KQ.slice(),
  };
  for (const v of Object.values(TRANG_THAI_CR)) kq.cr.theo_trang_thai[v] = 0;
  for (const v of Object.values(LOAI_CR)) kq.cr.theo_loai[v] = 0;
  if (!fs.existsSync(thuMuc) || !fs.statSync(thuMuc).isDirectory()) return kq;
  kq.co_tai_lieu = true;

  const tuongDoi = (p) => path.relative(goc, p).split(path.sep).join('/');
  const ctx = { tl: [], dinh_nghia: [], nhac: [], canh: [], mermaid: new Set(), mien_phu: new Set(), modTrongDoc3: new Set() };
  for (const p of duyetThuMuc(thuMuc)) {
    const ten = path.basename(p);
    const m = /^DOC-(\d{2})/.exec(ten);
    if (!m || !/\.md$/i.test(ten)) continue;
    phanTichFile(fs.readFileSync(p, 'utf8'), tuongDoi(p), Number(m[1]), ctx);
  }
  const tlTheoFile = new Map(ctx.tl.map((t) => [t.file, t]));
  const soDocCo = new Set(ctx.tl.map((t) => t.doc));
  kq.tai_lieu = ctx.tl.map((t) => ({ file: t.file, doc: t.doc, phien_ban: t.phien_ban, nhap: t.nhap, trang_thai: t.trang_thai }));

  // chế độ dự án
  try {
    const cm = /Chế độ tài liệu:\s*`?(mvp|standard|maintain)/i.exec(fs.readFileSync(path.join(goc, 'CLAUDE.md'), 'utf8'));
    if (cm) kq.che_do = cm[1].toLowerCase();
  } catch (e) { /* không có CLAUDE.md */ }

  // module
  const mods = new Set();
  try {
    const nd = fs.readFileSync(path.join(goc, 'ghi-chu', 'chung', 'module.md'), 'utf8');
    for (const d of nd.split(/\r?\n/)) {
      if (!d.trim().startsWith('|')) continue;
      const c = boDinhDang(tachO(d)[0] || '');
      if (/^[A-Z]{2,6}$/.test(c)) mods.add(c);
    }
  } catch (e) { /* không có module.md */ }
  if (!mods.size) ctx.modTrongDoc3.forEach((c) => mods.add(c));

  // ---- sổ ghi lỗi ----
  const daGhi = new Set();
  const ghi = (ma, mucDo, id, file, thongBao) => {
    const khoa = [ma, mucDo, id, file, thongBao].join('\u0001');
    if (daGhi.has(khoa)) return;
    daGhi.add(khoa);
    (mucDo === 'loi' ? kq.loi : kq.canh_bao).push({ ma, id: id || null, file: file || null, thong_bao: thongBao });
  };

  // ---- sổ định nghĩa ----
  const defs = new Map();
  for (const d of ctx.dinh_nghia) { if (!defs.has(d.id)) defs.set(d.id, []); defs.get(d.id).push(d); }
  const chinh = (id) => { const ds = defs.get(id); if (!ds) return null; const hl = HOP_LE[loaiCua(id)] || []; return ds.find((d) => hl.includes(d.doc)) || ds[0]; };
  const dsSapXep = (id) => { const c = chinh(id); return c ? [c, ...defs.get(id).filter((d) => d !== c)] : []; };
  const huy = (id) => { const c = chinh(id); return !!c && c.huy; };
  const thuocTinh = (id, tienTo) => { for (const d of dsSapXep(id)) { const v = lay(d, tienTo); if (v) return v; } return ''; };
  const muc = (id) => { const c = chinh(id); const t = c && tlTheoFile.get(c.file); return t && !t.nhap ? 'loi' : 'canh_bao'; };
  const mucTheoFile = (file) => (tlTheoFile.get(file) && !tlTheoFile.get(file).nhap ? 'loi' : 'canh_bao');
  const tenMuc = (m) => (m === 'loi' ? 'baseline' : 'bản nháp');
  const idsLoai = (loai) => [...defs.keys()].filter((id) => loaiCua(id) === loai && !huy(id)).sort((a, b) => a.localeCompare(b, 'en', { numeric: true }));

  // đồ thị: ra (tu → den), vao (den → tu); bỏ cạnh xuất phát từ ID đã huỷ
  const ra = new Map();
  const vao = new Map();
  const them = (m, k, v) => { if (!m.has(k)) m.set(k, new Set()); m.get(k).add(v); };
  for (const e of ctx.canh) {
    if (huy(e.tu)) continue;
    them(ra, e.tu, e.den);
    them(vao, e.den, e.tu);
  }
  const raLoai = (id, ...loai) => [...(ra.get(id) || [])].filter((x) => loai.includes(loaiCua(x)));
  const vaoLoai = (id, ...loai) => [...(vao.get(id) || [])].filter((x) => loai.includes(loaiCua(x)));
  const sapXep = (a) => a.sort((x, y) => x.localeCompare(y, 'en', { numeric: true }));

  // ---- A2, A3 ----
  for (const t of ctx.tl) {
    const thieu = [];
    if (!t.dau_bang) { ghi('A2', 'loi', null, t.file, 'thiếu bảng đầu (Phiên bản | Ngày | Trạng thái | Việc | Chế độ)'); continue; }
    for (const [ten, tt] of [['Phiên bản', 'phien ban'], ['Ngày', 'ngay'], ['Trạng thái', 'trang thai'], ['Việc', 'viec'], ['Chế độ', 'che do']]) {
      const j = t.dau_bang.cot.findIndex((c) => c.startsWith(tt));
      if (j === -1) thieu.push(`thiếu cột ${ten}`);
      else {
        const v = (t.dau_bang.o[j] || '').trim();
        if (!v) thieu.push(`ô ${ten} trống`);
        else if (/YYYY|(^|-)xx\b|\bx\.y\b/.test(v)) thieu.push(`ô ${ten} chưa điền ("${v}")`);
      }
    }
    if (t.dau_bang.o.length && !soPhienBan(t.phien_ban)) thieu.push(`phiên bản "${t.phien_ban}" không đọc được (cần dạng 0.1 / 1.0)`);
    if (thieu.length) ghi('A2', 'loi', null, t.file, `bảng đầu chưa đầy đủ: ${thieu.join('; ')}`);
  }
  const coSCR = ctx.nhac.some((n) => loaiCua(n.id) === 'SCR');
  if (kq.che_do === 'mvp') {
    for (const n of [3, 5, 6, 7, 16]) if (!soDocCo.has(n)) ghi('A3', 'loi', null, null, `chế độ mvp thiếu DOC-${String(n).padStart(2, '0')}`);
    if (coSCR && !soDocCo.has(19)) ghi('A3', 'canh_bao', null, null, 'có SCR được dẫn chiếu nhưng thiếu DOC-19');
  } else if (kq.che_do === 'standard') {
    for (let n = 1; n <= 19; n++) if (!soDocCo.has(n)) ghi('A3', 'canh_bao', null, null, `chế độ standard thiếu DOC-${String(n).padStart(2, '0')}`);
  } else if (kq.che_do === 'maintain') {
    if (!soDocCo.has(18)) ghi('A3', 'loi', null, null, 'chế độ maintain thiếu DOC-18');
  }

  // ---- B1 trùng / sai chỗ / lệch giữa các tài liệu ----
  const vanBanChinh = (d) => {
    const v = loaiCua(d.id) === 'NFR' ? lay(d, 'yeu cau') : (d.o[1] || '');
    return chuan(v || '');
  };
  for (const [id, ds] of defs) {
    const hl = HOP_LE[loaiCua(id)] || [];
    const theoDoc = new Map();
    for (const d of ds) { if (!theoDoc.has(d.doc)) theoDoc.set(d.doc, []); theoDoc.get(d.doc).push(d); }
    for (const [doc, nhom] of theoDoc) {
      if (nhom.length > 1) ghi('B1', 'loi', id, nhom[1].file, `ID định nghĩa ${nhom.length} lần trong DOC-${String(doc).padStart(2, '0')} (${nhom.map((d) => `${d.file}:${d.dong}`).join(', ')})`);
    }
    for (const d of ds) if (hl.length && !hl.includes(d.doc)) ghi('B1', 'canh_bao', id, d.file, `loại ${loaiCua(id)} chỉ được định nghĩa ở ${hl.map((n) => 'DOC-' + String(n).padStart(2, '0')).join(', ')}, đang định nghĩa ở DOC-${String(d.doc).padStart(2, '0')} (dòng ${d.dong})`);
    const dai = [...theoDoc.entries()].filter(([doc]) => hl.includes(doc)).map(([doc, nhom]) => nhom[0]);
    if (dai.length > 1) {
      const goc0 = dai[0];
      for (const d of dai.slice(1)) {
        const a = vanBanChinh(goc0);
        const b = vanBanChinh(d);
        const giaTri = (x) => (x.o[loaiCua(id) === 'NFR' ? x.cot.findIndex((k) => k.startsWith('yeu cau')) : 1] || '').trim();
        if (a && b && a !== b) ghi('B1', 'canh_bao', id, d.file, `nội dung khác nhau giữa các tài liệu: DOC-${String(goc0.doc).padStart(2, '0')} "${giaTri(goc0)}" ≠ DOC-${String(d.doc).padStart(2, '0')} "${giaTri(d)}"`);
      }
    }
  }

  // ---- B2, B3, B5 ----
  const modGapRoi = new Set();
  let daBaoKhongModule = false;
  for (const n of ctx.nhac) {
    const { mod } = phanLoai(n.id);
    if (!defs.has(n.id)) {
      const hl = HOP_LE[loaiCua(n.id)] || [];
      const coTaiLieuDn = hl.some((d) => soDocCo.has(d));
      ghi('B2', coTaiLieuDn ? 'loi' : 'canh_bao', n.id, n.file, `dẫn chiếu tới ID chưa được định nghĩa (dòng ${n.dong})${coTaiLieuDn ? '' : `; tài liệu định nghĩa ${hl.map((d) => 'DOC-' + String(d).padStart(2, '0')).join('/')} chưa có`}`);
    } else if (huy(n.id) && !n.huy_dong && !(n.tu && huy(n.tu)) && !(n.tu === n.id)) {
      ghi('B5', 'canh_bao', n.id, n.file, `dẫn chiếu tới ID đã huỷ (dòng ${n.dong})`);
    }
    if (mod && !mods.has(mod)) {
      if (!mods.size) {
        if (!daBaoKhongModule) { daBaoKhongModule = true; ghi('B3', 'canh_bao', null, null, 'không có danh mục module (ghi-chu/chung/module.md hoặc bảng "Mã MOD" ở DOC-03) nên không kiểm được MOD'); }
      } else if (!modGapRoi.has(mod + '|' + n.file)) {
        modGapRoi.add(mod + '|' + n.file);
        ghi('B3', 'loi', n.id, n.file, `MOD "${mod}" chưa khai báo trong danh mục module (dòng ${n.dong})`);
      }
    }
  }
  // ---- B4 ----
  if (soDocCo.has(3)) {
    for (const [id, ds] of defs) {
      if (loaiCua(id) !== 'BR') continue;
      if (ds.some((d) => d.doc === 4) && !ds.some((d) => d.doc === 3)) ghi('B4', 'loi', id, ds.find((d) => d.doc === 4).file, 'BR ở DOC-04 chưa được đăng ký ở DOC-03 (mục 7)');
    }
  }

  // ---- C ----
  const baoCC = (ma, id, thongBao) => { const m = muc(id); ghi(ma, m, id, chinh(id).file, `${thongBao} (${tenMuc(m)})`); };
  if (soDocCo.has(1)) {
    for (const id of idsLoai('BO')) if (!raLoai(id, 'G').length) ghi('C1', 'canh_bao', id, chinh(id).file, 'BO chưa trỏ về mục tiêu G nào (có DOC-01)');
  }
  for (const id of idsLoai('BRD')) {
    if (!raLoai(id, 'BO').length) baoCC('C2', id, 'BRD chưa trỏ về BO nào');
    if (hangUuTien(thuocTinh(id, 'uu tien')) === 4 && !ctx.mien_phu.has(id) && !vaoLoai(id, 'UC', 'FR').length) baoCC('C3', id, 'BRD mức Must chưa được UC hoặc FR phủ và không có lý do ở bảng phủ của DOC-05');
  }
  for (const id of idsLoai('UC')) {
    if (hangUuTien(thuocTinh(id, 'uu tien')) === 4 && !vaoLoai(id, 'FR').length) baoCC('C4', id, 'UC mức Must chưa có FR nào trỏ tới (mới kiểm mức UC, chưa kiểm từng bước)');
  }
  for (const id of idsLoai('FR')) {
    if (!raLoai(id, 'UC', 'BRD').length) baoCC('C5', id, 'FR chưa có nguồn UC hoặc BRD');
    if (hangUuTien(thuocTinh(id, 'uu tien')) === 4) {
      const acs = vaoLoai(id, 'AC').filter((a) => !huy(a));
      const loaiAc = (a) => chuan(thuocTinh(a, 'loai'));
      const coDung = acs.some((a) => loaiAc(a) === 'dung');
      const coSai = acs.some((a) => /^(sai|bien|ngoai le)/.test(loaiAc(a)));
      if (!coDung || !coSai) baoCC('C6', id, `FR mức Must thiếu ${[!coDung && 'AC loại đúng', !coSai && 'AC loại sai/biên/ngoại lệ'].filter(Boolean).join(' và ')}`);
    }
    // D4
    const hf = hangUuTien(thuocTinh(id, 'uu tien'));
    const hn = raLoai(id, 'UC', 'BRD').map((s) => hangUuTien(thuocTinh(s, 'uu tien'))).filter((x) => x);
    if (hf && hn.length && hf > Math.max(...hn)) ghi('D4', 'canh_bao', id, chinh(id).file, 'FR có ưu tiên cao hơn mọi nguồn UC/BRD của nó');
  }
  for (const loai of ['AC', 'AC-NFR']) {
    for (const id of idsLoai(loai)) {
      const frs = raLoai(id, 'FR');
      const nfrs = raLoai(id, 'NFR');
      const file = chinh(id).file;
      if (loai === 'AC' && frs.length + nfrs.length !== 1) ghi('C7', 'loi', id, file, `AC phải trỏ đúng 1 FR hoặc 1 NFR, đang trỏ ${frs.length + nfrs.length}${frs.length + nfrs.length ? ` (${[...frs, ...nfrs].join(', ')})` : ''}`);
      if (loai === 'AC-NFR' && (nfrs.length !== 1 || frs.length)) ghi('C7', 'loi', id, file, `AC-NFR phải trỏ đúng 1 NFR và không trỏ FR, đang trỏ NFR=${nfrs.length}, FR=${frs.length}`);
    }
  }
  for (const id of idsLoai('NFR')) {
    if (hangUuTien(thuocTinh(id, 'uu tien')) === 4 && !vaoLoai(id, 'AC-NFR').length) baoCC('C9', id, 'NFR mức Must chưa có AC-NFR');
  }
  for (const id of idsLoai('TC')) {
    if (!raLoai(id, 'AC', 'AC-NFR').length) baoCC('C11', id, 'TC chưa trỏ tới AC nào');
  }
  if (soDocCo.has(19)) {
    for (const id of idsLoai('UC')) if (hangUuTien(thuocTinh(id, 'uu tien')) === 4 && !vaoLoai(id, 'SCR').length) ghi('C10', 'canh_bao', id, chinh(id).file, 'UC mức Must chưa có SCR nào trỏ tới (mới kiểm mức UC)');
    for (const id of idsLoai('SCR')) if (!ctx.mermaid.has(id)) ghi('C10', 'canh_bao', id, chinh(id).file, 'SCR không xuất hiện trong sơ đồ mermaid của DOC-19 (màn hình mồ côi)');
  }

  // ---- E ----
  for (const [id, ds] of defs) {
    const loai = loaiCua(id);
    if (!['FR', 'NFR', 'AC', 'AC-NFR'].includes(loai)) continue;
    for (const d of ds) {
      if (d.huy) continue;
      const tu = timTuMoHo(d.o.slice(1).join(' | '));
      if (tu.length) { const m = mucTheoFile(d.file); ghi('E1', m, id, d.file, `từ mơ hồ: ${tu.join(', ')} (dòng ${d.dong}; ${tenMuc(m)})`); }
      if (loai === 'FR') { const v = lay(d, 'kiem bang'); if (laTrong(v)) ghi('E2', 'loi', id, d.file, `FR thiếu giá trị "Kiểm bằng" (dòng ${d.dong})`); }
      if (loai === 'NFR') {
        for (const [ten, tt] of [['Chỉ số', 'chi so'], ['Ngưỡng', 'nguong'], ['Điều kiện đo', 'dieu kien do']]) {
          const v = lay(d, tt);
          if (v !== null && laTrong(v)) ghi('E2', 'loi', id, d.file, `NFR thiếu "${ten}" (dòng ${d.dong})`);
        }
      }
    }
  }
  for (const t of ctx.tl) {
    for (const g of t.gherkin) {
      const tu = timTuMoHo(g.van);
      if (tu.length) { const m = mucTheoFile(t.file); ghi('E1', m, g.chu_de, t.file, `từ mơ hồ trong Gherkin: ${tu.join(', ')} (dòng ${g.dong}; ${tenMuc(m)})`); }
    }
    if (t.tbd) {
      const coCauHoi = t.cau_hoi_mo.some((b) => b.hang.some((r) => r.o.slice(1).some((c) => !laTrong(c))));
      if (!coCauHoi) ghi('E4', 'canh_bao', null, t.file, 'tài liệu có TBD nhưng bảng "Câu hỏi mở" không có dòng nào có nội dung');
    }
    if (t.doc === 3) {
      for (const b of t.cau_hoi_mo) {
        const jl = b.cot.findIndex((c) => c.startsWith('loai'));
        const jt = b.cot.findIndex((c) => c.startsWith('tra loi'));
        if (jl === -1) continue;
        for (const r of b.hang) {
          if (chuan(boDinhDang(r.o[jl] || '')) === 'pham vi' && (jt === -1 || laTrong(r.o[jt]))) ghi('E5', 'loi', null, t.file, `câu hỏi mở loại "phạm vi" chưa có câu trả lời (dòng ${r.dong}); chặn cổng Tiền đề`);
        }
      }
    }
    // F1
    for (const dt of t.dua_tren) {
      const dich = ganNhat(t.file, ctx.tl.filter((x) => x.doc === dt.doc));
      if (!dich.length || dich.some((x) => cungPhienBan(x.phien_ban, dt.ban))) continue;
      const m = mucTheoFile(t.file);
      ghi('F1', m, null, t.file, `"Dựa trên DOC-${String(dt.doc).padStart(2, '0')} phiên bản ${dt.ban}" nhưng phiên bản hiện tại là ${dich.map((x) => x.phien_ban || '?').join(' / ')} (dòng ${dt.dong}; ${tenMuc(m)})`);
    }
  }

  // ---- CR ----
  for (const id of idsLoai('CR')) {
    const d = chinh(id);
    if (d.doc !== 18) continue;
    const tt = lay(d, 'trang thai');
    const ttChuan = TRANG_THAI_CR[chuan(boDinhDang(tt || ''))];
    if (ttChuan) kq.cr.theo_trang_thai[ttChuan]++;
    else ghi('CR1', 'loi', id, d.file, `trạng thái CR không hợp lệ: "${tt === null ? '(thiếu cột Trạng thái)' : tt}" (chỉ nhận ${Object.values(TRANG_THAI_CR).join(' / ')})`);
    const lc = LOAI_CR[chuan(boDinhDang(lay(d, 'loai') || ''))] || 'khác';
    kq.cr.theo_loai[lc] = (kq.cr.theo_loai[lc] || 0) + 1;
  }

  // ---- số ID theo loại ----
  const dem = {};
  for (const id of defs.keys()) if (!huy(id)) dem[loaiCua(id)] = (dem[loaiCua(id)] || 0) + 1;
  for (const l of [...THU_TU_LOAI, ...Object.keys(dem)]) if (dem[l] && kq.so_id_theo_loai[l] === undefined) kq.so_id_theo_loai[l] = dem[l];

  // ---- ma trận ----
  const tinhNang = coBoCucTinhNang(kq);
  const thuMucCuaId = (id) => (tinhNang ? { thu_muc: thuMucCua(chinh(id).file).slice(kq.thu_muc.length + 1) || '.' } : {});
  for (const id of idsLoai('FR')) {
    const ac = sapXep(vaoLoai(id, 'AC'));
    const tc = new Set(vaoLoai(id, 'TC'));
    for (const a of ac) vaoLoai(a, 'TC').forEach((x) => tc.add(x));
    kq.ma_tran.push({
      loai: 'FR', id, ...thuMucCuaId(id), uu_tien: thuocTinh(id, 'uu tien'), nguon: sapXep(raLoai(id, 'UC', 'BRD')), br: sapXep(raLoai(id, 'BR')),
      scr: sapXep([...new Set([...raLoai(id, 'SCR'), ...vaoLoai(id, 'SCR')])]), ac, tc: sapXep([...tc]),
    });
  }
  for (const id of idsLoai('NFR')) {
    const ac = sapXep(vaoLoai(id, 'AC-NFR'));
    const tc = new Set(vaoLoai(id, 'TC'));
    for (const a of ac) vaoLoai(a, 'TC').forEach((x) => tc.add(x));
    kq.ma_tran.push({ loai: 'NFR', id, ...thuMucCuaId(id), ac_nfr: ac, tc: sapXep([...tc]) });
  }

  // mô hình nội bộ cho anh-huong (không xuất ra JSON)
  Object.defineProperty(kq, '_mo_hinh', { enumerable: false, value: { defs, ra, vao, canh: ctx.canh, huy, chinh } });
  return kq;
}

// ---------- ghi ma trận ----------
function ghiMaTran(goc, kq) {
  if (!kq.co_tai_lieu) return null;
  const ngay = new Date();
  const ngayChuoi = `${ngay.getFullYear()}-${String(ngay.getMonth() + 1).padStart(2, '0')}-${String(ngay.getDate()).padStart(2, '0')}`;
  const ds = (a) => (a && a.length ? a.join(', ') : '—');
  const d = ['# Ma trận truy vết', '', 'Tự sinh bởi thong-ke/truy-vet.js — không sửa tay', '', `Ngày sinh: ${ngayChuoi}`, ''];
  const tn = coBoCucTinhNang(kq); // bố cục theo tính năng: thêm cột Thư mục, xếp theo thư mục rồi ID
  const cotTm = (x) => (tn ? ` ${x.thu_muc || '.'} |` : '');
  const xep = (a) => (tn ? a.map((x, k) => [x, k]).sort((p, q) => (p[0].thu_muc < q[0].thu_muc ? -1 : p[0].thu_muc > q[0].thu_muc ? 1 : p[1] - q[1])).map((p) => p[0]) : a);
  d.push('## Theo FR', '', `| FR |${tn ? ' Thư mục |' : ''} Ưu tiên | Nguồn (UC/BRD) | BR | SCR | AC | TC |`, `|---|${tn ? '---|' : ''}---|---|---|---|---|---|`);
  const frs = xep(kq.ma_tran.filter((x) => x.loai === 'FR'));
  for (const x of frs) d.push(`| ${x.id} |${cotTm(x)} ${x.uu_tien || '—'} | ${ds(x.nguon)} | ${ds(x.br)} | ${ds(x.scr)} | ${ds(x.ac)} | ${ds(x.tc)} |`);
  if (!frs.length) d.push('| (chưa có FR) | | | | | | |');
  d.push('', '## Theo NFR', '', `| NFR |${tn ? ' Thư mục |' : ''} AC-NFR | TC |`, `|---|${tn ? '---|' : ''}---|---|`);
  const nfrs = xep(kq.ma_tran.filter((x) => x.loai === 'NFR'));
  for (const x of nfrs) d.push(`| ${x.id} |${cotTm(x)} ${ds(x.ac_nfr)} | ${ds(x.tc)} |`);
  if (!nfrs.length) d.push('| (chưa có NFR) | | |');
  d.push('', `## Lỗi (${kq.loi.length})`, '');
  for (const l of kq.loi) d.push(`- [${l.ma}]${l.id ? ' ' + l.id : ''}${l.file ? ' (' + l.file + ')' : ''}: ${l.thong_bao}`);
  if (!kq.loi.length) d.push('Không có.');
  d.push('', `## Cảnh báo (${kq.canh_bao.length})`, '');
  for (const l of kq.canh_bao) d.push(`- [${l.ma}]${l.id ? ' ' + l.id : ''}${l.file ? ' (' + l.file + ')' : ''}: ${l.thong_bao}`);
  if (!kq.canh_bao.length) d.push('Không có.');
  d.push('', '## Chưa kiểm bằng script', '');
  for (const g of kq.ghi_chu) d.push(`- ${g}`);
  const dich = path.join(goc, kq.thu_muc, TEN_MA_TRAN);
  fs.writeFileSync(dich, d.join('\n') + '\n');
  return path.relative(goc, dich).split(path.sep).join('/');
}

// ---------- quét dòng (dùng cho "nhắc tới" và "xem") ----------
const cat = (s, n) => { const x = String(s).replace(/\s+/g, ' ').trim(); return x.length > n ? x.slice(0, n - 1) + '…' : x; };
const RE_TIEU_DE_ID = new RegExp(`^(?:\\d+(?:\\.\\d+)*\\.?\\s+)?(${MAU_ID})(?![A-Za-z0-9_])`);

// Phân loại từng dòng: tieu_de | bang | rao (trong/viền khối code) | van; mỗi dòng mang tiêu đề gần nhất phía trên.
function quetDong(noiDung) {
  let tieuDe = '';
  let rao = null;
  return noiDung.normalize('NFC').split(/\r?\n/).map((van, i) => {
    const t = van.trim();
    const o = { so: i + 1, van, loai: 'van', muc: 0, tieu_de: tieuDe };
    if (rao) { o.loai = 'rao'; if (t.startsWith(rao)) rao = null; return o; }
    const r = /^(`{3,}|~{3,})/.exec(t);
    if (r) { rao = r[1]; o.loai = 'rao'; return o; }
    const h = /^(#{1,6})\s+(.*)$/.exec(t);
    if (h) { tieuDe = h[2]; o.loai = 'tieu_de'; o.muc = h[1].length; o.tieu_de = h[2]; return o; }
    if (t.startsWith('|')) o.loai = 'bang';
    return o;
  });
}

// Đọc và quét mọi tài liệu một lần: [{ file, doc, dong: [...] }], xếp theo số DOC rồi đường dẫn
function docQuet(goc, kq) {
  const kqDs = [];
  for (const t of [...kq.tai_lieu].sort((a, b) => a.doc - b.doc || (a.file < b.file ? -1 : 1))) {
    try { kqDs.push({ file: t.file, doc: t.doc, dong: quetDong(fs.readFileSync(path.join(goc, t.file), 'utf8')) }); } catch (e) { /* file biến mất giữa chừng */ }
  }
  return kqDs;
}

// Chỗ NHẮC TỚI các ID trong `ids` mà không phải dòng định nghĩa.
// Quy tắc bỏ qua (chống nhiễu): (1) dòng là dòng định nghĩa (bảng có cột đầu ID) của một ID trong `boQua` — chỗ đó đã được báo ở mục khác
// (định nghĩa / dẫn chiếu đi-đến / CR liên quan); (2) tiêu đề dạng "### <ID> — …" của chính ID đó (khối chi tiết của định nghĩa).
// Dòng trong bảng phủ, bảng "khác" (thực thể, endpoint…), văn xuôi, tiêu đề khác, khối code (mermaid…) đều tính.
// Kết quả: { file: [{ dong, ids, boi_canh }] }; boi_canh = ô đầu của dòng bảng, nếu không thì tiêu đề gần nhất phía trên.
function quetNhacToi(goc, kq, ids, boQua, dsQuet) {
  const kqN = {};
  if (!kq.co_tai_lieu || !ids.size) return kqN;
  const mh = kq._mo_hinh;
  const dongDn = new Set();
  for (const id of boQua) for (const d of mh.defs.get(id) || []) dongDn.add(`${d.file}:${d.dong}`);
  for (const f of dsQuet || docQuet(goc, kq)) {
    for (const o of f.dong) {
      if (dongDn.has(`${f.file}:${o.so}`)) continue;
      let tim = [...new Set(timIds(o.van))].filter((id) => ids.has(id));
      if (o.loai === 'tieu_de') { const m = RE_TIEU_DE_ID.exec(o.tieu_de); if (m) tim = tim.filter((id) => id !== m[1]); }
      if (!tim.length) continue;
      const o0 = o.loai === 'bang' ? tachO(o.van)[0] : null;
      const boi = o0 === null ? o.tieu_de : /^#?\d*$/.test(o0) ? `${cat(o.tieu_de, 40)} › #${o0}` : o0; // ô đầu chỉ là số thứ tự thì kèm tiêu đề
      (kqN[f.file] ||= []).push({ dong: o.so, ids: tim, boi_canh: cat(boi, 60) || '(đầu tài liệu)' });
    }
  }
  return kqN;
}

// ---------- phân tích ảnh hưởng ----------
function anhHuong(goc, ids, kqCoSan) {
  const kq = kqCoSan || phanTichTruyVet(goc);
  const kqAh = { co_tai_lieu: kq.co_tai_lieu, goc: [], khong_hop_le: [], chua_dinh_nghia: [], tang: [], theo_loai: {}, theo_file: {}, cr_lien_quan: [], nhac_toi: {} };
  if (!kq.co_tai_lieu) return kqAh;
  const mh = kq._mo_hinh;
  const goc0 = new Set();
  for (const tok of ids) {
    const t = timIds(tok);
    if (!t.length) kqAh.khong_hop_le.push(tok);
    t.forEach((x) => goc0.add(x));
  }
  kqAh.goc = [...goc0];
  kqAh.chua_dinh_nghia = kqAh.goc.filter((id) => !mh.defs.has(id));
  const thay = new Set(goc0);
  let hienTai = [...goc0];
  while (hienTai.length) {
    const ke = new Set();
    for (const id of hienTai) {
      for (const tu of mh.vao.get(id) || []) {
        if (['CR', 'BL'].includes(loaiCua(tu)) || thay.has(tu)) continue;
        thay.add(tu);
        ke.add(tu);
      }
    }
    if (ke.size) kqAh.tang.push([...ke].sort((a, b) => a.localeCompare(b, 'en', { numeric: true })));
    hienTai = [...ke];
  }
  const anh = [...thay].filter((id) => !goc0.has(id));
  for (const id of anh) {
    const l = loaiCua(id);
    (kqAh.theo_loai[l] ||= []).push(id);
  }
  for (const l of Object.keys(kqAh.theo_loai)) kqAh.theo_loai[l].sort((a, b) => a.localeCompare(b, 'en', { numeric: true }));
  for (const id of anh) for (const d of mh.defs.get(id) || []) (kqAh.theo_file[d.file] ||= new Set()).add(id);
  for (const f of Object.keys(kqAh.theo_file)) kqAh.theo_file[f] = [...kqAh.theo_file[f]].sort((a, b) => a.localeCompare(b, 'en', { numeric: true }));
  const crs = new Set();
  for (const e of mh.canh) if (loaiCua(e.tu) === 'CR' && thay.has(e.den)) crs.add(e.tu);
  kqAh.cr_lien_quan = [...crs].sort();
  // tài liệu chỉ nhắc tới (C-12): bỏ qua dòng định nghĩa của các ID đã nằm trong kết quả (gốc, bị ảnh hưởng, CR)
  kqAh.nhac_toi = quetNhacToi(goc, kq, thay, new Set([...thay, ...crs]));
  return kqAh;
}

// ---------- xem một ID (C-13) ----------
const SO_DONG_TOI_DA = 60;
const sapTheoSo = (a) => a.sort((x, y) => x.localeCompare(y, 'en', { numeric: true }));

// Gợi ý khi ID không có: cùng loại (+2) hoặc cùng số (+1), gần số nhất trước; tối đa 5
function goiY(mh, id) {
  const so = (x) => (/-(\d+)$/.exec(x) || [])[1];
  const l = loaiCua(id);
  const n = so(id);
  const diem = (x) => (loaiCua(x) === l ? 2 : 0) + (n && so(x) === n ? 1 : 0);
  return [...mh.defs.keys()].filter((x) => x !== id && diem(x) > 0)
    .sort((a, b) => diem(b) - diem(a) || Math.abs(Number(so(a)) - Number(n)) - Math.abs(Number(so(b)) - Number(n)) || a.localeCompare(b, 'en', { numeric: true }))
    .slice(0, 5);
}

// Mọi tiêu đề bắt đầu bằng ID (vd "### BILL-FR-001 — …") và nội dung đến tiêu đề cùng cấp hoặc cao hơn kế tiếp
function khoiChiTiet(dsQuet, id) {
  const kqK = [];
  for (const f of dsQuet) {
    f.dong.forEach((o, i) => {
      if (o.loai !== 'tieu_de') return;
      const m = RE_TIEU_DE_ID.exec(o.tieu_de);
      if (!m || m[1] !== id) return;
      let j = i + 1;
      while (j < f.dong.length && !(f.dong[j].loai === 'tieu_de' && f.dong[j].muc <= o.muc)) j++;
      const nd = f.dong.slice(i + 1, j).map((x) => x.van);
      while (nd.length && !nd[nd.length - 1].trim()) nd.pop();
      kqK.push({ file: f.file, dong: o.so, tieu_de: o.van.trim(), noi_dung: nd.slice(0, SO_DONG_TOI_DA), bi_cat: nd.length > SO_DONG_TOI_DA, tong_dong: nd.length });
    });
  }
  return kqK;
}

function xem(goc, tokens, kqCoSan) {
  const kq = kqCoSan || phanTichTruyVet(goc);
  const kqX = { co_tai_lieu: kq.co_tai_lieu, khong_hop_le: [], ket_qua: [] };
  if (!kq.co_tai_lieu) return kqX;
  const mh = kq._mo_hinh;
  const tlTheoFile = new Map(kq.tai_lieu.map((t) => [t.file, t]));
  const dsQuet = docQuet(goc, kq);
  const nhan = (x) => { const d = mh.chinh(x); return { id: x, nhan: d ? cat(d.o[1] || '', 70) : '(chưa định nghĩa)', huy: !!d && d.huy }; };
  const daCo = new Set();
  for (const tok of tokens) {
    const t = timIds(tok);
    if (!t.length) { kqX.khong_hop_le.push(tok); continue; }
    const id = t[0];
    if (daCo.has(id)) continue;
    daCo.add(id);
    const p = phanLoai(id);
    const ds = mh.defs.get(id) || [];
    const c = mh.chinh(id);
    const di = sapTheoSo([...(mh.ra.get(id) || [])]).map(nhan);
    const den = sapTheoSo([...(mh.vao.get(id) || [])]).map(nhan);
    const kqId = { id, nhap_vao: tok, loai: p.loai, mod: p.mod, da_dinh_nghia: ds.length > 0, huy: !!c && c.huy, dinh_nghia: [], chi_tiet: khoiChiTiet(dsQuet, id), dan_chieu_di: di, dan_chieu_den: den, goi_y: [], nhac_toi: {} };
    for (const d of c ? [c, ...ds.filter((x) => x !== c)] : []) {
      const tl = tlTheoFile.get(d.file) || {};
      const cot = [];
      d.o.forEach((v, j) => { if (v && v.trim()) cot.push({ cot: boDinhDang((d.hdr && d.hdr[j]) || '') || `cột ${j + 1}`, gia_tri: v }); });
      kqId.dinh_nghia.push({ chinh: d === c, file: d.file, dong: d.dong, doc: d.doc, phien_ban: tl.phien_ban || null, nhap: tl.nhap !== false, trang_thai: tl.trang_thai || null, huy: d.huy, cot });
    }
    if (!ds.length) kqId.goi_y = goiY(mh, id);
    // bỏ dòng định nghĩa của chính ID và của các ID đã liệt kê ở dẫn chiếu đi/đến
    kqId.nhac_toi = quetNhacToi(goc, kq, new Set([id]), new Set([id, ...di.map((x) => x.id), ...den.map((x) => x.id)]), dsQuet);
    kqX.ket_qua.push(kqId);
  }
  return kqX;
}

function inNhacToi(nt, tieuDe) {
  const files = Object.keys(nt);
  console.log(`${tieuDe}:${files.length ? '' : ' không có'}`);
  for (const f of files) {
    console.log(`  ${f}`);
    for (const m of nt[f]) console.log(`    dòng ${m.dong}: ${m.ids.join(', ')} ← ${m.boi_canh}`);
  }
}

function inXem(kqX) {
  if (!kqX.co_tai_lieu) { console.log('Chưa có tài liệu dự án, không có gì để xem.'); return; }
  for (const k of kqX.khong_hop_le) console.log(`⚠ "${k}" không phải ID hợp lệ (dạng đúng: BILL-FR-001, NFR-P01, ADR-001…; ID việc như BA-01 không tính)`);
  const inDong = (a) => a.forEach((x) => console.log(`    - ${x.id}${x.huy ? ' [HUỶ]' : ''} — ${x.nhan}`));
  kqX.ket_qua.forEach((r, n) => {
    if (n || kqX.khong_hop_le.length) console.log('');
    console.log(`=== ${r.id}${r.nhap_vao !== r.id ? ` (từ "${r.nhap_vao}")` : ''} — loại ${r.loai}${r.mod ? `, module ${r.mod}` : ''} ===`);
    if (!r.da_dinh_nghia) console.log(`ID chưa được định nghĩa trong tài liệu nào.${r.goi_y.length ? ` Có thể bạn muốn: ${r.goi_y.join(', ')}` : ''}`);
    for (const d of r.dinh_nghia) {
      console.log(`${d.chinh ? 'Định nghĩa' : 'Định nghĩa khác'}: ${d.file}:${d.dong} · DOC-${String(d.doc).padStart(2, '0')} phiên bản ${d.phien_ban || '?'} (${d.nhap ? 'nháp' : 'baseline'}${d.trang_thai && chuan(d.trang_thai) !== (d.nhap ? 'nhap' : 'baseline') ? ', ' + d.trang_thai : ''})${d.huy ? ' · ĐÃ HUỶ' : ''}`);
      for (const c of d.cot) console.log(`  ${c.cot}: ${c.gia_tri}`);
    }
    for (const k of r.chi_tiet) {
      console.log(`Khối chi tiết: ${k.file}:${k.dong}`);
      console.log(`  ${k.tieu_de}`);
      k.noi_dung.forEach((x) => console.log(`  ${x}`));
      if (k.bi_cat) console.log(`  … (đã cắt: hiện ${SO_DONG_TOI_DA}/${k.tong_dong} dòng, mở ${k.file} từ dòng ${k.dong} để đọc tiếp)`);
    }
    console.log(`Dẫn chiếu đi (${r.id} trỏ tới) (${r.dan_chieu_di.length}):${r.dan_chieu_di.length ? '' : ' không có'}`);
    inDong(r.dan_chieu_di);
    console.log(`Dẫn chiếu đến (trỏ tới ${r.id}) (${r.dan_chieu_den.length}):${r.dan_chieu_den.length ? '' : ' không có'}`);
    inDong(r.dan_chieu_den);
    inNhacToi(r.nhac_toi, 'Nhắc tới ở chỗ khác (không phải dòng định nghĩa)');
  });
}

// ---------- CLI ----------
function inTomTat(kq) {
  if (!kq.co_tai_lieu) { console.log(`TRUY VẾT: chưa có tài liệu dự án (${kq.thu_muc}/)`); return; }
  console.log(`TRUY VẾT (${kq.thu_muc}/): ${kq.tai_lieu.length} tài liệu, chế độ: ${kq.che_do || 'chưa khai báo'}`);
  console.log('  ID theo loại: ' + (Object.entries(kq.so_id_theo_loai).map(([k, v]) => `${k}=${v}`).join(', ') || 'không có'));
  console.log(`  CR theo trạng thái: ${Object.entries(kq.cr.theo_trang_thai).map(([k, v]) => `${k}=${v}`).join(', ')}`);
  console.log(`  LỖI: ${kq.loi.length}`);
  for (const l of kq.loi) console.log(`    ✗ [${l.ma}]${l.id ? ' ' + l.id : ''}${l.file ? ' (' + l.file + ')' : ''}: ${l.thong_bao}`);
  console.log(`  CẢNH BÁO: ${kq.canh_bao.length}`);
  for (const l of kq.canh_bao) console.log(`    ⚠ [${l.ma}]${l.id ? ' ' + l.id : ''}${l.file ? ' (' + l.file + ')' : ''}: ${l.thong_bao}`);
  console.log(`  Chưa kiểm bằng script (cần đọc): ${kq.chua_ho_tro.join(', ')}`);
}

function inAnhHuong(ah, ids) {
  if (!ah.co_tai_lieu) { console.log('Chưa có tài liệu dự án, không có gì để phân tích.'); return; }
  console.log(`ẢNH HƯỞNG của: ${ah.goc.join(', ') || '(không có ID hợp lệ)'}`);
  for (const k of ah.khong_hop_le) console.log(`  ⚠ "${k}" không phải ID hợp lệ`);
  for (const k of ah.chua_dinh_nghia) console.log(`  ⚠ ${k} chưa được định nghĩa trong tài liệu`);
  const tong = Object.values(ah.theo_loai).reduce((s, a) => s + a.length, 0);
  console.log(`Tổng: ${tong} ID bị ảnh hưởng`);
  ah.tang.forEach((t, k) => console.log(`  Tầng ${k + 1}: ${t.join(', ')}`));
  console.log('Theo loại:');
  for (const l of THU_TU_LOAI) if (ah.theo_loai[l]) console.log(`  ${l} (${ah.theo_loai[l].length}): ${ah.theo_loai[l].join(', ')}`);
  console.log('Theo tài liệu:');
  for (const [f, a] of Object.entries(ah.theo_file)) console.log(`  ${f}: ${a.join(', ')}`);
  inNhacToi(ah.nhac_toi, 'Tài liệu nhắc tới (không định nghĩa)');
  console.log(`CR liên quan: ${ah.cr_lien_quan.join(', ') || 'không có'}`);
}

const CACH_DUNG = [
  'Dùng:  node thong-ke/truy-vet.js                              kiểm truy vết, ghi tai-lieu/ma-tran-truy-vet.md',
  '       node thong-ke/truy-vet.js --thu-muc <thư mục>                 như trên nhưng chỉ báo lỗi/cảnh báo của file dưới thư mục đó',
  '       node thong-ke/truy-vet.js anh-huong <ID> [ID...]       ảnh hưởng của ID (theo tầng) + tài liệu chỉ nhắc tới',
  '       node thong-ke/truy-vet.js xem <ID> [ID...] [--json]    lát cắt một ID: định nghĩa, chi tiết, dẫn chiếu, chỗ nhắc tới',
].join('\n');

function chayCli(argv) {
  if (['-h', '--help', 'help'].includes(argv[0])) { console.log(CACH_DUNG); return; }
  if (argv[0] === 'anh-huong') {
    const ids = argv.slice(1);
    if (!ids.length) { console.error(CACH_DUNG); return; }
    inAnhHuong(anhHuong(GOC_MAC_DINH, ids), ids);
    return;
  }
  if (argv[0] === 'xem') {
    const json = argv.includes('--json');
    const ids = argv.slice(1).filter((a) => a !== '--json');
    if (!ids.length) { console.error(CACH_DUNG); return; }
    const kqX = xem(GOC_MAC_DINH, ids);
    if (json) console.log(JSON.stringify(kqX, null, 2)); else inXem(kqX);
    return;
  }
  const kq = phanTichTruyVet(GOC_MAC_DINH);
  const ft = argv.indexOf('--thu-muc');
  const f = ghiMaTran(GOC_MAC_DINH, kq); // ma trận luôn đầy đủ; bộ lọc chỉ áp cho phần in
  if (ft !== -1 && argv[ft + 1]) {
    // chỉ BÁO lỗi/cảnh báo của file nằm dưới thư mục đã cho (tính toán vẫn toàn cục); lỗi toàn cục (không gắn file) vẫn hiện
    const tm = argv[ft + 1].replace(/\\/g, '/').replace(/^\.\//, '').replace(/\/+$/, '');
    const trong = (l) => !l.file || l.file === tm || l.file.startsWith(tm + '/');
    const nL = kq.loi.length;
    const nC = kq.canh_bao.length;
    kq.loi = kq.loi.filter(trong);
    kq.canh_bao = kq.canh_bao.filter(trong);
    console.log(`(lọc theo thư mục ${tm}: ẩn ${nL - kq.loi.length} lỗi, ${nC - kq.canh_bao.length} cảnh báo ở file ngoài thư mục)`);
  }
  inTomTat(kq);
  if (f) console.log(`Đã ghi ${f}`);
}

module.exports = { phanTichTruyVet, ghiMaTran, anhHuong, xem, timIds, phanLoai, timTuMoHo, MAU_ID };
if (require.main === module) chayCli(process.argv.slice(2));
