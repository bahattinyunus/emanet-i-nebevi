#!/usr/bin/env python3
"""
Emanet-i Nebevî — Sıfır Bağımlılıklı Statik Dijital Külliyat Üreticisi

Depodaki tüm Markdown dosyalarını ve görselleri `_site/` klasöründe
tam metin aramalı, koyu/açık temalı, mobil uyumlu ve Mermaid destekli
bir web okuma uygulamasına dönüştürür.

Kullanım:
    python scripts/build_site.py
"""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "_site"

NAV_SECTIONS = [
    {
        "title": "Başlangıç",
        "items": [
            ("Ana Sayfa", "README.md"),
            ("Katkı Rehberi", "CONTRIBUTING.md"),
            ("Davranış ve Edep Kuralları", "CODE_OF_CONDUCT.md"),
            ("Değişiklik Günlüğü", "CHANGELOG.md"),
        ],
    },
    {
        "title": "01 · Veda Hutbesi ve Emanetler",
        "items": [
            ("Modül Özeti", "01-veda-hutbesi-ve-emanetler/README.md"),
            ("Sekaleyn ve Kur'an-Sünnet", "01-veda-hutbesi-ve-emanetler/sekaleyn-ve-kuran-sunnet.md"),
            ("Veda Hutbesi ve İnsan Hakları", "01-veda-hutbesi-ve-emanetler/evrensel-insan-haklari.md"),
            ("Medine Vesikası (Sahîfe)", "01-veda-hutbesi-ve-emanetler/medine-vesikasi.md"),
            ("Diplomatik Mektuplar", "01-veda-hutbesi-ve-emanetler/diplomatik-mektuplar-ve-antlasmalar.md"),
        ],
    },
    {
        "title": "02 · Kronolojik Siyer",
        "items": [
            ("Modül Özeti", "02-kronolojik-siyer/README.md"),
            ("Nübüvvet Öncesi (571–610)", "02-kronolojik-siyer/01-nubuvvet-oncesi.md"),
            ("Mekke Dönemi (610–622)", "02-kronolojik-siyer/02-mekke-donemi.md"),
            ("Medine Dönemi (622–632)", "02-kronolojik-siyer/03-medine-donemi.md"),
            ("Büyük Kronoloji ve Harita", "02-kronolojik-siyer/kronoloji-ve-harita-ozeti.md"),
            ("Örnek Sahâbe Portreleri", "02-kronolojik-siyer/sahabe-portreleri.md"),
        ],
    },
    {
        "title": "03 · Üsve-i Hasene Ahlâkı",
        "items": [
            ("Modül Özeti", "03-usve-i-hasene-ahlaki/README.md"),
            ("Aile ve Ev Hayatı", "03-usve-i-hasene-ahlaki/aile-ve-ev-hayati.md"),
            ("Yönetim ve Strateji", "03-usve-i-hasene-ahlaki/yonetim-ve-strateji.md"),
            ("İnsan, Toplum ve Çevre", "03-usve-i-hasene-ahlaki/insan-ve-toplum-iliskileri.md"),
            ("İbadet ve İç Dünya", "03-usve-i-hasene-ahlaki/ibadet-ve-ic-dunya.md"),
            ("İktisat, Ticaret ve Emek", "03-usve-i-hasene-ahlaki/ekonomi-ve-ticaret-ahlaki.md"),
            ("Şemâil ve Günlük Hayat", "03-usve-i-hasene-ahlaki/semail-ve-gunluk-hayat.md"),
            ("Nebevî Dualar ve Zikirler", "03-usve-i-hasene-ahlaki/nebevi-dualar-ve-zikirler.md"),
        ],
    },
    {
        "title": "04 · Hadis Usulü ve Rehber",
        "items": [
            ("Modül Özeti", "04-hadis-usulu-ve-okuma-rehberi/README.md"),
            ("Sıhhat Kriterleri", "04-hadis-usulu-ve-okuma-rehberi/sihhat-kriterleri.md"),
            ("Temel Kaynak Haritası", "04-hadis-usulu-ve-okuma-rehberi/temel-kaynak-haritasi.md"),
            ("Anlama ve Yorumlama", "04-hadis-usulu-ve-okuma-rehberi/anlama-ve-yorumlama.md"),
            ("Meşhur Zayıf ve Mevzu Rivayetler", "04-hadis-usulu-ve-okuma-rehberi/meshur-zayif-ve-mevzu-rivayetler.md"),
            ("Kırk Hadis Seçkisi", "04-hadis-usulu-ve-okuma-rehberi/kirk-hadis-seckisi.md"),
        ],
    },
    {
        "title": "05 · Eğitim ve Ders Notları",
        "items": [
            ("Modül Özeti", "05-egitim-ve-ders-notlari/README.md"),
            ("40 Haftalık Siyer Planı", "05-egitim-ve-ders-notlari/40-haftalik-siyer-plani.md"),
            ("Temel Kavramlar Sözlüğü", "05-egitim-ve-ders-notlari/temel-kavramlar-sozlugu.md"),
            ("Kaynakça ve Okuma Listesi", "05-egitim-ve-ders-notlari/kaynakca-ve-okuma-listesi.md"),
            ("Soru ve Değerlendirme Bankası", "05-egitim-ve-ders-notlari/soru-ve-degerlendirme-bankasi.md"),
            ("Ders ve Oturum Şablonu", "05-egitim-ve-ders-notlari/ders-sunum-sablonu.md"),
        ],
    },
]

INDEX_HTML = r"""<!DOCTYPE html>
<html lang="tr" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Emanet-i Nebevî — Siyer, Hadis ve Üsve-i Hasene Külliyatı</title>
  <meta name="description" content="Hz. Muhammed'in (s.a.v.) hayatı, hadis usulü, Veda Hutbesi ve Üsve-i Hasene ahlâkı üzerine açık kaynaklı dijital külliyat." />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Amiri:ital,wght@0,400;0,700;1,400&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>
  <style>
    :root {
      --bg: #F9F6F0;
      --surface: #FFFFFF;
      --sidebar-bg: #0B2B26;
      --sidebar-text: #E8EFEA;
      --sidebar-muted: #9DB5AD;
      --text: #1A2421;
      --muted: #53645F;
      --accent: #0B4F43;
      --gold: #C69C2E;
      --border: #E2DBD0;
      --quote-bg: #F2ECE0;
      --code-bg: #EFE9DD;
    }
    [data-theme="dark"] {
      --bg: #0D1619;
      --surface: #122024;
      --sidebar-bg: #081A18;
      --sidebar-text: #E6EFEA;
      --sidebar-muted: #8FA8A0;
      --text: #E8EFEA;
      --muted: #9CB2AA;
      --accent: #45B69C;
      --gold: #DFB953;
      --border: #20343A;
      --quote-bg: #172A2E;
      --code-bg: #18292E;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: 'Inter', system-ui, -apple-system, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.72;
      display: flex;
      min-height: 100vh;
    }
    .sidebar {
      width: 300px;
      flex-shrink: 0;
      background: var(--sidebar-bg);
      color: var(--sidebar-text);
      height: 100vh;
      position: sticky;
      top: 0;
      overflow-y: auto;
      padding: 20px 16px 32px;
      border-right: 1px solid rgba(212, 175, 55, 0.25);
      transition: transform 0.25s ease;
      z-index: 50;
    }
    .brand {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-bottom: 14px;
      margin-bottom: 14px;
      border-bottom: 1px solid rgba(212, 175, 55, 0.28);
    }
    .brand-title {
      font-family: 'Amiri', Georgia, serif;
      font-size: 1.45rem;
      font-weight: 700;
      color: #F2D479;
      cursor: pointer;
      letter-spacing: 0.01em;
    }
    .brand-sub {
      font-size: 0.76rem;
      color: var(--sidebar-muted);
      margin-top: 2px;
    }
    .search-box {
      width: 100%;
      padding: 9px 12px;
      border-radius: 8px;
      border: 1px solid rgba(212, 175, 55, 0.35);
      background: rgba(255, 255, 255, 0.08);
      color: #FFFFFF;
      font-size: 0.88rem;
      margin-bottom: 14px;
      outline: none;
    }
    .search-box::placeholder { color: var(--sidebar-muted); }
    .search-box:focus { border-color: #F2D479; background: rgba(255, 255, 255, 0.13); }
    .nav-section { margin-bottom: 16px; }
    .nav-section-title {
      font-size: 0.72rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: #D4AF37;
      margin: 12px 8px 6px;
    }
    .nav-link {
      display: block;
      padding: 6px 10px;
      border-radius: 6px;
      color: var(--sidebar-text);
      text-decoration: none;
      font-size: 0.87rem;
      transition: background 0.15s;
      cursor: pointer;
    }
    .nav-link:hover { background: rgba(255, 255, 255, 0.08); }
    .nav-link.active {
      background: rgba(212, 175, 55, 0.22);
      color: #F8E29B;
      font-weight: 600;
    }
    .main {
      flex: 1;
      min-width: 0;
      display: flex;
      flex-direction: column;
    }
    .topbar {
      position: sticky;
      top: 0;
      z-index: 30;
      background: var(--surface);
      border-bottom: 1px solid var(--border);
      padding: 10px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }
    .topbar-left { display: flex; align-items: center; gap: 10px; min-width: 0; }
    .menu-btn, .theme-btn {
      border: 1px solid var(--border);
      background: var(--bg);
      color: var(--text);
      padding: 6px 11px;
      border-radius: 7px;
      cursor: pointer;
      font-size: 0.85rem;
      font-weight: 500;
    }
    .menu-btn { display: none; }
    .current-path {
      font-size: 0.84rem;
      color: var(--muted);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .progress-bar {
      height: 3px;
      background: linear-gradient(90deg, var(--gold), var(--accent));
      width: 0%;
      position: fixed;
      top: 0;
      left: 0;
      z-index: 100;
    }
    .content-wrap {
      max-width: 900px;
      width: 100%;
      margin: 28px auto 64px;
      padding: 36px 42px;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 14px;
      box-shadow: 0 6px 24px rgba(11, 43, 38, 0.05);
    }
    .content img {
      max-width: 100%;
      border-radius: 10px;
      display: block;
      margin: 0 auto 20px;
    }
    .content h1, .content h2, .content h3 {
      font-family: 'Amiri', Georgia, serif;
      line-height: 1.32;
      color: var(--text);
    }
    .content h1 {
      font-size: 2.15rem;
      margin-top: 0.3em;
      padding-bottom: 0.3em;
      border-bottom: 2px solid rgba(212, 175, 55, 0.4);
    }
    .content h2 { font-size: 1.55rem; margin-top: 1.7em; }
    .content h3 { font-size: 1.25rem; margin-top: 1.3em; }
    .content a { color: var(--accent); text-decoration: none; font-weight: 500; }
    .content a:hover { text-decoration: underline; }
    .content blockquote {
      margin: 18px 0;
      padding: 14px 18px;
      background: var(--quote-bg);
      border-left: 4px solid var(--gold);
      border-radius: 0 8px 8px 0;
    }
    .content blockquote p { margin: 0.3em 0; }
    .content table {
      width: 100%;
      border-collapse: collapse;
      margin: 18px 0;
      font-size: 0.92rem;
      display: block;
      overflow-x: auto;
    }
    .content th, .content td {
      border: 1px solid var(--border);
      padding: 9px 12px;
      text-align: left;
    }
    .content th { background: var(--quote-bg); font-weight: 600; }
    .content code {
      background: var(--code-bg);
      padding: 2px 6px;
      border-radius: 5px;
      font-size: 0.88em;
    }
    .content pre {
      background: var(--code-bg);
      padding: 14px 16px;
      border-radius: 8px;
      overflow-x: auto;
    }
    .content pre code { background: none; padding: 0; }
    .content details {
      background: var(--quote-bg);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 10px 14px;
      margin: 10px 0 18px;
    }
    .content summary {
      cursor: pointer;
      font-weight: 600;
      color: var(--accent);
    }
    .badge-sahih {
      display: inline-block; padding: 1px 7px; border-radius: 999px;
      font-size: 0.76rem; font-weight: 700;
      background: rgba(11, 107, 79, 0.14); color: #0B6B4F;
      border: 1px solid rgba(11, 107, 79, 0.3);
    }
    [data-theme="dark"] .badge-sahih { color: #6BE0BE; background: rgba(69, 182, 156, 0.18); }
    .badge-hasen {
      display: inline-block; padding: 1px 7px; border-radius: 999px;
      font-size: 0.76rem; font-weight: 700;
      background: rgba(198, 156, 46, 0.18); color: #8A650A;
      border: 1px solid rgba(198, 156, 46, 0.4);
    }
    [data-theme="dark"] .badge-hasen { color: #F2D479; }
    .badge-zayif {
      display: inline-block; padding: 1px 7px; border-radius: 999px;
      font-size: 0.76rem; font-weight: 700;
      background: rgba(186, 74, 46, 0.14); color: #9E341B;
      border: 1px solid rgba(186, 74, 46, 0.35);
    }
    [data-theme="dark"] .badge-zayif { color: #F59B82; }
    .search-results {
      background: rgba(0, 0, 0, 0.25);
      border-radius: 8px;
      padding: 6px;
      margin-bottom: 12px;
      display: none;
    }
    .search-result-item {
      padding: 7px 9px;
      border-radius: 6px;
      cursor: pointer;
      font-size: 0.83rem;
      border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    }
    .search-result-item:hover { background: rgba(212, 175, 55, 0.2); }
    .search-snippet { font-size: 0.75rem; color: var(--sidebar-muted); margin-top: 2px; }
    @media (max-width: 920px) {
      .sidebar { position: fixed; left: 0; top: 0; transform: translateX(-100%); }
      .sidebar.open { transform: translateX(0); }
      .menu-btn { display: inline-block; }
      .content-wrap { margin: 14px; padding: 20px 18px; border-radius: 10px; }
    }
  </style>
</head>
<body>
  <div class="progress-bar" id="progressBar"></div>
  <aside class="sidebar" id="sidebar">
    <div class="brand">
      <div>
        <div class="brand-title" onclick="navigate('README.md')">Emanet-i Nebevî</div>
        <div class="brand-sub">Siyer, Hadis ve Üsve-i Hasene</div>
      </div>
    </div>
    <input type="search" id="searchInput" class="search-box" placeholder="Külliyatta ara (örn: Veda, Hicret, Sahîh)..." />
    <div id="searchResults" class="search-results"></div>
    <nav id="navTree"></nav>
  </aside>
  <div class="main">
    <header class="topbar">
      <div class="topbar-left">
        <button class="menu-btn" onclick="toggleSidebar()">☰ Menü</button>
        <span class="current-path" id="currentPath">Ana Sayfa</span>
      </div>
      <div style="display:flex;gap:8px;align-items:center;">
        <a href="https://github.com/bahattinyunus/emanet-i-nebevi" target="_blank" rel="noopener" class="theme-btn" style="text-decoration:none;">GitHub</a>
        <button class="theme-btn" id="themeBtn" onclick="toggleTheme()">🌙 Koyu</button>
      </div>
    </header>
    <main class="content-wrap">
      <article class="content" id="content"></article>
    </main>
  </div>
  <script src="data.js"></script>
  <script>
    mermaid.initialize({ startOnLoad: false, theme: 'neutral' });
    let currentDoc = 'README.md';

    function resolvePath(baseFile, relPath) {
      if (/^(https?:|mailto:|#)/.test(relPath)) return relPath;
      const cleanRel = relPath.split('#')[0];
      const baseParts = baseFile.split('/').slice(0, -1);
      for (const part of cleanRel.split('/')) {
        if (!part || part === '.') continue;
        if (part === '..') baseParts.pop();
        else baseParts.push(part);
      }
      return baseParts.join('/');
    }

    function highlightBadges(html) {
      return html
        .replace(/<code>\[(SAHÎH[^\]]*)\]<\/code>/g, '<span class="badge-sahih">$1</span>')
        .replace(/<code>\[(HASEN[^\]]*)\]<\/code>/g, '<span class="badge-hasen">$1</span>')
        .replace(/<code>\[(İHTİLAFLI[^\]]*|MEVZU[^\]]*)\]<\/code>/g, '<span class="badge-zayif">$1</span>');
    }

    function renderNav() {
      const nav = document.getElementById('navTree');
      nav.innerHTML = SITE_NAV.map(sec => `
        <div class="nav-section">
          <div class="nav-section-title">${sec.title}</div>
          ${sec.items.map(([label, path]) => `
            <a class="nav-link ${path === currentDoc ? 'active' : ''}" href="#${encodeURIComponent(path)}" onclick="navigate('${path}'); return false;">${label}</a>
          `).join('')}
        </div>
      `).join('');
    }

    async function navigate(docPath, pushHash = true) {
      if (!SITE_DOCS[docPath]) {
        if (SITE_DOCS[docPath + '/README.md']) docPath = docPath + '/README.md';
        else docPath = 'README.md';
      }
      currentDoc = docPath;
      if (pushHash) window.location.hash = encodeURIComponent(docPath);
      document.getElementById('currentPath').textContent = docPath;
      document.getElementById('sidebar').classList.remove('open');
      renderNav();

      const rawMd = SITE_DOCS[docPath];
      const renderer = new marked.Renderer();
      const origImg = renderer.image.bind(renderer);
      renderer.image = (href, title, text) => {
        const src = typeof href === 'object' ? href.href : href;
        const alt = typeof href === 'object' ? (href.text || '') : (text || '');
        const resolved = resolvePath(docPath, src);
        return `<img src="${resolved}" alt="${alt}" loading="lazy" />`;
      };

      marked.setOptions({ gfm: true, breaks: false });
      let html = marked.parse(rawMd, { renderer });
      html = highlightBadges(html);

      const container = document.getElementById('content');
      container.innerHTML = html;

      // Rewrite relative markdown links to SPA navigation
      container.querySelectorAll('a[href]').forEach(a => {
        const href = a.getAttribute('href');
        if (!href || href.startsWith('http://') || href.startsWith('https://') || href.startsWith('mailto:')) return;
        if (href.startsWith('#')) return;
        const target = resolvePath(docPath, href);
        if (SITE_DOCS[target]) {
          a.setAttribute('href', '#' + encodeURIComponent(target));
          a.onclick = (e) => { e.preventDefault(); navigate(target); };
        }
      });

      // Render Mermaid diagrams
      const mermaidBlocks = container.querySelectorAll('pre code.language-mermaid');
      for (let i = 0; i < mermaidBlocks.length; i++) {
        const block = mermaidBlocks[i];
        const pre = block.parentElement;
        const div = document.createElement('div');
        div.className = 'mermaid';
        div.textContent = block.textContent;
        pre.replaceWith(div);
      }
      try { await mermaid.run({ querySelector: '.mermaid' }); } catch (e) {}

      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function toggleSidebar() {
      document.getElementById('sidebar').classList.toggle('open');
    }

    function toggleTheme() {
      const root = document.documentElement;
      const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      localStorage.setItem('emanet-theme', next);
      document.getElementById('themeBtn').textContent = next === 'dark' ? '☀️ Açık' : '🌙 Koyu';
    }

    // Search
    document.getElementById('searchInput').addEventListener('input', (e) => {
      const q = e.target.value.trim().toLocaleLowerCase('tr-TR');
      const box = document.getElementById('searchResults');
      if (q.length < 2) { box.style.display = 'none'; box.innerHTML = ''; return; }
      const matches = [];
      for (const [path, text] of Object.entries(SITE_DOCS)) {
        const lower = text.toLocaleLowerCase('tr-TR');
        const idx = lower.indexOf(q);
        if (idx !== -1) {
          const titleMatch = text.match(/^#\s+(.+)$/m);
          const title = titleMatch ? titleMatch[1] : path;
          const start = Math.max(0, idx - 35);
          const snippet = text.slice(start, idx + 85).replace(/\s+/g, ' ');
          matches.push({ path, title, snippet });
        }
      }
      if (!matches.length) {
        box.innerHTML = '<div class="search-result-item">Sonuç bulunamadı.</div>';
      } else {
        box.innerHTML = matches.slice(0, 8).map(m => `
          <div class="search-result-item" onclick="navigate('${m.path}'); document.getElementById('searchResults').style.display='none';">
            <strong>${m.title}</strong>
            <div class="search-snippet">…${m.snippet}…</div>
          </div>
        `).join('');
      }
      box.style.display = 'block';
    });

    // Reading progress bar
    window.addEventListener('scroll', () => {
      const h = document.documentElement;
      const pct = (h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) * 100;
      document.getElementById('progressBar').style.width = pct + '%';
    });

    // Init theme & route
    const savedTheme = localStorage.getItem('emanet-theme');
    if (savedTheme === 'dark') {
      document.documentElement.setAttribute('data-theme', 'dark');
      document.getElementById('themeBtn').textContent = '☀️ Açık';
    }
    const initial = decodeURIComponent(window.location.hash.replace(/^#/, '')) || 'README.md';
    navigate(SITE_DOCS[initial] ? initial : 'README.md', false);
    window.addEventListener('hashchange', () => {
      const target = decodeURIComponent(window.location.hash.replace(/^#/, '')) || 'README.md';
      if (target !== currentDoc && SITE_DOCS[target]) navigate(target, false);
    });
  </script>
</body>
</html>
"""


def build() -> None:
    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Copy assets/
    assets_src = ROOT / "assets"
    if assets_src.exists():
        shutil.copytree(assets_src, OUT_DIR / "assets")

    # Collect all Markdown files
    docs: dict[str, str] = {}
    for md in sorted(ROOT.rglob("*.md")):
        if any(part in {".git", ".github", "_site", "node_modules"} for part in md.parts):
            continue
        rel = md.relative_to(ROOT).as_posix()
        docs[rel] = md.read_text(encoding="utf-8")

    # Write data.js
    data_js = (
        "const SITE_NAV = "
        + json.dumps(NAV_SECTIONS, ensure_ascii=False, indent=2)
        + ";\nconst SITE_DOCS = "
        + json.dumps(docs, ensure_ascii=False)
        + ";\n"
    )
    (OUT_DIR / "data.js").write_text(data_js, encoding="utf-8")
    (OUT_DIR / "index.html").write_text(INDEX_HTML, encoding="utf-8")
    (OUT_DIR / ".nojekyll").write_text("", encoding="utf-8")

    print(f"Statik dijital külliyat üretildi: {OUT_DIR} ({len(docs)} Markdown sayfası)")


if __name__ == "__main__":
    build()
