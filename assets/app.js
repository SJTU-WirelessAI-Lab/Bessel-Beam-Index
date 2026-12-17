/* 贝塞尔波束索引 — 前端渲染（中 / 英双语）
   数据由 assets/data.js 提供（window.BB_DATA 结构化条目、window.BB_I18N 枚举标签中英对照、
   window.BB_ABBR 术语表），本文件只负责渲染、语言切换与交互。 */
(function () {
  'use strict';

  var D = window.BB_DATA || { meta: {}, records: [] };
  var I18N = window.BB_I18N || {};
  var ABBR = window.BB_ABBR || [];
  var RECS = (D.records || []).slice();
  var META = D.meta || {};

  function T(field, val) {
    var f = I18N[field];
    if (f && f[val]) return LANG === 'en' ? f[val][1] : f[val][0];
    return val;
  }
  function Torg(v) { return LANG === 'en' ? ((I18N.org && I18N.org[v]) || v) : v; }
  function Tcountry(v) { return LANG === 'en' ? ((I18N.country && I18N.country[v]) || v) : v; }
  function Tlist(field, arr) {
    return (arr || []).map(function (v) { return T(field, v); }).join(LANG === 'en' ? ', ' : '、');
  }

  var LANG = 'zh';
  var ZH_NODES = [], PH_NODES = [];
  var ZH_TITLE = document.title, ZH_DESC = '';
  var abbrQ = '';

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function dash(s) { var v = (s == null ? '' : String(s)).trim(); return v === '' ? '—' : v; }
  function $(id) { return document.getElementById(id); }

  // ---------------------------------------------------------------- 界面文案 [中文, English]
  var UI = {
    'stat.total': ['收录文献（篇）', 'Papers indexed'],
    'stat.theory': ['无衍射理论', 'Nondiffracting theory'],
    'stat.gen': ['产生与器件', 'Generation & devices'],
    'stat.app': ['应用与系统', 'Applications & systems'],
    'stat.span': ['时间跨度（年）', 'Time span'],

    'facet.track': ['研究轨道', 'Track'],
    'facet.relevance': ['关联度', 'Relevance'],
    'facet.band': ['频段', 'Band'],
    'facet.beam_type': ['光束类型', 'Beam type'],
    'facet.methods': ['产生 / 研究手段', 'Methods'],
    'facet.features': ['关键特性', 'Features'],
    'facet.apps': ['应用方向', 'Applications'],
    'facet.doc_type': ['文献类型', 'Document type'],
    'facet.decade': ['年代', 'Decade'],
    'facet.org': ['第一作者单位', 'First-author org.'],
    'facet.country': ['国家 / 地区', 'Country / region'],
    'facet.more': ['展开', 'More'],
    'facet.less': ['收起', 'Less'],
    'facet.empty': ['无匹配取值', 'No matching values'],
    'facet.decadeTag': ['s', 's'],

    'kv.org': ['单位', 'Org.'],
    'kv.methods': ['方法', 'Methods'],
    'kv.features': ['特性', 'Features'],
    'kv.apps': ['应用', 'Applications'],
    'kv.first': ['第一作者', 'First author'],

    'more.summary': ['出处与作者', 'Citation & authors'],
    'more.venue': ['出处：', 'Citation: '],
    'more.authors': ['作者：', 'Authors: '],
    'more.affil': ['第一作者单位：', 'First-author affiliation: '],
    'more.doi': ['DOI：', 'DOI: '],
    'more.zotero': ['Zotero 条目：', 'Zotero item: '],

    'res.empty': ['没有匹配的文献，试试放宽筛选条件或清空搜索词。', 'No matching entries. Try relaxing the filters or clearing the search.'],
    'res.count': ['共 <b>{n}</b> 条', '<b>{n}</b> entries'],
    'res.of': ['（筛选前 {total} 条）', ' (of {total})'],

    'card.rel.core': ['核心', 'Core'],
    'card.rel.context': ['关联', 'Context'],
    'card.highlight': ['关键结果', 'Key result'],
    'link.paper': ['论文 / DOI', 'Paper / DOI'],
    'link.none': ['暂无公开链接', 'No public link'],

    'mx.ref': ['文献', 'Reference'],
    'mx.band': ['频段', 'Band'],
    'mx.beam': ['光束类型', 'Beam type'],
    'mx.methods': ['产生 / 研究手段', 'Methods'],
    'mx.features': ['关键特性', 'Features'],
    'mx.apps': ['应用方向', 'Applications'],
    'mx.org': ['第一作者单位', 'First-author org.'],
    'mx.count': ['条', 'entries'],

    'dist.single': ['按条目计数（每条计 1 次）', 'Counted per record'],
    'dist.multi': ['多标签维度，同一条目可计入多个取值', 'Multi-label; one record may count in several values'],
    'dist.orgNote': ['按第一作者单位统计，显示前 10 名', 'By first-author organization, top 10 shown'],

    'f1.h': ['产生与器件是最主要的路线', 'Generation & devices is the largest track'],
    'f2.h': ['光学频段占比最高，太赫兹 / 毫米波合计约三分之一', 'Optical band leads; THz and mmWave together about one third'],
    'f3.h': ['2020 年后进入快速增长期', 'Rapid growth since 2020'],
    'f4.h': ['超表面与透镜 / 相位变换面最常用', 'Metasurfaces and lenses / PSS lead the methods'],
    'f1.p': ['共 {gen} 篇（{genp}%），无衍射理论 {theo} 篇、应用与系统 {app} 篇。', 'Generation & devices accounts for {gen} papers ({genp}%), followed by theory ({theo}) and applications & systems ({app}).'],
    'f2.p': ['太赫兹 / 亚太赫兹 {thz} 篇、毫米波 {mm} 篇，合计 {sum} 篇（{pct}%）；光学 {opt} 篇。', 'THz / sub-THz ({thz}) and mmWave ({mm}) together make {sum} papers ({pct}%); optical {opt}.'],
    'f3.p': ['2020 年及以后发表 {late} 篇（{latep}%），其中应用与系统 {appLate} 篇；{first} 年 McLeod 提出轴锥，1987 年 Durnin 给出无衍射光束严格解并完成实验验证。', '{late} papers ({latep}%) appeared in 2020 or later, including {appLate} in applications & systems. McLeod introduced the axicon in {first}, and Durnin gave the first exact nondiffracting solutions with experimental confirmation in 1987.'],
    'f4.p': ['超表面 {meta} 篇、透镜 / 相位变换面 {lens} 篇、漏波结构 {lw} 篇、天线阵列 {arr} 篇、轴锥 {ax} 篇（多标签计数）。', 'Metasurfaces {meta}, lenses / phase-shifting surfaces {lens}, leaky-wave structures {lw}, antenna arrays {arr}, axicons {ax} (multi-label).'],

    'abbr.abbr': ['缩写 / 术语', 'Abbreviation / term'],
    'abbr.desc': ['英文全称与中文释义', 'Full name and explanation'],
    'abbr.none': ['无匹配条目', 'No matching entries'],
    'abbr.count': ['共 {hit} / {total} 条', '{hit} of {total}']
  };
  function U(key) { var a = UI[key]; return a ? (LANG === 'en' ? a[1] : a[0]) : key; }
  function fmt(tpl, obj) {
    return tpl.replace(/\{(\w+)\}/g, function (_, k) { return obj[k] != null ? obj[k] : ''; });
  }

  // ---------------------------------------------------------------- 静态文案（英文；中文为页面原文）
  var EN = {
    'meta.title': 'Bessel Beam Index | Nondiffracting theory, generation & applications',
    'meta.desc': 'An index of Bessel-beam research: 168 papers from 1954 to 2026 across nondiffracting theory, generation & devices, and applications & systems, tabulating year, venue, band, beam type, methods, features, applications and key contributions.',
    'brand.name': 'Bessel Beam Index',
    'brand.sub': 'Theory · Devices · Applications',
    'nav.records': 'Papers',
    'nav.matrix': 'Roadmap',
    'nav.stats': 'Distributions',
    'nav.abbr': 'Abbreviations',
    'nav.about': 'About',
    'hero.h1': 'Bessel Beam Index<br><span class="grad">Nondiffracting theory · generation · applications</span>',
    'hero.lede': 'A structured index of <strong>168 papers</strong> on Bessel beams and nondiffracting waves — from McLeod’s <strong>axicon in 1954</strong> and Durnin’s <strong>diffraction-free beams in 1987</strong> to 2026 — organised into <strong>nondiffracting theory / generation &amp; devices / applications &amp; systems</strong>, with <strong>publication year, venue, operating band, beam type, generation method, key features, applications and a one-sentence contribution</strong> for every record, plus <strong>a paper link (DOI / arXiv)</strong> and <strong>first-author affiliation</strong>.',
    'hero.btn1': 'Browse papers &#8595;',
    'hero.btn2': 'View the roadmap matrix',
    'hero.btn3': 'Download data (beams.json)',
    'sec.records.h': 'Paper index',
    'sec.records.p': 'Click a card title to open the paper (DOI / arXiv / IEEE Xplore); “Citation &amp; authors” reveals the full citation, author list and first-author affiliation. Search covers titles, authors, organizations, venues, IDs, contributions and all tags; space-separated terms must all appear. Filter by track, relevance, band, beam type, methods, features, applications, document type, decade, first-author organization and country / region.',
    'ph.search': 'Search titles, authors, organizations, venues, IDs, contributions, tags… (space-separated)',
    'sort.label': 'Sort',
    'sort.dateDesc': 'Date (new → old)',
    'sort.dateAsc': 'Date (old → new)',
    'sort.codeAsc': 'ID (B001 →)',
    'sort.titleAsc': 'Title (A → Z)',
    'tool.reset': 'Reset',
    'tool.hint': 'Multiple chips in a row are OR-ed, rows are AND-ed; space-separated search terms must all appear. Click a selected chip again to clear it.',
    'tool.clearFacets': 'Clear filters',
    'legend.theory': 'Nondiffracting theory',
    'legend.generation': 'Generation & devices',
    'legend.applications': 'Applications & systems',
    'legend.core': 'Core papers',
    'legend.context': 'Context papers (candidate, baseline or review background)',
    'sec.matrix.h': 'Roadmap matrix',
    'sec.matrix.p': 'Three tracks side by side: <strong>nondiffracting theory</strong> (beam type, theoretical tools, key properties), <strong>generation &amp; devices</strong> (band, implementation, key metrics) and <strong>applications &amp; systems</strong> (band, beam form, problem addressed, quantitative results). Cell values come from the same annotated fields as the filters.',
    'mx.theory.h': 'Nondiffracting theory',
    'mx.theory.p': 'Exact solutions, self-healing mechanisms, space–time nondiffracting wave packets and reviews — why beams can propagate without diffracting and reconstruct behind obstacles.',
    'mx.gen.h': 'Generation & devices',
    'mx.gen.p': 'Realising Bessel / quasi-Bessel beams with axicons, metasurfaces, leaky-wave structures, antenna arrays, lenses and phase-shifting surfaces: band, bandwidth, steering and fabrication cost.',
    'mx.app.h': 'Applications & systems',
    'mx.app.p': 'Link analysis, beam optimization, channel measurements and system designs for near-field / THz communications, wireless power transfer, ISAC and localization, plus free-space optical communications, optical manipulation, imaging and laser machining.',
    'mx.note': 'Matrix values come directly from the annotated fields of data/beams.json; full wording is given in each paper card and in data/annotations.json.',
    'sec.stats.h': 'Distributions and trends',
    'sec.stats.p': 'All statistics are computed in the browser from data/beams.json: single-valued dimensions count records; multi-valued dimensions (methods, features, applications) count label occurrences, so one record may count several times.',
    'sec.abbr.h': 'Abbreviations and terms',
    'sec.abbr.p': 'Technical abbreviations, full names and explanations used in the text, tables and tags.',
    'ph.abbr': 'Filter abbreviations or definitions…',
    'sec.about.h': 'About this index',
    'sec.about.p': 'Scope, field conventions, data sources and license.',
    'about.scope.h': 'Scope',
    'about.scope.p': 'Public papers in which <strong>Bessel / nondiffracting beams</strong> are the research subject or a key candidate solution, covering <strong>nondiffracting theory, generation &amp; devices, and applications &amp; systems</strong> (near-field / THz communications, wireless power transfer, free-space optical communications, optical manipulation, imaging and laser machining), plus a few context papers that use Bessel beams as a baseline or background.',
    'about.scope.li1': 'August 1954 – July 2026, 168 papers: nondiffracting theory 26, generation &amp; devices 100, applications &amp; systems 42',
    'about.scope.li2': '73 first-author organizations across 22 countries / regions; 156 core and 12 context papers',
    'about.scope.li3': 'IDs run <strong>from earliest to latest</strong> by publication date (B001 is the earliest, zero-padded to three digits) and map one-to-one to the Zotero item key <code>zotero_key</code>',
    'about.scope.li4': '“—” means not stated in the paper or not applicable; nothing is inferred',
    'about.fields.h': 'Field conventions',
    'about.fields.p1': '<strong>Publication date</strong>: issue or online date for journals, conference date for proceedings, first arXiv version for preprints; a few 2026 online-first papers carry a year only and are placed first within that year.',
    'about.fields.p2': '<strong>Track</strong>: each paper is assigned to theory, generation &amp; devices or applications by its main contribution. <strong>Relevance</strong> separates core papers (Bessel beams as the subject) from context papers (Bessel beams as a candidate, baseline or review background).',
    'about.fields.p3': '<strong>Band</strong>: microwave (&lt;26.5 GHz), millimeter wave (26.5–100 GHz), THz / sub-THz (≥100 GHz), optical; “multi-band” for devices and reviews spanning two or more bands, “band-agnostic” for theory that does not fix a carrier frequency.',
    'about.fields.p4': '<strong>Features, methods and contributions</strong> are summarised by the maintainer from the abstract / full text; quantitative results (frequency, bandwidth, efficiency, field of view, etc.) are quoted from the paper rather than translated verbatim.',
    'about.data.h': 'Data and reproduction',
    'about.data.p': 'Data come from two layers: <code>data/zotero_raw.json</code> is the raw metadata pulled from the Zotero collection “Bessel Beam”, and <code>data/annotations.json</code> is the curated annotation layer; <code>tools/build_data.py</code> merges and validates them into <code>data/beams.json</code>, and <code>tools/build_site.py</code> generates <code>assets/data.js</code> plus the Chinese and English READMEs.',
    'about.data.li1': '<code>python tools/fetch_zotero.py</code>: Zotero local API → <code>data/zotero_raw.json</code>',
    'about.data.li2': '<code>python tools/build_data.py</code>: merge annotations → <code>data/beams.json</code> (with validation)',
    'about.data.li3': '<code>python tools/build_site.py</code>: JSON → <code>assets/data.js</code> + <code>README.md</code> + <code>README.en.md</code>',
    'about.data.repo': 'Repository: <a href="https://github.com/SJTU-WirelessAI-Lab/Bessel-Beam-Index" target="_blank" rel="noopener">SJTU-WirelessAI-Lab/Bessel-Beam-Index</a>',
    'about.data.maint': 'Maintainer: Jianhua Mo, School of Integrated Circuits, Shanghai Jiao Tong University',
    'about.cite.h': 'Citation and license',
    'about.cite.p1': 'Titles, authors, venues and DOIs are taken from the papers and publisher records and can be traced back to the paper page; the normalised data are released as <code>data/beams.json</code>.',
    'about.cite.p2': 'Corrections, additions and new papers are welcome through an Issue or Pull Request.',
    'about.cite.p3': 'Data and documentation are licensed under <a href="LICENSE" target="_blank" rel="noopener">CC BY 4.0</a> (copy, adapt and redistribute with attribution and an indication of changes); the site code is under <a href="LICENSE-CODE" target="_blank" rel="noopener">MIT</a>.',
    'footer.copy': 'Bessel Beam Index · maintained by SJTU-WirelessAI-Lab · Maintainer: Jianhua Mo (School of Integrated Circuits, Shanghai Jiao Tong University)',
    'footer.data': 'Data (JSON)',
    'footer.license': 'License (CC BY 4.0)'
  };

  // ---------------------------------------------------------------- 筛选维度
  function decadeOf(y) { return String(Math.floor(y / 10) * 10); }
  var FACETS = [
    { key: 'track', order: ['theory', 'generation', 'applications'], get: function (r) { return [r.track]; } },
    { key: 'relevance', order: ['core', 'context'], get: function (r) { return [r.relevance]; } },
    { key: 'band', order: ['thz', 'optical', 'mmwave', 'microwave', 'multi', 'general'], get: function (r) { return [r.band]; } },
    { key: 'beam_type', order: ['bessel0', 'quasi', 'bessel_high', 'frozen', 'nondiffracting', 'focused', 'general'], get: function (r) { return [r.beam_type]; } },
    { key: 'methods', multi: true, get: function (r) { return r.methods || []; } },
    { key: 'features', multi: true, get: function (r) { return r.features || []; } },
    { key: 'apps', multi: true, get: function (r) { return r.apps || []; } },
    { key: 'doc_type', order: ['article', 'review', 'conference', 'preprint'], get: function (r) { return [r.doc_type]; } },
    { key: 'decade', order: ['1980', '1990', '2000', '2010', '2020'], get: function (r) { return [decadeOf(r.year)]; } },
    { key: 'org', get: function (r) { return [r.org]; } },
    { key: 'country', get: function (r) { return [r.country]; } }
  ];

  function facetTag(key, v) {
    if (key === 'decade') return v + 's';
    if (key === 'org') return Torg(v);
    if (key === 'country') return Tcountry(v);
    return T(key, v);
  }

  function blankFacets() { var o = {}; FACETS.forEach(function (f) { o[f.key] = []; }); return o; }
  var state = { q: '', sort: 'date-desc', f: blankFacets() };
  var FACET_ORDER = {}, EXPAND = {}, hayCache = {};
  var FACET_MAX = 10;

  function buildFacetOrder() {
    FACETS.forEach(function (f) {
      if (f.order) {
        FACET_ORDER[f.key] = f.order.filter(function (v) {
          return RECS.some(function (r) { return f.get(r).indexOf(v) >= 0; });
        });
        return;
      }
      var c = {};
      RECS.forEach(function (r) { f.get(r).forEach(function (v) { if (v) c[v] = (c[v] || 0) + 1; }); });
      FACET_ORDER[f.key] = Object.keys(c).sort(function (a, b) { return (c[b] - c[a]) || String(a).localeCompare(String(b), 'zh'); });
    });
  }

  function haystack(r) {
    if (hayCache[r.code]) return hayCache[r.code];
    var extra = [];
    ['track', 'relevance', 'doc_type', 'band', 'beam_type'].forEach(function (f) {
      var p = I18N[f] && I18N[f][r[f]];
      if (p) extra.push(p[0], p[1]);
    });
    ['methods', 'features', 'apps'].forEach(function (f) {
      (r[f] || []).forEach(function (v) {
        var p = I18N[f] && I18N[f][v];
        if (p) extra.push(p[0], p[1]);
      });
    });
    var orgEn = (I18N.org && I18N.org[r.org]) || '';
    var ctryEn = (I18N.country && I18N.country[r.country]) || '';
    hayCache[r.code] = [
      r.code, r.zotero_key, r.title, r.authors, r.first_author, r.venue, r.venue_short, r.citation,
      r.contribution, r.contribution_en, r.highlight, r.highlight_en, r.affiliation, r.org, r.country, orgEn, ctryEn, r.doi
    ].concat(extra).join(' ').toLowerCase();
    return hayCache[r.code];
  }

  function matches(r, except) {
    if (state.q) {
      var hay = haystack(r);
      var toks = state.q.toLowerCase().split(/[\s\u3000]+/);
      for (var i = 0; i < toks.length; i++) if (toks[i] && hay.indexOf(toks[i]) < 0) return false;
    }
    for (var j = 0; j < FACETS.length; j++) {
      var f = FACETS[j];
      if (except && f.key === except) continue;
      var sel = state.f[f.key];
      if (!sel || !sel.length) continue;
      var vals = f.get(r), hit = false;
      for (var k = 0; k < sel.length; k++) if (vals.indexOf(sel[k]) >= 0) { hit = true; break; }
      if (!hit) return false;
    }
    return true;
  }

  function sortRecs(list, asc) {
    var arr = list.slice();
    arr.sort(function (a, b) {
      if (state.sort === 'title') return a.title.localeCompare(b.title, 'en');
      if (state.sort === 'code-asc' && !asc) return a.code.localeCompare(b.code);
      var c = a.date < b.date ? -1 : (a.date > b.date ? 1 : 0);
      if (c === 0) c = a.code < b.code ? -1 : (a.code > b.code ? 1 : 0);
      var desc = state.sort === 'date-desc';
      if (asc) return c;
      return desc ? -c : c;
    });
    return arr;
  }

  // ---------------------------------------------------------------- hero 统计
  function renderStats() {
    var host = $('stats-hero');
    if (!host) return;
    var items = [
      { num: META.total, lbl: U('stat.total') },
      { num: META.tracks.theory, lbl: U('stat.theory') },
      { num: META.tracks.generation, lbl: U('stat.gen') },
      { num: META.tracks.applications, lbl: U('stat.app') },
      { num: META.first_year + '–' + META.last_year, lbl: U('stat.span'), long: true }
    ];
    host.innerHTML = items.map(function (it) {
      return '<div class="stat"><div class="num' + (it.long ? ' long' : '') + '">' + esc(it.num) +
        '</div><div class="lbl">' + esc(it.lbl) + '</div></div>';
    }).join('');
  }

  // ---------------------------------------------------------------- 筛选区
  function renderFacets() {
    var host = $('facets');
    if (!host) return;
    host.innerHTML = FACETS.map(function (f) {
      var sel = state.f[f.key] || [];
      var pool = RECS.filter(function (r) { return matches(r, f.key); });
      var counts = {};
      pool.forEach(function (r) { f.get(r).forEach(function (v) { if (v) counts[v] = (counts[v] || 0) + 1; }); });
      var vals = (FACET_ORDER[f.key] || []).filter(function (v) { return counts[v] > 0; });
      sel.forEach(function (v) { if (vals.indexOf(v) < 0) vals.push(v); });
      var shown = vals, folded = vals.length > FACET_MAX && !EXPAND[f.key];
      if (folded) {
        shown = vals.slice(0, FACET_MAX);
        sel.forEach(function (v) { if (shown.indexOf(v) < 0) shown.push(v); });
      }
      var pills = !vals.length
        ? '<span class="facet-off">' + esc(U('facet.empty')) + '</span>'
        : shown.map(function (v) {
            var on = sel.indexOf(v) >= 0;
            var n = counts[v] || 0;
            return '<button type="button" class="chip' + (on ? ' on' : '') + (n === 0 ? ' zero' : '') +
              '" data-f="' + esc(f.key) + '" data-v="' + esc(v) + '"' + (n === 0 && !on ? ' disabled' : '') + '>' +
              esc(facetTag(f.key, v)) + '<i class="n">' + n + '</i></button>';
          }).join('');
      if (vals.length > FACET_MAX) {
        pills += '<button type="button" class="chip chip-more" data-more="' + esc(f.key) + '">' +
          esc(EXPAND[f.key] ? U('facet.less') : U('facet.more') + ' +' + (vals.length - FACET_MAX)) + '</button>';
      }
      return '<div class="facet-row"><span class="facet-label">' + esc(U('facet.' + f.key)) + '</span>' +
        '<div class="chips">' + pills + '</div></div>';
    }).join('');
  }

  function renderFoot() {
    var n = 0;
    FACETS.forEach(function (f) { n += (state.f[f.key] || []).length; });
    var cnt = $('active-count'), clr = $('clear-facets');
    if (cnt) cnt.innerHTML = n ? (LANG === 'en' ? '<b>' + n + '</b> selected' : '已选 <b>' + n + '</b> 项') : '';
    if (clr) clr.hidden = !n;
  }

  // ---------------------------------------------------------------- 卡片
  function kv(k, v) {
    if (!v || v === '—') return '';
    return '<div class="kv-row"><span class="kv-k">' + esc(k) + '</span><span class="kv-v">' + esc(v) + '</span></div>';
  }

  function card(r) {
    var rel = r.relevance === 'core' ? 'core' : 'context';
    var title = r.url
      ? '<a href="' + esc(r.url) + '" target="_blank" rel="noopener">' + esc(r.title) + '</a>'
      : esc(r.title);
    var meta = [Torg(r.org), Tcountry(r.country), r.venue_short, r.month].filter(Boolean).map(esc).join(' · ');
    var tags = '<span class="tag t-' + r.track + '">' + esc(T('track', r.track)) + '</span>' +
      '<span class="tag k-band">' + esc(T('band', r.band)) + '</span>' +
      '<span class="tag k-band">' + esc(T('beam_type', r.beam_type)) + '</span>';

    var rows = [];
    rows.push(kv(U('kv.methods'), Tlist('methods', r.methods)));
    rows.push(kv(U('kv.features'), Tlist('features', r.features)));
    rows.push(kv(U('kv.apps'), Tlist('apps', r.apps)));
    rows.push(kv(U('kv.first'), r.first_author));
    rows = rows.filter(Boolean).join('');

    var more = [];
    more.push('<p><span class="lbl">' + esc(U('more.venue')) + '</span>' + esc(r.citation) + '</p>');
    more.push('<p><span class="lbl">' + esc(U('more.authors')) + '</span>' + esc(r.authors) + '</p>');
    if (r.affiliation) more.push('<p><span class="lbl">' + esc(U('more.affil')) + '</span>' + esc(r.affiliation) + '</p>');
    if (r.doi) more.push('<p><span class="lbl">' + esc(U('more.doi')) + '</span>' + esc(r.doi) + '</p>');
    more.push('<p><span class="lbl">' + esc(U('more.zotero')) + '</span>' + esc(r.zotero_key) + '</p>');

    var links = r.url
      ? '<a class="link-btn primary" href="' + esc(r.url) + '" target="_blank" rel="noopener">' + esc(U('link.paper')) + '</a>'
      : '<span class="link-btn is-muted">' + esc(U('link.none')) + '</span>';

    return '<article class="card track-' + r.track + '">' +
      '<div class="card-top"><div class="card-title">' +
        '<h3>' + title + '</h3>' +
        '<div class="meta1">' + meta + '</div>' +
      '</div><div class="badges">' +
        '<span class="badge-year">' + esc(String(r.month)) + '</span>' +
        '<span class="badge-code">' + esc(r.code) + '</span>' +
        '<span class="badge-rel ' + rel + '">' + esc(U('card.rel.' + rel)) + '</span>' +
      '</div></div>' +
      '<p class="card-contrib">' + esc(LANG === 'en' ? (r.contribution_en || r.contribution) : r.contribution) + '</p>' +
      (r.highlight ? '<div class="card-highlight"><b>' + esc(U('card.highlight')) + '</b>' + esc(LANG === 'en' ? (r.highlight_en || r.highlight) : r.highlight) + '</div>' : '') +
      '<div class="tags">' + tags + '</div>' +
      '<div class="kv">' + rows + '</div>' +
      '<details class="more"><summary>' + esc(U('more.summary')) + '</summary><div class="more-body">' + more.join('') + '</div></details>' +
      '<div class="card-links">' + links + '</div>' +
    '</article>';
  }

  function renderGrid() {
    var host = $('grid-host');
    var hit = sortRecs(RECS.filter(function (r) { return matches(r); }));
    var total = RECS.length;
    $('result-line').innerHTML = LANG === 'en'
      ? '<b>' + hit.length + '</b> entries' + (hit.length !== total ? ' (of ' + total + ')' : '')
      : '共 <b>' + hit.length + '</b> 条' + (hit.length !== total ? '（筛选前 ' + total + ' 条）' : '');
    if (!hit.length) {
      host.innerHTML = '<div class="empty">' + esc(U('res.empty')) + '</div>';
      return;
    }
    host.innerHTML = '<div class="grid">' + hit.map(card).join('') + '</div>';
  }

  // ---------------------------------------------------------------- 矩阵
  var TRACK_NOTES = { theory: 'mx.theory', generation: 'mx.gen', applications: 'mx.app' };
  function renderMatrix() {
    ['theory', 'generation', 'applications'].forEach(function (tk) {
      var tbl = $('matrix-' + tk);
      if (!tbl) return;
      var rows = sortRecs(RECS.filter(function (r) { return r.track === tk; }), true);
      $('mx-' + tk + '-count').textContent = rows.length + ' ' + U('mx.count');
      var head = '<thead><tr>' +
        '<th>' + esc(U('mx.ref')) + '</th><th>' + esc(U('mx.band')) + '</th><th>' + esc(U('mx.beam')) + '</th>' +
        '<th>' + esc(U('mx.methods')) + '</th><th>' + esc(U('mx.features')) + '</th>' +
        '<th>' + esc(U('mx.apps')) + '</th><th>' + esc(U('mx.org')) + '</th></tr></thead>';
      var body = rows.map(function (r) {
        return '<tr>' +
          '<td class="name"><span class="code">' + esc(r.code) + '</span>' +
            (r.url ? '<a href="' + esc(r.url) + '" target="_blank" rel="noopener">' + esc(r.title) + '</a>' : esc(r.title)) +
            '<span class="yr">' + esc(String(r.month)) + '</span></td>' +
          '<td>' + esc(T('band', r.band)) + '</td>' +
          '<td>' + esc(T('beam_type', r.beam_type)) + '</td>' +
          '<td>' + esc(Tlist('methods', r.methods)) + '</td>' +
          '<td>' + esc(Tlist('features', r.features) || '—') + '</td>' +
          '<td>' + esc(Tlist('apps', r.apps)) + '</td>' +
          '<td>' + esc(Torg(r.org)) + '</td>' +
        '</tr>';
      }).join('');
      tbl.innerHTML = head + '<tbody>' + body + '</tbody>';
    });
  }

  // ---------------------------------------------------------------- 分布统计
  function countBy(getVals, pool) {
    var c = {};
    (pool || RECS).forEach(function (r) {
      getVals(r).forEach(function (v) { if (v) c[v] = (c[v] || 0) + 1; });
    });
    return c;
  }
  function sortedPairs(c, order) {
    var keys = Object.keys(c);
    if (order) {
      keys.sort(function (a, b) {
        var ia = order.indexOf(a), ib = order.indexOf(b);
        if (ia < 0) ia = 999; if (ib < 0) ib = 999;
        return ia - ib;
      });
    } else {
      keys.sort(function (a, b) { return (c[b] - c[a]) || String(a).localeCompare(String(b), 'zh'); });
    }
    return keys.map(function (k) { return [k, c[k]]; });
  }

  function distPanel(title, sub, pairs, tagFn, fillFn) {
    var max = pairs.reduce(function (m, p) { return Math.max(m, p[1]); }, 1);
    var rows = pairs.map(function (p) {
      var w = Math.max(2, Math.round(p[1] / max * 100));
      return '<div class="dist-row"><span class="dist-label" title="' + esc(tagFn(p[0])) + '">' + esc(tagFn(p[0])) + '</span>' +
        '<span class="dist-bar"><span class="dist-fill' + (fillFn ? ' ' + fillFn(p[0]) : '') + '" style="width:' + w + '%"></span></span>' +
        '<span class="dist-num">' + p[1] + '</span></div>';
    }).join('');
    return '<div class="dist-panel"><h3>' + esc(title) + '</h3><p class="sub">' + esc(sub) + '</p>' + rows + '</div>';
  }

  function renderStatsSection() {
    var total = RECS.length;
    var tr = countBy(function (r) { return [r.track]; });
    var bands = countBy(function (r) { return [r.band]; });
    var meths = countBy(function (r) { return r.methods || []; });
    var late = RECS.filter(function (r) { return r.year >= 2020; }).length;
    var lateApp = RECS.filter(function (r) { return r.year >= 2020 && r.track === 'applications'; }).length;
    var thzMm = (bands.thz || 0) + (bands.mmwave || 0);
    var pct = function (n) { return Math.round(n / total * 100); };
    var findings = [
      { cls: '', num: tr.generation || 0, small: '/ ' + total, h: U('f1.h'),
        p: fmt(U('f1.p'), { gen: tr.generation || 0, genp: pct(tr.generation || 0), theo: tr.theory || 0, app: tr.applications || 0 }) },
      { cls: 'alt', num: thzMm, small: '/ ' + total, h: U('f2.h'),
        p: fmt(U('f2.p'), { thz: bands.thz || 0, mm: bands.mmwave || 0, sum: thzMm, pct: pct(thzMm), opt: bands.optical || 0 }) },
      { cls: 'warn', num: late, small: '/ ' + total, h: U('f3.h'),
        p: fmt(U('f3.p'), { late: late, latep: pct(late), appLate: lateApp, first: META.first_year }) },
      { cls: '', num: meths.metasurface || 0, small: U('facet.methods') + ' · ' + total, h: U('f4.h'),
        p: fmt(U('f4.p'), { meta: meths.metasurface || 0, lens: meths.lens_pss || 0, lw: meths.leakywave || 0, arr: meths.array || 0, ax: meths.axicon || 0 }) }
    ];
    $('findings').innerHTML = findings.map(function (f) {
      return '<div class="finding ' + f.cls + '"><div class="fnum">' + f.num + '<small>' + esc(f.small) + '</small></div>' +
        '<h4>' + esc(f.h) + '</h4><p>' + esc(f.p) + '</p></div>';
    }).join('');

    var panels = [];
    panels.push(distPanel(U('facet.track'), U('dist.single'),
      sortedPairs(tr, ['theory', 'generation', 'applications']), function (v) { return T('track', v); }, function (v) { return 'f-' + v; }));
    panels.push(distPanel(U('facet.decade'), U('dist.single'),
      sortedPairs(countBy(function (r) { return [decadeOf(r.year)]; })), function (v) { return v + 's'; }));
    panels.push(distPanel(U('facet.band'), U('dist.single'),
      sortedPairs(bands, FACET_ORDER.band), function (v) { return T('band', v); }));
    panels.push(distPanel(U('facet.beam_type'), U('dist.single'),
      sortedPairs(countBy(function (r) { return [r.beam_type]; }), FACET_ORDER.beam_type), function (v) { return T('beam_type', v); }));
    panels.push(distPanel(U('facet.methods'), U('dist.multi'), sortedPairs(meths), function (v) { return T('methods', v); }));
    panels.push(distPanel(U('facet.features'), U('dist.multi'),
      sortedPairs(countBy(function (r) { return r.features || []; })), function (v) { return T('features', v); }));
    panels.push(distPanel(U('facet.apps'), U('dist.multi'),
      sortedPairs(countBy(function (r) { return r.apps || []; })), function (v) { return T('apps', v); }));
    panels.push(distPanel(U('facet.doc_type'), U('dist.single'),
      sortedPairs(countBy(function (r) { return [r.doc_type]; }), FACET_ORDER.doc_type), function (v) { return T('doc_type', v); }));
    panels.push(distPanel(U('facet.org'), U('dist.orgNote'),
      sortedPairs(countBy(function (r) { return [r.org]; })).slice(0, 10), Torg));
    panels.push(distPanel(U('facet.country'), U('dist.single'),
      sortedPairs(countBy(function (r) { return [r.country]; })), Tcountry));
    $('dist-grid').innerHTML = panels.join('');
  }

  // ---------------------------------------------------------------- 缩写
  function paintAbbr() {
    var host = $('abbr-table');
    if (!host) return;
    var q = abbrQ;
    var hit = ABBR.filter(function (a) {
      if (!q) return true;
      return (a.abbr + ' ' + a.zh + ' ' + a.en).toLowerCase().indexOf(q) >= 0;
    });
    host.innerHTML = '<thead><tr><th>' + esc(U('abbr.abbr')) + '</th><th>' + esc(U('abbr.desc')) + '</th></tr></thead><tbody>' +
      (hit.length ? hit.map(function (a) {
        return '<tr><td>' + esc(a.abbr) + '</td><td>' + esc(LANG === 'en' ? a.en : a.zh) + '</td></tr>';
      }).join('') : '<tr><td colspan="2" style="color:var(--text-3)">' + esc(U('abbr.none')) + '</td></tr>') + '</tbody>';
    $('abbr-count').textContent = fmt(U('abbr.count'), { hit: hit.length, total: ABBR.length });
  }

  // ---------------------------------------------------------------- 语言切换
  function collectStatic() {
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      ZH_NODES.push({ el: el, key: el.getAttribute('data-i18n'), zh: el.innerHTML });
    });
    document.querySelectorAll('[data-i18n-ph]').forEach(function (el) {
      PH_NODES.push({ el: el, key: el.getAttribute('data-i18n-ph'), zh: el.getAttribute('placeholder') || '' });
    });
    var md = document.querySelector('meta[name="description"]');
    ZH_DESC = md ? md.getAttribute('content') : '';
  }

  function applyStatic() {
    ZH_NODES.forEach(function (n) { n.el.innerHTML = LANG === 'en' && EN[n.key] != null ? EN[n.key] : n.zh; });
    PH_NODES.forEach(function (n) { n.el.setAttribute('placeholder', LANG === 'en' && EN[n.key] != null ? EN[n.key] : n.zh); });
    document.documentElement.setAttribute('lang', LANG === 'en' ? 'en' : 'zh-CN');
    document.title = LANG === 'en' ? EN['meta.title'] : ZH_TITLE;
    var md = document.querySelector('meta[name="description"]');
    if (md) md.setAttribute('content', LANG === 'en' ? EN['meta.desc'] : ZH_DESC);
    var btn = $('lang-btn');
    if (btn) {
      btn.querySelectorAll('.lang-opt').forEach(function (o) { o.classList.toggle('on', o.getAttribute('data-lang') === LANG); });
      btn.setAttribute('aria-label', LANG === 'en' ? 'Switch to Chinese' : '切换到英文');
    }
  }

  function renderAll() {
    renderStats();
    renderFacets();
    renderFoot();
    renderGrid();
    renderMatrix();
    renderStatsSection();
    paintAbbr();
  }

  function setLang(lang, remember) {
    LANG = lang === 'en' ? 'en' : 'zh';
    hayCache = {};
    applyStatic();
    renderAll();
    if (remember) {
      try { localStorage.setItem('bb-lang', LANG); } catch (e) { /* ignore */ }
      try {
        var u = new URL(window.location.href);
        if (LANG === 'en') u.searchParams.set('lang', 'en'); else u.searchParams.delete('lang');
        history.replaceState(null, '', u.toString());
      } catch (e) { /* file:// 下忽略 */ }
    }
  }

  function initialLang() {
    try {
      var q = new URLSearchParams(window.location.search).get('lang');
      if (q === 'en' || q === 'zh') return q;
      var s = localStorage.getItem('bb-lang');
      if (s === 'en') return 'en';
    } catch (e) { /* ignore */ }
    return 'zh';
  }

  // ---------------------------------------------------------------- 交互
  function clearFacets() {
    state.f = blankFacets();
    EXPAND = {};
    renderFacets(); renderFoot(); renderGrid();
  }

  function bind() {
    $('search').addEventListener('input', function () {
      state.q = this.value.trim();
      renderFacets(); renderFoot(); renderGrid();
    });
    $('sort').addEventListener('change', function () { state.sort = this.value; renderGrid(); });

    $('facets').addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('.chip') : null;
      if (!b) return;
      var more = b.getAttribute('data-more');
      if (more) { EXPAND[more] = !EXPAND[more]; renderFacets(); return; }
      var key = b.getAttribute('data-f'), v = b.getAttribute('data-v');
      if (!key) return;
      var arr = state.f[key];
      var i = arr.indexOf(v);
      if (i >= 0) arr.splice(i, 1); else arr.push(v);
      renderFacets(); renderFoot(); renderGrid();
    });

    $('clear-facets').addEventListener('click', clearFacets);

    $('reset').addEventListener('click', function () {
      state = { q: '', sort: 'date-desc', f: blankFacets() };
      EXPAND = {};
      $('search').value = '';
      $('sort').value = 'date-desc';
      renderFacets(); renderFoot(); renderGrid();
    });

    $('abbr-search').addEventListener('input', function () { abbrQ = this.value.trim().toLowerCase(); paintAbbr(); });

    $('lang-btn').addEventListener('click', function () { setLang(LANG === 'en' ? 'zh' : 'en', true); });

    document.addEventListener('keydown', function (e) {
      if (e.key === '/' && document.activeElement && ['INPUT', 'SELECT', 'TEXTAREA'].indexOf(document.activeElement.tagName) < 0) {
        e.preventDefault();
        $('search').focus();
      }
    });

    var y = $('year-now');
    if (y) y.textContent = new Date().getFullYear();
  }

  function boot() {
    collectStatic();
    buildFacetOrder();
    bind();
    setLang(initialLang(), false);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
