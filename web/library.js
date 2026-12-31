const $ = id => document.getElementById(id);
const icons = {
  search: '<circle cx="10.5" cy="10.5" r="7.5"/><path d="m16 16 5 5"/>',
  moon: '<path d="M20.9 13A9 9 0 0 1 11 3.1 9 9 0 1 0 20.9 13Z"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/>',
  file: '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M8 12h8m-8 4h6"/>',
  layers: '<path d="m2 7 10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5"/>',
  calendar: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 3v4m10-4v4M3 10h18"/>',
  down: '<path d="m6 9 6 6 6-6"/>',
  up: '<path d="M12 20V4m-7 7 7-7 7 7"/>',
  left: '<path d="m15 6-6 6 6 6"/>',
  right: '<path d="m9 6 6 6-6 6"/>',
  sort: '<path d="M7 20V4L3 8m4-4 4 4m6-4v16l-4-4m4 4 4-4"/>',
  cards: '<rect x="3" y="4" width="18" height="6" rx="1.3"/><rect x="3" y="14" width="18" height="6" rx="1.3"/>',
  list: '<path d="M8 5h13M8 12h13M8 19h13M3 5h.5M3 12h.5M3 19h.5"/>',
  menu: '<path d="M3 5h18M3 12h18M3 19h18"/>',
  close: '<path d="m5 5 14 14M5 19 19 5"/>',
  grid: '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
  folder: '<path d="M3 19V5a2 2 0 0 1 2-2h5l2 3h8a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2ZM3 10h19"/>',
  cube: '<path d="M3 7v10l9 5 9-5V7L12 2zM3 7l9 5 9-5m-9 5v10"/>',
  target: '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="2.5"/><path d="M12 1v4m0 14v4M1 12h4m14 0h4"/>',
  wave: '<path d="M2 12h5l3-9 4 18 3-9h5"/>',
  gauge: '<path d="M4 18a10 10 0 1 1 16 0H4Zm8-4 5-6M5 12h1m2-6 .5 1M12 5v1"/><circle cx="12" cy="14" r="1.4"/>',
  nav: '<path d="m3 10 18-7-7 18-3-8z"/>',
  atom: '<ellipse cx="12" cy="12" rx="11" ry="4.5" transform="rotate(45 12 12)"/><ellipse cx="12" cy="12" rx="11" ry="4.5" transform="rotate(-45 12 12)"/><circle cx="12" cy="12" r="1" fill="currentColor"/>',
  user: '<circle cx="12" cy="7" r="4"/><path d="M4 21v-2a5 5 0 0 1 5-5h6a5 5 0 0 1 5 5v2"/>',
  people: '<circle cx="9" cy="8" r="3.5"/><path d="M2 20v-1a5 5 0 0 1 5-5h4a5 5 0 0 1 5 5v1M16 4.8a3.5 3.5 0 0 1 0 6.4M18.5 14.3A5 5 0 0 1 22 19v1"/>',
  pin: '<path d="M12 22s7-7.2 7-12.5a7 7 0 0 0-14 0C5 14.8 12 22 12 22Z"/><circle cx="12" cy="9.5" r="2.5"/>',
  map: '<path d="m2 6 6-3 8 3 6-3v15l-6 3-8-3-6 3zM8 3v15m8-12v15"/>',
  bookmark: '<path d="M6 3a1 1 0 0 0-1 1v17l7-4 7 4V4a1 1 0 0 0-1-1Z"/>',
  code: '<path d="m7 7-5 5 5 5m10-10 5 5-5 5M14 4l-4 16"/>',
  star: '<path d="m12 2 3 6.5 7 1-5 5 .9 7-5.9-3.2-6 3.2 1-7-5-5 7-1z"/>',
  lab: '<path d="M8 2h8M10 2v7l-7 11q-.4 2 2 2h14q2.4 0 2-2L14 9V2M7 14h10"/>'
};
function icon(name) {
  return '<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + icons[name] + '</svg>';
}
document.querySelectorAll('[data-icon]').forEach(i => i.outerHTML = icon(i.dataset.icon));
const { topics, categories, labs, slugs } = JSON.parse($('data').textContent);
const groupNames = Object.keys(topics);
const current = categories.flatMap(([, names]) => names).filter(name => topics[name]);
const archived = groupNames.filter(name => !current.includes(name));
const labNames = Object.keys(labs);
const groupIcons = { 'SLAM':'cube', '几何退化与可观测性':'target', '滤波一致性与过度自信':'wave', '气压辅助导航与高度估计':'gauge', 'VLN':'nav',
  '三维重建':'layers', '3D Grounding 与度量空间':'pin', '空间记忆与语义地图':'map', '空间推理':'atom', '人形导航与感知行走':'user', '社交导航':'people' };
const saved = new Set(JSON.parse(localStorage.getItem('daily.saved') || '[]'));
const unique = new Map();
for (const group of [...current, ...archived]) {
  for (const paper of topics[group]) {
    const existing = unique.get(paper.id);
    const groups = existing?.groups || [];
    groups.push(group);
    if (!existing || paper.date > existing.date) unique.set(paper.id, {...paper, groups});
    paper.groups = [group];
  }
}
const allPapers = [...unique.values()];
const dates = allPapers.map(p => p.date).sort();
const format = n => n.toLocaleString('en-US');
const escapeHTML = s => String(s).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
$('total').textContent = format(allPapers.length);
$('numGroups').textContent = groupNames.length;
$('dates').textContent = (dates[0] + ' – ' + dates.at(-1)).replaceAll('-', '.');
document.querySelector('[data-page="labs"]').hidden = !labNames.length;
let page, group, source, filtered, pageNumber = 1;
const pageSize = 30;
const expandedIds = new Set();

function groupLink(name, label, size, type) {
  const link = page === 'papers' ? slugs[name] || 'all' : page + (name ? '/' + (slugs[name] || name) : '');
  return `<a class="group" href="#${encodeURI(link)}" ${group === name ? 'aria-current="page"' : ''}>
    <span class="group-name">${icon(type)}${escapeHTML(label)}</span><small>${format(size)}</small></a>`;
}
function renderSidebar() {
  const drawer = '<button class="square" id="closeGroups" aria-label="关闭分组">' + icon('close') + '</button>';
  if (page === 'labs') {
    $('sidebar').innerHTML = drawer + groupLink('', '全部项目', source.length, 'grid') +
      labNames.map(name => groupLink(name, name, Object.keys(labs[name]).length, 'lab')).join('');
    return;
  }
  function section(title, names) {
    const rows = names.map(name => {
      const size = page === 'saved' ? source.filter(p => p.groups.includes(name)).length : topics[name].length;
      return size || group === name ? groupLink(name, name, size, groupIcons[name] || 'folder') : '';
    }).join('');
    return rows ? `<details class="group-section" open><summary>${title}${icon('down')}</summary>${rows}</details>` : '';
  }
  $('sidebar').innerHTML = drawer + groupLink('', page === 'saved' ? '全部收藏' : '全部论文', source.length, page === 'saved' ? 'bookmark' : 'grid')
    + categories.map(([title, names]) => section(title, names.filter(name => topics[name]))).join('') + section('历史分组', archived);
}

function setMenu(open) {
  document.body.classList.toggle('menu', open);
  $('shade').hidden = !open;
  $('openGroups').setAttribute('aria-expanded', open);
  if (open) $('closeGroups').focus();
}
$('openGroups').onclick = () => setMenu(true);
$('shade').onclick = () => setMenu(false);
$('sidebar').onclick = event => {
  if (event.target.closest('a,button')) setMenu(false);
};
function goToResults() {
  const top = document.querySelector('.workspace').getBoundingClientRect().top + scrollY;
  window.scrollTo(0, top - document.querySelector('header').offsetHeight - 18);
}
function option(value, label) {
  return `<option value="${value}">${label}</option>`;
}

function route() {
  expandedIds.clear();
  const [key, sub] = decodeURIComponent(location.hash.slice(1)).split('/');
  page = (key === 'labs' && labNames.length) || key === 'saved' ? key : 'papers';
  const isLab = page === 'labs';
  group = isLab ? labNames.find(name => name === sub) : groupNames.find(name => slugs[name] === (page === 'papers' ? key : sub));
  group = group || '';
  $('items').classList.toggle('in-group', Boolean(group));
  if (isLab) {
    source = labNames.flatMap(org => Object.values(labs[org]).map(repo => ({...repo, org})));
  } else {
    source = page === 'saved' ? allPapers.filter(p => saved.has(p.id)) : allPapers;
  }
  const label = group || { papers:'全部论文', saved:'我的收藏', labs:'实验室项目' }[page];
  document.title = label + ' · arXiv Daily';
  $('heading').textContent = label;
  document.querySelectorAll('nav a').forEach(a => {
    if (a.dataset.page === page) a.setAttribute('aria-current', 'page');
    else a.removeAttribute('aria-current');
  });
  renderSidebar();
  $('query').value = '';
  $('query').placeholder = isLab ? '搜索项目或实验室' : group ? '搜索组内论文、作者或关键词' : '搜索论文、作者或关键词';
  $('query').setAttribute('aria-label', $('query').placeholder);
  $('monthControl').hidden = isLab;
  $('order').innerHTML = isLab ? option('stars', '星标优先') + option('name', '按名称排序')
    : option('new', '最新优先') + option('old', '最早优先');
  if (!isLab) {
    const months = [...new Set(inGroup().map(p => p.date.slice(0, 7)))].sort().reverse();
    $('month').innerHTML = option('', '全部月份') + months.map(m => option(m, m)).join('');
  }
  applyFilters();
}

function inGroup() {
  if (!group) return source;
  if (page === 'papers') return topics[group];
  if (page === 'saved') return source.filter(p => p.groups.includes(group));
  return source.filter(p => p.org === group);
}
function applyFilters() {
  const search = $('query').value.toLowerCase().trim();
  $('orderLabel').textContent = $('order').selectedOptions[0].text;
  $('monthLabel').textContent = $('month').value || '全部月份';
  if (page === 'labs') {
    filtered = inGroup().filter(r => [r.name,r.org,r.chinese_desc,r.description].join(' ').toLowerCase().includes(search));
    filtered.sort((a,b) => $('order').value === 'name' ? a.name.localeCompare(b.name) : b.stars - a.stars);
  } else {
    filtered = inGroup().filter(p => p.date.startsWith($('month').value) &&
      (!search || [p.title,p.author,p.id,p.summary].join(' ').toLowerCase().includes(search)));
    const direction = $('order').value === 'new' ? -1 : 1;
    filtered.sort((a,b) => direction * (a.date.localeCompare(b.date) || a.id.localeCompare(b.id)));
  }
  pageNumber = 1;
  renderItems();
}

function external(url, text) {
  return `<a href="${escapeHTML(url)}" target="_blank" rel="noopener">${text}</a>`;
}
function summaryPreview(text) {
  return text.replace(/^[◆\s]+/, '').split(/◆|\n/)[0];
}
function setAbstract(article, paper, expanded) {
  if (article.classList.contains('expanded') === expanded) return;
  article.classList.toggle('expanded', expanded);
  const summary = article.querySelector('.abstract');
  if (expanded) {
    summary.innerHTML = paper.summary.split(/(?=◆)|\n/).map(line => line.trim()).filter(Boolean)
      .map(line => `<p class="${line.startsWith('◆') ? 'point' : ''}">${escapeHTML(line.replace(/^◆\s*/, ''))}</p>`).join('');
  } else {
    summary.textContent = summaryPreview(paper.summary);
  }
  const button = article.querySelector('.expand');
  button.setAttribute('aria-expanded', expanded);
  button.firstChild.textContent = expanded ? '收起摘要' : '展开摘要';
}
function updateAbstractToggle() {
  const button = $('toggleAbstracts');
  button.hidden = page === 'labs' || !filtered.some(p => p.summary);
  if (button.hidden) return;
  const allOpen = filtered.every(p => !p.summary || expandedIds.has(p.id));
  button.setAttribute('aria-expanded', allOpen);
  const scope = $('query').value.trim() ? '匹配' : $('month').value ? '本月' : group ? '本组' : '全部';
  button.querySelector('span').textContent = (allOpen ? '收起' : '展开') + scope + '摘要';
}
function syncAbstracts() {
  updateAbstractToggle();
  if ($('toggleAbstracts').hidden) return;
  for (const article of $('items').children) {
    const paper = filtered[article.dataset.index];
    setAbstract(article, paper, expandedIds.has(paper.id));
  }
}
$('toggleAbstracts').onclick = () => {
  const expand = $('toggleAbstracts').getAttribute('aria-expanded') !== 'true';
  for (const paper of filtered) {
    if (!paper.summary) continue;
    if (expand) expandedIds.add(paper.id);
    else expandedIds.delete(paper.id);
  }
  syncAbstracts();
};
function paperCard(p, index) {
  const tags = p.groups.map(name => {
    const href = (page === 'saved' ? 'saved/' : '') + slugs[name];
    return `<a class="tag" data-tone="${current.indexOf(name)}" href="#${href}">${escapeHTML(name)}</a>`;
  }).join('');
  const title = escapeHTML(p.title);
  const label = saved.has(p.id) ? '取消收藏' : '收藏论文';
  return `<article data-index="${index}">
    <button class="bookmark square" aria-label="${label}" title="${label}" aria-pressed="${saved.has(p.id)}">${icon('bookmark')}</button>
    <div class="meta"><div class="tags">${tags}</div><time>${icon('calendar')}${p.date}</time>
      <span class="author">${icon('user')}${escapeHTML(p.author)}</span></div>
    <h3>${external('https://arxiv.org/abs/' + p.id, title)}</h3>
    <div class="abstract">${escapeHTML(summaryPreview(p.summary))}</div>
    <div class="actions">
      ${external(p.pdf, icon('file') + 'PDF')}
      ${p.code ? external(p.code, icon('code') + '代码') : ''}
      ${p.summary ? '<button class="expand" aria-expanded="false">展开摘要' + icon('down') + '</button>' : ''}
    </div>
  </article>`;
}
function projectCard(repo) {
  const desc = repo.chinese_desc || repo.description || '';
  return `<article>
    <div class="meta"><a class="tag" href="#labs/${repo.org}">${escapeHTML(repo.org)}</a>
    <span class="stars">${icon('star')}${format(repo.stars)}</span></div>
    <h3>${external(repo.url, escapeHTML(repo.name))}</h3>
    <p class="abstract">${escapeHTML(desc)}</p>
  </article>`;
}
function emptyState() {
  const noSaved = page === 'saved' && !inGroup().length;
  const title = noSaved ? '暂无收藏' : '没有匹配的结果';
  const note = noSaved ? '点击论文右上角的书签，收藏会保存在此浏览器。' : '试试其他关键词，或清除筛选条件。';
  const button = noSaved ? '浏览论文' : '清除筛选';
  return `<div class="empty">${icon(noSaved ? 'bookmark' : 'search')}<h3>${title}</h3>
    <p>${note}</p><button class="btn" id="reset">${button}</button></div>`;
}
function pagination(pages) {
  if (pages <= 1) return '';
  function button(n, content, label) {
    return `<button data-page="${n}" aria-label="${label}" ${n === pageNumber ? 'aria-current="page"' : ''}
      ${n < 1 || n > pages ? 'disabled' : ''}>${content}</button>`;
  }
  let nav = button(pageNumber - 1, icon('left'), '上一页');
  for (let n = 1; n <= pages; n++) {
    if (n === 1 || n === pages || Math.abs(n - pageNumber) <= 1) nav += button(n, n, '第 ' + n + ' 页');
    else if (Math.abs(n - pageNumber) === 2) nav += '…';
  }
  return nav + button(pageNumber + 1, icon('right'), '下一页');
}
function renderItems() {
  // 分组内一次呈现所有标题，便于用浏览器查找。
  const size = group ? filtered.length || 1 : pageSize;
  const start = (pageNumber - 1) * size;
  const rows = filtered.slice(start, start + size);
  $('count').textContent = format(filtered.length);
  $('items').innerHTML = rows.length ? rows.map((row, i) =>
    page === 'labs' ? projectCard(row) : paperCard(row, start + i)).join('') : emptyState();
  $('pageNav').innerHTML = pagination(Math.ceil(filtered.length / size));
  syncAbstracts();
}
$('pageNav').onclick = event => {
  const target = event.target.closest('button');
  if (!target) return;
  pageNumber = Number(target.dataset.page);
  renderItems();
  goToResults();
};
$('items').onclick = event => {
  const button = event.target.closest('button');
  if (!button) return;
  if (button.id === 'reset') {
    if (page === 'saved' && !inGroup().length) location.hash = 'all';
    else route();
    return;
  }
  const article = button.closest('article');
  const p = filtered[article.dataset.index];
  if (button.classList.contains('bookmark')) {
    if (saved.has(p.id)) saved.delete(p.id);
    else saved.add(p.id);
    localStorage.setItem('daily.saved', JSON.stringify([...saved]));
    button.setAttribute('aria-pressed', saved.has(p.id));
    button.title = saved.has(p.id) ? '取消收藏' : '收藏论文';
    button.setAttribute('aria-label', button.title);
    if (page === 'saved') {
      source = source.filter(item => item.id !== p.id);
      filtered = filtered.filter(item => item.id !== p.id);
      pageNumber = Math.min(pageNumber, Math.ceil(filtered.length / pageSize) || 1);
      renderSidebar();
      renderItems();
    }
  } else {
    if (expandedIds.has(p.id)) expandedIds.delete(p.id);
    else expandedIds.add(p.id);
    setAbstract(article, p, expandedIds.has(p.id));
    updateAbstractToggle();
  }
};
function setView(compact) {
  $('items').classList.toggle('compact', compact);
  $('cards').setAttribute('aria-pressed', !compact);
  $('compact').setAttribute('aria-pressed', compact);
}
function setTheme(dark) {
  document.documentElement.classList.toggle('dark', dark);
  $('theme').innerHTML = icon(dark ? 'sun' : 'moon');
  $('theme').title = dark ? '切换浅色模式' : '切换深色模式';
  $('theme').setAttribute('aria-label', $('theme').title);
}
$('theme').onclick = () => {
  const dark = !document.documentElement.classList.contains('dark');
  setTheme(dark);
  localStorage.setItem('daily.theme', dark ? 'dark' : 'light');
  drawLandscape();
};
$('compact').onclick = () => setView(true);
$('cards').onclick = () => setView(false);
$('month').onchange = $('order').onchange = $('query').oninput = () => {
  applyFilters();
  if (document.querySelector('.workspace').getBoundingClientRect().top < 0) goToResults();
};
window.onkeydown = event => {
  if (event.key === '/' && document.activeElement !== $('query')) {
    event.preventDefault();
    $('query').focus();
  }
  if (event.key === 'Escape') setMenu(false);
};
function navigate() {
  route();
  if (document.querySelector('.workspace').getBoundingClientRect().top < 0) goToResults();
}
window.onhashchange = navigate;
document.onclick = event => {
  const link = event.target.closest('a[href^="#"]');
  if (link && link.hash === location.hash) navigate();
};
matchMedia('(max-width: 900px)').onchange = () => setMenu(false);
window.onscroll = () => $('up').hidden = scrollY < 500;
$('up').onclick = () => scrollTo(0, 0);
setView(false);
setTheme(localStorage.getItem('daily.theme') === 'dark');
route();

// 投影采样曲面，按横幅的实际尺寸绘制网格和点云。
function drawLandscape() {
  const canvas = $('landscape');
  const w = canvas.clientWidth, h = canvas.clientHeight;
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  canvas.width = w * dpr;
  canvas.height = h * dpr;
  const ctx = canvas.getContext('2d');
  ctx.scale(dpr, dpr);
  const dark = document.documentElement.classList.contains('dark');
  const width = Math.min(w * .68, w < 740 ? w * .57 : 820);
  const start = w - width;
  const blue = dark ? '112,180,255' : '37,110,251';
  const rgb = a => 'rgba(' + blue + ',' + a + ')';
  for (let x = start; x < w; x += 16) {
    ctx.fillStyle = rgb(.18 * (x - start) / width);
    for (let y = 8; y < h; y += 16) ctx.fillRect(x, y, 1.4, 1.4);
  }
  const peak = (x, y) => Math.exp(-x*x - y*y);
  const rows = 61, cols = Math.ceil(width / 7);
  function project(u, v) {
    const z = .49 * peak((u-.32)*6, (v-.42)*4) +
      .74 * peak((u-.74)*5.3, (v-.34)*3.4) +
      .42 * peak((u-1.07)*7, (v-.55)*5) +
      .16 * Math.sin(13*u+5*v) * Math.sin(Math.PI*v);
    return [start + (u-.22*v)*width, h*(.64 + .8*v - z)];
  }
  for (let j = 0; j < rows; j++) {
    const v = j / (rows - 1);
    const points = [];
    for (let i = 0; i <= cols*1.3; i++) points.push(project(i/cols, v));
    ctx.beginPath();
    for (const [x,y] of points) ctx.lineTo(x,y);
    ctx.lineWidth = .7;
    ctx.strokeStyle = rgb(.28 + v * .45);
    ctx.stroke();
    ctx.lineTo(w, h*2);
    ctx.lineTo(start, h*2);
    ctx.closePath();
    ctx.fillStyle = rgb(.021);
    ctx.fill();
    ctx.beginPath();
    points.forEach(([x,y], i) => {
      ctx.moveTo(x,y);
      ctx.lineTo(...project(i/cols, v+1/(rows-1)));
    });
    ctx.strokeStyle = rgb(.22);
    ctx.stroke();
    ctx.fillStyle = dark ? '#b2d7ff' : rgb(.87);
    if (j%2 === 0) points.forEach(([x,y],i) => {
      const r = i%4 === 0 && j%6 === 0 ? 1.25 : .6;
      ctx.beginPath();
      ctx.arc(x,y,r,0,Math.PI*2);
      ctx.fill();
    });
  }
  const fade = ctx.createLinearGradient(start,0,w,0);
  fade.addColorStop(0,'transparent');
  fade.addColorStop(w < 740 ? .45 : w < 1000 ? .39 : .23,'#0003');
  fade.addColorStop(w < 740 ? .8 : .6,'#000');
  ctx.globalCompositeOperation = 'destination-in';
  ctx.fillStyle = fade;
  ctx.fillRect(0,0,w,h);
}
new ResizeObserver(drawLandscape).observe($('landscape'));
