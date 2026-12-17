/* Etkilesimli demolar / Interactive demos. Saf JavaScript, kutuphane gerektirmez. */
const LANG = document.documentElement.lang === 'en' ? 'en' : 'tr';
const T = (tr, en) => (LANG === 'en' ? en : tr);
const $ = (s, r = document) => r.querySelector(s);
function mulberry(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function randn(r) { let u = 0, v = 0; while (!u) u = r(); v = r(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); }
function el(tag, attrs, html) { const e = document.createElement(tag); if (attrs) for (const k in attrs) e.setAttribute(k, attrs[k]); if (html != null) e.innerHTML = html; return e; }
function slider(host, id, label, min, max, step, val, fmt, cb) {
  const l = el('label'); const b = el('b'); const inp = el('input', { type: 'range', min, max, step, value: val });
  const upd = () => { b.textContent = fmt ? fmt(+inp.value) : inp.value; };
  l.append(label + ': ', b, inp); upd();
  inp.addEventListener('input', () => { upd(); cb(+inp.value); }); host.appendChild(l);
  return { get: () => +inp.value, set: v => { inp.value = v; upd(); }, el: inp };
}
function btn(host, text, cb, cls) { const b = el('button', { class: 'btn small ' + (cls || 'dark'), type: 'button' }, text); b.addEventListener('click', cb); host.appendChild(b); return b; }
function seg(host, options, initial, cb) {
  const w = el('div', { class: 'seg' }); const bs = [];
  options.forEach(([k, txt]) => { const b = el('button', { type: 'button' }, txt); b.onclick = () => { bs.forEach(x => x.classList.remove('on')); b.classList.add('on'); cb(k); }; if (k === initial) b.classList.add('on'); bs.push(b); w.appendChild(b); });
  host.appendChild(w); return w;
}
function kpis(host) { const w = el('div', { class: 'out' }); host.appendChild(w); return (arr) => { w.innerHTML = arr.map(([a, b]) => `<div class="kpi"><small>${a}</small><b>${b}</b></div>`).join(''); }; }
function canvas(host, w, h) { const c = el('canvas'); const dpr = window.devicePixelRatio || 1; c.width = w * dpr; c.height = h * dpr; c.style.aspectRatio = w + '/' + h; const g = c.getContext('2d'); g.scale(dpr, dpr); c.W = w; c.H = h; host.appendChild(c); return [c, g]; }
function axes(g, W, H, m, xl, yl, xmax, ymax, xt = 5, yt = 5, xmin = 0, ymin = 0) {
  g.strokeStyle = '#cfd6e4'; g.fillStyle = '#5b6579'; g.font = '11px sans-serif'; g.lineWidth = 1;
  g.beginPath(); g.moveTo(m.l, m.t); g.lineTo(m.l, H - m.b); g.lineTo(W - m.r, H - m.b); g.stroke();
  for (let i = 0; i <= xt; i++) { const x = m.l + (W - m.l - m.r) * i / xt; const v = xmin + (xmax - xmin) * i / xt; g.fillText(Math.abs(v - Math.round(v)) < 1e-9 ? String(Math.round(v)) : v.toFixed(xmax - xmin < 10 ? 1 : 0), x - 8, H - m.b + 14); }
  for (let i = 0; i <= yt; i++) { const y = H - m.b - (H - m.t - m.b) * i / yt; const yv = ymin + (ymax - ymin) * i / yt, M = Math.abs(ymax); g.textAlign = 'right'; g.fillText(yv === 0 ? '0' : M >= 1e6 ? (yv / 1e6).toFixed(1).replace(/\.0$/, '') + 'M' : M >= 1e4 ? (yv / 1e3).toFixed(M >= 1e5 ? 0 : 1).replace(/\.0$/, '') + 'k' : yv.toFixed(ymax - ymin < 10 ? 2 : 0), m.l - 6, y + 4); g.textAlign = 'left'; g.strokeStyle = '#eef1f7'; g.beginPath(); g.moveTo(m.l, y); g.lineTo(W - m.r, y); g.stroke(); }
  g.fillStyle = '#1f3864'; g.font = '12px sans-serif'; g.fillText(xl, W / 2 - 20, H - 4); g.save(); g.translate(12, H / 2 + 20); g.rotate(-Math.PI / 2); g.fillText(yl, 0, 0); g.restore();
}
const COL = ['#1f3864', '#0e8f8a', '#e08a00', '#c0392b', '#6c5ce7', '#2e8b57'];

/* ============ 1. DOGRUSAL PROGRAMLAMA ============ */
function demoLP(host) {
  const [c, g] = canvas(host, 640, 420); const ctl = el('div', { class: 'ctl' }); host.insertBefore(ctl, c); const show = kpis(host);
  let c1 = 40, c2 = 30, m = 100, w = 80;
  const rd = () => {
    const cons = [[2, 1, m], [1, 2, w], [1, 0, 45], [-1, 0, 0], [0, -1, 0]];
    const pts = []; for (let i = 0; i < cons.length; i++) for (let j = i + 1; j < cons.length; j++) { const [a1, b1, r1] = cons[i], [a2, b2, r2] = cons[j]; const d = a1 * b2 - a2 * b1; if (Math.abs(d) < 1e-9) continue; const x = (r1 * b2 - r2 * b1) / d, y = (a1 * r2 - a2 * r1) / d; if (cons.every(([a, b, r]) => a * x + b * y <= r + 1e-7)) pts.push([x, y]); }
    const cx = pts.reduce((s, p) => s + p[0], 0) / pts.length, cy = pts.reduce((s, p) => s + p[1], 0) / pts.length; pts.sort((p, q) => Math.atan2(p[1] - cy, p[0] - cx) - Math.atan2(q[1] - cy, q[0] - cx));
    let best = pts[0]; pts.forEach(p => { if (c1 * p[0] + c2 * p[1] > c1 * best[0] + c2 * best[1]) best = p; });
    g.clearRect(0, 0, c.W, c.H); const X = v => 50 + v * 9.5, Y = v => 380 - v * 6.4;
    axes(g, c.W, c.H, { l: 50, r: 10, t: 10, b: 40 }, T('Ürün A (adet)', 'Product A (units)'), T('Ürün B', 'Product B'), 60, 60, 6, 6);
    g.fillStyle = 'rgba(14,143,138,.18)'; g.strokeStyle = '#0e8f8a'; g.lineWidth = 2; g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(X(p[0]), Y(p[1])) : g.moveTo(X(p[0]), Y(p[1]))); g.closePath(); g.fill(); g.stroke();
    const z = c1 * best[0] + c2 * best[1]; g.strokeStyle = '#e08a00'; g.setLineDash([6, 4]); g.beginPath(); g.moveTo(X(0), Y(z / c2)); g.lineTo(X(z / c1), Y(0)); g.stroke(); g.setLineDash([]);
    pts.forEach(p => { g.fillStyle = '#1f3864'; g.beginPath(); g.arc(X(p[0]), Y(p[1]), 4, 0, 7); g.fill(); });
    g.fillStyle = '#c0392b'; g.beginPath(); g.arc(X(best[0]), Y(best[1]), 7, 0, 7); g.fill();
    show([[T('En iyi A', 'Best A'), best[0].toFixed(1)], [T('En iyi B', 'Best B'), best[1].toFixed(1)], [T('Kâr (z)', 'Profit (z)'), z.toFixed(0)], [T('Köşe noktası', 'Corner points'), pts.length]]);
  };
  slider(ctl, 'c1', T('A birim kârı', 'Profit of A'), 5, 80, 1, c1, null, v => { c1 = v; rd(); });
  slider(ctl, 'c2', T('B birim kârı', 'Profit of B'), 5, 80, 1, c2, null, v => { c2 = v; rd(); });
  slider(ctl, 'm', T('Makine saati (2A+B ≤)', 'Machine hours (2A+B ≤)'), 40, 160, 1, m, null, v => { m = v; rd(); });
  slider(ctl, 'w', T('İşgücü saati (A+2B ≤)', 'Labour hours (A+2B ≤)'), 40, 160, 1, w, null, v => { w = v; rd(); });
  host.insertAdjacentHTML('beforeend', `<p class="hint">${T('Yeşil bölge: tüm kısıtları sağlayan çözümler. Kırmızı nokta: en iyi köşe. Turuncu kesikli çizgi: o noktadan geçen amaç fonksiyonu doğrusu. Kâr katsayılarını değiştirince en iyi köşenin nasıl el değiştirdiğine bakın.', 'Green area: all solutions meeting every constraint. Red dot: best corner. Dashed orange line: the objective line through it. Change the profits and watch the optimal corner switch.')}</p>`);
  rd();
}

/* ============ 2. TAHMINLEME ============ */
function demoForecast(host) {
  const rnd = mulberry(7), n = 36, y = []; for (let i = 0; i < n; i++) y.push(100 + 1.8 * i + 14 * Math.sin(2 * Math.PI * i / 12) + randn(rnd) * 5);
  const ctl = el('div', { class: 'ctl' }); host.appendChild(ctl); const [c, g] = canvas(host, 700, 360); const show = kpis(host);
  let method = 'ma', win = 3, alpha = .4;
  const fc = () => { const f = new Array(n).fill(null); if (method === 'ma') { for (let i = win; i < n; i++) { let s = 0; for (let j = 1; j <= win; j++) s += y[i - j]; f[i] = s / win; } } else if (method === 'ses') { let l = y[0]; for (let i = 1; i < n; i++) { f[i] = l; l = alpha * y[i] + (1 - alpha) * l; } } else if (method === 'naive') { for (let i = 1; i < n; i++) f[i] = y[i - 1]; } else { const k = 12; for (let i = 1; i < n; i++) { const m = Math.min(i, k); let sx = 0, sy = 0, sxx = 0, sxy = 0; for (let j = i - m; j < i; j++) { sx += j; sy += y[j]; sxx += j * j; sxy += j * y[j]; } const d = m * sxx - sx * sx; f[i] = d ? (sy - (m * sxy - sx * sy) / d * sx) / m + (m * sxy - sx * sy) / d * i : y[i - 1]; } } return f; };
  const rd = () => {
    const f = fc(); g.clearRect(0, 0, c.W, c.H); const lo = 60, hi = 200; const X = i => 50 + i * (c.W - 70) / (n - 1), Y = v => 320 - (v - lo) / (hi - lo) * 300;
    axes(g, c.W, c.H, { l: 50, r: 20, t: 20, b: 40 }, T('Dönem', 'Period'), T('Talep', 'Demand'), n, hi, 7, 7, 1, lo);
    g.strokeStyle = '#1f3864'; g.lineWidth = 2; g.beginPath(); y.forEach((v, i) => i ? g.lineTo(X(i), Y(v)) : g.moveTo(X(i), Y(v))); g.stroke();
    g.strokeStyle = '#e08a00'; g.beginPath(); let st = false; f.forEach((v, i) => { if (v == null) return; if (!st) { g.moveTo(X(i), Y(v)); st = true; } else g.lineTo(X(i), Y(v)); }); g.stroke();
    let ae = 0, se = 0, k = 0; f.forEach((v, i) => { if (v != null && i >= 12) { ae += Math.abs(y[i] - v); se += (y[i] - v) ** 2; k++; } });
    show([['MAE', (ae / k).toFixed(2)], ['RMSE', Math.sqrt(se / k).toFixed(2)], [T('Değerlendirilen dönem', 'Periods scored'), k]]);
    g.fillStyle = '#1f3864'; g.fillText(T('Gerçek talep (mavi), tahmin (turuncu)', 'Actual (blue), forecast (orange)'), 60, 14);
  };
  seg(ctl, [['naive', T('Naif', 'Naive')], ['ma', T('Hareketli ort.', 'Moving avg.')], ['ses', T('Üstel düzeltme', 'Exp. smoothing')], ['trend', T('Doğrusal eğilim', 'Linear trend')]], 'ma', k => { method = k; rd(); });
  slider(ctl, 'w', T('Pencere (k)', 'Window (k)'), 2, 12, 1, win, null, v => { win = v; rd(); });
  slider(ctl, 'a', T('Düzeltme katsayısı α', 'Smoothing α'), .05, .95, .05, alpha, v => v.toFixed(2), v => { alpha = v; rd(); });
  host.insertAdjacentHTML('beforeend', `<p class="hint">${T('Veri: eğilimli ve mevsimli, rastgele gürültülü yapay bir talep serisi. Hata ölçütleri ilk 12 dönem ısınma sayılarak hesaplanır. En düşük MAE’yi veren yöntemi arayın: hareketli ortalama pencereyi 12’ye yaklaştırınca mevsimi nasıl yuttuğuna bakın.', 'Data: a synthetic demand series with trend, seasonality and noise. Errors are scored after a 12-period warm-up. Look for the lowest MAE: see how a moving average with a 12-period window absorbs the seasonality.')}</p>`);
  rd();
}

/* ============ 3. CIZELGELEME ============ */
function demoSched(host) {
  const jobs = [{ n: 'J1', p: 6, d: 14 }, { n: 'J2', p: 2, d: 5 }, { n: 'J3', p: 8, d: 24 }, { n: 'J4', p: 3, d: 9 }, { n: 'J5', p: 5, d: 17 }, { n: 'J6', p: 4, d: 8 }];
  const ctl = el('div', { class: 'ctl' }); host.appendChild(ctl); const [c, g] = canvas(host, 700, 220); const show = kpis(host);
  const tbl = el('table', null, `<tr><th>${T('İş', 'Job')}</th>${jobs.map(j => `<th>${j.n}</th>`).join('')}</tr><tr><th>${T('İşlem süresi', 'Processing time')}</th>${jobs.map(j => `<td>${j.p}</td>`).join('')}</tr><tr><th>${T('Teslim tarihi', 'Due date')}</th>${jobs.map(j => `<td>${j.d}</td>`).join('')}</tr>`); host.insertBefore(tbl, c);
  const perms = a => a.length <= 1 ? [a] : a.flatMap((x, i) => perms([...a.slice(0, i), ...a.slice(i + 1)]).map(p => [x, ...p]));
  const metr = ord => { let t = 0, F = 0, L = 0, mx = 0, late = 0; ord.forEach(j => { t += j.p; F += t; const tt = Math.max(0, t - j.d); L += tt; mx = Math.max(mx, tt); if (tt > 0) late++; }); return { F: F / ord.length, L: L / ord.length, mx, late, mk: t }; };
  let rule = 'fifo';
  const order = () => rule === 'spt' ? [...jobs].sort((a, b) => a.p - b.p) : rule === 'edd' ? [...jobs].sort((a, b) => a.d - b.d) : jobs;
  const rd = () => {
    const o = order(); const m = metr(o); g.clearRect(0, 0, c.W, c.H); const sc = (c.W - 70) / m.mk; let t = 0;
    o.forEach((j, i) => { const x = 50 + t * sc, w = j.p * sc; g.fillStyle = COL[i % 6]; g.fillRect(x, 50, w - 2, 60); g.fillStyle = '#fff'; g.font = 'bold 14px sans-serif'; g.fillText(j.n, x + 8, 85); t += j.p; const tt = Math.max(0, t - j.d); g.fillStyle = tt ? '#c0392b' : '#2e8b57'; g.font = '11px sans-serif'; g.fillText(tt ? T('gecikme ', 'late ') + tt : T('zamanında', 'on time'), x + 4, 130); const dx = 50 + j.d * sc; g.strokeStyle = '#555'; g.beginPath(); g.moveTo(dx, 40); g.lineTo(dx, 118); g.stroke(); });
    g.fillStyle = '#5b6579'; g.font = '11px sans-serif'; g.fillText(T('Dikey çizgi: işin teslim tarihi. Tek makine, soldan sağa zaman.', 'Vertical line: the job’s due date. One machine, time runs left to right.'), 50, 190);
    show([[T('Ort. akış süresi', 'Mean flow time'), m.F.toFixed(2)], [T('Ort. gecikme', 'Mean tardiness'), m.L.toFixed(2)], [T('En büyük gecikme', 'Max tardiness'), m.mx], [T('Geciken iş', 'Late jobs'), m.late]]);
  };
  seg(ctl, [['fifo', T('Geliş sırası', 'As listed')], ['spt', 'SPT'], ['edd', 'EDD']], 'fifo', k => { rule = k; rd(); });
  const all = perms(jobs); let bf = Infinity, bl = Infinity; all.forEach(p => { const m = metr(p); bf = Math.min(bf, m.F); bl = Math.min(bl, m.L); });
  host.insertAdjacentHTML('beforeend', `<p class="hint">${T(`Tüm ${all.length} sırayı denedik: en küçük ortalama akış süresi ${bf.toFixed(2)} (SPT’nin bulduğu değer), en küçük ortalama gecikme ${bl.toFixed(2)}. SPT akış süresini, EDD ise en büyük gecikmeyi en aza indirir.`, `We tried all ${all.length} sequences: the smallest mean flow time is ${bf.toFixed(2)} (what SPT finds) and the smallest mean tardiness is ${bl.toFixed(2)}. SPT minimises mean flow time; EDD minimises maximum tardiness.`)}</p>`);
  rd();
}

/* ============ 4. GEZGEN SATICI ============ */
function demoTSP(host) {
  const ctl = el('div', { class: 'ctl' }); host.appendChild(ctl); const [c, g] = canvas(host, 640, 440); const show = kpis(host);
  let n = 18, seed = 3, pts = [], tour = [], mode = 'nn', done = false;
  const D = (a, b) => Math.hypot(pts[a][0] - pts[b][0], pts[a][1] - pts[b][1]);
  const len = t => t.reduce((s, v, i) => s + D(v, t[(i + 1) % t.length]), 0);
  const gen = () => { const r = mulberry(seed); pts = Array.from({ length: n }, () => [30 + r() * 580, 30 + r() * 380]); const left = new Set(pts.map((_, i) => i)); tour = [0]; left.delete(0); while (left.size) { const l = tour[tour.length - 1]; let b = -1, bd = 1e9; left.forEach(k => { const d = D(l, k); if (d < bd) { bd = d; b = k; } }); tour.push(b); left.delete(b); } nn = len(tour); done = false; rd(); };
  let nn = 0;
  const twoOptStep = () => { let best = 0, bi = -1, bj = -1; for (let i = 1; i < n - 1; i++) for (let j = i + 1; j < n; j++) { const a = tour[i - 1], b = tour[i], cc = tour[j], d = tour[(j + 1) % n]; const delta = D(a, cc) + D(b, d) - D(a, b) - D(cc, d); if (delta < best - 1e-9) { best = delta; bi = i; bj = j; } } if (bi < 0) { done = true; return false; } tour = [...tour.slice(0, bi), ...tour.slice(bi, bj + 1).reverse(), ...tour.slice(bj + 1)]; return true; };
  const rd = () => {
    g.clearRect(0, 0, c.W, c.H); g.strokeStyle = '#1f3864'; g.lineWidth = 2; g.beginPath(); tour.forEach((v, i) => i ? g.lineTo(pts[v][0], pts[v][1]) : g.moveTo(pts[v][0], pts[v][1])); g.closePath(); g.stroke();
    pts.forEach((p, i) => { g.fillStyle = i === 0 ? '#c0392b' : '#0e8f8a'; g.beginPath(); g.arc(p[0], p[1], i === 0 ? 8 : 5, 0, 7); g.fill(); });
    const L = len(tour); show([[T('Tur uzunluğu', 'Tour length'), L.toFixed(0)], [T('En yakın komşu', 'Nearest neighbour'), nn.toFixed(0)], [T('İyileşme', 'Improvement'), ((1 - L / nn) * 100).toFixed(1) + '%'], [T('Durum', 'Status'), done ? T('2-opt tamam', '2-opt converged') : T('devam eder', 'improvable')]]);
  };
  slider(ctl, 'n', T('Nokta sayısı', 'Number of points'), 6, 40, 1, n, null, v => { n = v; gen(); });
  btn(ctl, T('Yeni noktalar', 'New points'), () => { seed++; gen(); });
  btn(ctl, T('Bir 2-opt adımı', 'One 2-opt step'), () => { twoOptStep(); rd(); });
  btn(ctl, T('2-opt’u tamamla', 'Run 2-opt to end'), () => { let k = 0; while (twoOptStep() && k++ < 500); rd(); });
  btn(ctl, T('Başa al', 'Reset'), gen, 'ghost');
  host.insertAdjacentHTML('beforeend', `<p class="hint">${T('Başlangıç turu “en yakın komşu” kuralıyla kurulur (kırmızı nokta: depo). 2-opt, turdaki iki kenarı çıkarıp parçayı ters çevirerek toplam uzunluğu kısaltan değişimi arar; daha iyi değişim kalmayınca durur. Küçük n için tüm turlar denenebilir, büyüdükçe (n−1)!/2 tur olduğundan sezgisel yöntem gerekir.', 'The starting tour comes from the nearest-neighbour rule (red dot: depot). 2-opt removes two edges and reverses the segment whenever that shortens the tour, and stops when no improving swap is left. For small n every tour can be tried, but there are (n−1)!/2 of them, so heuristics are needed as n grows.')}</p>`);
  gen();
}

/* ============ 5. MONTE CARLO ============ */
function demoMC(host) {
  const ctl = el('div', { class: 'ctl' }); host.appendChild(ctl); const [c, g] = canvas(host, 700, 300); const show = kpis(host);
  const tasks = { A: [3, 4, 7], B: [5, 8, 14], C: [4, 6, 12], D: [2, 3, 5] };
  const tri = (r, a, m, b) => { const u = r(), f = (m - a) / (b - a); return u < f ? a + Math.sqrt(u * (b - a) * (m - a)) : b - Math.sqrt((1 - u) * (b - a) * (b - m)); };
  let N = 2000, seed = 1;
  const rd = () => {
    const r = mulberry(seed), res = []; for (let i = 0; i < N; i++) { const a = tri(r, ...tasks.A), b = tri(r, ...tasks.B), cc = tri(r, ...tasks.C), d = tri(r, ...tasks.D); res.push(a + Math.max(b, cc) + d); }
    res.sort((x, y) => x - y); const q = p => res[Math.min(N - 1, Math.floor(p * N))]; const plan = tasks.A[1] + Math.max(tasks.B[1], tasks.C[1]) + tasks.D[1]; const mean = res.reduce((s, v) => s + v, 0) / N;
    const lo = 10, hi = 34, bins = 24, h = new Array(bins).fill(0); res.forEach(v => { const k = Math.min(bins - 1, Math.max(0, Math.floor((v - lo) / (hi - lo) * bins))); h[k]++; });
    g.clearRect(0, 0, c.W, c.H); const mx = Math.max(...h), bw = (c.W - 70) / bins; axes(g, c.W, c.H, { l: 50, r: 20, t: 20, b: 40 }, T('Proje süresi (gün)', 'Project duration (days)'), T('Sıklık', 'Count'), hi, mx, 6, 4, lo);
    h.forEach((v, i) => { g.fillStyle = (lo + (i + .5) * (hi - lo) / bins) <= q(.8) ? '#0e8f8a' : '#c8d3e6'; g.fillRect(50 + i * bw, 260 - v / mx * 230, bw - 1, v / mx * 230); });
    const px = v => 50 + (v - lo) / (hi - lo) * (c.W - 70); g.strokeStyle = '#c0392b'; g.lineWidth = 2; g.beginPath(); g.moveTo(px(plan), 20); g.lineTo(px(plan), 260); g.stroke(); g.fillStyle = '#c0392b'; g.fillText(T('Tek noktalı plan: ', 'Single-point plan: ') + plan, px(plan) + 4, 30);
    show([[T('Ortalama', 'Mean'), mean.toFixed(1)], ['P50', q(.5).toFixed(1)], ['P80', q(.8).toFixed(1)], ['P90', q(.9).toFixed(1)], [T('Plan süresini aşma olasılığı', 'P(over plan)'), (res.filter(v => v > plan).length / N * 100).toFixed(0) + '%']]);
  };
  slider(ctl, 'N', T('Tekrar sayısı', 'Replications'), 20, 20000, 20, N, null, v => { N = v; rd(); });
  btn(ctl, T('Yeni rastgele sayılar', 'New random numbers'), () => { seed++; rd(); });
  host.insertAdjacentHTML('beforeend', `<p class="hint">${T('Ağ: A → (B ve C paralel) → D. Süreler üçgen dağılımlı (en az, en olası, en çok): A 3-4-7, B 5-8-14, C 4-6-12, D 2-3-5 gün. Kırmızı çizgi her görevin en olası süresini toplayan “tek sayılık” plandır; histogram gerçekte ne kadar sık aştığını gösterir. Tekrar sayısı az iken sonuç oynar, artınca oturur.', 'Network: A → (B and C in parallel) → D. Durations are triangular (min, most likely, max): A 3-4-7, B 5-8-14, C 4-6-12, D 2-3-5 days. The red line is the “single number” plan that adds the most likely durations; the histogram shows how often reality exceeds it. Few replications are noisy; more of them settle down.')}</p>`);
  rd();
}
function demoPi(host) {
  const ctl = el('div', { class: 'ctl' }); host.appendChild(ctl); const [c, g] = canvas(host, 360, 360); const show = kpis(host); let ins = 0, tot = 0, r = mulberry(11);
  const add = k => { for (let i = 0; i < k; i++) { const x = r(), y = r(); const inside = x * x + y * y <= 1; tot++; if (inside) ins++; if (tot <= 6000) { g.fillStyle = inside ? '#0e8f8a' : '#e08a00'; g.fillRect(x * 340 + 10, 350 - y * 340, 2, 2); } } show(tot ? [[T('Atılan nokta', 'Points'), tot], [T('Çeyrek daire içinde', 'Inside'), ins], ['π ≈', (4 * ins / tot).toFixed(4)], [T('Mutlak hata', 'Abs. error'), Math.abs(4 * ins / tot - Math.PI).toFixed(4)]] : [[T('Atılan nokta', 'Points'), 0]]); };
  const reset = () => { ins = 0; tot = 0; g.clearRect(0, 0, c.W, c.H); g.strokeStyle = '#1f3864'; g.strokeRect(10, 10, 340, 340); g.beginPath(); g.arc(10, 350, 340, -Math.PI / 2, 0); g.stroke(); add(0); };
  btn(ctl, '+100', () => add(100)); btn(ctl, '+1.000', () => add(1000)); btn(ctl, '+10.000', () => add(10000)); btn(ctl, T('Sıfırla', 'Reset'), reset, 'ghost'); reset();
  host.insertAdjacentHTML('beforeend', `<p class="hint">${T('Birim kareye rastgele nokta atıyoruz; çeyrek daireye düşenlerin oranı π/4’e yaklaşır. Hata yaklaşık 1/√n hızıyla küçülür: 100 kat daha çok nokta, yalnızca 10 kat daha az hata.', 'We throw random points into the unit square; the share landing in the quarter circle approaches π/4. The error shrinks roughly like 1/√n: 100 times more points buys only 10 times less error.')}</p>`);
}

/* ============ 6. KUYRUK + BENZETIM ============ */
function erlangC(lam, mu, c) { const a = lam / mu, rho = a / c; if (rho >= 1) return null; let s = 0, term = 1; for (let k = 0; k < c; k++) { if (k > 0) term *= a / k; s += term; } const tc = term * a / c / (1 - rho) * 1; /* a^c/c! */ let ac = 1; for (let k = 1; k <= c; k++) ac *= a / k; const pw = ac / (1 - rho) / (s + ac / (1 - rho)); const Wq = pw / (c * mu - lam); return { rho, pw, Wq, Lq: lam * Wq, W: Wq + 1 / mu, L: lam * (Wq + 1 / mu) }; }
function demoQueue(host) {
  const ctl = el('div', { class: 'ctl' }); host.appendChild(ctl); const [c, g] = canvas(host, 700, 300); const show = kpis(host);
  let lam = 8, mu = 2, cs = 5, seed = 5;
  const sim = (days) => { const r = mulberry(seed), H = 24 * 60, W0 = 16 * 60; const mean = []; let all = 0, cnt = 0; for (let d = 0; d < days; d++) { const free = new Array(cs).fill(0); let t = 0, sw = 0, k = 0; while (true) { t += -Math.log(1 - r()) / (lam / 60); if (t > H) break; let b = 0; for (let i = 1; i < cs; i++) if (free[i] < free[b]) b = i; const st = Math.max(t, free[b]); const sv = -Math.log(1 - r()) / (mu / 60); if (t > W0) { sw += st - t; k++; } free[b] = st + sv; } mean.push(k ? sw / k : 0); all += sw; cnt += k; } return { mean, avg: all / cnt }; };
  const rd = () => {
    const th = erlangC(lam, mu, cs); const days = 400; const s = sim(days);
    g.clearRect(0, 0, c.W, c.H); const sm = s.mean.slice().sort((p, q) => p - q), p97 = sm[Math.floor(.97 * (sm.length - 1))], raw = Math.max(12, Math.max(p97, th ? th.Wq * 78 : 0) * 1.05), step = [2, 5, 10, 20, 50, 100, 200, 500, 1000].find(q => raw / q <= 8) || 1000, mx = Math.ceil(raw / step) * step, bins = 30, h = new Array(bins).fill(0); s.mean.forEach(v => h[Math.min(bins - 1, Math.floor(v / mx * bins))]++); const hm = Math.max(...h), bw = (c.W - 70) / bins;
    axes(g, c.W, c.H, { l: 50, r: 20, t: 20, b: 40 }, T('Günlük ortalama bekleme (dk)', 'Daily mean wait (min)'), T('Gün sayısı', 'Days'), mx, hm, mx / step, 4);
    h.forEach((v, i) => { g.fillStyle = '#c8d3e6'; g.fillRect(50 + i * bw, 260 - v / hm * 230, bw - 1, v / hm * 230); });
    if (th) { const x = 50 + th.Wq * 60 / mx * (c.W - 70); g.strokeStyle = '#c0392b'; g.lineWidth = 2; g.beginPath(); g.moveTo(x, 20); g.lineTo(x, 260); g.stroke(); g.fillStyle = '#c0392b'; g.fillText(T('Formül (Erlang C)', 'Formula (Erlang C)'), x > c.W - 150 ? x - 112 : x + 4, 30); }
    show(th ? [[T('Kasa kullanımı ρ', 'Utilisation ρ'), (th.rho * 100).toFixed(0) + '%'], [T('Formül: ort. bekleme (dk)', 'Formula: mean wait (min)'), (th.Wq * 60).toFixed(2)], [T('Benzetim: ort. bekleme (dk)', 'Simulation: mean wait (min)'), s.avg.toFixed(2)], [T('Beklemek zorunda kalma', 'P(wait)'), (th.pw * 100).toFixed(0) + '%'], [T('Sistemdeki ort. kişi L', 'Mean in system L'), th.L.toFixed(2)], [T('Kuyrukta ort. kişi Lq', 'Mean in queue Lq'), th.Lq.toFixed(2)]] : [[T('Durum', 'Status'), T('Kararsız: ρ ≥ 1, kuyruk sonsuza büyür', 'Unstable: ρ ≥ 1, queue grows without bound')]]);
  };
  slider(ctl, 'l', T('Gelen müşteri (kişi/saat)', 'Arrivals (per hour)'), 2, 30, 1, lam, null, v => { lam = v; rd(); });
  slider(ctl, 'm', T('Kasa hızı (kişi/saat/kasa)', 'Service rate (per hour per till)'), 1, 8, .5, mu, null, v => { mu = v; rd(); });
  slider(ctl, 'c', T('Kasa sayısı', 'Number of tills'), 1, 12, 1, cs, null, v => { cs = v; rd(); });
  host.insertAdjacentHTML('beforeend', `<p class="hint">${T('Çok kasalı tek kuyruk (M/M/c). Histogram: 400 benzetim gününde (sistem önce 16 saat ısındıktan sonraki 8 saatte) günlük ortalama bekleme (en sağdaki sütun daha uzun bekleme günlerini de içerir); kırmızı çizgi: kapalı formülün uzun dönem ortalaması. Kullanım %100’e yaklaştıkça bekleme patlar: son birkaç yüzde puan en pahalıdır. Gelen ve hizmet hızları üstel dağılımlı varsayılır.', 'One queue feeding several tills (M/M/c). Histogram: daily mean wait over 400 simulated days (measured in the 8 hours after a 16-hour warm-up; the rightmost bar also holds longer-wait days); red line: the long-run mean from the closed formula. As utilisation approaches 100% waiting explodes: the last few percentage points are the expensive ones. Arrivals and service times are assumed exponential.')}</p>`);
  rd();
}
function demoMarkov(host) {
  const names = [T('Uçuşta', 'Flying'), T('Bakımda', 'Maintenance'), T('Arızalı', 'Broken')];
  let P = [[.8, .15, .05], [.5, .4, .1], [.1, .3, .6]]; const ctl = el('div', { class: 'ctl' }); host.appendChild(ctl); const [c, g] = canvas(host, 700, 280); const show = kpis(host);
  const tb = el('table'); host.insertBefore(tb, c);
  const draw = () => { tb.innerHTML = `<tr><th>${T('bugün → yarın', 'today → tomorrow')}</th>${names.map(n => `<th>${n}</th>`).join('')}<th>Σ</th></tr>` + P.map((r, i) => `<tr><th>${names[i]}</th>${r.map((v, j) => `<td><input type="number" step="0.05" min="0" max="1" value="${v}" data-i="${i}" data-j="${j}" style="width:70px"></td>`).join('')}<td>${r.reduce((a, b) => a + b, 0).toFixed(2)}</td></tr>`).join(''); tb.querySelectorAll('input').forEach(inp => inp.onchange = () => { P[+inp.dataset.i][+inp.dataset.j] = +inp.value; rd(); }); };
  let days = 20;
  const rd = () => {
    draw(); const ok = P.every(r => Math.abs(r.reduce((a, b) => a + b, 0) - 1) < 1e-6);
    if (!ok) { show([[T('Uyarı', 'Warning'), T('Her satırın toplamı 1 olmalı', 'Each row must sum to 1')]]); return; }
    let pi = [1, 0, 0]; const hist = [pi]; for (let d = 0; d < days; d++) { pi = [0, 1, 2].map(j => pi.reduce((s, v, i) => s + v * P[i][j], 0)); hist.push(pi); }
    let st = [1 / 3, 1 / 3, 1 / 3]; for (let k = 0; k < 500; k++) st = [0, 1, 2].map(j => st.reduce((s, v, i) => s + v * P[i][j], 0));
    g.clearRect(0, 0, c.W, c.H); axes(g, c.W, c.H, { l: 50, r: 20, t: 20, b: 40 }, T('Gün', 'Day'), T('Olasılık', 'Probability'), days, 1, 5, 5);
    [0, 1, 2].forEach(s => { g.strokeStyle = COL[s]; g.lineWidth = 2; g.beginPath(); hist.forEach((p, d) => { const x = 50 + d / days * (c.W - 70), y = 240 - p[s] * 220; d ? g.lineTo(x, y) : g.moveTo(x, y); }); g.stroke(); g.fillStyle = COL[s]; g.fillText(names[s], 60 + s * 100, 14); });
    show(st.map((v, i) => [T('Denge: ', 'Steady: ') + names[i], (v * 100).toFixed(1) + '%']));
  };
  slider(ctl, 'd', T('Gün sayısı', 'Days'), 5, 60, 1, days, null, v => { days = v; rd(); });
  host.insertAdjacentHTML('beforeend', `<p class="hint">${T('Bir İHA filosunun günlük durumu: satır = bugünkü durum, sütun = yarınki durum olasılığı. Eğriler, tüm filo bugün uçuştayken olasılıkların günler içinde denge dağılımına nasıl oturduğunu gösterir. Geçiş olasılıklarını değiştirin; her satır 1’e toplanmalıdır.', 'Daily state of a drone fleet: row = today’s state, column = probability of tomorrow’s state. The curves show probabilities settling into the steady state starting from a fleet that is entirely flying. Edit the transition probabilities; each row must sum to 1.')}</p>`);
  rd();
}

/* ============ 7. SISTEM DINAMIGI (SIR) ============ */
function demoSIR(host) {
  const ctl = el('div', { class: 'ctl' }); host.appendChild(ctl); const [c, g] = canvas(host, 700, 340); const show = kpis(host);
  let k = 10, p = .03, dur = 5, vax = 0, cap = 1000; const N = 10000;
  const rd = () => {
    const beta = k * p, gamma = 1 / dur; let S = N * (1 - vax) - 10, I = 10, R = N * vax; const days = 150, series = []; let peak = 0, pd = 0;
    for (let d = 0; d <= days; d++) { series.push([S, I, R]); if (I > peak) { peak = I; pd = d; } const inf = beta * S * I / N, rec = gamma * I; S -= inf; I += inf - rec; R += rec; }
    g.clearRect(0, 0, c.W, c.H); axes(g, c.W, c.H, { l: 50, r: 20, t: 20, b: 40 }, T('Gün', 'Day'), T('Kişi', 'People'), days, N, 5, 5);
    const lbl = [T('Duyarlı (S)', 'Susceptible (S)'), T('Hasta (I)', 'Infected (I)'), T('İyileşen (R)', 'Recovered (R)')]; [0, 1, 2].forEach(s => { g.strokeStyle = COL[[0, 3, 1][s]]; g.lineWidth = 2; g.beginPath(); series.forEach((v, d) => { const x = 50 + d / days * (c.W - 70), y = 300 - v[s] / N * 280; d ? g.lineTo(x, y) : g.moveTo(x, y); }); g.stroke(); g.fillStyle = COL[[0, 3, 1][s]]; g.fillText(lbl[s], 60 + s * 120, 14); });
    const cy = 300 - cap / N * 280; g.strokeStyle = '#999'; g.setLineDash([5, 4]); g.beginPath(); g.moveTo(50, cy); g.lineTo(c.W - 20, cy); g.stroke(); g.setLineDash([]); g.fillStyle = '#666'; g.fillText(T('sağlık kapasitesi', 'care capacity'), c.W - 120, cy - 4);
    const R0 = beta * dur * (1 - vax); show([['R₀ (' + T('etkin', 'effective') + ')', R0.toFixed(2)], [T('Tepe hasta', 'Peak infected'), peak.toFixed(0)], [T('Tepe günü', 'Peak day'), pd], [T('Kapasite aşımı', 'Over capacity'), peak > cap ? T('Evet', 'Yes') : T('Hayır', 'No')], [T('Toplam hasta olan', 'Ever infected'), ((N - series[days][0]) / N * 100).toFixed(0) + '%']]);
  };
  slider(ctl, 'k', T('Günlük temas sayısı', 'Contacts per day'), 1, 20, 1, k, null, v => { k = v; rd(); });
  slider(ctl, 'p', T('Temasta bulaşma olasılığı', 'Transmission per contact'), .005, .08, .005, p, v => v.toFixed(3), v => { p = v; rd(); });
  slider(ctl, 'd', T('Hastalık süresi (gün)', 'Illness duration (days)'), 2, 14, 1, dur, null, v => { dur = v; rd(); });
  slider(ctl, 'v', T('Aşılı oranı', 'Vaccinated share'), 0, .9, .05, vax, v => (v * 100).toFixed(0) + '%', v => { vax = v; rd(); });
  host.insertAdjacentHTML('beforeend', `<p class="hint">${T('SIR modeli, üç stok (duyarlı, hasta, iyileşen) ve iki akış (bulaşma, iyileşme) ile kurulur: bulaşma = temas × olasılık × S × I / N, iyileşme = I / süre. R₀ = temas × olasılık × süre; R₀ < 1 ise salgın sönümlenir. Temas azaltma ve aşı, R₀’ı aynı mantıkla düşürür.', 'The SIR model has three stocks (susceptible, infected, recovered) and two flows (infection, recovery): infection = contacts × probability × S × I / N, recovery = I / duration. R₀ = contacts × probability × duration; the outbreak dies out when R₀ < 1. Reducing contacts and vaccination push R₀ down the same way.')}</p>`);
  rd();
}

/* ============ 8. AJAN TABANLI (SCHELLING) ============ */
function demoSchelling(host) {
  const ctl = el('div', { class: 'ctl' }); host.appendChild(ctl); const [c, g] = canvas(host, 480, 480); const show = kpis(host);
  const n = 32; let th = .3, vac = .1, seed = 1, grid, r, it = 0, timer = null;
  const init = () => { r = mulberry(seed); grid = Array.from({ length: n * n }, () => { const u = r(); return u < vac ? 0 : u < vac + (1 - vac) / 2 ? 1 : 2; }); it = 0; rd(); };
  const nb = (i) => { const x = i % n, y = (i / n) | 0; let s = 0, o = 0; for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) { if (!dx && !dy) continue; const xx = x + dx, yy = y + dy; if (xx < 0 || yy < 0 || xx >= n || yy >= n) continue; const v = grid[yy * n + xx]; if (!v) continue; if (v === grid[i]) s++; else o++; } return [s, o]; };
  const happy = i => { const [s, o] = nb(i); return s + o === 0 || s / (s + o) >= th; };
  const step = () => { const unhappy = []; grid.forEach((v, i) => { if (v && !happy(i)) unhappy.push(i); }); const empt = []; grid.forEach((v, i) => { if (!v) empt.push(i); }); for (let k = unhappy.length - 1; k > 0; k--) { const j = Math.floor(r() * (k + 1)); [unhappy[k], unhappy[j]] = [unhappy[j], unhappy[k]]; } unhappy.forEach(i => { if (!empt.length) return; const e = Math.floor(r() * empt.length); const t = empt[e]; grid[t] = grid[i]; grid[i] = 0; empt[e] = i; }); it++; rd(); return unhappy.length; };
  const rd = () => {
    const w = c.W / n; g.clearRect(0, 0, c.W, c.H); let h = 0, tot = 0, sim = 0; grid.forEach((v, i) => { const x = i % n, y = (i / n) | 0; g.fillStyle = v === 0 ? '#f3f5fa' : v === 1 ? '#1f3864' : '#e08a00'; g.fillRect(x * w, y * w, w - 1, w - 1); if (v) { tot++; if (happy(i)) h++; const [s, o] = nb(i); if (s + o) sim += s / (s + o); } });
    show([[T('Tur', 'Round'), it], [T('Mutlu ajan', 'Happy agents'), (h / tot * 100).toFixed(0) + '%'], [T('Aynı gruptan komşu oranı', 'Share of same-type neighbours'), (sim / tot * 100).toFixed(0) + '%']]);
  };
  slider(ctl, 't', T('Memnuniyet eşiği (en az benzer komşu)', 'Tolerance threshold (min. similar neighbours)'), 0, .8, .05, th, v => (v * 100).toFixed(0) + '%', v => { th = v; });
  btn(ctl, T('Bir tur', 'One round'), () => step()); const run = btn(ctl, T('Çalıştır / durdur', 'Run / stop'), () => { if (timer) { clearInterval(timer); timer = null; } else timer = setInterval(() => { if (step() === 0) { clearInterval(timer); timer = null; } }, 120); }, 'dark');
  btn(ctl, T('Yeniden başlat', 'Restart'), () => { if (timer) { clearInterval(timer); timer = null; } seed++; init(); }, 'ghost');
  host.insertAdjacentHTML('beforeend', `<p class="hint">${T('Her kare bir ev: lacivert ve turuncu iki grup, açık gri boş konut. Her ajan yalnızca “komşularımın en az şu kadarı benim gibi olsun” der; memnun olmayan boş bir eve taşınır. Eşiği %30-40 gibi mütevazı bir değere getirip çalıştırın: hiçbir ajan ayrışma istemediği hâlde mahalle belirgin biçimde ayrışır. Bu, bireysel kuraldan toplu sonucun “ortaya çıkması”dır.', 'Each square is a home: navy and orange are two groups, light grey is vacant. Every agent only says “at least this share of my neighbours should be like me”; unhappy agents move to a vacant home. Set the threshold to a modest 30-40% and run: although no one wants segregation, the neighbourhood segregates markedly. This is emergence: a collective outcome nobody intended.')}</p>`);
  init();
}

/* ============ 9. KNN ============ */
function demoKNN(host) {
  const ctl = el('div', { class: 'ctl' }); host.appendChild(ctl); const [c, g] = canvas(host, 640, 420); const show = kpis(host);
  const r = mulberry(21), data = []; const cl = [[160, 130, 0], [420, 120, 1], [300, 320, 2]]; cl.forEach(([cx, cy, k]) => { for (let i = 0; i < 14; i++) data.push([cx + randn(r) * 55, cy + randn(r) * 50, k]); });
  const names = [T('Dizi', 'Series'), T('Film', 'Film'), T('Belgesel', 'Documentary')]; let k = 5, dist = 'euc', q = [300, 200], bound = false;
  const d = (a, b) => dist === 'euc' ? Math.hypot(a[0] - b[0], a[1] - b[1]) : Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]);
  const classify = p => { const nbs = data.map(v => [d(p, v), v]).sort((a, b) => a[0] - b[0]).slice(0, k); const votes = [0, 0, 0]; nbs.forEach(([_, v]) => votes[v[2]]++); return { nbs, votes, cls: votes.indexOf(Math.max(...votes)) }; };
  const rd = () => {
    g.clearRect(0, 0, c.W, c.H); if (bound) for (let x = 0; x < c.W; x += 8) for (let y = 0; y < c.H; y += 8) { g.fillStyle = ['rgba(31,56,100,.12)', 'rgba(224,138,0,.15)', 'rgba(14,143,138,.15)'][classify([x + 4, y + 4]).cls]; g.fillRect(x, y, 8, 8); }
    const res = classify(q); g.strokeStyle = '#999'; g.lineWidth = 1; res.nbs.forEach(([_, v]) => { g.beginPath(); g.moveTo(q[0], q[1]); g.lineTo(v[0], v[1]); g.stroke(); });
    data.forEach(v => { g.fillStyle = ['#1f3864', '#e08a00', '#0e8f8a'][v[2]]; g.beginPath(); g.arc(v[0], v[1], 6, 0, 7); g.fill(); }); res.nbs.forEach(([_, v]) => { g.strokeStyle = '#c0392b'; g.lineWidth = 2; g.beginPath(); g.arc(v[0], v[1], 9, 0, 7); g.stroke(); });
    g.fillStyle = '#c0392b'; g.beginPath(); g.moveTo(q[0], q[1] - 12); g.lineTo(q[0] + 10, q[1] + 8); g.lineTo(q[0] - 10, q[1] + 8); g.closePath(); g.fill();
    show([[T('Karar', 'Decision'), names[res.cls]], ...res.votes.map((v, i) => [names[i] + ' ' + T('oyu', 'votes'), v]), ['k', k]]);
  };
  c.addEventListener('click', e => { const b = c.getBoundingClientRect(); q = [(e.clientX - b.left) / b.width * c.W, (e.clientY - b.top) / b.height * c.H]; rd(); });
  slider(ctl, 'k', T('Komşu sayısı k', 'Neighbours k'), 1, 15, 1, k, null, v => { k = v; rd(); });
  seg(ctl, [['euc', T('Öklid', 'Euclidean')], ['man', 'Manhattan']], 'euc', v => { dist = v; rd(); });
  btn(ctl, T('Karar bölgelerini göster/gizle', 'Toggle decision regions'), () => { bound = !bound; rd(); }, 'ghost');
  host.insertAdjacentHTML('beforeend', `<p class="hint">${T('Tuvale tıklayarak yeni bir izleyici (kırmızı üçgen) yerleştirin. KNN, en yakın k kayda bakar ve çoğunluğun etiketini verir. k = 1 iken karar bölgeleri gürültüye aşırı uyar; k büyüdükçe pürüzsüzleşir ama küçük grupları yutabilir. Burada özellikler aynı ölçektedir; gerçek veride özellikleri ölçeklemeyi unutmayın.', 'Click the canvas to place a new viewer (red triangle). KNN looks at the k nearest records and returns the majority label. With k = 1 the decision regions overfit noise; larger k smooths them but can swallow small groups. Here both features share a scale; with real data remember to scale features first.')}</p>`);
  rd();
}

/* ============ 10. NAIVE BAYES ============ */
function demoNB(host) {
  const ctl = el('div', { class: 'ctl' }); host.appendChild(ctl); const out = el('div'); host.appendChild(out);
  const N = { y: 60, n: 140 }; // Ayrilir / Kalir
  const F = [
    { k: 'c', n: T('Şikâyet', 'Complaint'), v: [T('Var', 'Yes'), T('Yok', 'No')], y: [42, 18], no: [28, 112] },
    { k: 'p', n: T('İnternet paketi', 'Data plan'), v: [T('Aşıyor', 'Exceeds'), T('Aşmıyor', 'Within')], y: [36, 24], no: [49, 91] },
    { k: 'j', n: T('Meslek', 'Occupation'), v: [T('Öğrenci', 'Student'), T('Çalışan', 'Employee')], y: [33, 27], no: [56, 84] }];
  const sel = { c: 0, p: 0, j: 0 }; let lap = false;
  F.forEach(f => { const l = el('label'); const s = el('select'); f.v.forEach((v, i) => s.appendChild(el('option', { value: i }, v))); s.onchange = () => { sel[f.k] = +s.value; rd(); }; l.append(f.n + ': ', s); ctl.appendChild(l); });
  const l2 = el('label'); const cb = el('input', { type: 'checkbox' }); cb.onchange = () => { lap = cb.checked; rd(); }; l2.append(T('Laplace düzeltmesi (+1)', 'Laplace smoothing (+1)'), cb); ctl.appendChild(l2);
  const rd = () => {
    const a = lap ? 1 : 0; const pr = [N.y / 200, N.n / 200]; let sy = pr[0], sn = pr[1]; let rows = '';
    F.forEach(f => { const i = sel[f.k]; const ly = (f.y[i] + a) / (N.y + a * 2), ln = (f.no[i] + a) / (N.n + a * 2); sy *= ly; sn *= ln; rows += `<tr><td>${f.n} = ${f.v[i]}</td><td>${f.y[i]}/${N.y} → ${ly.toFixed(3)}</td><td>${f.no[i]}/${N.n} → ${ln.toFixed(3)}</td></tr>`; });
    const post = sy / (sy + sn);
    out.innerHTML = `<table><tr><th>${T('Kanıt', 'Evidence')}</th><th>P(${T('kanıt', 'evidence')} | ${T('Ayrılır', 'Churns')})</th><th>P(${T('kanıt', 'evidence')} | ${T('Kalır', 'Stays')})</th></tr>
      <tr><td><b>${T('Öncül', 'Prior')}</b></td><td>P(${T('Ayrılır', 'Churns')}) = ${N.y}/200 = ${pr[0].toFixed(2)}</td><td>P(${T('Kalır', 'Stays')}) = ${N.n}/200 = ${pr[1].toFixed(2)}</td></tr>${rows}
      <tr><td><b>${T('Skor (çarpım)', 'Score (product)')}</b></td><td>${sy.toExponential(2)}</td><td>${sn.toExponential(2)}</td></tr></table>
      <div class="out"><div class="kpi"><small>P(${T('Ayrılır', 'Churns')} | ${T('özellikler', 'features')})</small><b>${(post * 100).toFixed(1)}%</b></div><div class="kpi"><small>${T('Karar (eşik %50)', 'Decision (50% cut-off)')}</small><b>${post >= .5 ? T('Ayrılır: teklif yap', 'Churns: make an offer') : T('Kalır', 'Stays')}</b></div></div>`;
  };
  host.insertAdjacentHTML('beforeend', `<p class="hint">${T('Örnek veri (yapay, 200 abone): 60’ı ayrılmış, 140’ı kalmış. Naïve Bayes, her kanıtın olabilirliğini sınıf içinde ayrı sayar ve öncülle çarpar; sonra iki skoru toplamı 1 olacak şekilde normalize eder. Sonuç koşullu bir olasılıktır: P(Ayrılır | özellikler); yalnızca P(Ayrılır) öncüldür. Bir kategori sınıfta hiç görülmediyse çarpım sıfırlanır; Laplace düzeltmesi bunu önler.', 'Illustrative data (synthetic, 200 subscribers): 60 churned, 140 stayed. Naïve Bayes counts each piece of evidence separately within a class, multiplies by the prior, then normalises the two scores to sum to 1. The result is a conditional probability, P(Churns | features); P(Churns) alone is only the prior. If a category never appeared in a class the product collapses to zero; Laplace smoothing prevents that.')}</p>`);
  rd();
}

/* ============ 11. K-MEANS ============ */
function demoKMeans(host) {
  const ctl = el('div', { class: 'ctl' }); host.appendChild(ctl); const [c, g] = canvas(host, 640, 420); const show = kpis(host); const [c2, g2] = canvas(host, 640, 200);
  const r0 = mulberry(5), pts = []; [[150, 110], [460, 120], [300, 320], [540, 330]].forEach(([cx, cy]) => { for (let i = 0; i < 25; i++) pts.push([cx + randn(r0) * 42, cy + randn(r0) * 38]); });
  let K = 3, seed = 1, cent = [], asg = [], iter = 0, phase = 0;
  const sse = (cc, as) => pts.reduce((s, p, i) => s + (p[0] - cc[as[i]][0]) ** 2 + (p[1] - cc[as[i]][1]) ** 2, 0);
  const assign = () => { asg = pts.map(p => { let b = 0, bd = 1e12; cent.forEach((q, j) => { const d = (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2; if (d < bd) { bd = d; b = j; } }); return b; }); };
  const update = () => { cent = cent.map((q, j) => { const m = pts.filter((_, i) => asg[i] === j); return m.length ? [m.reduce((s, p) => s + p[0], 0) / m.length, m.reduce((s, p) => s + p[1], 0) / m.length] : q; }); };
  const init = () => { const r = mulberry(seed * 13); cent = Array.from({ length: K }, () => { const p = pts[Math.floor(r() * pts.length)]; return [p[0], p[1]]; }); asg = new Array(pts.length).fill(0); iter = 0; phase = 0; assign(); rd(); };
  const elbow = () => { const out = []; for (let k = 1; k <= 8; k++) { let best = 1e15; for (let s = 1; s <= 6; s++) { const r = mulberry(s * 101 + k); let cc = Array.from({ length: k }, () => { const p = pts[Math.floor(r() * pts.length)]; return [p[0], p[1]]; }); let as = []; for (let it = 0; it < 30; it++) { as = pts.map(p => { let b = 0, bd = 1e12; cc.forEach((q, j) => { const d = (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2; if (d < bd) { bd = d; b = j; } }); return b; }); cc = cc.map((q, j) => { const m = pts.filter((_, i) => as[i] === j); return m.length ? [m.reduce((s, p) => s + p[0], 0) / m.length, m.reduce((s, p) => s + p[1], 0) / m.length] : q; }); } best = Math.min(best, sse(cc, as)); } out.push(best); } return out; };
  const el_ = elbow();
  const rd = () => {
    g.clearRect(0, 0, c.W, c.H); pts.forEach((p, i) => { g.fillStyle = COL[asg[i] % 6]; g.globalAlpha = .75; g.beginPath(); g.arc(p[0], p[1], 5, 0, 7); g.fill(); }); g.globalAlpha = 1;
    cent.forEach((q, j) => { g.strokeStyle = '#000'; g.fillStyle = COL[j % 6]; g.lineWidth = 2; g.beginPath(); g.rect(q[0] - 8, q[1] - 8, 16, 16); g.fill(); g.stroke(); });
    show([['K', K], [T('Tur', 'Iteration'), iter], [T('SSE (kümeler içi kareler toplamı)', 'SSE (within-cluster sum of squares)'), sse(cent, asg).toFixed(0)]]);
    g2.clearRect(0, 0, c2.W, c2.H); axes(g2, c2.W, c2.H, { l: 60, r: 20, t: 14, b: 36 }, T('Küme sayısı K', 'Number of clusters K'), 'SSE', 8, Math.max(...el_), 7, 3, 1);
    g2.strokeStyle = '#1f3864'; g2.lineWidth = 2; g2.beginPath(); el_.forEach((v, i) => { const x = 60 + i / 7 * (c2.W - 80), y = 164 - v / Math.max(...el_) * 150; i ? g2.lineTo(x, y) : g2.moveTo(x, y); }); g2.stroke(); el_.forEach((v, i) => { const x = 60 + i / 7 * (c2.W - 80), y = 164 - v / Math.max(...el_) * 150; g2.fillStyle = i + 1 === K ? '#c0392b' : '#1f3864'; g2.beginPath(); g2.arc(x, y, i + 1 === K ? 6 : 4, 0, 7); g2.fill(); });
  };
  slider(ctl, 'K', T('Küme sayısı K', 'Clusters K'), 1, 8, 1, K, null, v => { K = v; init(); });
  btn(ctl, T('Adım: ata → güncelle', 'Step: assign → update'), () => { update(); assign(); iter++; rd(); });
  btn(ctl, T('Yakınsayana dek çalıştır', 'Run until converged'), () => { for (let i = 0; i < 60; i++) { const old = asg.join(); update(); assign(); iter++; if (asg.join() === old) break; } rd(); });
  btn(ctl, T('Başka başlangıç', 'Different start'), () => { seed++; init(); }, 'ghost');
  host.insertAdjacentHTML('beforeend', `<p class="hint">${T('Kareler: küme merkezleri. Her adımda önce her nokta en yakın merkeze atanır, sonra merkezler kendi noktalarının ortalamasına taşınır; atama değişmeyince algoritma durur. Farklı başlangıç farklı bir yerel çözüme götürebilir (SSE’ye bakın). Alttaki dirsek grafiği K arttıkça SSE’nin nasıl düştüğünü gösterir: eğimin keskin biçimde azaldığı “dirsek” genellikle makul K’dir (bu veride dört küme vardır).', 'Squares: cluster centres. Each step first assigns every point to its nearest centre, then moves each centre to the mean of its points; the algorithm stops when assignments stop changing. Different starts can end in different local solutions (watch the SSE). The elbow chart below shows how SSE drops as K grows: the “elbow”, where the slope flattens sharply, is usually a sensible K (this data has four clusters).')}</p>`);
  init();
}

const DEMOS = { lp: demoLP, forecast: demoForecast, sched: demoSched, tsp: demoTSP, mc: demoMC, pi: demoPi, queue: demoQueue, markov: demoMarkov, sir: demoSIR, abm: demoSchelling, knn: demoKNN, nb: demoNB, kmeans: demoKMeans };
document.addEventListener('DOMContentLoaded', () => document.querySelectorAll('[data-demo]').forEach(h => { const f = DEMOS[h.dataset.demo]; if (f) f(h); }));
