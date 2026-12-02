import streamlit as st
import streamlit.components.v1 as components
import json
import base64
import urllib.request
import urllib.parse
from pathlib import Path

# 1. 頁面全域設定（必須是第一個 Streamlit 指令）
st.set_page_config(
    page_title="跨時代全球藝術家作品與生命歷程互動圖譜",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# 網站外觀（樣式、導覽列、主視覺、頁尾）
# ============================================================
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@500;600;700;900&family=Noto+Sans+TC:wght@400;500;700&family=LXGW+WenKai+TC:wght@300;400;700&display=swap');

:root {
  --bg: #1B2630;
  --bg-2: #25333E;
  --panel: #2F3E4A;
  --blue: #547791;
  --sky: #B9D9F6;
  --cream: #E2E1B5;
  --gold: #B7B082;
  --rust: #AA5D4C;
}

/* ---------- 1. 拿掉 Streamlit 的「App 感」 ---------- */
#MainMenu, footer, header[data-testid="stHeader"],
[data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stStatusWidget"], [data-testid="stSidebar"],
[data-testid="collapsedControl"], [data-testid="stSidebarCollapsedControl"] {
  display: none !important;
}

.stApp {
  background:
    radial-gradient(1200px 500px at 50% -10%, rgba(84,119,145,.35), transparent 70%),
    linear-gradient(180deg, var(--bg) 0%, #141C23 100%);
  font-family: 'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif;
  color: var(--cream);
  overflow-x: hidden;
}
.block-container {
  max-width: 1240px !important;
  padding: 0 28px 40px 28px !important;
}
html { scroll-behavior: smooth; }

/* ---------- 2. 固定導覽列 ---------- */
.site-nav {
  position: sticky; top: 0; z-index: 999;
  display: flex; align-items: center; justify-content: space-between;
  margin: 0 -28px 0 -28px; padding: 14px 32px;
  background: rgba(20,28,35,.82);
  backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid rgba(185,217,246,.18);
}
.site-nav .brand {
  font-family: 'Noto Serif TC', serif; font-weight: 900; font-size: 1.15rem;
  letter-spacing: 2px; color: var(--sky);
}
.site-nav .brand span { color: var(--rust); }
.site-nav .links a {
  color: var(--cream); text-decoration: none; margin-left: 26px;
  font-size: .95rem; letter-spacing: 1px; padding-bottom: 3px;
  border-bottom: 2px solid transparent; transition: all .2s;
}
.site-nav .links a:hover { color: var(--sky); border-bottom-color: var(--rust); }

/* ---------- 3. Hero 主視覺 ---------- */
.hero {
  margin: 0 -28px 34px -28px; padding: 84px 32px 70px 32px; text-align: center;
  background:
    linear-gradient(180deg, rgba(27,38,48,.35), var(--bg) 100%),
    radial-gradient(700px 300px at 20% 30%, rgba(170,93,76,.32), transparent 70%),
    radial-gradient(700px 320px at 80% 20%, rgba(84,119,145,.45), transparent 70%);
}
.hero.compact { padding: 38px 32px 30px 32px; margin-bottom: 22px; }
.hero .eyebrow {
  display: inline-block; font-size: .8rem; letter-spacing: 4px; color: var(--gold);
  border: 1px solid rgba(183,176,130,.5); padding: 5px 16px; border-radius: 30px;
  margin-bottom: 22px;
}
.hero h1 {
  font-family: 'Noto Serif TC', serif; font-weight: 900; letter-spacing: 3px;
  font-size: clamp(2rem, 4.6vw, 3.5rem); line-height: 1.25; margin: 0 0 16px 0;
  background: linear-gradient(135deg, #FFFFFF 0%, var(--sky) 45%, var(--blue) 100%);
  -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent;
}
.hero.compact h1 { font-size: clamp(1.5rem, 3vw, 2.2rem); }
.hero p { color: var(--gold); font-size: 1.1rem; letter-spacing: 1.5px; margin: 0; }
.hero .stats { display: flex; justify-content: center; gap: 46px; margin-top: 34px; }
.hero .stats div b { display: block; font-size: 1.8rem; color: var(--sky); font-family: 'Noto Serif TC', serif; }
.hero .stats div span { font-size: .85rem; color: var(--cream); opacity: .8; letter-spacing: 2px; }

/* ---------- 4. 區塊標題 ---------- */
.section-title {
  font-family: 'Noto Serif TC', serif; font-size: 1.5rem; font-weight: 700;
  color: var(--sky); letter-spacing: 2px; margin: 8px 0 4px 0;
  padding-left: 14px; border-left: 4px solid var(--rust);
}
.section-sub { color: var(--gold); font-size: .95rem; margin: 0 0 14px 18px; }

/* ---------- 5. 搜尋框、下拉選單、按鈕 → 網站風格 ---------- */
.stTextInput input {
  background: rgba(255,255,255,.06) !important; color: var(--cream) !important;
  border: 1px solid rgba(185,217,246,.35) !important; border-radius: 30px !important;
  padding: 12px 20px !important; font-size: 1rem !important;
}
.stTextInput input:focus { border-color: var(--sky) !important; box-shadow: 0 0 0 3px rgba(185,217,246,.18) !important; }
.stTextInput label p, .stSelectbox label p { color: var(--cream) !important; font-size: .95rem !important; }

div[data-baseweb="select"] > div {
  background-color: rgba(255,255,255,.06) !important;
  border: 1px solid rgba(185,217,246,.35) !important;
  border-radius: 20px !important;
  color: var(--cream) !important;
}

.stButton > button {
  background: transparent; color: var(--cream);
  border: 1px solid rgba(185,217,246,.45); border-radius: 30px;
  padding: 8px 14px; font-weight: 500; letter-spacing: 1px; transition: all .25s;
}
.stButton > button:hover {
  background: var(--rust); border-color: var(--rust); color: #fff;
  transform: translateY(-2px); box-shadow: 0 8px 20px rgba(170,93,76,.4);
}
.stButton > button:focus:not(:active) { border-color: var(--sky); color: var(--sky); }

/* ---------- 6. 卡片化 ---------- */
.artwork-card { text-align: center; margin-bottom: 14px; }
.artwork-card img {
  max-width: 100%; border-radius: 10px; border: 1px solid rgba(185,217,246,.3);
  box-shadow: 0 10px 30px rgba(0,0,0,.55); transition: transform .35s;
}
.artwork-card img:hover { transform: scale(1.025); }
.artwork-card .t { font-weight: 700; color: var(--cream); margin-top: 10px; }
.artwork-card .d { font-size: .95rem; color: var(--sky); margin-top: 4px; line-height: 1.7; }

/* ---------- 7. 分頁、提示框 ---------- */
.stTabs [data-baseweb="tab-list"] { gap: 6px; border-bottom: 1px solid rgba(185,217,246,.2); overflow-x: auto; }
.stTabs [data-baseweb="tab"] { color: var(--cream); border-radius: 10px 10px 0 0; padding: 8px 16px; }
.stTabs [aria-selected="true"] { color: var(--sky) !important; background: rgba(84,119,145,.25); }
.stTabs [data-baseweb="tab-highlight"] { background-color: var(--rust) !important; }
.stTabs [data-baseweb="tab-panel"] a { color: var(--sky) !important; }
div[data-testid="stAlert"] {
  background: rgba(84,119,145,.22); border: 1px solid rgba(185,217,246,.25); border-radius: 12px;
}
hr { border-color: rgba(185,217,246,.14) !important; }
iframe { border-radius: 14px; }
iframe[srcdoc] { width: 100% !important; border: 0; }

/* ---------- 8. 頁尾 ---------- */
.site-footer {
  margin: 50px -28px -40px -28px; padding: 34px 32px; text-align: center;
  background: #10171D; border-top: 1px solid rgba(185,217,246,.14);
  color: var(--gold); font-size: .88rem; letter-spacing: 1.5px; line-height: 2;
}
.site-footer b { color: var(--sky); font-family: 'Noto Serif TC', serif; }

/* ---------- 9. 字體（內文：霞鶩文楷；標題：思源宋體） ---------- */
.stMarkdown, .stMarkdown p, .stMarkdown li, [data-testid="stCaptionContainer"],
.stTextInput label p, .stTextInput input, .stButton button p,
div[data-testid="stAlert"] p, .stTabs [data-baseweb="tab"] p,
.stTabs [data-baseweb="tab-panel"] p, .stTabs [data-baseweb="tab-panel"] li {
  font-family: 'LXGW WenKai TC', 'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif !important;
  letter-spacing: .05em;
}
.stMarkdown p, .stMarkdown li { font-size: 1.1rem; line-height: 1.95; color: #E6E3C8; }
.stTabs [data-baseweb="tab-panel"] p, .stTabs [data-baseweb="tab-panel"] li {
  font-size: 1.15rem !important; line-height: 1.95 !important; color: #E6E3C8 !important;
}
div[data-testid="stAlert"] p { font-size: 1.05rem !important; line-height: 1.8 !important; color: var(--cream) !important; }
.stMarkdown strong, .stTabs [data-baseweb="tab-panel"] strong { font-weight: 700; color: #F3E7B8; }
[data-testid="stCaptionContainer"] p { font-size: .95rem !important; color: #B7B082 !important; }

h1, h2, h3, h4, [data-testid="stHeading"] h3 {
  font-family: 'Noto Serif TC', serif !important; font-weight: 600 !important;
  letter-spacing: .08em; color: var(--sky) !important;
}
[data-testid="stHeading"] h3 { font-size: 1.4rem !important; }
.stMarkdown h3, .stTabs [data-baseweb="tab-panel"] h3 { font-size: 1.3rem !important; margin: 1.2rem 0 .6rem !important; }
.stMarkdown h4 { font-size: 1.12rem !important; color: #B7B082 !important; }

/* ---------- 10. 手機 / 平板版 ---------- */
@media (max-width: 760px) {
  .block-container { padding: 0 14px 30px 14px !important; }
  .site-nav { padding: 12px 16px; margin: 0 -14px; }
  .site-nav .links { display: none; }
  .hero { padding: 54px 16px 44px 16px; margin: 0 -14px 24px -14px; }
  .hero.compact { padding: 28px 16px 22px 16px; margin-bottom: 18px; }
  .hero .stats { gap: 22px; margin-top: 26px; }
  .hero .stats div b { font-size: 1.5rem; }
  .hero p { font-size: .95rem; }
  .site-footer { margin: 40px -14px -30px -14px; padding: 26px 16px; font-size: .8rem; }
  .section-title { font-size: 1.25rem; }

  .stTextInput input { font-size: 16px !important; }
  .stButton > button { min-height: 46px; }

  [data-testid="stColumn"] [data-testid="stHorizontalBlock"],
  [data-testid="column"] [data-testid="stHorizontalBlock"] { flex-wrap: wrap !important; gap: .5rem !important; }
  [data-testid="stColumn"] [data-testid="stHorizontalBlock"] > [data-testid="stColumn"],
  [data-testid="column"] [data-testid="stHorizontalBlock"] > [data-testid="column"] {
    min-width: calc(33% - .5rem) !important; flex: 1 1 calc(33% - .5rem) !important; width: auto !important;
  }

  .stMarkdown p, .stMarkdown li { font-size: 1.02rem; }
  .stTabs [data-baseweb="tab-panel"] p, .stTabs [data-baseweb="tab-panel"] li { font-size: 1.05rem !important; }
  [data-testid="stHeading"] h3 { font-size: 1.2rem !important; }

  iframe[srcdoc] { height: auto !important; aspect-ratio: 3 / 4; }
}
"""


def inject_web_style():
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)


def render_navbar():
    st.markdown(
        '<div class="site-nav">'
        '<div class="brand">ART<span>·</span>MUSEUM 數位美術館</div>'
        '<div class="links"><a href="#search">探索名家</a><a href="#gallery">展廳漫遊</a><a href="#about">關於本館</a></div>'
        '</div>',
        unsafe_allow_html=True,
    )


def render_hero(in_gallery: bool, artist_count: int, artwork_count: int):
    if in_gallery:
        st.markdown(
            '<div class="hero compact">'
            '<h1>跨時代全球藝術家作品與生命歷程互動圖譜</h1>'
            '<p>痕跡與靈魂 ｜ 像素古典漫遊 × 多維生命脈絡</p>'
            '</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="hero">'
            '<div class="eyebrow">DIGITAL ART MUSEUM</div>'
            '<h1>跨時代全球藝術家作品<br>與生命歷程互動圖譜</h1>'
            '<p>痕跡與靈魂 ｜ 結合像素古典漫遊與多維生命脈絡之開放藝術平台</p>'
            f'<div class="stats"><div><b>{artist_count}</b><span>位館藏名家</span></div>'
            f'<div><b>{artwork_count}+</b><span>件典藏真跡</span></div>'
            '<div><b>∞</b><span>開放百科特展</span></div></div>'
            '</div>',
            unsafe_allow_html=True,
        )


def section_title(title: str, sub: str = "", anchor: str = ""):
    anchor_html = f'<a id="{anchor}"></a>' if anchor else ""
    sub_html = f'<div class="section-sub">{sub}</div>' if sub else ""
    st.markdown(f'{anchor_html}<div class="section-title">{title}</div>{sub_html}', unsafe_allow_html=True)


def render_footer():
    st.markdown(
        '<a id="about"></a><div class="site-footer">'
        '<b>ART·MUSEUM 數位美術館</b><br>'
        '電腦：方向鍵 / WASD 移動，走近掛畫按空白鍵 ｜ 手機、平板：點擊地面或使用畫面下方按鈕<br>'
        '資料來源：Wikipedia (zh-TW)、Art Institute of Chicago、Wikimedia Commons ｜ © 2026 跨時代藝術家互動圖譜'
        '</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# 2. 讀取外部 JSON + 內建 110 位台灣譯名藝術家 + 正體中文維基 API
# ============================================================
ROOT_DIR = Path(__file__).resolve().parent

# 內建 110 位跨時代藝術家索引（全數採用台灣慣用譯名與正體中文）
BUILTIN_100_ARTISTS = {
    # 文藝復興
    "拉斐爾": ("拉斐爾", "文藝復興", "👼"),
    "波提切利": ("桑德羅·波提切利", "文藝復興", "🐚"),
    "提香": ("提香", "文藝復興", "🎨"),
    "喬托": ("喬托·迪·邦多納", "文藝復興", "⛪"),
    "杜勒": ("阿爾布雷希特·杜勒", "文藝復興", "🐇"),
    "揚·范·艾克": ("揚·范·艾克", "文藝復興", "🪞"),
    "老布勒哲爾": ("老彼得·布勒哲爾", "文藝復興", "❄️"),
    "波希": ("耶羅尼米斯·波希", "文藝復興", "🦉"),
    "丁托列托": ("丁托列托", "文藝復興", "✨"),
    "委羅內塞": ("保羅·委羅內塞", "文藝復興", "🏛️"),
    "柯雷喬": ("柯雷喬", "文藝復興", "☁️"),
    "喬爾喬內": ("喬爾喬內", "文藝復興", "🌿"),
    "多納太羅": ("多納太羅", "文藝復興", "🗡️"),
    "馬薩喬": ("馬薩喬", "文藝復興", "🧱"),
    "安傑利科修士": ("安傑利科修士", "文藝復興", "🕊️"),
    "葛雷柯": ("艾爾·葛雷柯", "文藝復興", "🔥"),

    # 巴洛克與洛可可
    "林布蘭": ("林布蘭", "巴洛克與洛可可", "🕯️"),
    "維梅爾": ("揚·維梅爾", "巴洛克與洛可可", "💎"),
    "卡拉瓦喬": ("卡拉瓦喬", "巴洛克與洛可可", "🍎"),
    "魯本斯": ("彼得·保羅·魯本斯", "巴洛克與洛可可", "👑"),
    "委拉斯開茲": ("迪亞哥·委拉斯開茲", "巴洛克與洛可可", "🪞"),
    "貝尼尼": ("濟安·洛倫佐·貝尼尼", "巴洛克與洛可可", "⛲"),
    "普桑": ("尼古拉·普桑", "巴洛克與洛可可", "🏺"),
    "哈爾斯": ("法蘭斯·哈爾斯", "巴洛克與洛可可", "🍻"),
    "華鐸": ("尚-安東尼·華鐸", "巴洛克與洛可可", "🎭"),
    "布雪": ("法蘭索瓦·布雪", "巴洛克與洛可可", "🎀"),
    "福拉哥納爾": ("尚-歐諾黑·福拉哥納爾", "巴洛克與洛可可", "🌸"),
    "提埃坡羅": ("喬凡尼·巴蒂斯塔·提埃坡羅", "巴洛克與洛可可", "🌤️"),
    "真蒂萊斯基": ("阿爾泰米西婭·真蒂萊斯基", "巴洛克與洛可可", "⚔️"),

    # 新古典與浪漫主義
    "大衛": ("雅克-路易·大衛", "新古典與浪漫主義", "🏛️"),
    "安格爾": ("尚-奧古斯特-多米尼克·安格爾", "新古典與浪漫主義", "🎻"),
    "德拉克羅瓦": ("歐仁·德拉克羅瓦", "新古典與浪漫主義", "🚩"),
    "傑利柯": ("泰奧多爾·傑利柯", "新古典與浪漫主義", "⛵"),
    "哥雅": ("法蘭西斯科·哥雅", "新古典與浪漫主義", "🦇"),
    "透納": ("約瑟夫·瑪羅德·威廉·透納", "新古典與浪漫主義", "🚢"),
    "康斯特勃": ("約翰·康斯特勃", "新古典與浪漫主義", "🌾"),
    "弗里德里希": ("卡斯帕·大衛·弗里德里希", "新古典與浪漫主義", "⛰️"),
    "威廉·布萊克": ("威廉·布萊克", "新古典與浪漫主義", "👁️"),
    "卡諾瓦": ("安東尼奧·卡諾瓦", "新古典與浪漫主義", "🕊️"),

    # 寫實主義與巴比松畫派
    "庫爾貝": ("居斯塔夫·庫爾貝", "寫實主義", "🪨"),
    "米勒": ("尚-弗朗索瓦·米勒", "寫實主義", "🌾"),
    "杜米埃": ("奧諾雷·杜米埃", "寫實主義", "⚖️"),
    "柯洛": ("尚-巴蒂斯特-卡米耶·柯洛", "寫實主義", "🌳"),
    "列賓": ("伊利亞·葉菲莫維奇·列賓", "寫實主義", "🛶"),
    "薩金特": ("約翰·辛格·薩金特", "寫實主義", "👗"),
    "惠斯勒": ("詹姆斯·惠斯勒", "寫實主義", "🌉"),
    "霍默": ("溫斯洛·霍默", "寫實主義", "🌊"),

    # 印象派
    "雷諾瓦": ("皮埃爾-奧古斯特·雷諾瓦", "印象派", "💃"),
    "竇加": ("愛德加·竇加", "印象派", "🩰"),
    "馬內": ("愛德華·馬內", "印象派", "🌿"),
    "畢沙羅": ("卡米耶·畢沙羅", "印象派", "🏘️"),
    "希思黎": ("阿爾弗雷德·希思黎", "印象派", "🏞️"),
    "莫里索": ("貝爾特·莫里索", "印象派", "👒"),
    "卡薩特": ("瑪麗·卡薩特", "印象派", "👩‍👧"),
    "卡耶博特": ("居斯塔夫·卡耶博特", "印象派", "☔"),

    # 後印象派與象徵主義
    "塞尚": ("保羅·塞尚", "後印象派", "🍎"),
    "高更": ("保羅·高更", "後印象派", "🌴"),
    "秀拉": ("喬治·秀拉", "後印象派", "🏝️"),
    "希涅克": ("保羅·希涅克", "後印象派", "⛵"),
    "羅特列克": ("亨利·德·土魯斯-羅特列克", "後印象派", "🎪"),
    "盧梭": ("亨利·盧梭", "後印象派", "🦁"),
    "克林姆": ("古斯塔夫·克林姆", "後印象派", "✨"),
    "席勒": ("埃貢·席勒", "後印象派", "🍂"),
    "慕夏": ("阿爾豐斯·慕夏", "後印象派", "🌺"),
    "孟克": ("愛德華·孟克", "後印象派", "😱"),
    "魯東": ("奧迪隆·魯東", "後印象派", "👁️"),
    "莫羅": ("居斯塔夫·莫羅", "後印象派", "🦚"),

    # 野獸派、表現主義與立體派
    "馬諦斯": ("亨利·馬諦斯", "野獸派與表現主義", "🐠"),
    "德安": ("安德烈·德安", "野獸派與表現主義", "🌉"),
    "弗拉芒克": ("莫里斯·德·弗拉芒克", "野獸派與表現主義", "🌲"),
    "康丁斯基": ("瓦西里·康丁斯基", "野獸派與表現主義", "🎵"),
    "克利": ("保羅·克利", "野獸派與表現主義", "🐈"),
    "馬克": ("法蘭茲·馬克", "野獸派與表現主義", "🐎"),
    "凱爾希納": ("恩斯特·路德維希·凱爾希納", "野獸派與表現主義", "🏙️"),
    "布拉克": ("喬治·布拉克", "立體派與現代主義", "🎸"),
    "雷捷": ("費爾南·雷捷", "立體派與現代主義", "⚙️"),
    "胡安·格里斯": ("胡安·格里斯", "立體派與現代主義", "📰"),
    "杜象": ("馬塞爾·杜象", "立體派與現代主義", "🚲"),
    "莫迪利亞尼": ("阿梅代奧·莫迪利亞尼", "立體派與現代主義", "🦢"),
    "夏卡爾": ("馬克·夏卡爾", "立體派與現代主義", "🎻"),
    "羅丹": ("奧古斯特·羅丹", "立體派與現代主義", "🗿"),
    "布朗庫西": ("康斯坦丁·布朗庫西", "立體派與現代主義", "🦅"),

    # 超現實主義與抽象表現
    "達利": ("薩爾瓦多·達利", "超現實主義", "⏰"),
    "馬格利特": ("雷內·馬格利特", "超現實主義", "🍏"),
    "米羅": ("胡安·米羅", "超現實主義", "⭐"),
    "芙烈達·卡蘿": ("芙烈達·卡蘿", "超現實主義", "🌺"),
    "恩斯特": ("馬克斯·恩斯特", "超現實主義", "🦅"),
    "蒙德里安": ("皮特·蒙德里安", "抽象與現代主義", "🟥"),
    "馬列維奇": ("卡濟米爾·馬列維奇", "抽象與現代主義", "⬛"),
    "波洛克": ("傑克遜·波洛克", "抽象與現代主義", "🎨"),
    "羅斯科": ("馬克·羅斯科", "抽象與現代主義", "🟧"),
    "愛德華·霍普": ("愛德華·霍普", "現代寫實主義", "🌃"),
    "歐姬芙": ("喬治亞·歐姬芙", "抽象與現代主義", "🌼"),

    # 波普藝術與當代大師
    "安迪·沃荷": ("安迪·沃荷", "波普與當代藝術", "🥫"),
    "李奇登斯坦": ("羅伊·李奇登斯坦", "波普與當代藝術", "💥"),
    "凱斯·哈林": ("凱斯·哈林", "波普與當代藝術", "🕺"),
    "巴斯奇亞": ("尚-米榭·巴斯奇亞", "波普與當代藝術", "👑"),
    "大衛·霍克尼": ("大衛·霍克尼", "波普與當代藝術", "🏊"),
    "草間彌生": ("草間彌生", "波普與當代藝術", "🎃"),
    "奈良美智": ("奈良美智", "波普與當代藝術", "🐶"),
    "村上隆": ("村上隆", "波普與當代藝術", "🌼"),
    "班克斯": ("班克斯", "波普與當代藝術", "🎈"),

    # 浮世繪與東方經典名家
    "葛飾北齋": ("葛飾北齋", "浮世繪與東方經典", "🌊"),
    "歌川廣重": ("歌川廣重", "浮世繪與東方經典", "☔"),
    "喜多川歌麿": ("喜多川歌麿", "浮世繪與東方經典", "👘"),
    "東洲齋寫樂": ("東洲齋寫樂", "浮世繪與東方經典", "👺"),
    "張大千": ("張大千", "浮世繪與東方經典", "🏔️"),
    "齊白石": ("齊白石", "浮世繪與東方經典", "🦐"),
    "徐悲鴻": ("徐悲鴻", "浮世繪與東方經典", "🐎"),
    "吳冠中": ("吳冠中", "浮世繪與東方經典", "🏘️"),
    "常玉": ("常玉", "浮世繪與東方經典", "🐆"),
    "趙無極": ("趙無極", "浮世繪與東方經典", "🌌"),
    "陳澄波": ("陳澄波", "浮世繪與東方經典", "☀️"),
    "黃土水": ("黃土水", "浮世繪與東方經典", "🐃"),
}

# 預設 5 大核心典藏名家（防止尚未建立 artists.json 時也能正常運作）
DEFAULT_FEATURED_ARTISTS = {
    "莫內": {
        "title": "克勞德·莫內 (Claude Monet)",
        "period": "印象派奠基人 (1840–1926)",
        "movement": "印象派",
        "category": "油畫 / 外光派印象主義",
        "identity": "印象派之父 ｜ 追逐光影與剎那時間的色彩魔法師",
        "icon": "🌸",
        "quote": "「世上沒有固定不變的色彩，只有特定瞬間的光線折射。」",
        "artworks": [
            {
                "name": "《印象·日出》 (Impression, Sunrise, 1872)",
                "keywords": ["impressi", "日出", "sunrise"],
                "desc": "印象派定名之作。以勒阿弗爾港口的迷濛晨霧與橙紅旭日，徹底打破學院派精細勾勒的傳統，開啟現代視覺革命。",
                "url": "https://www.artic.edu/iiif/2/3c27b499-af56-f0d5-93b5-a7f2f1ad5813/full/843,/0/default.jpg"
            },
            {
                "name": "《阿讓特伊雪景》 (Snow at Argenteuil, 1875)",
                "keywords": ["argente", "snow", "雪景"],
                "desc": "外光派代表名作。莫內以敏銳的色彩直覺捕捉冬天積雪上的微藍冷光與夕陽暖調，呈現出空氣中流動的真實溫度。",
                "url": "https://www.artic.edu/iiif/2/25c31d8d-21a4-9ea1-1d73-6a2eca4dda7e/full/843,/0/default.jpg"
            }
        ],
        "extract": "### 📌 外光寫生革命與印象派誕生\n\n莫內出生於巴黎，自幼展露過人素描天賦，後師從尤金·布丹走出畫室，進入戶外大自然從事「外光寫生（En plein air）」。1874年，莫內與雷諾瓦等人舉辦獨立展覽，展出其名作《印象·日出》，遭受保守藝評家嘲諷，這群革新者反而自豪地以「印象派」為名，正式掀起近代美術史最偉大的視覺革命。\n\n### 🎨 光影的瞬間性與連作系列\n\n莫內突破了傳統繪畫以物體固有色上色的慣例，改用短促碎裂的純色筆觸直接並列在畫布上，讓色彩在觀者眼中自然融合；晚年打造睡蓮水上花園，即使飽受眼疾之苦，依然憑藉純粹色彩直覺創作超大尺幅壁畫，直接啟蒙後世抽象表現主義。",
        "representative": "* **《印象·日出》 (1872)**：印象派定名之作，捕捉晨霧與光影瞬間。\n\n* **《阿讓特伊雪景》 (1875)**：外光雪景經典，呈現藍紫光影與冷冽氛圍。\n\n* **《睡蓮》系列 (1897–1926)**：長達三十餘年對吉維尼池塘的極致凝視。",
        "link": "https://zh.wikipedia.org/zh-tw/克洛德·莫內"
    },
    "米開朗基羅": {
        "title": "米開朗基羅 (Michelangelo Buonarroti)",
        "period": "文藝復興全盛期 (1475–1564)",
        "movement": "文藝復興",
        "category": "大理石雕塑 / 濕壁畫 / 建築設計",
        "identity": "文藝復興三傑 ｜ 西方雕塑史的不朽神聖巨匠",
        "icon": "🗿",
        "quote": "「我看見天使在巨石裡，我雕刻直到使他重獲自由。」",
        "artworks": [
            {
                "name": "《大衛像》 (David, 1501–1504)",
                "keywords": ["大衛", "david"],
                "desc": "文藝復興雕塑的巔峰代表作，高達5公尺，精準捕捉迎戰巨人歌利亞前蓄勢待發的堅定眼神與肌肉張力。",
                "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/80/Michelangelo%27s_David_-_right_view_2.jpg/640px-Michelangelo%27s_David_-_right_view_2.jpg"
            },
            {
                "name": "《聖殤》 (Pietà, 1498–1499)",
                "keywords": ["聖殤", "pieta", "5450"],
                "desc": "聖伯多祿大殿鎮館之寶，以極致優雅的大理石褶皺展現聖母哀悼耶穌基督的靜謐與悲憫。",
                "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/54/Michelangelo%27s_Pieta_5450_cropncleaned.jpg/640px-Michelangelo%27s_Pieta_5450_cropncleaned.jpg"
            },
            {
                "name": "《創世紀：創造亞當》 (1508–1512)",
                "keywords": ["亞當", "adan", "creacion", "adam"],
                "desc": "西斯汀禮拜堂天頂壁畫核心，上帝與亞當即將觸碰的食指成為西方文明最具象徵性的構圖。",
                "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5b/Michelangelo_-_Creation_of_Adam_%28cropped%29.jpg/640px-Michelangelo_-_Creation_of_Adam_%28cropped%29.jpg"
            }
        ],
        "extract": "### 📌 雕刻家的靈魂與對石材的虔誠\n\n米開朗基羅出生於卡普雷塞，深受佛羅倫斯美第奇家族的人文主義薰陶。他畢生自視為「純粹的雕刻家」，認為雕刻的真諦不是塑造形體，而是將隱藏並禁錮在沉重冷硬大理石中的靈魂釋放出來。他對人體結構與肌肉張力的掌握達到神聖無比的高度。\n\n### 🗿 雄渾震撼的英雄人體美學\n\n米開朗基羅的作品充滿了強大的男性力量美感與緊繃的內在張力（Terribilità）。在教皇朱利奧二世的委託下，他歷時四年仰頭在西斯汀禮拜堂天頂獨力創作出宏偉的《創世紀》濕壁畫，將神性創生與人類痛苦抗爭的龐大場面展現得淋漓盡致；其晚年設計的聖伯多祿大殿圓頂更奠定歐洲巴洛克與古典建築的典範。",
        "representative": "* **《大衛像》 (David, 1501–1504)**：文藝復興雕塑的絕對代表作，捕捉少年英雄堅定無畏的眼神。\n\n* **《聖殤》 (Pietà, 1498–1499)**：大理石雕塑的至高典範，展現超越世俗痛苦的神聖寧靜。\n\n* **《創世紀：創造亞當》 (1508–1512)**：神人指尖相碰瞬間傳遞生命的永恆經典。",
        "link": "https://zh.wikipedia.org/zh-tw/米開朗基羅"
    },
    "梵谷": {
        "title": "文森·梵谷 (Vincent van Gogh)",
        "period": "後印象派 (1853–1890)",
        "movement": "後印象派",
        "category": "油畫 / 後印象派表現主義",
        "identity": "現代表現主義先驅 ｜ 燃燒靈魂的悲劇巨匠",
        "icon": "🌌",
        "quote": "「我夢想著繪畫，然後我畫下了我的夢想。」",
        "artworks": [
            {
                "name": "《臥室》 (The Bedroom, 1889)",
                "keywords": ["星夜", "vangogh", "gogh", "starry"],
                "desc": "芝加哥藝術學院藏真跡，以鮮明純色與傾斜透視表現阿爾勒黃屋的私密心靈空間。",
                "url": "https://www.artic.edu/iiif/2/25c31d8d-21a4-9ea1-1d73-6a2eca4dda7e/full/843,/0/default.jpg"
            }
        ],
        "extract": "### 📌 坎坷生平與創作狂熱\n\n梵谷一生飽受精神疾病與孤獨折磨，但在其生命的最後十年間，以驚人的創作狂熱完成兩千餘幅作品。\n\n### 🎨 厚塗旋渦與情感表現\n\n梵谷完全顛覆了傳統寫實色彩的用法，大膽採用鮮烈的高彩度原色與厚塗技法（Impasto），開啟了20世紀現代表現主義的大門。",
        "representative": "* **《星夜》 (1889)**：超凡旋渦星雲與生命探索。\n\n* **《向日葵》系列 (1888–1889)**：金黃色調歌頌陽光與生命力。",
        "link": "https://zh.wikipedia.org/zh-tw/文森·梵谷"
    },
    "達文西": {
        "title": "李奧納多·達文西 (Leonardo da Vinci)",
        "period": "文藝復興全盛期 (1452–1519)",
        "movement": "文藝復興",
        "category": "油畫 / 跨學科手稿 / 解剖研究",
        "identity": "文藝復興三傑 ｜ 人類史上最偉大的全才博學大師",
        "icon": "🖼️",
        "quote": "「簡約是細膩的極致。觀察是唯一的智慧泉源。」",
        "artworks": [
            {
                "name": "《蒙娜麗莎》 (Mona Lisa, 約1503–1519)",
                "keywords": ["蒙娜麗莎", "davinci", "mona", "lisa"],
                "desc": "羅浮宮鎮館之寶，以劃時代的暈塗法與神秘微笑聞名全球。",
                "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/ec/Mona_Lisa%2C_by_Leonardo_da_Vinci%2C_from_C2RMF_retouched.jpg/640px-Mona_Lisa%2C_by_Leonardo_da_Vinci%2C_from_C2RMF_retouched.jpg"
            }
        ],
        "extract": "### 📌 托斯卡尼的私生子與全方位的求知狂熱\n\n達文西跨越解剖學、工程學、流體力學、光學與建築，被譽為人類史上最博學全才。\n\n### 🎨 革命性技法：暈塗法與空氣透視\n\n發明微透明層次暈塗消除硬邊輪廓，以漸層模糊描摹遠方山巒，創造震撼的立體深度。",
        "representative": "* **《蒙娜麗莎》 (約1503–1519)**：暈塗法的巔峰之作。\n\n* **《最後的晚餐》 (1495–1498)**：嚴格單點透視與瞬間戲劇張力。",
        "link": "https://zh.wikipedia.org/zh-tw/李奧納多·達文西"
    },
    "畢卡索": {
        "title": "巴勃羅·畢卡索 (Pablo Picasso)",
        "period": "現代立體派 (1881–1973)",
        "movement": "立體派與現代主義",
        "category": "油畫 / 拼貼 / 雕塑 / 現代主義",
        "identity": "立體主義創始人 ｜ 20世紀現代藝術最多產的天才巨擘",
        "icon": "🧩",
        "quote": "「每個孩子都是藝術家，問題在於長大後如何保持。」",
        "artworks": [
            {
                "name": "《老吉他手》 (The Old Guitarist, 1903)",
                "keywords": ["格爾尼卡", "picasso", "guernica"],
                "desc": "芝加哥藝術學院藏藍色時期代表作，以憂鬱冷冽的深藍色調刻劃社會底層的蒼涼。",
                "url": "https://www.artic.edu/iiif/2/d5721330-285e-5059-1623-2905b8a42702/full/843,/0/default.jpg"
            }
        ],
        "extract": "### 📌 神童早慧與風格變奏\n\n徹底打破自文藝復興以來的單點透視，將物體解構、旋轉並置在同一畫布上。\n\n### 🕊️ 人文關懷與永恆傳奇\n\n以強烈的反戰精神創作《格爾尼卡》，展現藝術家作為時代良心的力量。",
        "representative": "* **《格爾尼卡》 (1937)**：反戰立體主義史詩。\n\n* **《亞維農的少女》 (1907)**：立體主義開山之作。",
        "link": "https://zh.wikipedia.org/zh-tw/巴勃羅·畢卡索"
    }
}


@st.cache_data
def load_artists_database():
    db = DEFAULT_FEATURED_ARTISTS.copy()
    json_path = ROOT_DIR / "artists.json"
    if json_path.exists():
        try:
            with open(json_path, "r", encoding="utf-8") as f:
                db.update(json.load(f))
        except Exception:
            pass

    for display_name, (wiki_title, movement, icon) in BUILTIN_100_ARTISTS.items():
        if display_name not in db:
            db[display_name] = {
                "title": display_name,
                "wiki_query": wiki_title,
                "period": f"{movement}代表大師",
                "movement": movement,
                "category": movement,
                "identity": f"{movement} ｜ 跨時代全球藝術家典藏",
                "icon": icon,
                "quote": f"「探索 {display_name} 在{movement}時期的經典筆觸與藝術靈魂。」",
                "artworks": [],
                "extract": "",
                "representative": f"* 收錄於本館【{movement}】典藏名錄，選取後即時載入正體中文權威文獻與代表作。",
                "link": f"https://zh.wikipedia.org/zh-tw/{urllib.parse.quote(wiki_title)}"
            }
    return db


@st.cache_data(ttl=3600)
def fetch_wikipedia_artist(query_name):
    """強制向維基百科請求台灣正體中文 (zh-TW) 摘要與代表作影像"""
    try:
        encoded = urllib.parse.quote(query_name)
        api_url = f"https://zh.wikipedia.org/api/rest_v1/page/summary/{encoded}"
        req = urllib.request.Request(
            api_url,
            headers={
                'User-Agent': 'ArtGalleryApp/1.0',
                'Accept-Language': 'zh-TW,zh;q=0.9'
            }
        )
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if data.get("type") == "standard":
                img_url = data.get("originalimage", {}).get("source") or data.get("thumbnail", {}).get("source", "")
                extract_text = data.get("extract", "暫無詳細介紹。")
                desc_short = data.get("description", "全球藝術家特展")
                title_str = data.get("title", query_name)
                page_url = f"https://zh.wikipedia.org/zh-tw/{urllib.parse.quote(title_str)}"

                artworks = []
                if img_url:
                    artworks.append({
                        "name": f"《{title_str} 代表典藏》",
                        "keywords": [],
                        "desc": desc_short,
                        "url": img_url
                    })
                return {
                    "matched_name": title_str,
                    "title": title_str,
                    "period": "全球藝術史典藏",
                    "movement": "開放百科特展",
                    "category": desc_short,
                    "identity": f"開放文化特展 ｜ {desc_short}",
                    "icon": "🏛️",
                    "quote": f"「探索 {title_str} 的藝術軌跡與時代印記。」",
                    "artworks": artworks,
                    "extract": f"### 📌 藝術家生平與概覽\n\n{extract_text}",
                    "representative": f"* 收錄於維基百科台灣正體開放文化典藏節點（{desc_short}）。",
                    "link": page_url
                }
    except Exception:
        pass
    return None


def resolve_artwork_image(keywords, fallback_url):
    try:
        for file in ROOT_DIR.iterdir():
            if file.is_file():
                filename_lower = file.name.lower()
                for kw in keywords:
                    if kw.lower() in filename_lower:
                        with open(file, "rb") as f:
                            data = f.read()
                            ext = file.suffix.lower().replace(".", "")
                            mime = "png" if ext == "png" else "jpeg"
                            return f"data:image/{mime};base64,{base64.b64encode(data).decode('utf-8')}"
    except Exception:
        pass
    return fallback_url


ARTISTS_DATABASE = load_artists_database()

# ============================================================
# 3. 狀態管理
# ============================================================
if "current_artist" not in st.session_state:
    st.session_state.current_artist = ""


def select_artist(name):
    st.session_state.current_artist = name


def reset_to_lobby():
    st.session_state.current_artist = ""


# ============================================================
# 4. 網站外觀：樣式、導覽列、主視覺
# ============================================================
inject_web_style()
render_navbar()
render_hero(
    in_gallery=bool(st.session_state.current_artist.strip()),
    artist_count=len(ARTISTS_DATABASE),
    artwork_count=sum(max(1, len(d.get("artworks", []))) for d in ARTISTS_DATABASE.values()),
)

# ============================================================
# 5. 搜尋、流派篩選與精選標籤區
# ============================================================
section_title("探索名家", "收錄逾百位台灣譯名藝術大師，支援流派篩選或任意輸入自動策展", anchor="search")

col_search, col_filter, col_tags = st.columns([2, 1.6, 2.4])

with col_search:
    user_input = st.text_input(
        "🔍 搜尋藝術家（支持任意中外藝術家）：",
        value=st.session_state.current_artist,
        placeholder="輸入台灣譯名（如：莫內、拉斐爾、林布蘭、草間彌生...）"
    )
    if user_input != st.session_state.current_artist:
        st.session_state.current_artist = user_input
        st.rerun()

with col_filter:
    movements = ["全部流派"] + sorted(list({d.get("movement", "其他") for d in ARTISTS_DATABASE.values()}))
    selected_movement = st.selectbox("🎨 依藝術流派瀏覽：", movements)

    filtered_names = [
        name for name, d in ARTISTS_DATABASE.items()
        if selected_movement == "全部流派" or d.get("movement") == selected_movement
    ]
    chosen_from_list = st.selectbox(
        f"📜 館藏名錄（共 {len(filtered_names)} 位）：",
        ["-- 請選擇藝術家 --"] + filtered_names
    )
    if chosen_from_list != "-- 請選擇藝術家 --" and chosen_from_list != st.session_state.current_artist:
        select_artist(chosen_from_list)
        st.rerun()

with col_tags:
    st.write("✨ **鎮館推薦名家：**")
    featured_names = ["莫內", "米開朗基羅", "梵谷", "達文西", "畢卡索"]
    tag_cols = st.columns(len(featured_names))
    for i, name in enumerate(featured_names):
        if tag_cols[i].button(name, key=f"tag_btn_{name}", use_container_width=True):
            select_artist(name)
            st.rerun()
    if st.session_state.current_artist:
        if st.button("🚪 返回接待大廳", key="leave_btn"):
            reset_to_lobby()
            st.rerun()

st.markdown("---")

# ============================================================
# 6. 比對藝術家（本地深度資料 + 百位名錄即時維基抓圖 + 任意關鍵字查詢）
# ============================================================
current_query = st.session_state.current_artist.strip()
target_artist_data = None

if current_query:
    for name, d in ARTISTS_DATABASE.items():
        if current_query.lower() in name.lower() or current_query.lower() in d.get("title", "").lower():
            target_artist_data = d.copy()
            target_artist_data["matched_name"] = name
            break

    if target_artist_data and not target_artist_data.get("extract"):
        wiki_key = target_artist_data.get("wiki_query", target_artist_data["matched_name"])
        with st.spinner(f"正在為【{target_artist_data['matched_name']}】調閱館藏真跡與正體中文文獻..."):
            fetched = fetch_wikipedia_artist(wiki_key)
            if fetched:
                target_artist_data["title"] = f"{target_artist_data['matched_name']} ({fetched['title']})"
                target_artist_data["identity"] = fetched["identity"]
                target_artist_data["artworks"] = fetched["artworks"]
                target_artist_data["extract"] = fetched["extract"]
                target_artist_data["link"] = fetched["link"]
            else:
                target_artist_data["extract"] = f"### 📌 {target_artist_data['matched_name']}\n\n本館收錄之【{target_artist_data['movement']}】代表藝術家。"

    elif not target_artist_data:
        with st.spinner(f"正在為【{current_query}】調閱全球開放藝術典藏..."):
            target_artist_data = fetch_wikipedia_artist(current_query)

if target_artist_data:
    processed_artworks = []
    for art in target_artist_data.get("artworks", []):
        art_copy = art.copy()
        art_copy["final_src"] = resolve_artwork_image(art.get("keywords", []), art.get("url", ""))
        processed_artworks.append(art_copy)
    target_artist_data["artworks"] = processed_artworks

is_in_gallery = target_artist_data is not None
if current_query and not is_in_gallery:
    st.warning(f"館內與開放百科暫無「{current_query}」的明確條目，請嘗試輸入完整台灣譯名（如：文森·梵谷、林布蘭、拉斐爾）。")

exhibit_json = json.dumps(target_artist_data, ensure_ascii=False) if target_artist_data else "{}"
mode_str = "gallery" if is_in_gallery else "lobby"

# ============================================================
# 7. 擬真展廳遊戲（響應式：電腦、平板、手機皆可操作）
# ============================================================
PIXEL_GAME_HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@500;700&family=LXGW+WenKai+TC:wght@400;700&display=swap" rel="stylesheet">
<style>
    html, body { margin:0; padding:0; background:transparent; overflow:hidden; width:100%;
           font-family:'LXGW WenKai TC','Noto Serif TC',serif; user-select:none; -webkit-user-select:none;
           -webkit-tap-highlight-color:transparent; outline:none; }
    #game-box { position:absolute; top:10px; left:0; width:660px; height:520px; border-radius:14px; overflow:hidden;
                border:1px solid rgba(185,217,246,.45); background:#1b2630; cursor:pointer;
                transform-origin:0 0; touch-action:manipulation;
                box-shadow:0 18px 50px rgba(0,0,0,.8), 0 0 0 4px rgba(84,119,145,.25); }
    canvas { display:block; }
    #guide-bar { position:absolute; top:12px; left:12px; background:rgba(20,28,35,.72); color:#E2E1B5;
                 padding:6px 14px; border-radius:20px; font-size:calc(12.5px * var(--k, 1));
                 border:1px solid rgba(185,217,246,.4); pointer-events:none; letter-spacing:.5px;
                 backdrop-filter:blur(6px); max-width:620px; box-sizing:border-box; }
    #interact-prompt { position:absolute; display:none; color:#fff; background:rgba(170,93,76,.95);
                       border:1.5px solid #f1e3b0; padding:5px 14px; border-radius:20px;
                       font-size:calc(12.5px * var(--k, 1)); pointer-events:none;
                       transform:translate(-50%,-100%); white-space:nowrap;
                       box-shadow:0 6px 18px rgba(0,0,0,.6); animation:bounce .8s infinite alternate; }
    @keyframes bounce { from { margin-top:0; } to { margin-top:-6px; } }
    @keyframes pop { from { opacity:0; transform:translate(-50%,-46%) scale(.94); } to { opacity:1; transform:translate(-50%,-50%) scale(1); } }

    #controls { position:absolute; left:0; right:0; display:none; justify-content:space-between; align-items:center;
                padding:0 20px; box-sizing:border-box; touch-action:none; }
    #dpad { display:grid; grid-template-columns:repeat(3,46px); grid-template-rows:repeat(3,46px); gap:3px; }
    .pad { width:46px; height:46px; border-radius:12px; background:rgba(47,62,74,.9);
           border:1px solid rgba(185,217,246,.55); color:#E2E1B5; font-size:20px; display:flex;
           align-items:center; justify-content:center; touch-action:none; cursor:pointer; }
    .pad.on { background:#AA5D4C; border-color:#f1e3b0; }
    #act { width:86px; height:86px; border-radius:50%; border:2px solid #f1e3b0; color:#fff; font-size:15px;
           font-family:inherit; cursor:pointer; touch-action:none; line-height:1.3;
           background:radial-gradient(circle at 35% 30%,#d98a74,#AA5D4C); box-shadow:0 6px 16px rgba(0,0,0,.5); }
    #act:active { transform:scale(.94); }

    #rpg-modal { position:fixed; top:50%; left:50%; transform:translate(-50%,-50%);
                 width:min(570px, calc(100vw - 16px)); max-height:calc(100vh - 12px); overflow:auto;
                 box-sizing:border-box; background:linear-gradient(145deg,rgba(47,62,74,.98),rgba(27,38,48,.98));
                 border:1px solid #d8b86a; border-radius:16px; padding:18px 22px; display:none; z-index:100;
                 color:#E2E1B5; box-shadow:0 24px 60px rgba(0,0,0,.9); animation:pop .25s ease-out; }
    #close-x { position:absolute; top:8px; right:10px; width:32px; height:32px; border-radius:50%;
               background:rgba(255,255,255,.08); border:1px solid rgba(185,217,246,.4); color:#E2E1B5;
               font-size:15px; cursor:pointer; }
    .modal-body { display:flex; gap:18px; align-items:center; }
    .modal-img-box { flex:0 0 215px; height:255px; border-radius:6px; overflow:hidden; background:#10171d;
                     border:6px solid #c9a85c; box-shadow:0 8px 22px rgba(0,0,0,.7); display:flex;
                     align-items:center; justify-content:center; }
    .modal-img-box img { width:100%; height:100%; object-fit:contain; display:block; }
    .modal-info { flex:1; min-width:0; }
    .modal-info h3 { margin:0 0 6px 0; padding-right:26px; color:#B9D9F6; font-size:18px;
                     font-family:'Noto Serif TC',serif; font-weight:700; line-height:1.4; }
    .period-tag { display:inline-block; background:#AA5D4C; color:#fff; padding:2px 10px; border-radius:20px;
                  font-size:11.5px; margin-bottom:8px; }
    .quote { font-size:13.5px; line-height:1.7; color:#E2E1B5; border-left:3px solid #AA5D4C;
             padding:4px 0 4px 12px; margin:6px 0 8px 0; }
    #modal-desc { font-size:13px; color:#c9c39a; line-height:1.75; }
    .nav-dots { display:flex; gap:6px; margin-top:10px; flex-wrap:wrap; }
    .nav-btn { background:transparent; color:#E2E1B5; border:1px solid rgba(185,217,246,.5); padding:5px 14px;
               font-size:12.5px; border-radius:20px; cursor:pointer; font-family:inherit; }
    .nav-btn.on, .nav-btn:hover { background:#AA5D4C; border-color:#AA5D4C; color:#fff; }
    .close-hint { margin-top:12px; text-align:right; font-size:11.5px; color:#B7B082; }
    @media (max-width:560px) {
        #rpg-modal { padding:14px 14px 12px 14px; }
        .modal-body { flex-direction:column; gap:10px; align-items:stretch; }
        .modal-img-box { flex:0 0 auto; width:100%; height:150px; box-sizing:border-box; }
        .modal-info h3 { font-size:16px; }
    }
</style>
</head>
<body tabindex="0">
<div id="game-box">
    <canvas id="gameCanvas"></canvas>
    <div id="guide-bar"></div>
    <div id="interact-prompt"></div>
</div>

<div id="controls">
    <div id="dpad">
        <div class="pad" id="b-up" style="grid-area:1/2">▲</div>
        <div class="pad" id="b-left" style="grid-area:2/1">◀</div>
        <div class="pad" id="b-right" style="grid-area:2/3">▶</div>
        <div class="pad" id="b-down" style="grid-area:3/2">▼</div>
    </div>
    <button id="act">🔍<br>鑑賞</button>
</div>

<div id="rpg-modal">
    <button id="close-x">✕</button>
    <div class="modal-body">
        <div class="modal-img-box"><img id="modal-img" src="" alt="作品" referrerpolicy="no-referrer"></div>
        <div class="modal-info">
            <h3 id="modal-title"></h3>
            <span class="period-tag" id="modal-period"></span>
            <div class="quote" id="modal-quote"></div>
            <div id="modal-desc"></div>
            <div class="nav-dots" id="modal-nav"></div>
        </div>
    </div>
    <div class="close-hint">按 [空白鍵] 或點 ✕ 關閉</div>
</div>

<script>
const W = 660, H = 520, WALL = 190, VPY = 60;
const canvas = document.getElementById('gameCanvas');
const dpr = Math.min(window.devicePixelRatio || 1, 2);
canvas.width = W * dpr; canvas.height = H * dpr;
canvas.style.width = W + 'px'; canvas.style.height = H + 'px';
const ctx = canvas.getContext('2d');
ctx.scale(dpr, dpr);
ctx.imageSmoothingQuality = 'high';

const box = document.getElementById('game-box');
const ctl = document.getElementById('controls');
const promptEl = document.getElementById('interact-prompt');
const modal = document.getElementById('rpg-modal');
const guide = document.getElementById('guide-bar');
const SERIF = '"Noto Serif TC","LXGW WenKai TC",serif';

const mode = "__MODE__";
const currentArtist = __ARTIST__;
const arts = currentArtist.artworks || [];
const imgs = arts.map(a => { const im = new Image(); im.referrerPolicy = 'no-referrer'; im.src = a.final_src; return im; });

const T = mode === 'gallery'
  ? { wallTop:'#3a5063', wallBot:'#263847', panel:'#1e2d39', floorA:'#80593a', floorB:'#6d4b32', rug:['#8a3232','#5c2025'] }
  : { wallTop:'#557590', wallBot:'#3a566d', panel:'#2d4458', floorA:'#ebe5cb', floorB:'#bdb798', rug:['#a24f40','#6f2f2b'] };

const player = { x: 330, y: mode === 'gallery' ? 440 : 400, speed: 3.2, dir: 'up', walkFrame: 0, moving: false };
const keys = {};
let target = null, nearIdx = -1, isModalOpen = false, pendingOpen = -1;

const isTouch = (window.matchMedia && window.matchMedia('(pointer:coarse)').matches) || ('ontouchstart' in window);
let S = 1, K = 1, lastH = 0;
function layout() {
  const iw = document.documentElement.clientWidth || window.innerWidth || W;
  S = Math.min(iw / W, 1.25);
  K = Math.max(1, Math.min(1.5, 1 / S));
  const needCtl = isTouch || iw < 520;
  const gameH = H * S, CTL = 150;
  box.style.transform = 'scale(' + S + ')';
  box.style.left = Math.max(0, (iw - W * S) / 2) + 'px';
  box.style.setProperty('--k', Math.max(1, Math.min(1.9, 1 / S)));
  ctl.style.display = needCtl ? 'flex' : 'none';
  ctl.style.top = (gameH + 20) + 'px';
  ctl.style.height = (CTL - 20) + 'px';
  const total = Math.round(gameH + 20 + (needCtl ? CTL : 0));
  document.body.style.height = total + 'px';
  if (total !== lastH) {
    lastH = total;
    try { window.frameElement.style.setProperty('height', total + 'px', 'important'); } catch (e) {}
  }
  guide.innerHTML = needCtl
    ? (mode === 'gallery' ? '🚶 點地面或按下方按鈕移動 ｜ 點掛畫鑑賞' : '🏛️ 接待大廳 ｜ 請於上方搜尋或點選名家')
    : (mode === 'gallery' ? '🚶 方向鍵 / WASD 或點擊地面移動 ｜ 走近掛畫按空白鍵' : '🏛️ 接待大廳 ｜ 請於上方搜尋或點選名家（先點一下畫面）');
}
window.addEventListener('resize', layout);
layout();

function rr(x, y, w, h, r) {
  ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
}
function lg(x0, y0, x1, y1, stops) {
  const g = ctx.createLinearGradient(x0, y0, x1, y1);
  stops.forEach(s => g.addColorStop(s[0], s[1])); return g;
}
function ell(x, y, rx, ry, color) {
  ctx.fillStyle = color; ctx.beginPath(); ctx.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2); ctx.fill();
}
function P(y, bx) { return 330 + (bx - 330) * (y - VPY) / (H - VPY); }
function hash(n) { const s = Math.sin(n * 12.9898) * 43758.5453; return s - Math.floor(s); }

function drawWall() {
  ctx.fillStyle = lg(0, 0, 0, WALL, [[0, T.wallTop], [1, T.wallBot]]); ctx.fillRect(0, 0, W, WALL);
  ctx.fillStyle = 'rgba(255,255,255,.035)';
  for (let x = 0; x < W; x += 44) { ctx.fillRect(x, 20, 2, 140); ctx.beginPath(); ctx.arc(x + 22, 90, 5, 0, 7); ctx.fill(); }
  ctx.fillStyle = lg(0, 0, 0, 18, [[0, '#14202a'], [1, '#2a3d4b']]); ctx.fillRect(0, 0, W, 18);
  ctx.fillStyle = lg(0, 18, 0, 22, [[0, '#e6c97a'], [1, '#8a6f35']]); ctx.fillRect(0, 18, W, 4);
  ctx.fillStyle = T.panel; ctx.fillRect(0, 160, W, 30);
  ctx.fillStyle = lg(0, 158, 0, 162, [[0, '#e6c97a'], [1, '#8a6f35']]); ctx.fillRect(0, 158, W, 4);
  ctx.strokeStyle = 'rgba(230,201,122,.28)'; ctx.lineWidth = 1;
  for (let x = 14; x < W; x += 110) ctx.strokeRect(x, 168, 94, 12);
  ctx.fillStyle = lg(0, 180, 0, 190, [[0, '#10181f'], [1, '#222f3a']]); ctx.fillRect(0, 180, W, 10);
}

function quad(y1, y2, bx1, bx2, fill) {
  ctx.beginPath(); ctx.moveTo(P(y1, bx1), y1); ctx.lineTo(P(y1, bx2), y1);
  ctx.lineTo(P(y2, bx2), y2); ctx.lineTo(P(y2, bx1), y2); ctx.closePath(); ctx.fillStyle = fill; ctx.fill();
}
function drawFloor() {
  const n = 9, step = 110;
  for (let i = 0; i < n; i++) {
    const y1 = WALL + (H - WALL) * Math.pow(i / n, 1.6), y2 = WALL + (H - WALL) * Math.pow((i + 1) / n, 1.6);
    for (let k = -5; k < 5; k++) {
      const base = mode === 'gallery' ? (k & 1 ? T.floorA : T.floorB) : (((i + k) & 1) ? T.floorA : T.floorB);
      quad(y1, y2, 330 + k * step, 330 + (k + 1) * step, base);
      quad(y1, y2, 330 + k * step, 330 + (k + 1) * step, 'rgba(0,0,0,' + (hash(i * 11 + k * 7) * 0.1) + ')');
      ctx.strokeStyle = 'rgba(0,0,0,.14)'; ctx.lineWidth = .6; ctx.stroke();
    }
  }
  ctx.fillStyle = lg(0, WALL, 0, WALL + 130, [[0, 'rgba(0,0,0,.4)'], [1, 'rgba(0,0,0,0)']]); ctx.fillRect(0, WALL, W, 130);
  const g = ctx.createRadialGradient(330, 330, 20, 330, 330, 280);
  g.addColorStop(0, 'rgba(255,244,210,.22)'); g.addColorStop(1, 'rgba(255,244,210,0)');
  ctx.fillStyle = g; ctx.fillRect(0, WALL, W, H - WALL);
}
function drawRug() {
  const y1 = WALL, y2 = H, half = 74;
  const path = h => { ctx.beginPath(); ctx.moveTo(P(y1, 330 - h), y1); ctx.lineTo(P(y1, 330 + h), y1);
    ctx.lineTo(P(y2, 330 + h), y2); ctx.lineTo(P(y2, 330 - h), y2); ctx.closePath(); };
  path(half); ctx.fillStyle = lg(0, y1, 0, y2, [[0, T.rug[1]], [1, T.rug[0]]]); ctx.fill();
  ctx.strokeStyle = '#d4b46a'; ctx.lineWidth = 3; ctx.stroke();
  path(half - 12); ctx.strokeStyle = 'rgba(212,180,106,.55)'; ctx.lineWidth = 1.2; ctx.stroke();
  [0.22, 0.5, 0.82].forEach(t => {
    const y = y1 + (y2 - y1) * Math.pow(t, 1.5), s = (y - VPY) / (H - VPY);
    ctx.strokeStyle = 'rgba(212,180,106,.5)'; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.ellipse(330, y, 38 * s, 12 * s, 0, 0, Math.PI * 2); ctx.stroke();
    ell(330, y, 8 * s, 3 * s, 'rgba(212,180,106,.5)');
  });
}

function column(cx) {
  const w = 40, top = 26, bot = 186;
  ell(cx + 8, bot + 10, 36, 8, 'rgba(0,0,0,.3)');
  ctx.fillStyle = lg(cx - w / 2, 0, cx + w / 2, 0, [[0, '#9c9577'], [.35, '#f1ebd1'], [.7, '#cfc8a8'], [1, '#7e775d']]);
  ctx.fillRect(cx - w / 2, top, w, bot - top);
  ctx.fillStyle = 'rgba(0,0,0,.07)';
  for (let i = 1; i < 4; i++) ctx.fillRect(cx - w / 2 + i * w / 4 - 1, top, 2, bot - top);
  ctx.fillStyle = lg(0, top - 10, 0, top + 2, [[0, '#efe8cc'], [1, '#bdb694']]); rr(cx - w / 2 - 7, top - 10, w + 14, 13, 3); ctx.fill();
  ctx.fillStyle = lg(0, bot - 4, 0, bot + 9, [[0, '#d8d2b2'], [1, '#9d967a']]); rr(cx - w / 2 - 9, bot - 4, w + 18, 13, 3); ctx.fill();
}
function plant(x, y) {
  ell(x, y + 4, 24, 6, 'rgba(0,0,0,.3)');
  for (let i = 0; i < 9; i++) {
    const a = (-80 + i * 20) * Math.PI / 180, len = 32 + hash(i + x) * 22;
    ctx.save(); ctx.translate(x, y - 30); ctx.rotate(a);
    ctx.fillStyle = lg(0, 0, 0, -len, [[0, '#1f5a3a'], [1, '#4f9a5c']]);
    ctx.beginPath(); ctx.ellipse(0, -len / 2, 7, len / 2, 0, 0, Math.PI * 2); ctx.fill(); ctx.restore();
  }
  ctx.fillStyle = lg(x - 16, 0, x + 16, 0, [[0, '#7a3f2e'], [.5, '#c97a5c'], [1, '#6b3526']]);
  ctx.beginPath(); ctx.moveTo(x - 15, y - 28); ctx.lineTo(x + 15, y - 28); ctx.lineTo(x + 10, y + 3); ctx.lineTo(x - 10, y + 3); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#d99a7a'; rr(x - 17, y - 32, 34, 7, 3); ctx.fill();
}
function frameBox(cx, cy, w, h, drawInner) {
  ctx.save(); ctx.shadowColor = 'rgba(0,0,0,.6)'; ctx.shadowBlur = 16; ctx.shadowOffsetY = 7;
  ctx.fillStyle = lg(cx - w / 2 - 8, cy - h / 2 - 8, cx + w / 2 + 8, cy + h / 2 + 8, [[0, '#f0d78a'], [.5, '#a98a42'], [1, '#e6c97a']]);
  ctx.fillRect(cx - w / 2 - 8, cy - h / 2 - 8, w + 16, h + 16); ctx.restore();
  ctx.fillStyle = '#16100a'; ctx.fillRect(cx - w / 2 - 3, cy - h / 2 - 3, w + 6, h + 6);
  ctx.save(); ctx.beginPath(); ctx.rect(cx - w / 2, cy - h / 2, w, h); ctx.clip();
  drawInner(cx - w / 2, cy - h / 2, w, h);
  ctx.fillStyle = lg(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, [[0, 'rgba(255,255,255,.13)'], [.4, 'rgba(255,255,255,0)'], [1, 'rgba(0,0,0,.12)']]);
  ctx.fillRect(cx - w / 2, cy - h / 2, w, h); ctx.restore();
}
function pictureLight(cx, topY, w) {
  const g = ctx.createLinearGradient(0, topY, 0, topY + 90);
  g.addColorStop(0, 'rgba(255,236,170,.28)'); g.addColorStop(1, 'rgba(255,236,170,0)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(cx - 14, topY); ctx.lineTo(cx + 14, topY);
  ctx.lineTo(cx + w / 2 + 14, topY + 90); ctx.lineTo(cx - w / 2 - 14, topY + 90); ctx.closePath(); ctx.fill();
  ctx.fillStyle = lg(0, topY - 5, 0, topY + 1, [[0, '#f0d78a'], [1, '#8a6f35']]); rr(cx - 22, topY - 5, 44, 6, 3); ctx.fill();
  ctx.fillStyle = '#8a6f35'; ctx.fillRect(cx - 1.5, topY - 12, 3, 8);
}
function plaque(cx, y, text) {
  ctx.font = (11 * K) + 'px ' + SERIF;
  const w = Math.max(80, ctx.measureText(text).width + 22), h = 6 + 11 * K;
  ctx.fillStyle = '#17120c'; rr(cx - w / 2, y, w, h, 3); ctx.fill();
  ctx.strokeStyle = '#c9a85c'; ctx.lineWidth = 1; ctx.stroke();
  ctx.fillStyle = '#ecdcab'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(text, cx, y + h / 2 + 0.5);
}
function shortName(n) { return n.split(' (')[0].split('(')[0]; }

function artSlots() {
  const n = arts.length; return arts.map((a, i) => 330 + (i - (n - 1) / 2) * 175);
}
function drawGalleryWall() {
  const cs = artSlots();
  arts.forEach((a, i) => {
    const im = imgs[i], ok = im.complete && im.naturalWidth > 0;
    let w = 120, h = 84;
    if (ok) { const r = im.naturalWidth / im.naturalHeight; if (r > 128 / 88) { w = 128; h = 128 / r; } else { h = 88; w = 88 * r; } }
    pictureLight(cs[i], 40, w);
    frameBox(cs[i], 104, w, h, (x, y, ww, hh) => {
      if (ok) ctx.drawImage(im, x, y, ww, hh);
      else { ctx.fillStyle = lg(x, y, x + ww, y + hh, [[0, '#5a7a92'], [1, '#2a3a48']]); ctx.fillRect(x, y, ww, hh); }
    });
    plaque(cs[i], 163, shortName(a.name));
    const pool = ctx.createRadialGradient(cs[i], 235, 4, cs[i], 235, 85);
    pool.addColorStop(0, 'rgba(255,238,180,.16)'); pool.addColorStop(1, 'rgba(255,238,180,0)');
    ctx.fillStyle = pool; ctx.fillRect(cs[i] - 90, 195, 180, 80);
  });
}
function drawLobbyWall() {
  frameBox(135, 100, 84, 62, (x, y, w, h) => {
    ctx.fillStyle = lg(x, y, x, y + h, [[0, '#f2b36b'], [.55, '#c8604a'], [1, '#2f3e5c']]); ctx.fillRect(x, y, w, h);
    ell(x + w * .5, y + h * .5, 14, 14, 'rgba(255,240,200,.85)');
  });
  frameBox(525, 100, 84, 62, (x, y, w, h) => {
    ctx.fillStyle = lg(x, y, x + w, y + h, [[0, '#1f3b5c'], [.5, '#4f86a8'], [1, '#b9d9f6']]); ctx.fillRect(x, y, w, h);
    ctx.fillStyle = 'rgba(255,255,255,.35)'; ctx.fillRect(x, y + h * .62, w, 3); ctx.fillRect(x, y + h * .74, w, 2);
  });
  pictureLight(135, 44, 84); pictureLight(525, 44, 84);
}
function desk() {
  const x = 215, w = 230, top = 124, bot = 190;
  ell(330, bot + 5, 128, 8, 'rgba(0,0,0,.35)');
  ctx.fillStyle = lg(0, top, 0, bot, [[0, '#7d5638'], [1, '#442b1d']]); ctx.fillRect(x, top, w, bot - top);
  ctx.strokeStyle = 'rgba(230,201,122,.5)'; ctx.lineWidth = 1;
  for (let i = 0; i < 3; i++) ctx.strokeRect(x + 10 + i * 74, top + 12, 62, bot - top - 22);
  ctx.fillStyle = lg(0, top - 9, 0, top + 2, [[0, '#dcb583'], [1, '#a67c52']]); rr(x - 9, top - 9, w + 18, 11, 3); ctx.fill();
  ctx.fillStyle = '#e6c97a'; ctx.font = 'bold ' + (15 * Math.min(K, 1.3)) + 'px ' + SERIF; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('接待諮詢處', 330, top + 34);
  ctx.fillStyle = '#3a2a1a'; ctx.fillRect(x + 28, top - 14, 4, 6);
  ctx.fillStyle = '#2f6b4f'; ctx.beginPath(); ctx.moveTo(x + 18, top - 14); ctx.lineTo(x + 42, top - 14); ctx.lineTo(x + 36, top - 28); ctx.lineTo(x + 24, top - 28); ctx.closePath(); ctx.fill();
  const g = ctx.createRadialGradient(x + 30, top - 12, 2, x + 30, top - 12, 46);
  g.addColorStop(0, 'rgba(255,236,170,.4)'); g.addColorStop(1, 'rgba(255,236,170,0)'); ctx.fillStyle = g; ctx.fillRect(x - 20, top - 60, 100, 90);
  ctx.fillStyle = '#e8e2c8'; ctx.fillRect(x + w - 62, top - 13, 34, 4); ctx.fillStyle = '#AA5D4C'; ctx.fillRect(x + w - 60, top - 17, 30, 4);
}
function chandelier(t) {
  const fl = 0.9 + 0.1 * Math.sin(t / 280);
  ctx.strokeStyle = '#8a7a4a'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(330, 0); ctx.lineTo(330, 44); ctx.stroke();
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const g = ctx.createRadialGradient(330, 58, 6, 330, 58, 190);
  g.addColorStop(0, 'rgba(255,226,150,' + (0.34 * fl) + ')'); g.addColorStop(1, 'rgba(255,226,150,0)');
  ctx.fillStyle = g; ctx.fillRect(100, 0, 460, 300); ctx.restore();
  ctx.strokeStyle = '#e0bf6c'; ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(330, 58, 54, 11, 0, 0, Math.PI * 2); ctx.stroke();
  for (let a = 0; a < 8; a++) {
    const x = 330 + Math.cos(a * Math.PI / 4) * 54, y = 58 + Math.sin(a * Math.PI / 4) * 11;
    ctx.strokeStyle = 'rgba(255,255,255,.55)'; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 12); ctx.stroke();
    ell(x, y - 3, 3.4, 3.4, '#fff6cf'); ell(x, y + 13, 2, 2.6, 'rgba(210,235,255,.85)');
  }
  ell(330, 72, 5, 6, '#e0bf6c');
}

function drawPlayer() {
  const s = (0.7 + 0.4 * (player.y - 215) / (H - 215)) * 1.2;
  const sw = player.moving ? Math.sin(player.walkFrame) : 0;
  ctx.save(); ctx.translate(player.x, player.y); ctx.scale(s, s);
  ell(0, 2, 16, 5, 'rgba(0,0,0,.4)');
  ctx.fillStyle = '#1c2630'; rr(-8, -14 + Math.max(0, sw) * -2, 6, 15, 2); ctx.fill(); rr(2, -14 + Math.max(0, -sw) * -2, 6, 15, 2); ctx.fill();
  ctx.fillStyle = '#0d1218'; rr(-9, -2 + Math.max(0, sw) * -2, 8, 4, 2); ctx.fill(); rr(1, -2 + Math.max(0, -sw) * -2, 8, 4, 2); ctx.fill();
  if (player.dir === 'right' || player.dir === 'left') { const d = player.dir === 'right' ? 1 : -1;
    ctx.strokeStyle = '#d4b46a'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(d * 12, -22 + sw * 2); ctx.lineTo(d * 16, 0); ctx.stroke(); }
  ctx.fillStyle = lg(-10, 0, 10, 0, [[0, '#2f4a61'], [.5, '#5b86a6'], [1, '#2a4257']]); rr(-10, -36, 20, 24, 5); ctx.fill();
  ctx.fillStyle = '#f1ead2'; ctx.beginPath(); ctx.moveTo(-3.5, -36); ctx.lineTo(3.5, -36); ctx.lineTo(0, -22); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#AA5D4C'; ctx.fillRect(-3, -35, 6, 3);
  ctx.fillStyle = '#2f4a61'; rr(-14, -35 + sw * 2, 5, 17, 2.5); ctx.fill(); rr(9, -35 - sw * 2, 5, 17, 2.5); ctx.fill();
  ctx.fillStyle = '#f3d3b0'; ctx.beginPath(); ctx.arc(0, -43, 8, 0, 7); ctx.fill();
  ctx.fillStyle = '#1b1f27'; ctx.beginPath(); ctx.ellipse(0, -49, 13, 3.2, 0, 0, 7); ctx.fill(); rr(-7.5, -64, 15, 16, 2); ctx.fill();
  ctx.fillStyle = '#AA5D4C'; ctx.fillRect(-7.5, -54, 15, 3.5);
  if (player.dir === 'down') { ell(-3, -42, 1.2, 1.6, '#1a120b'); ell(3, -42, 1.2, 1.6, '#1a120b'); }
  else if (player.dir === 'left') ell(-4, -42, 1.2, 1.6, '#1a120b');
  else if (player.dir === 'right') ell(4, -42, 1.2, 1.6, '#1a120b');
  ctx.restore();
}

const dust = Array.from({ length: 30 }, (_, i) => ({ x: hash(i) * W, y: hash(i + 50) * 400, v: 0.1 + hash(i + 9) * 0.25, r: 0.8 + hash(i + 3) * 1.4 }));
function drawDust() {
  dust.forEach(d => { d.y += d.v * 0.3; d.x += Math.sin((d.y + d.r * 50) / 40) * 0.15; if (d.y > 480) d.y = 20;
    ctx.fillStyle = 'rgba(255,244,210,' + (0.18 + d.r * 0.08) + ')'; ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, 7); ctx.fill(); });
}
function vignette() {
  const g = ctx.createRadialGradient(330, 270, 170, 330, 270, 440);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.5)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
function hud(text) {
  const fs = 13 * Math.min(K, 1.4);
  ctx.font = fs + 'px ' + SERIF;
  const w = ctx.measureText(text).width + 36, h = fs + 14;
  ctx.fillStyle = 'rgba(14,20,26,.74)'; rr(330 - w / 2, 508 - h, w, h, h / 2); ctx.fill();
  ctx.strokeStyle = 'rgba(212,180,106,.7)'; ctx.lineWidth = 1; ctx.stroke();
  ctx.fillStyle = '#ecdcab'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(text, 330, 508 - h / 2 + 0.5);
}

function showArt(i) {
  const a = arts[i];
  document.getElementById('modal-img').src = a.final_src;
  document.getElementById('modal-title').innerHTML = (currentArtist.icon || '') + ' ' + a.name;
  document.getElementById('modal-desc').innerText = a.desc;
  document.querySelectorAll('.nav-btn').forEach((b, j) => b.classList.toggle('on', j === i));
}
function openModal(i) {
  document.getElementById('modal-period').innerText = '【' + currentArtist.matched_name + '】' + currentArtist.period;
  document.getElementById('modal-quote').innerText = currentArtist.quote;
  const nav = document.getElementById('modal-nav'); nav.innerHTML = '';
  if (arts.length > 1) arts.forEach((a, j) => { const b = document.createElement('button'); b.className = 'nav-btn';
    b.innerText = '作品 ' + (j + 1); b.onclick = e => { e.stopPropagation(); showArt(j); }; nav.appendChild(b); });
  showArt(i); modal.style.display = 'block'; isModalOpen = true;
}
function closeModal() { modal.style.display = 'none'; isModalOpen = false; }
function doAction() {
  if (mode !== 'gallery') return;
  if (isModalOpen) closeModal(); else if (nearIdx >= 0) openModal(nearIdx);
}
document.getElementById('close-x').addEventListener('click', closeModal);

window.addEventListener('keydown', e => {
  if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', ' '].includes(e.key)) e.preventDefault();
  keys[e.key.toLowerCase()] = true;
  if (e.key === ' ' || e.key === 'Enter') doAction();
});
window.addEventListener('keyup', e => { keys[e.key.toLowerCase()] = false; });

[['b-up', 'arrowup'], ['b-down', 'arrowdown'], ['b-left', 'arrowleft'], ['b-right', 'arrowright']].forEach(p => {
  const el = document.getElementById(p[0]);
  const on = e => { e.preventDefault(); keys[p[1]] = true; el.classList.add('on'); };
  const off = e => { e.preventDefault(); keys[p[1]] = false; el.classList.remove('on'); };
  el.addEventListener('pointerdown', on);
  ['pointerup', 'pointercancel', 'pointerleave'].forEach(ev => el.addEventListener(ev, off));
});
document.getElementById('act').addEventListener('pointerdown', e => { e.preventDefault(); doAction(); });

box.addEventListener('pointerdown', e => {
  window.focus(); document.body.focus();
  const r = canvas.getBoundingClientRect();
  const px = (e.clientX - r.left) * W / r.width, py = (e.clientY - r.top) * H / r.height;
  if (mode === 'gallery' && py < 190) {
    const cs = artSlots(); let bi = -1, bd = 85;
    cs.forEach((cx, i) => { const d = Math.abs(px - cx); if (d < bd) { bd = d; bi = i; } });
    if (bi >= 0) {
      if (nearIdx === bi && !isModalOpen) { openModal(bi); return; }
      target = { x: cs[bi], y: 232 }; pendingOpen = bi; return;
    }
  }
  pendingOpen = -1;
  target = { x: Math.max(30, Math.min(W - 30, px)), y: Math.max(215, Math.min(470, py)) };
});

function update() {
  let dx = 0, dy = 0, arrived = false;
  if (keys['arrowup'] || keys['w']) dy -= 1; if (keys['arrowdown'] || keys['s']) dy += 1;
  if (keys['arrowleft'] || keys['a']) dx -= 1; if (keys['arrowright'] || keys['d']) dx += 1;
  if (dx || dy) { target = null; pendingOpen = -1; }
  else if (target) {
    const vx = target.x - player.x, vy = target.y - player.y, d = Math.hypot(vx, vy);
    if (d < 4) { target = null; arrived = true; } else { dx = vx / d; dy = vy / d; }
  }
  player.moving = !!(dx || dy);
  if (player.moving) {
    const len = Math.hypot(dx, dy) || 1;
    player.x += dx / len * player.speed; player.y += dy / len * player.speed;
    player.dir = Math.abs(dx) > Math.abs(dy) ? (dx < 0 ? 'left' : 'right') : (dy < 0 ? 'up' : 'down');
    player.walkFrame += 0.28; if (isModalOpen) closeModal();
  }
  player.x = Math.max(30, Math.min(W - 30, player.x));
  player.y = Math.max(215, Math.min(470, player.y));

  nearIdx = -1;
  if (mode === 'gallery') {
    const cs = artSlots(); let best = 75;
    cs.forEach((cx, i) => { const d = Math.abs(player.x - cx); if (d < best && player.y < 300) { best = d; nearIdx = i; } });
  }
  if (arrived && pendingOpen >= 0) { if (nearIdx === pendingOpen) openModal(pendingOpen); pendingOpen = -1; }

  if (nearIdx >= 0 && !isModalOpen) {
    promptEl.style.display = 'block'; promptEl.style.left = player.x + 'px';
    promptEl.style.top = (player.y - 90) + 'px';
    promptEl.innerText = '❗ ' + (isTouch ? '點掛畫或按「鑑賞」' : '[空白鍵]') + ' 鑑賞 ' + shortName(arts[nearIdx].name);
  } else promptEl.style.display = 'none';
}

function loop(t) {
  update(); ctx.clearRect(0, 0, W, H);
  drawWall();
  if (mode === 'gallery') drawGalleryWall(); else drawLobbyWall();
  drawFloor(); drawRug();
  if (mode === 'lobby') desk();
  column(48); column(612);
  if (mode === 'lobby') chandelier(t || 0);
  const items = [{ y: player.y, f: drawPlayer }];
  if (mode === 'lobby') { items.push({ y: 255, f: () => plant(92, 255) }); items.push({ y: 255, f: () => plant(568, 255) }); }
  else { items.push({ y: 250, f: () => plant(100, 250) }); items.push({ y: 250, f: () => plant(560, 250) }); }
  items.sort((a, b) => a.y - b.y).forEach(o => o.f());
  drawDust(); vignette();
  if (mode === 'lobby') hud(K > 1.2 ? '✨ 請於上方搜尋或點選名家 ✨' : '✨ 請於上方搜尋藝術家，或點選名家標籤開啟專屬展廳 ✨');
  else hud((currentArtist.icon || '') + ' 【' + currentArtist.matched_name + '】專屬展廳');
  requestAnimationFrame(loop);
}
requestAnimationFrame(loop);
</script>
</body>
</html>
"""

game_html = (PIXEL_GAME_HTML
             .replace("__MODE__", mode_str)
             .replace("__ARTIST__", exhibit_json))

# ============================================================
# 8. 主內容：左遊戲、右資訊
# ============================================================
section_title("展廳漫遊", "電腦用方向鍵 / WASD，手機與平板可點擊地面或使用下方按鈕", anchor="gallery")

col_game, col_info = st.columns([3, 2], gap="large")

with col_game:
    if is_in_gallery:
        st.subheader(f"🏛️ 【{target_artist_data['matched_name']}】專屬古典展廳")
        st.caption("漫步於展廳中，走近牆上的掛畫（或直接點選掛畫），鑑賞真實館藏代表作！")
    else:
        st.subheader("🛋️ 古典接待大廳 (Grand Entrance Lobby)")
        st.caption("紳士漫步於古典大廳中；請於上方搜尋或點選名家標籤以開啟專屬展廳！")

    components.html(game_html, height=540)

with col_info:
    if is_in_gallery:
        st.subheader(f"🖼️ 【{target_artist_data['matched_name']}】代表作全覽")

        artworks = target_artist_data.get("artworks", [])
        if artworks:
            art_tabs = st.tabs([art["name"].split(' ')[0] for art in artworks])
            for i, tab in enumerate(art_tabs):
                with tab:
                    art = artworks[i]
                    st.markdown(
                        f'<div class="artwork-card"><img src="{art["final_src"]}" referrerpolicy="no-referrer">'
                        f'<div class="t">{art["name"]}</div><div class="d">{art["desc"]}</div></div>',
                        unsafe_allow_html=True
                    )

        st.markdown(f"### {target_artist_data['title']}")
        st.info(f"🏷️ **身份地位：** {target_artist_data['identity']}")

        tab_bio, tab_detail = st.tabs(["📜 深度生命脈絡與轉折", "🎨 傳世代表作解析與媒材"])
        with tab_bio:
            st.markdown(target_artist_data["extract"])
            st.markdown(f"[🔗 前往維基百科閱讀權威典藏文獻]({target_artist_data['link']})")
        with tab_detail:
            st.markdown(target_artist_data["representative"])
            st.divider()
            st.markdown(f"""
⏳ **活躍年代：** {target_artist_data['period']}  
🎨 **主要媒材：** {target_artist_data.get('category', '油畫 / 雕塑')}
""")
    else:
        st.subheader("🏛️ 美術館迎賓服務處")
        st.markdown("""
### 歡迎光臨跨時代數位美術館！
本館典藏文藝復興、印象派至現代主義之劃時代藝術大師與雕塑家。

#### 🎫 參觀動線說明：
1. **領取展覽門票**：請於上方 **「搜尋藝術家」** 輸入人名，或直接點選 **「熱門名家標籤」** 或流派名錄。
2. **啟程漫遊專屬展廳**：領取門票後，左側畫面將開啟該藝術家的**專屬展廳**，牆上掛滿他的代表作！
3. **深度互動鑑賞**：走近掛畫並按下 **【空白鍵】**（手機、平板可直接點選掛畫或按「鑑賞」鍵），即可放大鑑賞作品並同步解鎖其生平脈絡。
""")
        st.info("💡 試著從上方「依藝術流派瀏覽」挑選任意大師（如：**拉斐爾**、**林布蘭**、**草間彌生**、**葛飾北齋**），立即開啟專屬展廳！")

# 9. 頁尾
render_footer()
