'use strict';
/** Ghép partials → tai-lieu/DOC-07-acceptance-criteria.md */
const fs = require('fs');
const path = require('path');

const GOC = path.resolve(__dirname, '../..');
const PART = path.join(__dirname, 'partials');
const OUT = path.join(GOC, 'tai-lieu', 'DOC-07-acceptance-criteria.md');

const MODULE_FILES = [
  'MENU-ac.md',
  'DON-A-ac.md',
  'DON-B-ac.md',
  'TT-ac.md',
  'CA-ac.md',
  'KHO-A-ac.md',
  'KHO-B-ac.md',
];

function section(raw, ...needles) {
  const lines = raw.split(/\r?\n/);
  let start = -1;
  for (let i = 0; i < lines.length; i++) {
    if (!lines[i].startsWith('## ')) continue;
    const h = lines[i].toLowerCase();
    if (needles.every((n) => h.includes(n.toLowerCase()))) {
      start = i;
      break;
    }
  }
  if (start < 0) return '';
  let end = lines.length;
  for (let i = start + 1; i < lines.length; i++) {
    if (lines[i].startsWith('## ')) {
      end = i;
      break;
    }
  }
  return lines.slice(start + 1, end).join('\n').trim();
}

function tableBody(block) {
  const lines = block.split(/\r?\n/).filter((l) => l.trim().startsWith('|'));
  if (lines.length < 2) return [];
  // skip header + separator
  return lines.slice(2).filter((l) => !/^\|\s*---/.test(l));
}

function mergeRows(blocks, header) {
  const rows = [];
  for (const b of blocks) rows.push(...tableBody(b));
  const sep =
    '|' +
    Array(header.split('|').length - 2)
      .fill('---')
      .join('|') +
    '|';
  return [header, sep, ...rows].join('\n');
}

const catalogs = [];
const scenarios = [];
const covers = [];
const questions = [];

for (const f of MODULE_FILES) {
  const p = path.join(PART, f);
  if (!fs.existsSync(p)) throw new Error('Thiếu ' + f);
  const raw = fs.readFileSync(p, 'utf8');
  const cat =
    section(raw, 'danh mục') ||
    section(raw, 'danh muc');
  const scen =
    section(raw, 'kịch bản') ||
    section(raw, 'kich ban') ||
    section(raw, 'cho trước') ||
    section(raw, '3.');
  const cov =
    section(raw, 'bảng phủ') ||
    section(raw, 'bang phu') ||
    section(raw, '5.');
  const q =
    section(raw, 'câu hỏi') ||
    section(raw, 'cau hoi') ||
    section(raw, '7.');
  if (!cat) console.warn('no catalog', f);
  if (!scen) console.warn('no scenario', f);
  if (!cov) console.warn('no cover', f);
  catalogs.push(cat);
  scenarios.push(scen);
  covers.push(cov);
  if (q) questions.push(q);
}

const nfrRaw = fs.readFileSync(path.join(PART, 'NFR-ac.md'), 'utf8');
const nfrTable = section(nfrRaw, 'tiêu chí phi') || section(nfrRaw, '4.');
const nfrQ = section(nfrRaw, 'câu hỏi') || section(nfrRaw, '7.');
if (nfrQ) questions.push(nfrQ);

const header = fs.readFileSync(path.join(PART, '00-header.md'), 'utf8').trim();
const footer = fs.readFileSync(path.join(PART, '99-footer-stub.md'), 'utf8').trim();

const catalogHeader =
  '| ID | Tên kịch bản | Loại (đúng / sai / biên / ngoại lệ) | Ưu tiên (MoSCoW) | Trace (FR, BR, UC) | Duyệt |';
const coverHeader = '| FR | Ưu tiên | AC đúng | AC sai / biên / ngoại lệ | Đủ? |';
const qHeader =
  '| # | Câu hỏi | Liên quan tới (AC / FR / BR) | Hỏi ai (SH) | Hạn | Trả lời | Duyệt |';

// Đánh số lại câu hỏi mở
const qRows = [];
let qn = 1;
for (const block of questions) {
  for (const row of tableBody(block)) {
    const cells = row.split('|').slice(1, -1).map((c) => c.trim());
    if (!cells.length) continue;
    // chuẩn hoá 6 cột nội dung + Duyệt
    while (cells.length < 6) cells.push('');
    if (cells.length === 6) cells.push(''); // thiếu Duyệt
    cells[0] = String(qn++);
    qRows.push('| ' + cells.slice(0, 7).join(' | ') + ' |');
  }
}

const out = [
  header,
  '',
  '## 2. Danh mục tiêu chí chấp nhận',
  mergeRows(catalogs, catalogHeader),
  '',
  '## 3. Kịch bản Cho trước / Khi / Thì',
  'Bắt buộc cho AC mức Must. Dữ liệu là dữ liệu giả.',
  '',
  scenarios.filter(Boolean).join('\n\n'),
  '',
  '## 4. Tiêu chí phi chức năng',
  nfrTable.trim(),
  '',
  '## 5. Bảng phủ FR → AC',
  mergeRows(covers, coverHeader),
  '',
  footer.match(/^## 6\.[\s\S]*?(?=^## 8\.)/m)?.[0]?.trim() ||
    footer.split('## 8.')[0].trim(),
  '',
  '## 7. Câu hỏi mở',
  [
    qHeader,
    '|' + Array(7).fill('---').join('|') + '|',
    ...qRows,
  ].join('\n'),
  '',
  '## 8. Phê duyệt ▸ full',
  footer.includes('## 8.')
    ? footer.split(/## 8\.[^\n]*\n/)[1].trim()
    : '',
  '',
].join('\n');

fs.writeFileSync(OUT, out.replace(/\n{3,}/g, '\n\n') + '\n', 'utf8');
const text = fs.readFileSync(OUT, 'utf8');
const ac = new Set([...text.matchAll(/\| ((?:MENU|DON|TT|CA|KHO)-AC-\d{3}) \|/g)].map((m) => m[1]));
const acnfr = new Set([...text.matchAll(/\| (AC-NFR-\d{3}) \|/g)].map((m) => m[1]));
console.log('Wrote', OUT);
console.log('AC', ac.size, 'AC-NFR', acnfr.size, 'câu hỏi', qRows.length);
console.log('bytes', fs.statSync(OUT).size);
