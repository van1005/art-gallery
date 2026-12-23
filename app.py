CSS = """
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500&family=Noto+Serif+TC:wght@400;600;700&family=Inter:wght@400;500;600&family=Noto+Sans+TC:wght@300;400;500;700&display=swap');

:root {
  /* 調整背景：將原本偏白的 #F9F8F6 改為溫潤的美術館亞麻米灰，與頂部過渡更柔和 */
  --bg: #EFECE6;
  --band: #E6E2DA;
  --card-bg: #E6E2DA;
  --ink: #1A1A1A;
  --ink-2: #3F3E3A;
  --mute: #6E6C66;
  --line: #D5D0C6;
  --accent: #8C3B2E;
  --pad: clamp(20px, 5.5vw, 84px);
  --nav-h: 68px;
  --serif: 'Playfair Display', 'Noto Serif TC', 'Songti TC', 'PMingLiU', serif;
  --sans: 'Inter', 'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif;
  color-scheme: light;
}

/* ---------- 1. 隱藏 Streamlit 的所有「工具感」 ---------- */
#MainMenu, footer, header[data-testid="stHeader"], [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"], [data-testid="stSidebar"],
[data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"],
[data-testid="stAppDeployButton"], .stDeployButton, [class*="viewerBadge"],
[data-testid="stHeaderActionElements"] {
  display: none !important;
}
header { background: transparent !important; height: 0 !important; }

/* 全站背景與字體強制統一 */
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
  background: var(--bg) !important;
  color: var(--ink) !important;
  font-family: var(--sans) !important;
  overflow-x: hidden;
}
.stApp p, .stApp li, .stApp span, .stApp div, .stApp a, .stApp button {
  font-family: var(--sans) !important;
}
.block-container, [data-testid="stMainBlockContainer"] {
  max-width: 1360px !important;
  padding: 0 var(--pad) 0 var(--pad) !important;
}
html { scroll-behavior: smooth; }
::selection { background: #1A1A1A; color: var(--bg); }
.anchor { scroll-margin-top: calc(var(--nav-h) + 12px); height: 0; }

/* ---------- 2. 置頂導覽列 ---------- */
.site-nav {
  position: fixed; top: 0; left: 0; right: 0; z-index: 1000; height: var(--nav-h);
  display: flex; align-items: center; justify-content: space-between;
  padding: 0 var(--pad); box-sizing: border-box;
  background: rgba(239,236,230,.92); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--line);
}
.site-nav .brand {
  font-family: var(--sans) !important; font-weight: 600; font-size: 1rem; letter-spacing: .28em;
  color: var(--ink) !important; text-decoration: none; text-transform: uppercase;
}
.site-nav .brand small { font-weight: 400; letter-spacing: .12em; color: var(--mute); margin-left: 12px; font-size: .88rem; }
.site-nav nav a {
  color: var(--ink) !important; text-decoration: none; margin-left: 34px; font-size: .95rem;
  letter-spacing: .14em; padding-bottom: 4px; border-bottom: 1px solid transparent; transition: border-color .25s;
}
.site-nav nav a:hover { border-bottom-color: var(--ink); }

/* ---------- 3. Hero ---------- */
.hero {
  width: 100vw; position: relative; left: 50%; margin-left: -50vw;
  background: var(--band); border-bottom: 1px solid var(--line);
  padding: calc(var(--nav-h) + clamp(48px, 8vw, 110px)) 0 clamp(56px, 8vw, 110px) 0; box-sizing: border-box;
}
.hero-in {
  max-width: 1360px; margin: 0 auto; padding: 0 var(--pad); box-sizing: border-box;
  display: grid; grid-template-columns: 1.05fr .95fr; gap: clamp(32px, 6vw, 88px); align-items: center;
}
.eyebrow { font-size: .85rem !important; letter-spacing: .24em; text-transform: uppercase; color: var(--mute); font-weight: 500; }
.hero h1 {
  font-family: var(--serif) !important; font-weight: 600 !important; color: var(--ink) !important;
  font-size: clamp(2.8rem, 6.4vw, 5.6rem) !important; line-height: 1.1 !important; letter-spacing: .02em;
  margin: 18px 0 14px 0 !important; padding: 0 !important;
}
.hero .sub { font-family: var(--serif) !important; font-size: clamp(1.15rem, 1.8vw, 1.5rem) !important; color: var(--ink-2); margin: 0 0 26px 0; letter-spacing: .04em; }
.hero .lede { max-width: 540px; color: var(--ink-2); line-height: 1.95; font-size: 1.12rem !important; margin: 0 0 38px 0; }
.ghost-btn {
  display: inline-block; padding: 14px 32px; border: 1px solid var(--ink); color: var(--ink) !important;
  text-decoration: none; font-size: .95rem !important; letter-spacing: .2em; transition: all .3s ease;
}
.ghost-btn:hover { background: var(--ink); color: var(--bg) !important; }
.hero-art .frame {
  background: #FAF9F6; padding: clamp(10px, 1.6vw, 20px); box-shadow: 0 30px 60px rgba(26,26,26,.14);
}
.hero-art img { display: block; width: 100%; height: auto; max-height: 520px; object-fit: contain; background: #EAE6DF; }
.hero-art .cap { margin-top: 16px; font-size: .95rem !important; color: var(--mute); }
.hero-art .cap b { color: var(--ink); font-weight: 600; margin-right: 10px; }

/* ---------- 4. 區塊標題 ---------- */
.sec { padding: clamp(56px, 8vw, 110px) 0 8px 0; }
.sec-title {
  font-family: var(--serif) !important; font-weight: 600; font-size: clamp(1.9rem, 3.4vw, 2.9rem) !important;
  line-height: 1.2; margin: 10px 0 12px 0; color: var(--ink);
}
.sec-sub { color: var(--ink-2); max-width: 680px; line-height: 1.9; font-size: 1.12rem !important; margin: 0; }

/* ---------- 5. 篩選按鈕（Ghost / 實心） ---------- */
.stButton > button {
  background: transparent; color: var(--ink); border: 1px solid var(--ink); border-radius: 0;
  font-family: var(--sans) !important; font-size: .95rem !important; letter-spacing: .12em; padding: .6rem 1.1rem; min-height: 0;
  transition: all .25s ease; box-shadow: none;
}
.stButton > button p { color: inherit !important; font-family: var(--sans) !important; font-size: .95rem !important; letter-spacing: .12em; }
.stButton > button:hover { background: var(--ink); color: var(--bg); border-color: var(--ink); }
.stButton > button:focus:not(:active) { border-color: var(--ink); color: var(--ink); }
.stButton > button[kind="primary"], .stButton > button[data-testid="stBaseButton-primary"] {
  background: var(--ink); color: var(--bg); border-color: var(--ink);
}
.stButton > button[kind="primary"]:hover, .stButton > button[data-testid="stBaseButton-primary"]:hover { background: #3a3a38; }

/* ---------- 6. 作品展示：CSS Grid ---------- */
.grid-head { display: flex; align-items: baseline; justify-content: space-between; border-top: 1px solid var(--ink); padding-top: 14px; margin: 44px 0 36px 0; }
.grid-head span { font-size: .88rem !important; letter-spacing: .2em; color: var(--mute); text-transform: uppercase; }
.gallery-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 64px 40px; }
.work-media {
  position: relative; overflow: hidden; aspect-ratio: 4 / 5; background: var(--card-bg);
  display: flex; align-items: center; justify-content: center; transition: box-shadow .4s ease;
}
.work-media img {
  width: 100%; height: 100%; object-fit: contain; padding: 7%; box-sizing: border-box; display: block;
  transition: transform .4s ease;
}
.work-card:hover .work-media { box-shadow: 0 24px 48px rgba(26,26,26,.16); }
.work-card:hover .work-media img { transform: scale(1.03); }
.work-over {
  position: absolute; left: 0; right: 0; bottom: 0; padding: 40px 20px 18px 20px; color: #fff;
  font-size: .95rem !important; line-height: 1.75; background: linear-gradient(transparent, rgba(26,26,26,.85));
  opacity: 0; transform: translateY(10px); transition: all .4s ease;
}
.work-card:hover .work-over { opacity: 1; transform: none; }
.work-label { padding-top: 16px; }
.work-label .t { font-weight: 700; font-size: 1.12rem !important; color: var(--ink); line-height: 1.5; }
.work-label .m { font-size: .94rem !important; color: var(--mute); margin-top: 4px; letter-spacing: .04em; }
@media (hover: none) { .work-over { display: none; } }

/* ---------- 7. 藝術家介紹 ---------- */
.artist-head h2 {
  font-family: var(--serif) !important; font-weight: 600 !important; font-size: clamp(1.8rem, 3vw, 2.5rem) !important;
  line-height: 1.3 !important; color: var(--ink) !important; margin: 12px 0 16px 0 !important; padding: 0 !important;
}
.artist-head .quote {
  font-family: var(--serif) !important; font-style: italic; font-size: 1.12rem !important; color: var(--ink-2); line-height: 1.9;
  border-left: 2px solid var(--accent); padding-left: 16px; margin: 18px 0;
}
.artist-head .identity { font-size: 1rem !important; color: var(--mute); margin-bottom: 18px; letter-spacing: .04em; line-height: 1.7; }
.text-link { color: var(--ink) !important; font-size: .95rem !important; letter-spacing: .1em; text-decoration: none; border-bottom: 1px solid var(--ink); padding-bottom: 2px; }
.mini-title { font-size: .84rem !important; letter-spacing: .24em; text-transform: uppercase; color: var(--mute); margin: 30px 0 6px 0; }

.stMarkdown, [data-testid="stMarkdownContainer"] { color: var(--ink); }
.stMarkdown p, .stMarkdown li {
  font-family: var(--sans) !important; color: var(--ink-2) !important;
  line-height: 1.95 !important; font-size: 1.12rem !important;
}
.stMarkdown strong { color: var(--ink); font-weight: 600; }
.stMarkdown h3, .stMarkdown h4 {
  font-family: var(--serif) !important; color: var(--ink) !important; font-weight: 600 !important;
  font-size: 1.38rem !important; margin: 1.6rem 0 .6rem 0 !important; padding: 0 !important; letter-spacing: .03em;
}
.stMarkdown a { color: var(--ink); }

/* ---------- 8. 虛擬漫遊 ---------- */
iframe { border: 0; border-radius: 14px; }
iframe[srcdoc] { width: 100% !important; }

/* ---------- 9. About 與 Footer ---------- */
.about { display: grid; grid-template-columns: 1fr 1.4fr; gap: clamp(24px, 6vw, 96px); border-top: 1px solid var(--ink); padding-top: 28px; }
.about p { color: var(--ink-2); line-height: 1.95; font-size: 1.12rem !important; margin: 0 0 14px 0; }
.site-footer {
  width: 100vw; position: relative; left: 50%; margin-left: -50vw; margin-top: clamp(64px, 9vw, 120px);
  background: #1A1A1A; color: #CFCDC6; padding: 56px 0 40px 0; box-sizing: border-box;
}
.site-footer .in { max-width: 1360px; margin: 0 auto; padding: 0 var(--pad); box-sizing: border-box; display: flex; justify-content: space-between; gap: 32px; flex-wrap: wrap; }
.site-footer .b { font-weight: 600; letter-spacing: .28em; color: #F9F8F6; font-size: .98rem !important; text-transform: uppercase; }
.site-footer p { margin: 10px 0 0 0; font-size: .92rem !important; line-height: 1.9; color: #A9A79F; max-width: 460px; }
.site-footer a { color: #F9F8F6 !important; text-decoration: none; margin-right: 26px; font-size: .92rem !important; letter-spacing: .14em; }

/* ---------- 10. 平板與手機 ---------- */
@media (max-width: 1000px) {
  .gallery-grid { grid-template-columns: repeat(2, 1fr); gap: 52px 28px; }
  .hero-in, .about { grid-template-columns: 1fr; }
}
@media (max-width: 640px) {
  .gallery-grid { grid-template-columns: 1fr; gap: 48px; }
  .site-nav nav a { margin-left: 18px; font-size: .85rem !important; letter-spacing: .08em; }
  .site-nav nav a.hide-sm { display: none; }
  .site-nav .brand small { display: none; }
  .stButton > button { min-height: 44px; }
  .st-key-filters [data-testid="stHorizontalBlock"] { flex-wrap: wrap !important; gap: .5rem !important; }
  .st-key-filters [data-testid="stHorizontalBlock"] > [data-testid="stColumn"],
  .st-key-filters [data-testid="stHorizontalBlock"] > [data-testid="column"] {
    min-width: calc(33% - .5rem) !important; flex: 1 1 calc(33% - .5rem) !important; width: auto !important;
  }
}
"""
