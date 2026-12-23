import streamlit as st
import streamlit.components.v1 as components
import html as html_lib
import json
import base64
import re
from pathlib import Path

# 1. 頁面設定（必須是第一個 Streamlit 指令）
st.set_page_config(
    page_title="痕跡與靈魂｜跨時代藝術家作品與生命歷程圖譜",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

def esc(s):
    return html_lib.escape(str(s), quote=True)

# ============================================================
# 2. 全站樣式：美術館亞麻米灰、統一字體、放大內文字級
# ============================================================
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500&family=Noto+Serif+TC:wght@400;600;700&family=Inter:wght@400;500;600&family=Noto+Sans+TC:wght@300;400;500;700&display=swap');

:root {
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
st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

# ============================================================
# 3. 資料：藝術家與作品
# ============================================================
ROOT_DIR = Path(__file__).resolve().parent

@st.cache_data(show_spinner=False)
def resolve_artwork_image(keywords: tuple, fallback_url: str) -> str:
    """優先使用專案資料夾內的本地圖片（轉 Base64），找不到才用網路圖片。"""
    try:
        for file in ROOT_DIR.iterdir():
            if file.is_file():
                name = file.name.lower()
                for kw in keywords:
                    if kw.lower() in name:
                        data = file.read_bytes()
                        mime = "png" if file.suffix.lower() == ".png" else "jpeg"
                        return f"data:image/{mime};base64,{base64.b64encode(data).decode('utf-8')}"
    except Exception:
        pass
    return fallback_url

ARTISTS_DATABASE = {
    "莫內": {
        "title": "克勞德·莫內 (Claude Monet)",
        "period": "印象派奠基人 (1840–1926)",
        "category": "油畫 / 外光派印象主義",
        "identity": "印象派之父 ｜ 追逐光影與剎那時間的色彩魔法師",
        "icon": "🌸",
        "quote": "「世上沒有固定不變的色彩，只有特定瞬間的光線折射。」",
        "artworks": [
            {
                "name": "《印象·日出》 (Impression, Sunrise, 1872)",
                "keywords": ["impressi", "日出", "sunrise"],
                "desc": "印象派定名之作。以勒阿弗爾港口的迷濛晨霧與橙紅旭日，徹底打破學院派精細勾勒的傳統，開啟現代視覺革命。",
                "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/59/Monet_-_Impression%2C_Sunrise.jpg/640px-Monet_-_Impression%2C_Sunrise.jpg"
            },
            {
                "name": "《阿讓特伊雪景》 (Snow at Argenteuil, 1875)",
                "keywords": ["argente", "snow", "雪景"],
                "desc": "外光派代表名作。莫內以敏銳的色彩直覺捕捉冬天積雪上的微藍冷光與夕陽暖調，呈現出空氣中流動的真實溫度。",
                "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d4/Monet_Snow_at_Argenteuil.jpg/640px-Monet_Snow_at_Argenteuil.jpg"
            }
        ],
        "extract": (
            "### 📌 外光寫生革命與印象派誕生\n\n"
            "莫內出生於巴黎，自幼展露過人素描天賦，後師從尤金·布丹走出畫室，進入戶外大自然從事「外光寫生（En plein air）」。1874年，莫內與雷諾瓦等人舉辦獨立展覽，展出其名作《印象·日出》，遭受保守藝評家嘲諷，這群革新者反而自豪地以「印象派」為名，正式掀起近代美術史最偉大的視覺革命。\n\n"
            "### 🎨 光影的瞬間性與連作系列\n\n"
            "莫內突破了傳統繪畫以物體固有色上色的慣例，改用短促碎裂的純色筆觸直接並列在畫布上，讓色彩在觀者眼中自然融合；晚年打造睡蓮水上花園，即使飽受眼疾之苦，依然憑藉純粹色彩直覺創作超大尺幅壁畫，直接啟蒙後世抽象表現主義。"
        ),
        "representative": (
            "* **《印象·日出》 (1872)**：印象派定名之作，捕捉晨霧與光影瞬間。\n\n"
            "* **《阿讓特伊雪景》 (1875)**：外光雪景經典，呈現藍紫光影與冷冽氛圍。\n\n"
            "* **《睡蓮》系列 (1897–1926)**：長達三十餘年對吉維尼池塘的極致凝視。"
        ),
        "link": "https://zh.wikipedia.org/wiki/克洛德·莫奈"
    },
    "米開朗基羅": {
        "title": "米開朗基羅 (Michelangelo Buonarroti)",
        "period": "文藝復興全盛期 (1475–1564)",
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
        "extract": (
            "### 📌 雕刻家的靈魂與對石材的虔誠\n\n"
            "米開朗基羅出生於卡普雷塞，深受佛羅倫斯美第奇家族的人文主義薰陶。他畢生自視為「純粹的雕刻家」，認為雕刻的真諦不是塑造形體，而是將隱藏並禁錮在沉重冷硬大理石中的靈魂釋放出來。他對人體結構與肌肉張力的掌握達到神聖無比的高度。\n\n"
            "### 🗿 雄渾震撼的英雄人體美學\n\n"
            "米開朗基羅的作品充滿了強大的男性力量美感與緊繃的內在張力（Terribilità）。在教皇朱利奧二世的委託下，他歷時四年仰頭在西斯汀禮拜堂天頂獨力創作出宏偉的《創世紀》濕壁畫，將神性創生與人類痛苦抗爭的龐大場面展現得淋漓盡致；其晚年設計的聖伯多祿大殿圓頂更奠定歐洲巴洛克與古典建築的典範。"
        ),
        "representative": (
            "* **《大衛像》 (David, 1501–1504)**：文藝復興雕塑的絕對代表作，捕捉少年英雄堅定無畏的眼神。\n\n"
            "* **《聖殤》 (Pietà, 1498–1499)**：大理石雕塑的至高典範，展現超越世俗痛苦的神聖寧靜。\n\n"
            "* **《創世紀：創造亞當》 (1508–1512)**：神人指尖相碰瞬間傳遞生命的永恆經典。"
        ),
        "link": "https://zh.wikipedia.org/wiki/米开朗基罗"
    },
    "梵谷": {
        "title": "文森·梵谷 (Vincent van Gogh)",
        "period": "後印象派 (1853–1890)",
        "category": "油畫 / 後印象派表現主義",
        "identity": "現代表現主義先驅 ｜ 燃燒靈魂的悲劇巨匠",
        "icon": "🌌",
        "quote": "「我夢想著繪畫，然後我畫下了我的夢想。」",
        "artworks": [
            {
                "name": "《星夜》 (The Starry Night, 1889)",
                "keywords": ["星夜", "vangogh", "gogh", "starry"],
                "desc": "紐約現代藝術博物館藏，以旋渦天體、柏樹與靜謐小鎮展現深層的精神掙扎與超凡想像。",
                "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/ea/Van_Gogh_-_Starry_Night_-_Google_Art_Project.jpg/640px-Van_Gogh_-_Starry_Night_-_Google_Art_Project.jpg"
            }
        ],
        "extract": (
            "### 📌 坎坷生平與創作狂熱\n\n"
            "梵谷一生飽受精神疾病與孤獨折磨，但在其生命的最後十年間，以驚人的創作狂熱完成兩千餘幅作品。\n\n"
            "### 🎨 厚塗旋渦與情感表現\n\n"
            "梵谷完全顛覆了傳統寫實色彩的用法，大膽採用鮮烈的高彩度原色與厚塗技法（Impasto），開啟了20世紀現代表現主義的大門。"
        ),
        "representative": (
            "* **《星夜》 (1889)**：超凡旋渦星雲與生命探索。\n\n"
            "* **《向日葵》系列 (1888–1889)**：金黃色調歌頌陽光與生命力。"
        ),
        "link": "https://zh.wikipedia.org/wiki/文森特·梵高"
    },
    "達文西": {
        "title": "李奧納多·達文西 (Leonardo da Vinci)",
        "period": "文藝復興全盛期 (1452–1519)",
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
        "extract": (
            "### 📌 托斯卡尼的私生子與全方位的求知狂熱\n\n"
            "達文西跨越解剖學、工程學、流體力學、光學與建築，被譽為人類史上最博學全才。\n\n"
            "### 🎨 革命性技法：暈塗法與空氣透視\n\n"
            "發明微透明層次暈塗消除硬邊輪廓，以漸層模糊描摹遠方山巒，創造震撼的立體深度。"
        ),
        "representative": (
            "* **《蒙娜麗莎》 (約1503–1519)**：暈塗法的巔峰之作。\n\n"
            "* **《最後的晚餐》 (1495–1498)**：嚴格單點透視與瞬間戲劇張力。"
        ),
        "link": "https://zh.wikipedia.org/wiki/列奥纳多·达·芬奇"
    },
    "畢卡索": {
        "title": "巴勃羅·畢卡索 (Pablo Picasso)",
        "period": "現代立體派 (1881–1973)",
        "category": "油畫 / 拼貼 / 雕塑 / 現代主義",
        "identity": "立體主義創始人 ｜ 20世紀現代藝術最多產的天才巨擘",
        "icon": "🧩",
        "quote": "「每個孩子都是藝術家，問題在於長大後如何保持。」",
        "artworks": [
            {
                "name": "《格爾尼卡》 (Guernica, 1937)",
                "keywords": ["格爾尼卡", "picasso", "guernica"],
                "desc": "黑白灰純色調鋪陳的史詩級反戰名作，描繪西班牙內戰平民慘遭轟炸的巨大悲鳴。",
                "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b8/Guernica_reproduction_at_the_UN.jpg/640px-Guernica_reproduction_at_the_UN.jpg"
            }
        ],
        "extract": (
            "### 📌 神童早慧與風格變奏\n\n"
            "徹底打破自文藝復興以來的單點透視，將物體解構、旋轉並置在同一畫布上。\n\n"
            "### 🕊️ 人文關懷與永恆傳奇\n\n"
            "以強烈的反戰精神創作《格爾尼卡》，展現藝術家作為時代良心的力量。"
        ),
        "representative": (
            "* **《格爾尼卡》 (1937)**：反戰立體主義史詩。\n\n"
            "* **《亞維農的少女》 (1907)**：立體主義開山之作。"
        ),
        "link": "https://zh.wikipedia.org/wiki/巴勃罗·毕加索"
    }
}

YEAR_RE = re.compile(r"約?\d{3,4}(?:[–-]\d{2,4})?")

def build_works():
    works = []
    for key, a in ARTISTS_DATABASE.items():
        for art in a["artworks"]:
            years = YEAR_RE.findall(art["name"])
            works.append({
                "artist": key,
                "title": art["name"].split(" (")[0].strip(),
                "year": years[-1] if years else "",
                "desc": art["desc"],
                "src": resolve_artwork_image(tuple(art.get("keywords", [])), art.get("url", "")),
                "name": art["name"],
            })
    return works

WORKS = build_works()

# ============================================================
# 4. 狀態
# ============================================================
if "current_artist" not in st.session_state:
    st.session_state.current_artist = ""

def select_artist(name):
    st.session_state.current_artist = name

sel = st.session_state.current_artist if st.session_state.current_artist in ARTISTS_DATABASE else ""

# ============================================================
# 5. 導覽列與 Hero
# ============================================================
st.markdown(
    '<div class="site-nav">'
    '<a class="brand" href="#top">Art Museum<small>數位美術館</small></a>'
    '<nav><a href="#exhibition">展覽</a><a href="#collection">作品集</a>'
    '<a class="hide-sm" href="#immersive">虛擬漫遊</a><a href="#about">關於我們</a></nav>'
    '</div>',
    unsafe_allow_html=True,
)

feat = WORKS[0]
st.markdown(
    '<div id="top" class="anchor"></div>'
    '<section class="hero"><div class="hero-in">'
    '<div class="hero-text">'
    '<div class="eyebrow">Curated Exhibition ｜ 2026</div>'
    '<h1>痕跡與靈魂</h1>'
    '<p class="sub">跨時代全球藝術家作品與生命歷程互動圖譜</p>'
    '<p class="lede">從文藝復興的大理石到印象派的晨霧，從吉維尼的睡蓮池到星夜下的柏樹。'
    '本展以跨越數個世紀的藝術家為線索，將作品與生命歷程並置，邀請你在安靜的展廳裡，慢慢看見創作者留下的痕跡與靈魂。</p>'
    '<a class="ghost-btn" href="#collection">進入作品集 &nbsp;→</a>'
    '</div>'
    '<div class="hero-art"><div class="frame">'
    f'<img src="{esc(feat["src"])}" alt="{esc(feat["title"])}" referrerpolicy="no-referrer">'
    '</div>'
    f'<div class="cap"><b>{esc(feat["title"])}</b>{esc(feat["artist"])}｜{esc(feat["year"])}</div>'
    '</div>'
    '</div></section>',
    unsafe_allow_html=True,
)

# ============================================================
# 6. 展覽：選擇藝術家
# ============================================================
st.markdown(
    '<div id="exhibition" class="anchor"></div>'
    '<div class="sec"><div class="eyebrow">Exhibition</div>'
    '<div class="sec-title">選擇一位藝術家</div>'
    '<p class="sec-sub">點選名字聚焦單一藝術家的展覽，並閱讀他的生命歷程；選回「全部」可瀏覽完整作品集。</p></div>',
    unsafe_allow_html=True,
)
st.write("")

try:
    filter_box = st.container(key="filters")
except TypeError:
    filter_box = st.container()

with filter_box:
    names = list(ARTISTS_DATABASE.keys())
    cols = st.columns([1] * (len(names) + 1) + [2])
    cols[0].button("全部", key="f_all", type="primary" if not sel else "secondary",
                   on_click=select_artist, args=("",), use_container_width=True)
    for i, n in enumerate(names):
        cols[i + 1].button(n, key=f"f_{n}", type="primary" if sel == n else "secondary",
                           on_click=select_artist, args=(n,), use_container_width=True)

if sel:
    a = ARTISTS_DATABASE[sel]
    st.write("")
    c1, c2 = st.columns([2, 3], gap="large")
    with c1:
        st.markdown(
            '<div class="artist-head">'
            f'<div class="eyebrow">{esc(a["period"])}</div>'
            f'<h2>{esc(a["title"])}</h2>'
            f'<div class="identity">{esc(a["identity"])}｜{esc(a["category"])}</div>'
            f'<div class="quote">{esc(a["quote"])}</div>'
            f'<a class="text-link" href="{esc(a["link"])}" target="_blank" rel="noopener">在維基百科閱讀更多 ↗</a>'
            '</div>',
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(re.sub(r"^(#+)\s*[^\w\s#]+\s*", r"\1 ", a["extract"], flags=re.M))
        st.markdown('<div class="mini-title">Selected Works ｜ 代表作品</div>', unsafe_allow_html=True)
        st.markdown(a["representative"])

# ============================================================
# 7. 作品集：CSS Grid 卡片
# ============================================================
shown = [w for w in WORKS if not sel or w["artist"] == sel]

def work_card(w):
    meta = esc(w["artist"]) + (f"｜{esc(w['year'])}" if w["year"] else "")
    return (
        '<div class="work-card">'
        '<div class="work-media">'
        f'<img src="{esc(w["src"])}" alt="{esc(w["title"])}" loading="lazy" referrerpolicy="no-referrer">'
        f'<div class="work-over">{esc(w["desc"])}</div>'
        '</div>'
        f'<div class="work-label"><div class="t">{esc(w["title"])}</div><div class="m">{meta}</div></div>'
        '</div>'
    )

st.markdown(
    '<div id="collection" class="anchor"></div>'
    '<div class="sec"><div class="eyebrow">Collection</div>'
    f'<div class="sec-title">{"作品集" if not sel else esc(sel) + "｜作品集"}</div></div>'
    f'<div class="grid-head"><span>{len(shown)} Works</span><span>Hover for details</span></div>'
    '<div class="gallery-grid">' + "".join(work_card(w) for w in shown) + '</div>',
    unsafe_allow_html=True,
)

# ============================================================
# 8. 虛擬漫遊（互動展廳：字體與主站統一）
# ============================================================
PIXEL_GAME_HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@500;700&family=Noto+Sans+TC:wght@400;500;700&display=swap" rel="stylesheet">
<style>
    html, body { margin:0; padding:0; background:transparent; overflow:hidden; width:100%;
           font-family:'Noto Sans TC','Noto Serif TC',sans-serif; user-select:none; -webkit-user-select:none;
           -webkit-tap-highlight-color:transparent; outline:none; }
    #game-box { position:absolute; top:10px; left:0; width:660px; height:520px; border-radius:14px; overflow:hidden;
                border:1px solid rgba(26,26,26,.18); background:#1b2630; cursor:pointer;
                transform-origin:0 0; touch-action:manipulation;
                box-shadow:0 24px 60px rgba(0,0,0,.28); }
    canvas { display:block; }
    #guide-bar { position:absolute; top:12px; left:12px; background:rgba(20,28,35,.72); color:#E2E1B5;
                 padding:6px 14px; border-radius:20px; font-size:calc(13px * var(--k, 1));
                 border:1px solid rgba(185,217,246,.4); pointer-events:none; letter-spacing:.5px;
                 backdrop-filter:blur(6px); max-width:620px; box-sizing:border-box; }
    #interact-prompt { position:absolute; display:none; color:#fff; background:rgba(170,93,76,.95);
                       border:1.5px solid #f1e3b0; padding:5px 14px; border-radius:20px;
                       font-size:calc(13px * var(--k, 1)); pointer-events:none;
                       transform:translate(-50%,-100%); white-space:nowrap;
                       box-shadow:0 6px 18px rgba(0,0,0,.6); animation:bounce .8s infinite alternate; }
    @keyframes bounce { from { margin-top:0; } to { margin-top:-6px; } }
    @keyframes pop { from { opacity:0; transform:translate(-50%,-46%) scale(.94); } to { opacity:1; transform:translate(-50%,-50%) scale(1); } }

    /* 觸控控制鍵（手機、平板自動顯示） */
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

    /* 作品視窗 */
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
    .modal-info h3 { margin:0 0 6px 0; padding-right:26px; color:#B9D9F6; font-size:19px;
                     font-family:'Noto Serif TC',serif; font-weight:700; line-height:1.4; }
    .period-tag { display:inline-block; background:#AA5D4C; color:#fff; padding:2px 10px; border-radius:20px;
                  font-size:12.5px; margin-bottom:8px; }
    .quote { font-size:14.5px; line-height:1.7; color:#E2E1B5; border-left:3px solid #AA5D4C;
             padding:4px 0 4px 12px; margin:6px 0 8px 0; font-family:'Noto Serif TC',serif; }
    #modal-desc { font-size:14px; color:#c9c39a; line-height:1.75; }
    .nav-dots { display:flex; gap:6px; margin-top:10px; flex-wrap:wrap; }
    .nav-btn { background:transparent; color:#E2E1B5; border:1px solid rgba(185,217,246,.5); padding:5px 14px;
               font-size:13px; border-radius:20px; cursor:pointer; font-family:inherit; }
    .nav-btn.on, .nav-btn:hover { background:#AA5D4C; border-color:#AA5D4C; color:#fff; }
    .close-hint { margin-top:12px; text-align:right; font-size:12px; color:#B7B082; }
    @media (max-width:560px) {
        #rpg-modal { padding:14px 14px 12px 14px; }
        .modal-body { flex-direction:column; gap:10px; align-items:stretch; }
        .modal-img-box { flex:0 0 auto; width:100%; height:150px; box-sizing:border-box; }
        .modal-info h3 { font-size:17px; }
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
const SERIF = '"Noto Serif TC","Noto Sans TC",serif';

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

/* ---------- 響應式版面 ---------- */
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
    ? (mode === 'gallery' ? '🚶 點地面或按下方按鈕移動 ｜ 點掛畫鑑賞' : '🏛️ 接待大廳 ｜ 請於上方選擇藝術家')
    : (mode === 'gallery' ? '🚶 方向鍵 / WASD 或點擊地面移動 ｜ 走近掛畫按空白鍵' : '🏛️ 接待大廳 ｜ 請於上方選擇藝術家（先點一下畫面）');
}
window.addEventListener('resize', layout);
layout();

/* ---------- 小工具 ---------- */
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

/* ---------- 牆面 ---------- */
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

/* ---------- 地板 ---------- */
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

/* ---------- 擺設 ---------- */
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

/* ---------- 紳士 ---------- */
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

/* ---------- 灰塵光點、暗角、底部標示 ---------- */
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

/* ---------- 互動 ---------- */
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
  if (mode === 'lobby') hud(K > 1.2 ? '✨ 請於上方選擇藝術家 ✨' : '✨ 請於上方選擇一位藝術家，開啟專屬展廳 ✨');
  else hud((currentArtist.icon || '') + ' 【' + currentArtist.matched_name + '】專屬展廳');
  requestAnimationFrame(loop);
}
requestAnimationFrame(loop);
</script>
</body>
</html>
"""

if sel:
    a = ARTISTS_DATABASE[sel]
    exhibit = {
        "matched_name": sel, "icon": a["icon"], "period": a["period"], "quote": a["quote"],
        "artworks": [{"name": w["name"], "desc": w["desc"], "final_src": w["src"]} for w in WORKS if w["artist"] == sel],
    }
    mode_str, exhibit_json = "gallery", json.dumps(exhibit, ensure_ascii=False)
else:
    mode_str, exhibit_json = "lobby", "{}"

game_html = PIXEL_GAME_HTML.replace("__MODE__", mode_str).replace("__ARTIST__", exhibit_json)

st.markdown(
    '<div id="immersive" class="anchor"></div>'
    '<div class="sec"><div class="eyebrow">Immersive Walk</div>'
    '<div class="sec-title">虛擬漫遊</div>'
    '<p class="sec-sub">以像素導覽走進展廳。電腦可用方向鍵或 WASD 移動，走近掛畫按空白鍵；手機與平板可直接點擊地面，或使用畫面下方的按鈕。'
    + ('' if sel else '請先於上方選擇一位藝術家，即可進入他的專屬展廳。') + '</p></div>',
    unsafe_allow_html=True,
)
st.write("")
components.html(game_html, height=540)

# ============================================================
# 9. 關於我們與頁尾
# ============================================================
st.markdown(
    '<div id="about" class="anchor"></div>'
    '<div class="sec"><div class="eyebrow">About</div><div class="sec-title">關於我們</div></div>'
    '<div class="about">'
    '<div><p style="color:#1A1A1A;font-family:var(--serif);font-size:1.35rem;line-height:1.7;">'
    '讓經典作品與創作者的生命故事，在同一個空間裡相遇。</p></div>'
    '<div><p>本平台為教學與研究用途之數位藝術圖譜，結合作品展示、生命歷程與互動式虛擬展廳，讓使用者能以更貼近實體美術館的方式認識藝術家。</p>'
    '<p>作品圖片與文字資料參考自維基百科與維基共享資源（Wikimedia Commons），僅供學習與非商業用途。</p></div>'
    '</div>'
    '<div class="site-footer"><div class="in">'
    '<div><div class="b">Art Museum</div><p>跨時代全球藝術家作品與生命歷程互動圖譜<br>© 2026 All rights reserved.</p></div>'
    '<div><a href="#exhibition">展覽</a><a href="#collection">作品集</a><a href="#immersive">虛擬漫遊</a><a href="#about">關於我們</a></div>'
    '</div></div>',
    unsafe_allow_html=True,
)
