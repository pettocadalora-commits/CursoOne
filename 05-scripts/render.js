// Converte um .dc.html em HTML estático autônomo
const fs = require('fs');
const [,, inp, out] = process.argv;
const src = fs.readFileSync(inp, 'utf8');

const script = src.match(/<script type="text\/x-dc"[^>]*>([\s\S]*?)<\/script>/)[1];
class DCLogic { constructor() { this.props = {}; this.state = {}; } }
const Component = new Function('DCLogic', script + '\nreturn Component;')(DCLogic);
const vals = new Component().renderVals();

const helmet = src.match(/<helmet>([\s\S]*?)<\/helmet>/)[1];
let body = src.match(/<\/helmet>([\s\S]*?)<\/x-dc>/)[1];
const title = src.match(/<title>(.*?)<\/title>/)[1];
const lang = src.match(/<html lang="([^"]+)"/)[1];

const get = (path, scope) => path.trim().split('.').reduce((o, k) => (o == null ? undefined : o[k]), scope);
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

function findBlock(s, tag, from) {
  const open = s.indexOf('<' + tag, from);
  if (open < 0) return null;
  const openEnd = s.indexOf('>', open) + 1;
  let depth = 1, i = openEnd;
  const re = new RegExp('<(/?)' + tag + '\\b', 'g');
  re.lastIndex = openEnd;
  let m;
  while ((m = re.exec(s))) {
    depth += m[1] ? -1 : 1;
    if (depth === 0) {
      const close = s.indexOf('>', m.index) + 1;
      return { open, openTag: s.slice(open, openEnd), inner: s.slice(openEnd, m.index), end: close };
    }
  }
  throw new Error('unbalanced ' + tag);
}

function render(s, scope) {
  let out = '';
  let i = 0;
  while (true) {
    const nf = s.indexOf('<sc-for', i), ni = s.indexOf('<sc-if', i);
    const cands = [nf, ni].filter((x) => x >= 0);
    if (!cands.length) break;
    const pos = Math.min(...cands);
    const tag = pos === nf ? 'sc-for' : 'sc-if';
    const b = findBlock(s, tag, pos);
    out += subst(s.slice(i, b.open), scope);
    if (tag === 'sc-for') {
      const list = get(b.openTag.match(/list="\{\{(.*?)\}\}"/)[1], scope) || [];
      const as = b.openTag.match(/as="(\w+)"/)[1];
      list.forEach((item, idx) => { out += render(b.inner, { ...scope, [as]: item, $index: idx }); });
    } else {
      if (get(b.openTag.match(/value="\{\{(.*?)\}\}"/)[1], scope)) out += render(b.inner, scope);
    }
    i = b.end;
  }
  return out + subst(s.slice(i), scope);
}
const subst = (s, scope) => s.replace(/\{\{(.*?)\}\}/g, (_, p) => { const v = get(p, scope); return v == null ? '' : esc(v); });

const html = `<!doctype html>
<html lang="${lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${title}</title>
${helmet.trim()}
</head>
<body>${render(body, vals)}</body>
</html>
`;
fs.writeFileSync(out, html);
console.log('ok', out, html.length);
