'use strict';
const fs = require('fs');
const path = require('path');

function renumberFile(file, prefix, startNew) {
  let t = fs.readFileSync(file, 'utf8');
  const re = new RegExp(prefix + '\\d{3}', 'g');
  const ids = [...new Set([...t.matchAll(re)].map((m) => m[0]))].sort(
    (a, b) => Number(a.slice(-3)) - Number(b.slice(-3)),
  );
  if (!ids.length) throw new Error('no ids in ' + file);
  const map = new Map();
  ids.forEach((old, i) => {
    map.set(old, prefix + String(startNew + i).padStart(3, '0'));
  });
  for (const old of map.keys()) t = t.split(old).join('@@' + old + '@@');
  for (const [old, neu] of map) t = t.split('@@' + old + '@@').join(neu);
  fs.writeFileSync(file, t);
  const after = [...new Set([...t.matchAll(re)].map((m) => m[0]))].sort(
    (a, b) => Number(a.slice(-3)) - Number(b.slice(-3)),
  );
  console.log(
    path.basename(file),
    ids.length,
    ids[0],
    '->',
    map.get(ids[0]),
    '...',
    ids[ids.length - 1],
    '->',
    map.get(ids[ids.length - 1]),
    'afterUnique',
    after.length,
  );
}

const part = path.join(__dirname, 'partials');
renumberFile(path.join(part, 'DON-B-ac.md'), 'DON-AC-', 115);
renumberFile(path.join(part, 'KHO-B-ac.md'), 'KHO-AC-', 80);
