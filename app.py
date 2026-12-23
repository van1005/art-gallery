import streamlit as st
import html as html_lib
import base64
from datetime import datetime

# 1. 頁面設定（必須是第一個 Streamlit 指令）
st.set_page_config(
    page_title="痕跡與靈魂｜藝術創作者交流與委託媒合平台",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

def esc(s):
    return html_lib.escape(str(s), quote=True)

# ============================================================
# 2. 全站樣式：延續美術館亞麻米灰、統一字體、清晰放大字級
# ============================================================
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500&family=Noto+Serif+TC:wght@400;600;700&family=Inter:wght@400;500;600&family=Noto+Sans+TC:wght@300;400;500;700&display=swap');

:root {
  --bg: #EFECE6;
  --band: #E6E2DA;
  --card: #F8F6F2;
  --ink: #1A1A1A;
  --ink-2: #3F3E3A;
  --mute: #6E6C66;
  --line: #D5D0C6;
  --accent: #8C3B2E;
  --accent-soft: rgba(140, 59, 46, 0.1);
  --pad: clamp(20px, 5vw, 72px);
  --nav-h: 68px;
  --serif: 'Playfair Display', 'Noto Serif TC', 'Songti TC', serif;
  --sans: 'Inter', 'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif;
  color-scheme: light;
}

/* 隱藏 Streamlit 預設工具列 */
#MainMenu, footer, header[data-testid="stHeader"], [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"], [data-testid="stSidebar"],
[data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"],
[data-testid="stAppDeployButton"], .stDeployButton, [class*="viewerBadge"],
[data-testid="stHeaderActionElements"] {
  display: none !important;
}
header { background: transparent !important; height: 0 !important; }

/* 全站背景與統一字體 */
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
  background: var(--bg) !important;
  color: var(--ink) !important;
  font-family: var(--sans) !important;
  overflow-x: hidden;
}
.stApp p, .stApp li, .stApp span, .stApp div, .stApp a, .stApp button,
.stApp label, .stApp input, .stApp textarea, .stApp select {
  font-family: var(--sans) !important;
}
.block-container, [data-testid="stMainBlockContainer"] {
  max-width: 1320px !important;
  padding: 0 var(--pad) 64px var(--pad) !important;
}

/* 頂部品牌列 */
.top-brand {
  width: 100vw; position: relative; left: 50%; margin-left: -50vw;
  background: rgba(239, 236, 230, 0.95);
  border-bottom: 1px solid var(--line);
  padding: 18px var(--pad);
  box-sizing: border-box;
  display: flex; justify-content: space-between; align-items: center;
}
.top-brand .logo {
  font-family: var(--serif) !important; font-weight: 700; font-size: 1.35rem;
  letter-spacing: .12em; color: var(--ink);
}
.top-brand .logo small {
  font-family: var(--sans) !important; font-weight: 400; font-size: .9rem;
  color: var(--mute); margin-left: 12px; letter-spacing: .14em;
}
.top-brand .badge-top {
  font-size: .85rem; color: var(--accent); background: var(--accent-soft);
  padding: 5px 14px; border-radius: 99px; font-weight: 500;
}

/* Hero */
.hero-box {
  padding: 44px 0 28px 0;
  border-bottom: 1px solid var(--line);
  margin-bottom: 24px;
}
.eyebrow {
  font-size: .85rem !important; letter-spacing: .24em; text-transform: uppercase;
  color: var(--mute); font-weight: 500;
}
.hero-box h1 {
  font-family: var(--serif) !important; font-weight: 700 !important;
  font-size: clamp(2.2rem, 4.5vw, 3.6rem) !important; color: var(--ink) !important;
  margin: 10px 0 12px 0 !important; line-height: 1.2 !important;
}
.hero-box p {
  font-size: 1.12rem !important; color: var(--ink-2) !important;
  max-width: 760px; line-height: 1.85 !important; margin: 0;
}

/* 導覽 Tabs 美化 */
.stTabs [data-baseweb="tab-list"] {
  gap: 10px;
  border-bottom: 1px solid var(--line);
  padding-bottom: 8px;
  margin-bottom: 24px;
  flex-wrap: wrap;
}
.stTabs [data-baseweb="tab"] {
  background: transparent;
  border: 1px solid transparent;
  border-radius: 8px;
  padding: 10px 20px;
  font-size: 1.02rem !important;
  font-weight: 500;
  color: var(--ink-2);
}
.stTabs [aria-selected="true"] {
  background: var(--ink) !important;
  color: var(--bg) !important;
}
.stTabs [data-baseweb="tab-highlight"] {
  display: none;
}

/* 卡片樣式 */
.ui-card {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 22px 24px;
  margin-bottom: 18px;
  transition: box-shadow .25s ease, transform .25s ease;
}
.ui-card:hover {
  box-shadow: 0 12px 28px rgba(26, 26, 26, 0.08);
}
.ui-card h3 {
  font-family: var(--serif) !important; font-size: 1.35rem !important;
  color: var(--ink) !important; margin: 0 0 8px 0 !important; font-weight: 600 !important;
}
.ui-card p {
  font-size: 1.05rem !important; line-height: 1.8 !important; color: var(--ink-2) !important;
  margin: 0 0 10px 0 !important;
}
.tag {
  display: inline-block; font-size: .85rem !important; padding: 3px 10px;
  border-radius: 99px; background: var(--band); color: var(--ink-2);
  margin: 0 6px 6px 0; border: 1px solid var(--line);
}
.tag-accent {
  background: var(--accent-soft); color: var(--accent); border-color: rgba(140,59,46,.25);
  font-weight: 500;
}
.tag-dark {
  background: var(--ink); color: var(--bg); border-color: var(--ink);
}
.meta-row {
  font-size: .92rem !important; color: var(--mute); margin-bottom: 10px;
}

/* 估價結果大字框 */
.price-box {
  background: var(--ink);
  color: var(--bg);
  border-radius: 14px;
  padding: 28px 26px;
  text-align: center;
}
.price-box .lbl { font-size: .95rem; letter-spacing: .16em; color: #CFCDC6; }
.price-box .num {
  font-family: var(--serif) !important; font-size: 2.6rem; font-weight: 700;
  color: #F8F6F2; margin: 10px 0;
}
.price-box .range { font-size: 1rem; color: #D5D0C6; }

/* 區塊標題 */
.sec-h {
  font-family: var(--serif) !important; font-size: 1.75rem !important;
  font-weight: 600 !important; color: var(--ink) !important; margin: 6px 0 4px 0 !important;
}
.sec-p { font-size: 1.05rem !important; color: var(--ink-2) !important; margin-bottom: 18px; }

/* Streamlit 元件文字放大 */
.stMarkdown p, .stMarkdown li {
  font-size: 1.05rem !important; line-height: 1.8 !important; color: var(--ink-2);
}
.stButton > button {
  border-radius: 8px;
  font-size: .96rem !important;
  padding: .5rem 1.1rem;
  border: 1px solid var(--ink);
  transition: all .2s ease;
}
.stButton > button[kind="primary"], .stButton > button[data-testid="stBaseButton-primary"] {
  background: var(--ink); color: var(--bg); border-color: var(--ink);
}
.stButton > button[kind="primary"]:hover, .stButton > button[data-testid="stBaseButton-primary"]:hover {
  background: #333;
}
.stExpander {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 10px;
}

/* Footer */
.site-footer {
  width: 100vw; position: relative; left: 50%; margin-left: -50vw; margin-top: 64px;
  background: #1A1A1A; color: #CFCDC6; padding: 40px var(--pad); box-sizing: border-box;
  display: flex; justify-content: space-between; flex-wrap: wrap; gap: 20px;
}
.site-footer p { margin: 6px 0 0 0; font-size: .92rem !important; color: #A9A79F; }
"""
st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

# ============================================================
# 3. 初始化示範資料（Session State）
# ============================================================
def init_state():
    if "posts" not in st.session_state:
        st.session_state.posts = [
            {
                "id": 1,
                "author_code": "匿名創作者 #A204",
                "title": "凌晨三點的港邊霧氣",
                "category": "插畫 / 數位繪畫",
                "tags": ["光影練習", "尋求建議", "氛圍"],
                "content": "第一次嘗試只用三個低彩度色階去疊出空間感，覺得前景的船身好像太搶戲了，想聽聽大家對構圖和明暗的建議。",
                "img": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/59/Monet_-_Impression%2C_Sunrise.jpg/640px-Monet_-_Impression%2C_Sunrise.jpg",
                "likes": 24,
                "ratings": [4.5, 5.0, 4.0],
                "comments": [
                    {"by": "匿名 #C118", "text": "水面倒影的筆觸很有呼吸感！可以把前景船隻的邊緣稍微虛化。"},
                    {"by": "匿名 #K092", "text": "色溫對比很舒服，橘色點綴得剛剛好。"},
                ],
                "time": "2026-12-22 23:40",
                "mine": False,
            },
            {
                "id": 2,
                "author_code": "匿名創作者 #B771",
                "title": "雪地街道色彩實驗",
                "category": "油畫 / 傳統媒材",
                "tags": ["色彩", "外光派", "作品分享"],
                "content": "過去總習慣用純白畫雪，這次強迫自己觀察陰影裡的紫藍和暖灰，成品比預期更有冬天的空氣感。",
                "img": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d4/Monet_Snow_at_Argenteuil.jpg/640px-Monet_Snow_at_Argenteuil.jpg",
                "likes": 19,
                "ratings": [5.0, 4.5],
                "comments": [
                    {"by": "匿名 #M305", "text": "路上的冷暖交界處理得很細膩！"},
                ],
                "time": "2026-12-21 15:12",
                "mine": False,
            },
        ]

    if "collabs" not in st.session_state:
        st.session_state.collabs = [
            {
                "id": 101,
                "title": "獨立音樂 EP《夜霧》封面與動態視覺聯名",
                "owner": "林語辰（音樂製作）",
                "need_skills": ["插畫", "動態設計", "排版"],
                "terms": "非商用宣傳共同署名，串流收益分潤 7:3（音樂:視覺）",
                "division": "我方提供完整 4 首 Demo 與情緒板；合作者負責主視覺與 15 秒循環動畫。",
                "status": "招募中",
                "progress": 20,
                "applicants": ["陳昱廷（插畫）"],
            },
            {
                "id": 102,
                "title": "奇幻短篇小說集 × 黑白版畫插圖企劃",
                "owner": "沈致遠（文字創作）",
                "need_skills": ["插畫", "版畫", "書籍裝幀"],
                "terms": "預計明年參加獨立出版展，印刷成本共同分攤、販售收益均分",
                "division": "文字 3 萬字已定稿，徵求 6 幅章節插圖與封面設計。",
                "status": "進行中",
                "progress": 55,
                "applicants": ["周品希（版畫/插畫）"],
            },
        ]

    if "commissions" not in st.session_state:
        st.session_state.commissions = [
            {
                "id": 201,
                "title": "YT 頻道常駐人物頭像與 Banner",
                "client": "日和科技頻道",
                "style": "日系清透",
                "budget_min": 4000,
                "budget_max": 7500,
                "usage": "商用",
                "deadline": "2027-01-20",
                "detail": "需要一組半身角色立繪（含 3 個表情差分）及 16:9 頻道橫幅，色調偏柔和米白與藍灰。",
                "status": "待接案",
                "progress": 0,
                "applicants": [],
                "messages": [
                    {"sender": "委託者", "text": "您好！歡迎附上作品集與預估工期申請接案。"}
                ],
            },
            {
                "id": 202,
                "title": "個人小說封面（古風水彩氛圍）",
                "client": "蘇念",
                "style": "厚塗 / 水彩",
                "budget_min": 3000,
                "budget_max": 5000,
                "usage": "非商用",
                "deadline": "2027-02-05",
                "detail": "直式 B6 尺寸，主角背影立於石橋上，遠方有薄霧與燈籠，希望保留上方書名排版留白。",
                "status": "草圖階段",
                "progress": 30,
                "applicants": ["張晏齊（水彩插畫）"],
                "messages": [
                    {"sender": "委託者", "text": "希望橋身再往右偏一點，留出更多霧氣空間。"},
                    {"sender": "藝術家", "text": "收到！明天晚上會更新第二版構圖草圖。"},
                ],
            },
        ]

init_state()

# ============================================================
# 4. 頁首與主視覺
# ============================================================
st.markdown(
    '<div class="top-brand">'
    '<div class="logo">TRACE &amp; SOUL<small>藝術創作者交流與委託媒合平台</small></div>'
    '<div class="badge-top">創作者社群 BETA</div>'
    '</div>'
    '<div class="hero-box">'
    '<div class="eyebrow">Creator Community · Collaboration · Commission</div>'
    '<h1>讓創作被看見，讓合作自然發生</h1>'
    '<p>結合<strong>匿名投稿交流</strong>、<strong>跨領域聯名合作</strong>、'
    '<strong>透明委託估價</strong>與<strong>案件媒合追蹤</strong>。'
    '無論你想匿名尋求建議、尋找企劃夥伴，或是精準對接委託與報價，都在這裡完成。</p>'
    '</div>',
    unsafe_allow_html=True,
)

# ============================================================
# 5. 四大核心功能分頁
# ============================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "🎭 匿名投稿",
    "🤝 聯名合作媒合",
    "🧮 委託估價系統",
    "📋 委託需求媒合",
])

# ------------------------------------------------------------
# 功能 1：匿名投稿
# ------------------------------------------------------------
with tab1:
    st.markdown('<div class="sec-h">匿名投稿交流牆</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-p">不必公開真實身分，也能安心分享作品草稿、創作理念與尋求同好建議。</div>', unsafe_allow_html=True)

    with st.expander("＋ 發布新的匿名投稿", expanded=False):
        with st.form("new_post_form", clear_on_submit=True):
            c1, c2 = st.columns([2, 1])
            p_title = c1.text_input("作品／貼文標題", placeholder="例如：第一次嘗試厚塗光影，求建議")
            p_cat = c2.selectbox("作品分類", ["插畫 / 數位繪畫", "油畫 / 傳統媒材", "3D / 動態設計", "雕塑 / 手作", "概念設計"])
            p_tags = st.text_input("標籤（以逗號分隔）", placeholder="例如：尋求建議, 構圖, 色彩")
            p_content = st.text_area("創作理念或想詢問的問題", height=100)
            p_img_url = st.text_input("作品圖片網址（選填）", placeholder="https://...")
            p_upload = st.file_uploader("或直接上傳圖片（JPG / PNG）", type=["jpg", "jpeg", "png"])
            submit_post = st.form_submit_button("匿名發布", type="primary")

            if submit_post:
                if not p_title.strip() or not p_content.strip():
                    st.warning("請填寫標題與內容喔！")
                else:
                    img_src = p_img_url.strip()
                    if p_upload is not None:
                        b64 = base64.b64encode(p_upload.getvalue()).decode("utf-8")
                        mime = "png" if p_upload.name.lower().endswith(".png") else "jpeg"
                        img_src = f"data:image/{mime};base64,{b64}"
                    new_id = max([x["id"] for x in st.session_state.posts], default=0) + 1
                    st.session_state.posts.insert(0, {
                        "id": new_id,
                        "author_code": f"匿名創作者 #U{100 + new_id}",
                        "title": p_title.strip(),
                        "category": p_cat,
                        "tags": [t.strip() for t in p_tags.split(",") if t.strip()] or ["交流"],
                        "content": p_content.strip(),
                        "img": img_src,
                        "likes": 0,
                        "ratings": [],
                        "comments": [],
                        "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                        "mine": True,
                    })
                    st.success("已匿名發布！")
                    st.rerun()

    # 篩選列
    f1, f2 = st.columns([1, 2])
    sel_cat = f1.selectbox("依分類篩選", ["全部", "插畫 / 數位繪畫", "油畫 / 傳統媒材", "3D / 動態設計", "雕塑 / 手作", "概念設計"], key="post_filter_cat")
    search_tag = f2.text_input("搜尋關鍵字或標籤", placeholder="輸入例如：光影、色彩、尋求建議", key="post_search")

    filtered_posts = [
        p for p in st.session_state.posts
        if (sel_cat == "全部" or p["category"] == sel_cat)
        and (not search_tag or search_tag.lower() in (p["title"] + p["content"] + " ".join(p["tags"])).lower())
    ]

    if not filtered_posts:
        st.info("目前沒有符合條件的投稿。")

    for p in filtered_posts:
        avg_rate = f"{sum(p['ratings'])/len(p['ratings']):.1f}" if p["ratings"] else "尚無評分"
        tags_html = "".join(f'<span class="tag">#{esc(t)}</span>' for t in p["tags"])
        st.markdown(
            f'<div class="ui-card">'
            f'<div class="meta-row">{esc(p["author_code"])} ｜ {esc(p["category"])} ｜ {esc(p["time"])}</div>'
            f'<h3>{esc(p["title"])}</h3>'
            f'<p>{esc(p["content"])}</p>'
            f'<div>{tags_html}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
        col_img, col_act = st.columns([1.2, 2])
        with col_img:
            if p["img"]:
                st.image(p["img"], use_container_width=True)
        with col_act:
            b1, b2, b3 = st.columns([1, 1.5, 1])
            if b1.button(f"❤️ 按讚 ({p['likes']})", key=f"like_{p['id']}"):
                p["likes"] += 1
                st.rerun()
            b2.markdown(f"**平均評價：** ⭐ {avg_rate}（{len(p['ratings'])} 人評分）")
            if p["mine"] and b3.button("🗑️ 刪除", key=f"del_{p['id']}"):
                st.session_state.posts = [x for x in st.session_state.posts if x["id"] != p["id"]]
                st.rerun()

            r_col, rb_col = st.columns([2, 1])
            rate_val = r_col.slider("給予匿名評價", 1.0, 5.0, 4.5, 0.5, key=f"rate_val_{p['id']}")
            if rb_col.button("送出評分", key=f"rate_btn_{p['id']}"):
                p["ratings"].append(rate_val)
                st.rerun()

            with st.expander(f"💬 匿名討論串（{len(p['comments'])} 則留言）"):
                for cm in p["comments"]:
                    st.markdown(f"**{esc(cm['by'])}：** {esc(cm['text'])}")
                new_cm = st.text_input("留下匿名回饋", key=f"cm_in_{p['id']}", placeholder="寫下你的建議或鼓勵...")
                if st.button("送出留言", key=f"cm_btn_{p['id']}") and new_cm.strip():
                    p["comments"].append({"by": "匿名訪客", "text": new_cm.strip()})
                    st.rerun()
        st.markdown("---")

# ------------------------------------------------------------
# 功能 2：聯名合作媒合
# ------------------------------------------------------------
with tab2:
    st.markdown('<div class="sec-h">跨領域聯名合作媒合</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-p">插畫、音樂、文字、版畫與動態設計——發布企劃，設定合作條件與分工，一起完成作品。</div>', unsafe_allow_html=True)

    with st.expander("＋ 發布新的聯名合作企劃", expanded=False):
        with st.form("new_collab_form", clear_on_submit=True):
            c_title = st.text_input("企劃名稱", placeholder="例如：獨立遊戲概念美術 × 配樂合作")
            c_owner = st.text_input("發起人與你的專長", placeholder="例如：王小明（劇本企劃）")
            c_skills = st.multiselect("徵求的合作專長", ["插畫", "動態設計", "排版", "音樂製作", "文字創作", "版畫", "3D 建模", "書籍裝幀"])
            c_terms = st.text_input("合作條件（署名／分潤／展演規劃）", placeholder="例如：共同署名，販售收益 5:5")
            c_div = st.text_area("雙方分工說明", height=90)
            submit_collab = st.form_submit_button("發布企劃", type="primary")
            if submit_collab and c_title.strip() and c_owner.strip():
                new_cid = max([x["id"] for x in st.session_state.collabs], default=100) + 1
                st.session_state.collabs.insert(0, {
                    "id": new_cid,
                    "title": c_title.strip(),
                    "owner": c_owner.strip(),
                    "need_skills": c_skills or ["跨領域"],
                    "terms": c_terms.strip() or "私訊協議",
                    "division": c_div.strip() or "待討論",
                    "status": "招募中",
                    "progress": 10,
                    "applicants": [],
                })
                st.success("聯名企劃已發布！")
                st.rerun()

    skill_filter = st.text_input("搜尋創作者或專長關鍵字", placeholder="輸入例如：插畫、版畫、音樂", key="collab_search")
    for cb in st.session_state.collabs:
        hay = cb["title"] + cb["owner"] + " ".join(cb["need_skills"]) + cb["division"]
        if skill_filter and skill_filter.lower() not in hay.lower():
            continue
        skills_html = "".join(f'<span class="tag tag-accent">{esc(s)}</span>' for s in cb["need_skills"])
        st.markdown(
            f'<div class="ui-card">'
            f'<div class="meta-row">發起人：{esc(cb["owner"])} ｜ <span class="tag tag-dark">{esc(cb["status"])}</span></div>'
            f'<h3>{esc(cb["title"])}</h3>'
            f'<div>{skills_html}</div>'
            f'<p><strong>合作條件：</strong>{esc(cb["terms"])}</p>'
            f'<p><strong>分工設定：</strong>{esc(cb["division"])}</p>'
            f'</div>',
            unsafe_allow_html=True,
        )
        cc1, cc2 = st.columns([2, 1])
        with cc1:
            st.caption(f"目前合作進度：{cb['progress']}%")
            st.progress(cb["progress"] / 100)
            st.markdown(f"**已申請／參與名單：** {'、'.join(cb['applicants']) if cb['applicants'] else '尚無人申請'}")
        with cc2:
            app_name = st.text_input("你的暱稱與專長", key=f"cb_app_{cb['id']}", placeholder="例如：陳小華（動態）")
            if st.button("送出合作申請", key=f"cb_btn_{cb['id']}") and app_name.strip():
                cb["applicants"].append(app_name.strip())
                st.success("已送出申請！")
                st.rerun()
            new_prog = st.slider("更新進度 (%)", 0, 100, cb["progress"], 10, key=f"cb_prog_{cb['id']}")
            if new_prog != cb["progress"]:
                cb["progress"] = new_prog
                cb["status"] = "已完成" if new_prog == 100 else ("進行中" if new_prog > 20 else "招募中")
                st.rerun()
        st.markdown("---")

# ------------------------------------------------------------
# 功能 3：委託估價系統
# ------------------------------------------------------------
with tab3:
    st.markdown('<div class="sec-h">委託報價即時試算</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-p">協助委託者掌握合理預算，也讓創作者能建立透明、一致的報價標準。</div>', unsafe_allow_html=True)

    left, right = st.columns([1.35, 1], gap="large")
    with left:
        work_type = st.selectbox("1. 選擇作品類型", [
            "頭像 / 大頭貼", "半身角色立繪", "全身角色立繪", "場景 / 氛圍插畫", "書籍 / 專輯封面"
        ])
        base_prices = {
            "頭像 / 大頭貼": 1200,
            "半身角色立繪": 2500,
            "全身角色立繪": 4000,
            "場景 / 氛圍插畫": 5000,
            "書籍 / 專輯封面": 6500,
        }
        size_opt = st.selectbox("2. 尺寸與解析度", [
            "標準社群用（約 1500px，×1.0）",
            "高解析輸出 / A4 印刷（300dpi，×1.25）",
            "大型海報 / A3 以上（×1.5）",
        ])
        size_mult = {"標準": 1.0, "高解析": 1.25, "大型": 1.5}
        sm = 1.0 if "標準" in size_opt else (1.25 if "高解析" in size_opt else 1.5)

        complexity = st.select_slider("3. 畫面與角色複雜度", options=["簡約", "標準", "精緻", "高度複雜"], value="標準")
        comp_mult = {"簡約": 0.85, "標準": 1.0, "精緻": 1.35, "高度複雜": 1.7}[complexity]

        usage = st.radio("4. 授權範圍", ["非商用（個人收藏／頭像，×1.0）", "輕商用（實況／頻道／小物，×1.5）", "全商用 / 買斷（×2.2）"], horizontal=False)
        usage_mult = 1.0 if "非商用" in usage else (1.5 if "輕商用" in usage else 2.2)

        addons = st.multiselect("5. 加購項目（可複選）", [
            "額外表情差分（+500）",
            "精緻背景繪製（+1,800）",
            "多加一位角色（+1,500）",
            "原始檔 PSD 交付（+1,000）",
        ])
        addon_map = {
            "額外表情差分（+500）": 500,
            "精緻背景繪製（+1,800）": 1800,
            "多加一位角色（+1,500）": 1500,
            "原始檔 PSD 交付（+1,000）": 1000,
        }
        addon_total = sum(addon_map[a] for a in addons)

        rush = st.checkbox("⚡ 急件處理（7 日內交稿，總價 +30%）")

    subtotal = int(base_prices[work_type] * sm * comp_mult)
    after_usage = int(subtotal * usage_mult)
    before_rush = after_usage + addon_total
    rush_fee = int(before_rush * 0.3) if rush else 0
    total = before_rush + rush_fee
    low_est = int(total * 0.9 // 100 * 100)
    high_est = int(total * 1.15 // 100 * 100)

    with right:
        st.markdown(
            f'<div class="price-box">'
            f'<div class="lbl">預估參考報價（TWD）</div>'
            f'<div class="num">NT$ {total:,}</div>'
            f'<div class="range">常見合理區間：NT$ {low_est:,} ～ NT$ {high_est:,}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
        st.write("")
        st.markdown("#### 報價明細")
        st.markdown(
            f"- 基礎價格（{work_type}）：`NT$ {base_prices[work_type]:,}`\n"
            f"- 尺寸與複雜度調整（×{sm} ×{comp_mult}）：`NT$ {subtotal:,}`\n"
            f"- 授權範圍倍率（×{usage_mult}）：`NT$ {after_usage:,}`\n"
            f"- 加購項目小計：`NT$ {addon_total:,}`\n"
            f"- 急件費用（+30%）：`NT$ {rush_fee:,}`"
        )
        st.caption("實際價格仍會依創作者資歷、畫風與排程略有浮動，此結果適合作為雙方議價起點。")

# ------------------------------------------------------------
# 功能 4：委託需求媒合
# ------------------------------------------------------------
with tab4:
    st.markdown('<div class="sec-h">委託需求媒合與進度追蹤</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-p">委託者發布案件需求，藝術家依風格與預算主動申請，並直接在平台上溝通與追蹤進度。</div>', unsafe_allow_html=True)

    with st.expander("＋ 發布新的委託需求", expanded=False):
        with st.form("new_comm_form", clear_on_submit=True):
            cm_title = st.text_input("案件標題", placeholder="例如：角色 Q 版貼圖 8 張")
            cm_client = st.text_input("委託者名稱", placeholder="例如：小宇工作室")
            cm1, cm2, cm3 = st.columns(3)
            cm_style = cm1.selectbox("期望風格", ["日系清透", "厚塗 / 水彩", "美式 / 歐美", "極簡 / 扁平", "不限"])
            cm_bmin = cm2.number_input("最低預算（TWD）", min_value=500, value=3000, step=500)
            cm_bmax = cm3.number_input("最高預算（TWD）", min_value=500, value=6000, step=500)
            cm_usage = st.selectbox("用途", ["非商用", "商用"])
            cm_deadline = st.text_input("預計截稿日", value="2027-02-28")
            cm_detail = st.text_area("詳細需求說明", height=90)
            submit_comm = st.form_submit_button("發布委託案件", type="primary")
            if submit_comm and cm_title.strip() and cm_client.strip():
                new_id = max([x["id"] for x in st.session_state.commissions], default=200) + 1
                st.session_state.commissions.insert(0, {
                    "id": new_id,
                    "title": cm_title.strip(),
                    "client": cm_client.strip(),
                    "style": cm_style,
                    "budget_min": int(cm_bmin),
                    "budget_max": int(max(cm_bmin, cm_bmax)),
                    "usage": cm_usage,
                    "deadline": cm_deadline.strip(),
                    "detail": cm_detail.strip(),
                    "status": "待接案",
                    "progress": 0,
                    "applicants": [],
                    "messages": [{"sender": "委託者", "text": "案件已發布，歡迎私訊討論細節！"}],
                })
                st.success("委託案件已發布！")
                st.rerun()

    # 風格與預算篩選
    fc1, fc2 = st.columns([1, 1])
    f_style = fc1.selectbox("依風格篩選", ["全部", "日系清透", "厚塗 / 水彩", "美式 / 歐美", "極簡 / 扁平", "不限"], key="cm_filter_style")
    f_min_budget = fc2.slider("只顯示最高預算至少為（TWD）", 0, 15000, 0, 500, key="cm_filter_budget")

    for cm in st.session_state.commissions:
        if (f_style != "全部" and cm["style"] != f_style) or (cm["budget_max"] < f_min_budget):
            continue
        st.markdown(
            f'<div class="ui-card">'
            f'<div class="meta-row">委託者：{esc(cm["client"])} ｜ 截稿：{esc(cm["deadline"])} ｜ <span class="tag tag-dark">{esc(cm["status"])}</span></div>'
            f'<h3>{esc(cm["title"])}</h3>'
            f'<div><span class="tag tag-accent">{esc(cm["style"])}</span>'
            f'<span class="tag">{esc(cm["usage"])}</span>'
            f'<span class="tag">預算 NT$ {cm["budget_min"]:,} – {cm["budget_max"]:,}</span></div>'
            f'<p>{esc(cm["detail"])}</p>'
            f'</div>',
            unsafe_allow_html=True,
        )
        t_left, t_right = st.columns([1.2, 1.5])
        with t_left:
            st.caption(f"訂單進度：{cm['status']}（{cm['progress']}%）")
            st.progress(cm["progress"] / 100)
            st.markdown(f"**申請接案藝術家：** {'、'.join(cm['applicants']) if cm['applicants'] else '尚無人申請'}")
            artist_name = st.text_input("藝術家名稱／連結", key=f"art_app_{cm['id']}", placeholder="例如：林子涵（作品集連結）")
            if st.button("申請接案", key=f"art_btn_{cm['id']}") and artist_name.strip():
                cm["applicants"].append(artist_name.strip())
                if cm["status"] == "待接案":
                    cm["status"] = "媒合中"
                    cm["progress"] = 10
                st.success("已送出接案申請！")
                st.rerun()

            stages = ["待接案", "媒合中", "草圖階段", "線稿上色", "完稿交付"]
            cur_idx = stages.index(cm["status"]) if cm["status"] in stages else 0
            new_stage = st.selectbox("更新訂單狀態", stages, index=cur_idx, key=f"stage_{cm['id']}")
            if new_stage != cm["status"]:
                cm["status"] = new_stage
                cm["progress"] = {"待接案": 0, "媒合中": 10, "草圖階段": 30, "線稿上色": 70, "完稿交付": 100}[new_stage]
                st.rerun()

        with t_right:
            with st.expander(f"✉️ 委託者與藝術家私訊（{len(cm['messages'])} 則）", expanded=False):
                for m in cm["messages"]:
                    st.markdown(f"**{esc(m['sender'])}：** {esc(m['text'])}")
                ms1, ms2 = st.columns([1, 2.2])
                sender = ms1.selectbox("身分", ["藝術家", "委託者"], key=f"ms_role_{cm['id']}")
                mtxt = ms2.text_input("訊息內容", key=f"ms_txt_{cm['id']}", placeholder="討論細節、報價或交稿時間...")
                if st.button("傳送私訊", key=f"ms_btn_{cm['id']}") and mtxt.strip():
                    cm["messages"].append({"sender": sender, "text": mtxt.strip()})
                    st.rerun()
        st.markdown("---")

# ============================================================
# 6. Footer
# ============================================================
st.markdown(
    '<div class="site-footer">'
    '<div><strong>TRACE &amp; SOUL</strong><p>藝術創作者交流與委託媒合平台<br>© 2026 All rights reserved.</p></div>'
    '<div><p>匿名投稿 · 聯名合作 · 委託估價 · 委託媒合</p></div>'
    '</div>',
    unsafe_allow_html=True,
)
