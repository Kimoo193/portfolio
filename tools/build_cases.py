import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
BASE='https://kareem-mohamed.pages.dev/'

def srcset(name, w):
    if w >= 1000:
        return f'src="assets/work/{name}.webp" srcset="assets/work/{name}-w480.webp 480w, assets/work/{name}-w800.webp 800w, assets/work/{name}.webp {w}w" sizes="(max-width: 980px) 92vw, 820px"'
    return f'src="assets/work/{name}.webp" srcset="assets/work/{name}-w320.webp 320w, assets/work/{name}.webp {w}w" sizes="(max-width: 720px) 80vw, 300px"'

def shot(name, w, h, alt, cap, label=None, phone=False, lazy=True):
    chrome = '' if phone or not label else f'<span class="chrome"><i></i><i></i><i></i><span>{label}</span></span>'
    cls = 'shot phone' if phone else 'shot'
    ld = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return f'<button class="{cls}" type="button" data-full="assets/work/{name}.webp" data-caption="{cap}">{chrome}<img {srcset(name, w)} alt="{alt}" width="{w}" height="{h}"{ld}></button>'

ARROW = '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="d-arrow"/></marker></defs>'

def page(slug, title, ar, desc, impact, facts, hero, sections, prev, nxt):
    toc = ''.join(f'<a href="#{sid}">{st}</a>' for sid, st, _ in sections)
    body = ''.join(f'<section class="cs-section" id="{sid}" aria-labelledby="{sid}-h"><h2 id="{sid}-h">{st}</h2>{html}</section>' for sid, st, html in sections)
    factsh = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in facts)
    nav = ''.join(f'<a href="{h}"><span>{lab}</span><b>{t}</b></a>' for lab, h, t in (prev, nxt))
    ar_html = f' <span lang="ar" dir="rtl">{ar}</span>' if ar else ''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} case study | Kareem Mohamed</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{slug}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Kareem Mohamed">
<meta property="og:url" content="{BASE}{slug}">
<meta property="og:title" content="{title} case study | Kareem Mohamed">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}assets/work/{hero[0]}.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#EEF1F5" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0D1117" media="(prefers-color-scheme: dark)">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/plex-cond-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/plex-sans-var.woff2" as="font" type="font/woff2" crossorigin>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Article","headline":"{title}: case study","description":"{desc}","url":"{BASE}{slug}","image":"{BASE}assets/work/{hero[0]}.webp","author":{{"@type":"Person","name":"Kareem Mohamed Morsy","url":"{BASE}"}},"dateModified":"2026-12-01"}}
</script>
<link rel="stylesheet" href="style.css">
<script>(function(){{document.documentElement.classList.add('js');var t=localStorage.getItem('theme');if(t)document.documentElement.setAttribute('data-theme',t);}})();</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
<header class="bar" id="top">
  <div class="wrap bar-inner">
    <a class="mark" href="./" aria-label="KM, Kareem Mohamed, home">KM</a>
    <nav class="nav" aria-label="Site">
      <a href="./#work">Work</a>
      <a href="./#how">How I work</a>
      <a href="./#experience">Experience</a>
      <a href="./#contact">Contact</a>
    </nav>
    <div class="bar-actions">
      <a class="btn btn-small" href="assets/Kareem_Mohamed_CV.pdf" download>Download CV</a>
      <button class="theme" id="theme" type="button" aria-label="Switch theme"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 1 0 0 18V3Z" fill="currentColor"/><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>
    </div>
  </div>
</header>
<main id="main" class="cs">
  <div class="wrap">
    <a class="back" href="./#work"><span aria-hidden="true">←</span> All projects</a>
    <h1 class="cs-title vt-{slug}">{title}{ar_html}</h1>
    <p class="cs-impact">{impact}</p>
    <dl class="cs-facts">{factsh}</dl>
    <div class="cs-hero-shot">{shot(*hero, lazy=False).replace('class="shot', 'class="shot vs-' + slug + '', 1)}</div>
    <div class="cs-body">
      <aside class="toc" aria-label="On this page"><p>On this page</p>{toc}</aside>
      <div>{body}
        <section class="cs-section" aria-label="More projects"><h2>More projects</h2><div class="next">{nav}</div></section>
      </div>
    </div>
  </div>
  <section class="contact" aria-labelledby="contact-h">
    <div class="wrap contact-grid">
      <div>
        <h2 id="contact-h">Hiring a .NET or full-stack developer?</h2>
        <p>I'm based in Cairo and ready to relocate to Saudi Arabia or elsewhere in the Gulf. Notice period: 30 days.</p>
        <a class="big-mail" href="mailto:Kareemmoursy75432@gmail.com">Kareemmoursy75432@gmail.com</a>
      </div>
      <ul class="contact-list">
        <li><span>WhatsApp</span><a href="https://wa.me/201063582529" target="_blank" rel="noopener">+20 106 358 2529</a></li>
        <li><span>LinkedIn</span><a href="https://www.linkedin.com/in/kareem-mohamed-swe/" target="_blank" rel="noopener">kareem-mohamed-swe</a></li>
        <li><span>CV</span><a href="assets/Kareem_Mohamed_CV.pdf" download>Download PDF (3 pages)</a></li>
      </ul>
    </div>
  </section>
</main>
<footer class="foot"><div class="wrap foot-inner"><span class="colophon">© 2026 Kareem Mohamed</span><a href="#top">Back to top</a></div></footer>
<dialog class="viewer" id="viewer" aria-label="Screenshot viewer"><form method="dialog"><button class="close">Close</button></form><div id="viewer-body"></div><p id="viewer-cap"></p></dialog>
<script src="script.js"></script>
</body>
</html>
'''

def decision(title, ctx, choice, cost):
    return f'<div class="decision"><h3>{title}</h3><dl><dt>Situation</dt><dd>{ctx}</dd><dt>Decision</dt><dd>{choice}</dd><dt>Trade-off</dt><dd>{cost}</dd></dl></div>'

def box(x, y, w, h, cls, lines):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" class="{cls}"/>'
    ty = y + 26
    for i, (txt, kind) in enumerate(lines):
        out += f'<text x="{x+14}" y="{ty}" class="{kind}">{txt}</text>'
        ty += 22 if kind == 'd-t' else 19
    return out

def arrow(x1, y1, x2, y2, label=None, lx=None, ly=None, both=False):
    m = ' marker-start="url(#ah)"' if both else ''
    s = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="d-line" marker-end="url(#ah)"{m}/>'
    if label:
        s += f'<text x="{lx}" y="{ly}" class="d-l">{label}</text>'
    return s

def svg(vb, inner, title, desc):
    return f'<figure class="diagram reveal"><svg viewBox="{vb}" role="img" aria-labelledby="dt dd"><title id="dt">{title}</title><desc id="dd">{desc}</desc>{ARROW}{inner}</svg><figcaption>{title}</figcaption></figure>'

# ---------------- Masna3 ----------------
m_svg = svg('0 0 900 470',
    box(20, 40, 220, 92, 'd-ext', [('Factory staff', 'd-t'), ('manager · supervisor', 'd-s'), ('Arabic UI, phone + desktop', 'd-s')]) +
    box(290, 20, 330, 300, 'd-sys', [('Masna3 web app', 'd-t'), ('ASP.NET Core · .NET 10 · Render', 'd-s')]) +
    box(310, 90, 290, 46, 'd-box', [('Web: Razor Pages, two role layouts', 'd-s')]) +
    box(310, 146, 290, 46, 'd-box', [('Application: use-case handlers', 'd-s')]) +
    box(310, 202, 290, 46, 'd-box', [('Domain: rules, zero dependencies', 'd-s')]) +
    box(310, 258, 290, 46, 'd-box', [('Infrastructure: EF Core, migrations', 'd-s')]) +
    box(670, 20, 210, 92, 'd-ext', [('Licensed POS', 'd-t'), ('sales · final stock', 'd-s'), ('invoicing (untouched)', 'd-s')]) +
    box(670, 190, 210, 130, 'd-db', [('PostgreSQL (Neon)', 'd-t'), ('masna3_app:', 'd-s'), ('SELECT + INSERT only', 'd-s'), ('on movements', 'd-s'), ('masna3_migrator: schema', 'd-s')]) +
    box(290, 370, 330, 80, 'd-box', [('GitHub Actions', 'd-t'), ('265 tests on real PostgreSQL;', 'd-s'), ('deploy only when all pass', 'd-s')]) +
    arrow(240, 86, 288, 86, 'HTTPS', 244, 76) +
    arrow(600, 281, 668, 255) +
    arrow(620, 66, 668, 66, 'Excel', 626, 56, both=True) +
    arrow(455, 368, 455, 322, 'deploys', 463, 352),
    'Masna3 containers: the app connects to PostgreSQL only as a role that cannot update or delete stock movements.',
    'Factory staff use the Masna3 web app over HTTPS. The app has four layers: Web, Application, Domain and Infrastructure. Infrastructure connects to PostgreSQL on Neon as masna3_app, which may only select and insert movements. A separate migrator role owns the schema. The factory licensed POS keeps sales and invoicing and exchanges data with Masna3 only through Excel files. GitHub Actions runs 265 tests and deploys only when all pass.')

masna3 = page('masna3', 'Masna3', 'مصنع',
  'Case study: production and accounts system for a garment factory in Egypt. .NET 10, PostgreSQL, 265 tests, CI-gated deploys.',
  "A garment factory ran production and contractor accounts on Excel. I replaced it with one system that tracks every piece from fabric to finished garment and closes the books each month, built alone from requirements to staff training.",
  [('Role', 'Sole engineer: requirements, design, build, deployment, training'), ('Client', 'Garment factory in Egypt, through 3A Technology Solution'), ('Timeline', 'Sep 2026 – present · 760 commits'),
   ('Status', 'In production since 2026; month-end close live since Oct 2026'), ('Stack', '.NET 10, Razor Pages, EF Core, PostgreSQL, Tailwind CSS, Docker, GitHub Actions'),
   ('Code', 'Private client code · <a href="https://github.com/Kimoo193/masna3-case-study" target="_blank" rel="noopener">public write-up on GitHub</a>')],
  ('masna3-materials', 1440, 969, 'Masna3 materials list in Arabic with codes, units and unit prices', 'Masna3: materials with unit prices (demo account)', 'Materials'),
  [
   ('problem', 'The problem', '<div class="prose"><p>The factory sends fabric and cut pieces to its own floor and to outside contractors, gets finished garments back, pays contractors weekly advances and settles with them every month. All of it was tracked by hand in Excel sheets.</p><p>The factory also runs a licensed point-of-sale system for sales, final stock and invoicing. That system could not be changed, so anything new had to work beside it.</p></div>'),
   ('built', 'What I built', '<div class="prose"><ul class="did"><li><b>Production:</b> work orders and production stages, issue and receipt of fabric and cut pieces, a live view of what each contractor is holding, and discrepancies flagged when quantities don\'t match.</li><li><b>People:</b> workers and contractors with piece rates, attendance, payroll, bonuses and advances, and a monthly settlement per contractor.</li><li><b>Materials and products:</b> materials with unit prices, product sheets with bill of materials, costing and photos.</li><li><b>Accounting:</b> double-entry journals generated from operations, trial balance, balance sheet, cash flow and a month-end close that runs in order and locks each month\'s figures.</li><li><b>Integration:</b> Excel import and export with the POS, which is never modified.</li></ul></div>'),
   ('architecture', 'Architecture', '<div class="prose"><p>One ASP.NET Core application in four layers. The Domain project holds the business rules and is not allowed to reference anything: the build fails if it does. Each use case has its own handler in the Application layer, and EF Core mapping stays in Infrastructure so the domain has no database attributes.</p></div>' + m_svg),
   ('decisions', 'Key decisions', decision('Make the stock ledger append-only in the database, not just in code', 'Every stock and money figure is derived from movements. If a movement can be edited quietly, every balance after it becomes untrustworthy, and the owner and accountant need to trust these numbers.', 'Two PostgreSQL roles. <code>masna3_migrator</code> owns the schema; the app connects only as <code>masna3_app</code>, which has <code>SELECT</code> and <code>INSERT</code> on movements and nothing else. A test runs the real role script to prove updates and deletes are refused.', 'Corrections are recorded as new reversing movements instead of edits. Setting up a new database takes care: on Neon, a role created through the API inherits write-all permissions, so the app role is created with plain SQL. That is documented in the runbook.') +
      decision('Integrate with the POS through Excel only', 'The POS is licensed software the factory depends on for sales and invoicing. Touching its database could break it or void support.', 'Masna3 never writes to the POS. Data moves through Excel import and export, with a preview before anything is saved.', 'One manual step for the accountant, in exchange for zero risk to the system that takes the money.') +
      decision('Let the build enforce the rules reviewers would miss', 'I\'m the only engineer, so there is no second reviewer to catch an architecture slip or a broken right-to-left layout.', 'Build guards: the Domain project fails the build if it gains any reference, a CSS lint rule fails the build on <code>margin-left</code> and other physical-direction properties, and warnings are errors in production code.', 'Slightly slower iteration when a guard fires, but mistakes are caught on my machine instead of in front of the client.')),
   ('quality', 'Quality and operations', '<div class="prose"><ul class="did"><li><b>265 automated tests:</b> 87 domain, 26 application and 152 integration tests that run against real PostgreSQL containers (Testcontainers).</li><li><b>CI/CD:</b> GitHub Actions runs everything on each commit; a deploy happens only when all tests pass.</li><li><b>Production:</b> one Docker container on Render (Frankfurt) with PostgreSQL on Neon, secrets only in the host\'s environment, <code>/health</code> and <code>/health/ready</code> endpoints, and an uptime check every ten minutes.</li><li><b>Runbook:</b> releases, rollback, backups and a rehearsed restore are written down. A September 2026 expert review is recorded with what was found and fixed.</li></ul></div>'),
   ('screens', 'Screens', '<div class="gallery"><figure>' + shot('masna3-trial-balance', 1280, 800, 'Masna3 trial balance in Arabic with opening balances and debit and credit movements', 'Masna3: trial balance (test account)', 'Trial balance') + '<figcaption>Trial balance generated from operations (test account).</figcaption></figure><figure>' + shot('masna3-dashboard', 1366, 900, 'Masna3 dashboard in Arabic with production, contractor and monthly result cards', 'Masna3: dashboard on a fresh account', 'Dashboard') + '<figcaption>Dashboard on a fresh account, before any movements are recorded.</figcaption></figure></div>'),
  ],
  ('Next project', 'subcover', 'SubCover'), ('After that', 'clinicqueue', 'ClinicQueue'))

# ---------------- SubCover ----------------
s_svg = svg('0 0 900 400',
    box(20, 30, 210, 92, 'd-ext', [('School staff', 'd-t'), ('coordinator · HR · admin', 'd-s'), ('English / Arabic', 'd-s')]) +
    box(20, 220, 210, 74, 'd-ext', [('Teachers', 'd-t'), ('WhatsApp link · email', 'd-s')]) +
    box(280, 20, 320, 230, 'd-sys', [('SubCover school app', 'd-t'), ('.NET 10 · Blazor Server · MudBlazor', 'd-s')]) +
    box(300, 90, 280, 64, 'd-box', [('Scheduling engine', 'd-t'), ('pure code, property-tested', 'd-s')]) +
    box(300, 168, 280, 64, 'd-box', [('Import · print · notify', 'd-t'), ('ClosedXML · QuestPDF · SMTP', 'd-s')]) +
    box(280, 300, 320, 70, 'd-db', [('SQLite', 'd-t'), ('one database file per school', 'd-s')]) +
    box(660, 20, 220, 150, 'd-sys', [('Vendor control plane', 'd-t'), ('ASP.NET Core · PostgreSQL', 'd-s'), ('schools · plans · licenses', 'd-s'), ('2FA · audit log', 'd-s')]) +
    arrow(230, 76, 278, 76) +
    arrow(278, 230, 232, 250, 'notify', 236, 232) +
    arrow(440, 252, 440, 298) +
    arrow(602, 120, 658, 120, None, None, None, both=True) +
    '<text x="612" y="200" class="d-l">signed licenses (ECDSA P-256)</text><text x="612" y="218" class="d-l">activation · heartbeat</text><text x="612" y="300" class="d-s">The control plane never</text><text x="612" y="318" class="d-s">reads a school\'s database.</text>',
    'SubCover containers: each school runs its own app and database; the vendor only exchanges signed licenses with it.',
    'School staff use the SubCover school app, built with Blazor Server on .NET 10. It contains a pure scheduling engine and import, print and notification features, and stores data in one SQLite file per school. Teachers receive WhatsApp links and emails. A separate vendor control plane on ASP.NET Core and PostgreSQL manages schools and licenses and exchanges ECDSA-signed licenses, activation and heartbeat with the school app, without reading any school database.')

subcover = page('subcover', 'SubCover', 'الاحتياط',
  'Case study: substitute-teacher scheduling for an international school, built as a bilingual product licensed per school. .NET 10, Blazor, signed licenses.',
  "Every morning a school has to cover absent teachers' lessons within its rules. I turned the school's Excel workbook into a bilingual product that does it in one click, explains every choice, and can be licensed to other schools.",
  [('Role', 'Sole engineer: product, design, build, release'), ('Client', 'International school, through 3A Technology Solution'), ('Timeline', 'Nov 2026 – present'),
   ('Status', 'Phase 1 (web app) built for the first school'), ('Stack', '.NET 10, Blazor Server, MudBlazor, EF Core, SQLite, PostgreSQL, QuestPDF, ClosedXML'), ('Code', 'Private client code · walkthrough on request')],
  ('subcover-today', 1400, 900, 'SubCover today screen in Arabic: absent teachers and substitutes assigned per period', 'SubCover: today\'s board (demo school)', 'Today'),
  [
   ('problem', 'The problem', '<div class="prose"><p>The school\'s coordinator covered absences by hand from a large Excel workbook, checking for every period who is free, who has already covered enough lessons this week, and who teaches that class. The same checks had to be repeated every morning.</p></div>'),
   ('built', 'What I built', '<div class="prose"><ul class="did"><li><b>Day board:</b> add absences (full day, some periods or early dismissal), press Distribute, review, then lock or change any cover. Every blocked choice shows the rule that blocks it.</li><li><b>Early dismissal:</b> proposes one-day lesson swaps with a teacher of the same class first, then covers whatever is left.</li><li><b>Uncovered periods:</b> suggests teachers who would become eligible if one supervision duty were released, and the closest candidates with the rules they fail.</li><li><b>Output:</b> substitution form PDF in English and Arabic, HR report in PDF and Excel, teacher notifications by WhatsApp link and email.</li><li><b>Setup:</b> imports the school\'s Excel workbook (teachers, classes, subjects, timetable) with a preview before saving.</li></ul></div>'),
   ('architecture', 'Architecture', '<div class="prose"><p>Each school runs its own copy of the app with its own SQLite file, so there is nothing to install beyond .NET or Docker and no way for one school to see another\'s data. The vendor side is a separate application.</p></div>' + s_svg),
   ('decisions', 'Key decisions', decision('Keep the scheduling engine as pure code', 'The rules are the product. They have to be right, easy to change, and explainable to a teacher who asks "why me?".', 'The engine takes the day\'s data in and returns assignments plus the reason for every rejected candidate. It does no I/O, so it is tested directly, including property-based tests (FsCheck) that check the rules hold for generated timetables.', 'More code to map data in and out of the engine, but its behaviour can be proven without a database or UI.') +
      decision('One database file per school', 'Schools want their data on their own premises or account, and the product has to be simple to install.', 'SQLite, one file per school, behind EF Core.', 'No cross-school queries inside the app. Business data the vendor needs (plans, subscriptions) lives in the control plane instead.') +
      decision('Signed licenses instead of a phone-home database', 'The vendor needs to sell and revoke licenses, but must never be able to read a school\'s records.', 'The control plane signs license tokens and commands with ECDSA P-256; the school app verifies them against published public keys. The private key is never in the repository or a database.', 'Key generation and rotation need a documented procedure, which is in the security baseline.')),
   ('quality', 'Quality and operations', '<div class="prose"><ul class="did"><li>Unit, component (bUnit) and property-based (FsCheck) tests, run in CI.</li><li>Pushing a version tag builds, tests and publishes Docker images and a GitHub release.</li><li>A vulnerable-package check runs in CI.</li><li>User guide in English and Arabic, and a demo script for sales calls.</li></ul></div>'),
   ('next', "What's next", '<div class="prose"><p>Phase 2 puts the same interface in a Windows desktop app for schools that don\'t want a server.</p></div>'),
  ],
  ('Previous project', 'masna3', 'Masna3'), ('Next project', 'clinicqueue', 'ClinicQueue'))

# ---------------- ClinicQueue ----------------
c_svg = svg('0 0 900 330',
    box(20, 30, 220, 112, 'd-ext', [('React 19 app', 'd-t'), ('patient · reception', 'd-s'), ('doctor · owner · admin', 'd-s'), ('English / Arabic', 'd-s')]) +
    box(290, 56, 110, 60, 'd-box', [('Nginx', 'd-t')]) +
    box(450, 20, 250, 140, 'd-sys', [('ClinicQueue API', 'd-t'), ('ASP.NET Core 10', 'd-s'), ('modular monolith', 'd-s'), ('Minimal APIs + SignalR hub', 'd-s')]) +
    box(450, 210, 250, 80, 'd-box', [('Hangfire worker', 'd-t'), ('same image, jobs only', 'd-s')]) +
    '<rect x="728" y="8" width="164" height="290" rx="10" class="d-ext"/><text x="742" y="290" class="d-l">shared data</text>' +
    box(740, 20, 140, 120, 'd-db', [('PostgreSQL 16', 'd-t'), ('row-level', 'd-s'), ('security per', 'd-s'), ('clinic', 'd-s')]) +
    box(740, 160, 140, 96, 'd-db', [('Redis 7', 'd-t'), ('SignalR', 'd-s'), ('backplane', 'd-s')]) +
    arrow(240, 86, 288, 86) + '<text x="20" y="170" class="d-l">HTTPS · cookie auth + CSRF token</text><text x="20" y="188" class="d-l">live queue over WebSocket</text>' +
    arrow(400, 86, 448, 86) +
    arrow(700, 90, 726, 90) +
    arrow(700, 250, 726, 250),
    'ClinicQueue containers: one API and one background worker share PostgreSQL, which enforces clinic isolation, and Redis.',
    'The React app talks to the API through Nginx over HTTPS using cookie authentication with a CSRF token, and receives live queue updates over WebSocket. The ASP.NET Core 10 API is a modular monolith with Minimal APIs and a SignalR hub. A Hangfire worker runs from the same image. Both use PostgreSQL 16, which enforces row-level security per clinic, and Redis 7 as the SignalR backplane.')

clinic = page('clinicqueue', 'ClinicQueue', 'طابور العيادة',
  'Case study: multi-tenant SaaS for clinic queues. ASP.NET Core 10, PostgreSQL row-level security, SignalR, Redis, React 19.',
  "Patients wait hours in crowded clinics because nobody knows when their turn will come. ClinicQueue lets them book and watch how many people are ahead of them from home, and gives each clinic a live, isolated queue it fully controls.",
  [('Role', 'Designed and built the backend and React app'), ('Type', 'SaaS product, multi-tenant'), ('Timeline', '2026'),
   ('Status', 'Working product with demo accounts'), ('Stack', 'ASP.NET Core 10, PostgreSQL 16, Redis 7, SignalR, Hangfire, React 19, TypeScript, Docker, Nginx'),
   ('Code', '<a href="https://github.com/Kimoo193/ClinicQueue" target="_blank" rel="noopener">github.com/Kimoo193/ClinicQueue</a>')],
  ('clinic-en', 575, 1000, 'Patient screen in English: temporary number 42, 7 patients ahead, wait at home', 'ClinicQueue: patient screen', None, True),
  [
   ('problem', 'The problem', '<div class="prose"><p>In many clinics patients arrive early and wait in a full room, because the only way to keep your place is to be there. Reception juggles walk-ins, bookings and urgent cases on paper, and when the doctor is delayed nobody is told.</p></div>'),
   ('built', 'What I built', '<div class="prose"><ul class="did"><li><b>Patients</b> book and see how many people are ahead of them, with clear states: wait at home, head to the clinic now, it\'s your turn, the clinic is paused.</li><li><b>Reception</b> confirms arrivals and numbers them, inserts urgent cases between regular ones, books for walk-ins and closes the day.</li><li><b>Doctors</b> pause the queue and record visits. <b>Owners</b> manage their clinics; <b>platform admins</b> manage clinics and subscriptions.</li></ul></div>'),
   ('architecture', 'Architecture', '<div class="prose"><p>A modular monolith in ASP.NET Core 10: domain, application and infrastructure projects behind Minimal APIs, with a SignalR hub for the live queue. Background work runs in a separate Hangfire worker built from the same image.</p></div>' + c_svg),
   ('decisions', 'Key decisions', decision('Show people ahead, not an estimated wait time', 'Consultation times vary a lot. An estimated time that turns out wrong makes patients leave home too early or too late, and they stop trusting the app.', 'The patient sees a count of people ahead and a plain instruction: wait at home, or head to the clinic now.', 'Less precise-looking than a countdown, but it is always true.') +
      decision('Enforce clinic isolation in the database', 'Many clinics share one database. A single missing filter in one query would show one clinic\'s patients to another.', 'PostgreSQL row-level security policies scope every row to its clinic, on top of the application\'s own checks. I audited the policies, closed four critical gaps, and added a dedicated set of isolation integration tests.', 'Migrations and queries need care with the tenant context, and tests have to run on real PostgreSQL to mean anything.') +
      decision('Cookies and a CSRF token instead of tokens in the browser', 'Medical booking data deserves more than a token in local storage that any injected script could read.', 'Access and refresh tokens live in HttpOnly cookies; every state-changing request must send a header that matches a separate CSRF cookie.', 'Slightly more work in the React client and for cross-origin setups.') +
      decision('Modular monolith, not microservices', 'One developer, one product, and features that share most of their data.', 'One deployable API with clear module boundaries, plus one worker process for jobs.', 'Scaling is all-or-nothing for the API, which is fine at this size, and modules can be split out later if needed.')),
   ('quality', 'Quality and operations', '<div class="prose"><ul class="did"><li>140+ unit and integration tests; integration tests run on real PostgreSQL with Testcontainers.</li><li>k6 load tests, a security pass, and a backup and restore drill.</li><li>CI on every change. Docker Compose with Nginx for deployment, with backup and monitoring helpers.</li><li>Written spec, plan and API contracts (GitHub Spec Kit) before the code.</li></ul></div>'),
   ('screens', 'Screens', '<div class="gallery"><figure>' + shot('clinic-ar', 575, 1000, 'Patient screen in Arabic, right to left', 'ClinicQueue: the patient screen in Arabic', None, True) + '<figcaption>The same patient screen in Arabic, right to left.</figcaption></figure></div>'),
  ],
  ('Previous project', 'subcover', 'SubCover'), ('Back to', './#work', 'All projects'))

for slug, html in (('masna3', masna3), ('subcover', subcover), ('clinicqueue', clinic)):
    open(OUT + slug + '.html', 'w', encoding='utf-8').write(html)
    print(slug, len(html))
