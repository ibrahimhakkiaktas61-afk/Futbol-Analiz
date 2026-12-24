import os
import numpy as np
import pandas as pd
from scipy.stats import poisson
import streamlit as st

st.set_page_config(
    page_title="Futbol Analiz & Bahis Marketleri Merkezi",
    page_icon="⚽",
    layout="wide",
)

# === YENİLENMİŞ SOFT & YÜKSEK OKUNABİLİRLİKLİ FUTBOL TEMASI (INTER FONT) ===
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
        font-size: 14px !important;
    }

    /* Üst başlık banner'ı */
    .hero-banner {
        background: linear-gradient(135deg, #1d352e 0%, #24453c 100%);
        border: 1px solid rgba(76, 175, 125, 0.45);
        border-radius: 12px;
        padding: 18px 24px;
        margin-bottom: 18px;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.22);
    }
    .hero-banner h1 {
        color: #f1f5f9 !important;
        margin: 0 !important;
        font-size: 1.55rem !important;
        font-weight: 800 !important;
        letter-spacing: -0.3px;
    }
    .hero-banner p {
        color: #c6e6d5 !important;
        margin: 6px 0 0 0 !important;
        font-size: 0.92rem !important;
        font-weight: 400 !important;
    }

    /* Maç Karşılaşma Skor Tabelası */
    .match-card {
        background: linear-gradient(90deg, #1e2b38 0%, #223c34 50%, #1e2b38 100%);
        border: 1px solid rgba(76, 175, 125, 0.4);
        border-radius: 12px;
        padding: 16px 20px;
        text-align: center;
        margin: 10px 0 18px 0;
    }
    .match-teams {
        font-size: 1.45rem !important;
        font-weight: 700 !important;
        color: #f1f5f9 !important;
    }
    .match-vs {
        color: #6bc497 !important;
        font-size: 1.05rem !important;
        font-weight: 800 !important;
        padding: 0 14px;
    }
    .match-league {
        color: #b8c9d9 !important;
        font-size: 0.82rem !important;
        text-transform: uppercase;
        letter-spacing: 1.3px;
        margin-top: 4px;
        font-weight: 500 !important;
    }

    /* Alt Başlıklar */
    h2 {
        font-size: 1.25rem !important;
        font-weight: 700 !important;
        color: #f1f5f9 !important;
        margin-top: 0.5rem !important;
    }
    h3 {
        font-size: 1.05rem !important;
        font-weight: 600 !important;
        color: #e2eaf2 !important;
        margin-bottom: 0.4rem !important;
    }

    /* Tüm etiketler, radyo butonları ve sol menü yazıları */
    label,
    .stRadio label p,
    .stSelectbox label p,
    .stNumberInput label p,
    .stSlider label p {
        color: #dce6f0 !important;
        font-size: 0.88rem !important;
        font-weight: 500 !important;
    }
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] h3 {
        color: #e6eef6 !important;
        font-size: 0.9rem !important;
    }

    /* Metrik Kartları */
    [data-testid="stMetric"] {
        background-color: #1e2b38 !important;
        border: 1px solid #2f4154 !important;
        border-left: 4px solid #4caf7d !important;
        border-radius: 10px !important;
        padding: 12px 15px !important;
    }
    [data-testid="stMetricLabel"] p {
        color: #b8c9d9 !important;
        font-size: 0.82rem !important;
        font-weight: 600 !important;
    }
    [data-testid="stMetricValue"] div {
        color: #f1f5f9 !important;
        font-size: 1.45rem !important;
        font-weight: 700 !important;
    }

    /* Sekmeler (Tabs) */
    .stTabs [data-baseweb="tab-list"] {
        gap: 6px;
        background-color: #121a22;
        padding: 6px;
        border-radius: 10px;
        border: 1px solid #2f4154;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #1e2b38 !important;
        border-radius: 8px;
        padding: 8px 16px;
        border: 1px solid transparent;
    }
    .stTabs [data-baseweb="tab"] p {
        color: #d6e2ed !important;
        font-size: 0.9rem !important;
        font-weight: 600 !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: #24453c !important;
        border: 1px solid #4caf7d !important;
    }
    .stTabs [aria-selected="true"] p {
        color: #f1f5f9 !important;
        font-weight: 700 !important;
    }

    /* Tablolar */
    [data-testid="stDataFrame"] {
        border: 1px solid #2f4154;
        border-radius: 10px;
        overflow: hidden;
    }

    /* Butonlar */
    .stButton > button {
        background-color: #24453c !important;
        color: #f1f5f9 !important;
        border: 1px solid #4caf7d !important;
        border-radius: 8px !important;
        font-size: 0.9rem !important;
        font-weight: 600 !important;
        width: 100%;
        padding: 0.45rem 0.75rem !important;
    }
    .stButton > button:hover {
        background-color: #4caf7d !important;
        color: #121a22 !important;
    }

    /* Giriş kutuları (NumberInput / Selectbox) */
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div {
        background-color: #1e2b38 !important;
        border-color: #364b61 !important;
        color: #f1f5f9 !important;
        font-size: 0.9rem !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

DOSYA_ADI = "footiqo_6_lig_uzun_turkce_2026_2027.xlsx"


@st.cache_data
def veri_yukle(dosya_degisim_zamani):
    df = pd.read_excel(DOSYA_ADI, sheet_name="TUM_VERILER")
    df = df.dropna(subset=["Maç ID", "Lig", "Ev Sahibi Takım", "Deplasman Takımı"])

    if "Maç Tarihi" in df.columns:
        df["Maç Tarihi"] = pd.to_datetime(df["Maç Tarihi"], errors="coerce")

    sayisal_anahtarlar = ["Gol", "Korner", "Kart", "Topa Sahip", "Şut", "Oran -"]
    for col in df.columns:
        if any(k in col for k in sayisal_anahtarlar):
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def puan_durumu_hesapla(lig_df, konum="Genel", donem="Maç Sonu"):
    c_ev_gol = f"{donem} Ev Sahibi Gol"
    c_dep_gol = f"{donem} Deplasman Gol"
    c_ev_kor = f"{donem} Ev Sahibi Korner"
    c_dep_kor = f"{donem} Deplasman Korner"
    c_ev_kart = f"{donem} Ev Sahibi Sarı Kart"
    c_dep_kart = f"{donem} Deplasman Sarı Kart"
    c_ev_sut = f"{donem} Ev Sahibi Toplam Şut"
    c_dep_sut = f"{donem} Deplasman Toplam Şut"
    c_ev_isab = f"{donem} Ev Sahibi İsabetli Şut"
    c_dep_isab = f"{donem} Deplasman İsabetli Şut"
    c_ev_topla = f"{donem} Ev Sahibi Topa Sahip Olma (%)"
    c_dep_topla = f"{donem} Deplasman Topa Sahip Olma (%)"

    takimlar = sorted(
        set(lig_df["Ev Sahibi Takım"].unique())
        | set(lig_df["Deplasman Takımı"].unique())
    )
    satirlar = []

    for t in takimlar:
        ev = lig_df[lig_df["Ev Sahibi Takım"] == t]
        dep = lig_df[lig_df["Deplasman Takımı"] == t]

        if konum == "İç Saha":
            mac_df = ev
            om = len(ev)
            ag = ev[c_ev_gol].sum()
            yg = ev[c_dep_gol].sum()
            g = (ev[c_ev_gol] > ev[c_dep_gol]).sum()
            b = (ev[c_ev_gol] == ev[c_dep_gol]).sum()
            korner = ev[c_ev_kor].mean() if c_ev_kor in ev.columns else np.nan
            kart = ev[c_ev_kart].mean() if c_ev_kart in ev.columns else np.nan
            sut = ev[c_ev_sut].mean() if c_ev_sut in ev.columns else np.nan
            isabet = ev[c_ev_isab].mean() if c_ev_isab in ev.columns else np.nan
            topla = ev[c_ev_topla].mean() if c_ev_topla in ev.columns else np.nan
        elif konum == "Dış Saha":
            mac_df = dep
            om = len(dep)
            ag = dep[c_dep_gol].sum()
            yg = dep[c_ev_gol].sum()
            g = (dep[c_dep_gol] > dep[c_ev_gol]).sum()
            b = (dep[c_dep_gol] == dep[c_ev_gol]).sum()
            korner = dep[c_dep_kor].mean() if c_dep_kor in dep.columns else np.nan
            kart = dep[c_dep_kart].mean() if c_dep_kart in dep.columns else np.nan
            sut = dep[c_dep_sut].mean() if c_dep_sut in dep.columns else np.nan
            isabet = dep[c_dep_isab].mean() if c_dep_isab in dep.columns else np.nan
            topla = dep[c_dep_topla].mean() if c_dep_topla in dep.columns else np.nan
        else:
            mac_df = pd.concat([ev, dep])
            om = len(ev) + len(dep)
            ag = ev[c_ev_gol].sum() + dep[c_dep_gol].sum()
            yg = ev[c_dep_gol].sum() + dep[c_ev_gol].sum()
            g = (ev[c_ev_gol] > ev[c_dep_gol]).sum() + (
                dep[c_dep_gol] > dep[c_ev_gol]
            ).sum()
            b = (ev[c_ev_gol] == ev[c_dep_gol]).sum() + (
                dep[c_dep_gol] == dep[c_ev_gol]
            ).sum()
            korner = (
                (ev[c_ev_kor].sum() + dep[c_dep_kor].sum()) / om
                if om and c_ev_kor in ev.columns
                else np.nan
            )
            kart = (
                (ev[c_ev_kart].sum() + dep[c_dep_kart].sum()) / om
                if om and c_ev_kart in ev.columns
                else np.nan
            )
            sut = (
                (ev[c_ev_sut].sum() + dep[c_dep_sut].sum()) / om
                if om and c_ev_sut in ev.columns
                else np.nan
            )
            isabet = (
                (ev[c_ev_isab].sum() + dep[c_dep_isab].sum()) / om
                if om and c_ev_isab in ev.columns
                else np.nan
            )
            topla = (
                (ev[c_ev_topla].sum() + dep[c_dep_topla].sum()) / om
                if om and c_ev_topla in ev.columns
                else np.nan
            )

        if om == 0:
            continue

        m = om - g - b
        puan = g * 3 + b

        toplam_gol = mac_df[c_ev_gol] + mac_df[c_dep_gol]
        if donem == "Maç Sonu":
            ust_a_ad, ust_b_ad, ust_c_ad = "1.5 Üst %", "2.5 Üst %", "3.5 Üst %"
            ust_a = (toplam_gol > 1.5).mean() * 100
            ust_b = (toplam_gol > 2.5).mean() * 100
            ust_c = (toplam_gol > 3.5).mean() * 100
        else:
            ust_a_ad, ust_b_ad, ust_c_ad = "0.5 Üst %", "1.5 Üst %", "2.5 Üst %"
            ust_a = (toplam_gol > 0.5).mean() * 100
            ust_b = (toplam_gol > 1.5).mean() * 100
            ust_c = (toplam_gol > 2.5).mean() * 100

        kg_var = (
            (mac_df[c_ev_gol] > 0) & (mac_df[c_dep_gol] > 0)
        ).mean() * 100

        satirlar.append(
            {
                "Takım": t,
                "OM": int(om),
                "G": int(g),
                "B": int(b),
                "M": int(m),
                "AG": int(ag),
                "YG": int(yg),
                "AV": int(ag - yg),
                "Puan": int(puan),
                ust_a_ad: round(ust_a, 1),
                ust_b_ad: round(ust_b, 1),
                ust_c_ad: round(ust_c, 1),
                "KG Var %": round(kg_var, 1),
                "Korner Ort": round(korner, 2) if pd.notna(korner) else "-",
                "Kart Ort": round(kart, 2) if pd.notna(kart) else "-",
                "Şut Ort": round(sut, 2) if pd.notna(sut) else "-",
                "İsab. Şut": round(isabet, 2) if pd.notna(isabet) else "-",
                "Topla Oyn. %": round(topla, 1) if pd.notna(topla) else "-",
            }
        )

    tablo = pd.DataFrame(satirlar).sort_values(
        by=["Puan", "AV", "AG"], ascending=[False, False, False]
    )
    tablo.index = range(1, len(tablo) + 1)
    return tablo


def poisson_detayli(lambda_ev, lambda_dep, max_gol=7):
    matris = np.zeros((max_gol + 1, max_gol + 1))
    for i in range(max_gol + 1):
        for j in range(max_gol + 1):
            matris[i, j] = poisson.pmf(i, lambda_ev) * poisson.pmf(j, lambda_dep)

    ev_k = np.sum(np.tril(matris, -1))
    ber = np.sum(np.diag(matris))
    dep_k = np.sum(np.triu(matris, 1))

    def ust_hesapla(esik):
        return (
            sum(
                matris[i, j]
                for i in range(max_gol + 1)
                for j in range(max_gol + 1)
                if (i + j) > esik
            )
            * 100
        )

    kg_var = (
        sum(
            matris[i, j]
            for i in range(1, max_gol + 1)
            for j in range(1, max_gol + 1)
        )
        * 100
    )

    handikap_ev_15 = (
        sum(
            matris[i, j]
            for i in range(max_gol + 1)
            for j in range(max_gol + 1)
            if (i - j) >= 2
        )
        * 100
    )
    handikap_dep_15 = (
        sum(
            matris[i, j]
            for i in range(max_gol + 1)
            for j in range(max_gol + 1)
            if (j - i) >= 2
        )
        * 100
    )

    skorlar = [
        (f"{i} - {j}", matris[i, j] * 100)
        for i in range(max_gol + 1)
        for j in range(max_gol + 1)
    ]
    skorlar.sort(key=lambda x: x[1], reverse=True)

    return {
        "1": ev_k * 100,
        "X": ber * 100,
        "2": dep_k * 100,
        "1X": (ev_k + ber) * 100,
        "12": (ev_k + dep_k) * 100,
        "X2": (ber + dep_k) * 100,
        "0.5 Üst": ust_hesapla(0.5),
        "1.5 Üst": ust_hesapla(1.5),
        "2.5 Üst": ust_hesapla(2.5),
        "3.5 Üst": ust_hesapla(3.5),
        "4.5 Üst": ust_hesapla(4.5),
        "KG Var": kg_var,
        "KG Yok": 100 - kg_var,
        "Hnd -1.5 Ev": handikap_ev_15,
        "Hnd -1.5 Dep": handikap_dep_15,
        "Skorlar": skorlar[:10],
    }


def guc_ve_tahmin(
    lig_df, ev_takim, dep_takim, col_ev, col_dep, form_agirlik=0.35
):
    sirali = (
        lig_df.sort_values("Maç Tarihi", ascending=True)
        if "Maç Tarihi" in lig_df.columns
        else lig_df
    )
    ev_m = sirali[sirali["Ev Sahibi Takım"] == ev_takim]
    dep_m = sirali[sirali["Deplasman Takımı"] == dep_takim]

    lig_ev_ort = lig_df[col_ev].mean()
    lig_dep_ort = lig_df[col_dep].mean()
    if pd.isna(lig_ev_ort) or lig_ev_ort == 0:
        lig_ev_ort = 1.3
    if pd.isna(lig_dep_ort) or lig_dep_ort == 0:
        lig_dep_ort = 1.1

    sezon_agirlik = 1.0 - form_agirlik

    def agirlikli_ort(seri):
        if seri.empty or seri.isna().all():
            return np.nan
        son5 = seri.tail(5).mean()
        tum = seri.mean()
        return tum if pd.isna(son5) else (tum * sezon_agirlik) + (son5 * form_agirlik)

    ev_att = agirlikli_ort(ev_m[col_ev]) / lig_ev_ort
    ev_def = agirlikli_ort(ev_m[col_dep]) / lig_dep_ort
    dep_att = agirlikli_ort(dep_m[col_dep]) / lig_dep_ort
    dep_def = agirlikli_ort(dep_m[col_ev]) / lig_ev_ort

    lambda_ev = max(
        0.10,
        (ev_att if pd.notna(ev_att) else 1.0)
        * (dep_def if pd.notna(dep_def) else 1.0)
        * lig_ev_ort,
    )
    lambda_dep = max(
        0.10,
        (dep_att if pd.notna(dep_att) else 1.0)
        * (ev_def if pd.notna(ev_def) else 1.0)
        * lig_dep_ort,
    )
    return lambda_ev, lambda_dep


def sonuc_kodu(ev_g, dep_g):
    if pd.isna(ev_g) or pd.isna(dep_g):
        return "-"
    if ev_g > dep_g:
        return "1"
    elif ev_g < dep_g:
        return "2"
    return "X"


def skor_format(ev_g, dep_g):
    if pd.isna(ev_g) or pd.isna(dep_g):
        return "-"
    return f"{int(ev_g)} - {int(dep_g)}"


# === ÜST HERO BANNER ===
st.markdown(
    """
    <div class="hero-banner">
        <h1>⚽ FUTBOL ANALİZ & POISSON TAHMİN MERKEZİ</h1>
        <p>İlk Yarı • İkinci Yarı • Maç Sonu • Korner, Kart, Şut & Değerli Oran (Value Bet) Paneli</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if not os.path.exists(DOSYA_ADI):
    st.error(
        f"'{DOSYA_ADI}' dosyası bulunamadı. Lütfen önce veri çekimini çalıştırın."
    )
    st.stop()

st.sidebar.markdown("### ⚙️ Kontrol Paneli")
if st.sidebar.button("🔄 Verileri Yenile"):
    st.cache_data.clear()
    st.rerun()

try:
    dosya_zamani = os.path.getmtime(DOSYA_ADI)
    df = veri_yukle(dosya_zamani)
except Exception as e:
    st.error(f"Excel dosyası okunamadı ({DOSYA_ADI}): {e}")
    st.stop()

ligler = sorted(df["Lig"].unique())
secili_lig = st.sidebar.selectbox("🏆 Lig Seçiniz", ligler)
lig_df = df[df["Lig"] == secili_lig].copy()
takimlar = sorted(
    set(lig_df["Ev Sahibi Takım"].unique())
    | set(lig_df["Deplasman Takımı"].unique())
)

form_agirligi = (
    st.sidebar.slider(
        "Son 5 Maç Form Ağırlığı (%)", min_value=0, max_value=80, value=35, step=5
    )
    / 100.0
)

st.sidebar.markdown("---")
st.sidebar.metric("Ligde Oynanan Maç", len(lig_df))
st.sidebar.metric(
    "Maç Başı Gol (MS)",
    f"{(lig_df['Maç Sonu Ev Sahibi Gol'].mean() + lig_df['Maç Sonu Deplasman Gol'].mean()):.2f}",
)
st.sidebar.metric(
    "Maç Başı Korner (MS)",
    f"{(lig_df['Maç Sonu Ev Sahibi Korner'].mean() + lig_df['Maç Sonu Deplasman Korner'].mean()):.2f}",
)
st.sidebar.metric(
    "Maç Başı Sarı Kart (MS)",
    f"{(lig_df['Maç Sonu Ev Sahibi Sarı Kart'].mean() + lig_df['Maç Sonu Deplasman Sarı Kart'].mean()):.2f}",
)

# 4 TEKRARSIZ ANA SEKME
sekme_mac, sekme_tek_takim, sekme_lig, sekme_veri = st.tabs(
    [
        "🎯 Maç Analizi & Marketler",
        "🔎 Takım Röntgeni & Son Maçlar",
        "🏆 Lig Röntgeni & Puan Durumu",
        "📋 Ham Veriler",
    ]
)

# ---------------------------------------------------------
# 1. SEKME: MAÇ ANALİZİ & TÜM BAHİS MARKETLERİ
# ---------------------------------------------------------
with sekme_mac:
    c1, c2 = st.columns(2)
    with c1:
        ev_takim = st.selectbox("🏠 Ev Sahibi Takım", takimlar, index=0)
    with c2:
        dep_takim = st.selectbox(
            "✈️ Deplasman Takımı", takimlar, index=min(1, len(takimlar) - 1)
        )

    if ev_takim == dep_takim:
        st.warning("Lütfen iki farklı takım seçiniz.")
    else:
        st.markdown(
            f"""
            <div class="match-card">
                <div class="match-teams">{ev_takim} <span class="match-vs">VS</span> {dep_takim}</div>
                <div class="match-league">🏆 {secili_lig} • 2026/2027 SEZONU</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        l_ev, l_dep = guc_ve_tahmin(
            lig_df,
            ev_takim,
            dep_takim,
            "Maç Sonu Ev Sahibi Gol",
            "Maç Sonu Deplasman Gol",
            form_agirligi,
        )
        ms_p = poisson_detayli(l_ev, l_dep)

        l_ev_iy, l_dep_iy = guc_ve_tahmin(
            lig_df,
            ev_takim,
            dep_takim,
            "İlk Yarı Ev Sahibi Gol",
            "İlk Yarı Deplasman Gol",
            form_agirligi,
        )
        iy_p = poisson_detayli(l_ev_iy, l_dep_iy)

        l_ev_2y, l_dep_2y = guc_ve_tahmin(
            lig_df,
            ev_takim,
            dep_takim,
            "İkinci Yarı Ev Sahibi Gol",
            "İkinci Yarı Deplasman Gol",
            form_agirligi,
        )
        iy2_p = poisson_detayli(l_ev_2y, l_dep_2y)

        m1, m2, m3, m4, m5 = st.columns(5)
        m1.metric("Beklenen Gol (Ev)", f"{l_ev:.2f}")
        m2.metric("Beklenen Gol (Dep)", f"{l_dep:.2f}")
        m3.metric("MS 1", f"%{ms_p['1']:.1f}")
        m4.metric("MS X", f"%{ms_p['X']:.1f}")
        m5.metric("MS 2", f"%{ms_p['2']:.1f}")

        st.divider()

        k1, k2, k3 = st.columns(3)
        with k1:
            st.subheader("🎯 Alt / Üst & KG Marketleri (MS)")
            au_df = pd.DataFrame(
                [
                    {
                        "Market": "0.5 Gol",
                        "Üst %": f"%{ms_p['0.5 Üst']:.1f}",
                        "Alt %": f"%{100 - ms_p['0.5 Üst']:.1f}",
                    },
                    {
                        "Market": "1.5 Gol",
                        "Üst %": f"%{ms_p['1.5 Üst']:.1f}",
                        "Alt %": f"%{100 - ms_p['1.5 Üst']:.1f}",
                    },
                    {
                        "Market": "2.5 Gol",
                        "Üst %": f"%{ms_p['2.5 Üst']:.1f}",
                        "Alt %": f"%{100 - ms_p['2.5 Üst']:.1f}",
                    },
                    {
                        "Market": "3.5 Gol",
                        "Üst %": f"%{ms_p['3.5 Üst']:.1f}",
                        "Alt %": f"%{100 - ms_p['3.5 Üst']:.1f}",
                    },
                    {
                        "Market": "4.5 Gol",
                        "Üst %": f"%{ms_p['4.5 Üst']:.1f}",
                        "Alt %": f"%{100 - ms_p['4.5 Üst']:.1f}",
                    },
                    {
                        "Market": "KG Var / Yok",
                        "Üst %": f"%{ms_p['KG Var']:.1f}",
                        "Alt %": f"%{ms_p['KG Yok']:.1f}",
                    },
                ]
            )
            st.dataframe(au_df, use_container_width=True, hide_index=True)

        with k2:
            st.subheader("⏱️ İY / 2Y & Çifte Şans")
            iy_df = pd.DataFrame(
                [
                    {"Market": "Çifte Şans 1X", "Olasılık": f"%{ms_p['1X']:.1f}"},
                    {"Market": "Çifte Şans 12", "Olasılık": f"%{ms_p['12']:.1f}"},
                    {"Market": "Çifte Şans X2", "Olasılık": f"%{ms_p['X2']:.1f}"},
                    {
                        "Market": "Handikap -1.5 Ev",
                        "Olasılık": f"%{ms_p['Hnd -1.5 Ev']:.1f}",
                    },
                    {
                        "Market": "Handikap -1.5 Dep",
                        "Olasılık": f"%{ms_p['Hnd -1.5 Dep']:.1f}",
                    },
                    {
                        "Market": "İY 1 / X / 2",
                        "Olasılık": f"%{iy_p['1']:.0f} / %{iy_p['X']:.0f} / %{iy_p['2']:.0f}",
                    },
                    {
                        "Market": "2Y 1 / X / 2",
                        "Olasılık": f"%{iy2_p['1']:.0f} / %{iy2_p['X']:.0f} / %{iy2_p['2']:.0f}",
                    },
                ]
            )
            st.dataframe(iy_df, use_container_width=True, hide_index=True)

        with k3:
            st.subheader("🔢 En Olası 10 Skor")
            skor_df = pd.DataFrame(
                [
                    {
                        "Skor": s,
                        "Olasılık": f"%{y:.1f}",
                        "Adil Oran": f"{100 / y:.2f}" if y > 0 else "-",
                    }
                    for s, y in ms_p["Skorlar"]
                ]
            )
            st.dataframe(skor_df, use_container_width=True, hide_index=True)

        st.divider()

        st.subheader("📈 İY / 2Y / MS Detaylı İstatistik Beklentisi")
        ev_m = lig_df[lig_df["Ev Sahibi Takım"] == ev_takim]
        dep_m = lig_df[lig_df["Deplasman Takımı"] == dep_takim]

        st.markdown(
            f"**📊 {ev_takim} (İç Saha) vs {dep_takim} (Dış Saha) — Maç Sonu"
            " Ortalamaları**"
        )
        grafik_verisi = pd.DataFrame(
            {
                "İstatistik": ["Gol", "Korner", "Sarı Kart", "Toplam Şut", "İsabetli Şut"],
                ev_takim: [
                    round(ev_m["Maç Sonu Ev Sahibi Gol"].mean(), 2)
                    if not ev_m.empty
                    else 0,
                    round(ev_m["Maç Sonu Ev Sahibi Korner"].mean(), 2)
                    if not ev_m.empty
                    else 0,
                    round(ev_m["Maç Sonu Ev Sahibi Sarı Kart"].mean(), 2)
                    if not ev_m.empty
                    else 0,
                    round(ev_m["Maç Sonu Ev Sahibi Toplam Şut"].mean(), 2)
                    if not ev_m.empty
                    else 0,
                    round(ev_m["Maç Sonu Ev Sahibi İsabetli Şut"].mean(), 2)
                    if not ev_m.empty
                    else 0,
                ],
                dep_takim: [
                    round(dep_m["Maç Sonu Deplasman Gol"].mean(), 2)
                    if not dep_m.empty
                    else 0,
                    round(dep_m["Maç Sonu Deplasman Korner"].mean(), 2)
                    if not dep_m.empty
                    else 0,
                    round(dep_m["Maç Sonu Deplasman Sarı Kart"].mean(), 2)
                    if not dep_m.empty
                    else 0,
                    round(dep_m["Maç Sonu Deplasman Toplam Şut"].mean(), 2)
                    if not dep_m.empty
                    else 0,
                    round(dep_m["Maç Sonu Deplasman İsabetli Şut"].mean(), 2)
                    if not dep_m.empty
                    else 0,
                ],
            }
        ).set_index("İstatistik")

        st.bar_chart(
            grafik_verisi,
            stack=False,
            use_container_width=True,
            color=["#4caf7d", "#5ba4cf"],
        )

        satirlar_ist = []
        metrik_listesi = [
            ("Korner", "Ev Sahibi Korner", "Deplasman Korner"),
            ("Sarı Kart", "Ev Sahibi Sarı Kart", "Deplasman Sarı Kart"),
            ("Toplam Şut", "Ev Sahibi Toplam Şut", "Deplasman Toplam Şut"),
            ("İsabetli Şut", "Ev Sahibi İsabetli Şut", "Deplasman İsabetli Şut"),
            ("İsabetsiz Şut", "Ev Sahibi İsabetsiz Şut", "Deplasman İsabetsiz Şut"),
            (
                "Topa Sahip Olma (%)",
                "Ev Sahibi Topa Sahip Olma (%)",
                "Deplasman Topa Sahip Olma (%)",
            ),
        ]
        for ad, col_ev_ek, col_dep_ek in metrik_listesi:
            for donem in ["İlk Yarı", "İkinci Yarı", "Maç Sonu"]:
                c_ev = f"{donem} {col_ev_ek}"
                c_dep = f"{donem} {col_dep_ek}"
                if c_ev in lig_df.columns and c_dep in lig_df.columns:
                    v_ev = ev_m[c_ev].mean()
                    v_dep = dep_m[c_dep].mean()
                    toplam = (
                        "-"
                        if "Topa" in ad
                        else round(
                            (v_ev if pd.notna(v_ev) else 0)
                            + (v_dep if pd.notna(v_dep) else 0),
                            2,
                        )
                    )
                    satirlar_ist.append(
                        {
                            "Metrik": ad,
                            "Dönem": donem,
                            ev_takim: round(v_ev, 2) if pd.notna(v_ev) else "-",
                            dep_takim: round(v_dep, 2) if pd.notna(v_dep) else "-",
                            "Toplam Beklenti": toplam,
                        }
                    )
        st.dataframe(
            pd.DataFrame(satirlar_ist), use_container_width=True, hide_index=True
        )

        st.divider()

        st.subheader("💰 Value Bet (Değerli Oran) Kontrolü")
        vc1, vc2, vc3, vc4, vc5 = st.columns(5)
        marketler_vb = [
            ("MS 1", ms_p["1"], 2.00, vc1),
            ("MS X", ms_p["X"], 3.30, vc2),
            ("MS 2", ms_p["2"], 3.50, vc3),
            ("2.5 Üst", ms_p["2.5 Üst"], 1.85, vc4),
            ("KG Var", ms_p["KG Var"], 1.80, vc5),
        ]
        for ad, olasilik, varsayilan, col in marketler_vb:
            with col:
                p_oran = st.number_input(
                    ad, min_value=1.01, value=varsayilan, step=0.05, key=f"vb_{ad}"
                )
                adil = 100 / olasilik if olasilik > 0 else 99
                deger = (olasilik / 100 * p_oran - 1) * 100
                st.write(f"Adil: **{adil:.2f}**")
                if deger > 0:
                    st.success(f"Değer: **+%{deger:.1f}**")
                else:
                    st.caption(f"Değer: %{deger:.1f}")

        h2h = lig_df[
            (
                (lig_df["Ev Sahibi Takım"] == ev_takim)
                & (lig_df["Deplasman Takımı"] == dep_takim)
            )
            | (
                (lig_df["Ev Sahibi Takım"] == dep_takim)
                & (lig_df["Deplasman Takımı"] == ev_takim)
            )
        ]
        if not h2h.empty:
            st.subheader("🤝 Bu Sezon Aralarında Oynanan Maçlar (H2H)")
            st.dataframe(
                h2h[
                    [
                        "Maç Tarihi",
                        "Ev Sahibi Takım",
                        "Deplasman Takımı",
                        "Maç Sonu Ev Sahibi Gol",
                        "Maç Sonu Deplasman Gol",
                        "Maç Sonucu (1-X-2)",
                    ]
                ],
                use_container_width=True,
                hide_index=True,
            )

# ---------------------------------------------------------
# 2. SEKME: TAKIM RÖNTGENİ & TÜM İSTATİSTİKLERİ
# ---------------------------------------------------------
with sekme_tek_takim:
    fc1, fc2, fc3 = st.columns([2, 1, 1])
    with fc1:
        secili_takim = st.selectbox(
            "🔎 Analiz Edilecek Takım", takimlar, key="tek_takim_sec"
        )
    with fc2:
        konum_secim = st.radio(
            "Saha Filtresi", ["Genel", "İç Saha", "Dış Saha"], horizontal=True, index=0
        )
    with fc3:
        mac_sayisi_secim = st.radio(
            "Maç Sayısı", ["Tümü", 5, 10], horizontal=True, index=0
        )

    if konum_secim == "İç Saha":
        takim_maclari = lig_df[lig_df["Ev Sahibi Takım"] == secili_takim].copy()
    elif konum_secim == "Dış Saha":
        takim_maclari = lig_df[lig_df["Deplasman Takımı"] == secili_takim].copy()
    else:
        takim_maclari = lig_df[
            (lig_df["Ev Sahibi Takım"] == secili_takim)
            | (lig_df["Deplasman Takımı"] == secili_takim)
        ].copy()

    if "Maç Tarihi" in takim_maclari.columns:
        takim_maclari = takim_maclari.sort_values("Maç Tarihi", ascending=False)

    if mac_sayisi_secim != "Tümü":
        takim_maclari = takim_maclari.head(int(mac_sayisi_secim))

    if takim_maclari.empty:
        st.info("Bu filtrede maç verisi bulunamadı.")
    else:
        n_mac = len(takim_maclari)
        g_say, b_say, m_say = 0, 0, 0
        iyms_listesi = []
        satirlar_takim = []

        for _, r in takim_maclari.iterrows():
            ev_mi = r["Ev Sahibi Takım"] == secili_takim
            rakip = r["Deplasman Takımı"] if ev_mi else r["Ev Sahibi Takım"]
            saha = "Ev" if ev_mi else "Dep"

            ms_ev, ms_dep = r.get("Maç Sonu Ev Sahibi Gol"), r.get("Maç Sonu Deplasman Gol")
            iy_ev, iy_dep = r.get("İlk Yarı Ev Sahibi Gol"), r.get("İlk Yarı Deplasman Gol")

            ms_sonuc = sonuc_kodu(ms_ev, ms_dep)
            iy_sonuc = sonuc_kodu(iy_ev, iy_dep)
            iyms = f"{iy_sonuc}/{ms_sonuc}" if iy_sonuc != "-" and ms_sonuc != "-" else "-"
            if iyms != "-":
                iyms_listesi.append(iyms)

            if pd.notna(ms_ev) and pd.notna(ms_dep):
                if (ev_mi and ms_ev > ms_dep) or (not ev_mi and ms_dep > ms_ev):
                    t_durum = "G"
                    g_say += 1
                elif ms_ev == ms_dep:
                    t_durum = "B"
                    b_say += 1
                else:
                    t_durum = "M"
                    m_say += 1
            else:
                t_durum = "-"

            k_ev, k_dep = r.get("Maç Sonu Ev Sahibi Korner"), r.get("Maç Sonu Deplasman Korner")
            s_ev, s_dep = r.get("Maç Sonu Ev Sahibi Sarı Kart"), r.get("Maç Sonu Deplasman Sarı Kart")
            k_takim = k_ev if ev_mi else k_dep
            k_toplam = (k_ev + k_dep) if pd.notna(k_ev) and pd.notna(k_dep) else np.nan
            s_takim = s_ev if ev_mi else s_dep
            s_toplam = (s_ev + s_dep) if pd.notna(s_ev) and pd.notna(s_dep) else np.nan

            tarih_str = (
                r["Maç Tarihi"].strftime("%d.%m.%Y")
                if pd.notna(r.get("Maç Tarihi"))
                else "-"
            )

            satirlar_takim.append(
                {
                    "Tarih": tarih_str,
                    "Saha": saha,
                    "Rakip": rakip,
                    "Durum": t_durum,
                    "İY": skor_format(iy_ev, iy_dep),
                    "MS": skor_format(ms_ev, ms_dep),
                    "İY/MS": iyms,
                    "Korner (Tk/Top)": (
                        f"{int(k_takim)} / {int(k_toplam)}"
                        if pd.notna(k_takim) and pd.notna(k_toplam)
                        else "-"
                    ),
                    "Kart (Tk/Top)": (
                        f"{int(s_takim)} / {int(s_toplam)}"
                        if pd.notna(s_takim) and pd.notna(s_toplam)
                        else "-"
                    ),
                    "Oran 1": r.get("Oran - Ev Sahibi Kazanır (1)", "-"),
                    "Oran X": r.get("Oran - Beraberlik (X)", "-"),
                    "Oran 2": r.get("Oran - Deplasman Kazanır (2)", "-"),
                    "2.5 Üst Oran": r.get("Oran - 2.5 Gol Üst", "-"),
                    "KG Var Oran": r.get("Oran - Karşılıklı Gol Var", "-"),
                }
            )

        toplam_ms_gol = (
            takim_maclari["Maç Sonu Ev Sahibi Gol"]
            + takim_maclari["Maç Sonu Deplasman Gol"]
        )
        toplam_iy_gol = (
            takim_maclari["İlk Yarı Ev Sahibi Gol"]
            + takim_maclari["İlk Yarı Deplasman Gol"]
        )
        kg_orani = (
            (takim_maclari["Maç Sonu Ev Sahibi Gol"] > 0)
            & (takim_maclari["Maç Sonu Deplasman Gol"] > 0)
        ).mean() * 100

        st.subheader(
            f"🔎 {secili_takim} Röntgeni ({konum_secim} • {n_mac} Maç)"
        )
        tm1, tm2, tm3, tm4, tm5 = st.columns(5)
        tm1.metric("Form (G-B-M)", f"{g_say}G - {b_say}B - {m_say}M")
        tm2.metric("Galibiyet %", f"%{(g_say / n_mac) * 100:.1f}")
        tm3.metric("Beraberlik %", f"%{(b_say / n_mac) * 100:.1f}")
        tm4.metric("Mağlubiyet %", f"%{(m_say / n_mac) * 100:.1f}")
        tm5.metric("KG Var %", f"%{kg_orani:.1f}")

        st.divider()
        tc1, tc2 = st.columns(2)
        with tc1:
            st.subheader("📊 Alt / Üst Gerçekleşme Oranları")
            takim_au = pd.DataFrame(
                [
                    {
                        "Market": "MS 0.5 Üst",
                        "Gerçekleşme %": f"%{(toplam_ms_gol > 0.5).mean() * 100:.1f}",
                    },
                    {
                        "Market": "MS 1.5 Üst",
                        "Gerçekleşme %": f"%{(toplam_ms_gol > 1.5).mean() * 100:.1f}",
                    },
                    {
                        "Market": "MS 2.5 Üst",
                        "Gerçekleşme %": f"%{(toplam_ms_gol > 2.5).mean() * 100:.1f}",
                    },
                    {
                        "Market": "MS 3.5 Üst",
                        "Gerçekleşme %": f"%{(toplam_ms_gol > 3.5).mean() * 100:.1f}",
                    },
                    {
                        "Market": "MS 4.5 Üst",
                        "Gerçekleşme %": f"%{(toplam_ms_gol > 4.5).mean() * 100:.1f}",
                    },
                    {
                        "Market": "İY 0.5 Üst",
                        "Gerçekleşme %": f"%{(toplam_iy_gol > 0.5).mean() * 100:.1f}",
                    },
                    {
                        "Market": "İY 1.5 Üst",
                        "Gerçekleşme %": f"%{(toplam_iy_gol > 1.5).mean() * 100:.1f}",
                    },
                ]
            )
            st.dataframe(takim_au, use_container_width=True, hide_index=True)

        with tc2:
            st.subheader("🔄 İY / MS Kombinasyon Dağılımı")
            if iyms_listesi:
                t_iyms_df = (
                    pd.Series(iyms_listesi).value_counts(normalize=True) * 100
                ).reset_index()
                t_iyms_df.columns = ["İY / MS", "Oran (%)"]
                t_iyms_df["Oran (%)"] = t_iyms_df["Oran (%)"].apply(
                    lambda x: f"%{x:.1f}"
                )
                st.dataframe(t_iyms_df, use_container_width=True, hide_index=True)
            else:
                st.info("İY/MS verisi bulunamadı.")

        st.divider()
        st.subheader(
            f"📈 {secili_takim} — İY / 2Y / MS Ortalama İstatistikleri"
        )
        metrikler = [
            ("Gol", "Ev Sahibi Gol", "Deplasman Gol"),
            ("Korner", "Ev Sahibi Korner", "Deplasman Korner"),
            ("Sarı Kart", "Ev Sahibi Sarı Kart", "Deplasman Sarı Kart"),
            ("Toplam Şut", "Ev Sahibi Toplam Şut", "Deplasman Toplam Şut"),
            ("İsabetli Şut", "Ev Sahibi İsabetli Şut", "Deplasman İsabetli Şut"),
            ("İsabetsiz Şut", "Ev Sahibi İsabetsiz Şut", "Deplasman İsabetsiz Şut"),
            (
                "Topa Sahip Olma (%)",
                "Ev Sahibi Topa Sahip Olma (%)",
                "Deplasman Topa Sahip Olma (%)",
            ),
        ]
        ozet_satirlar = []
        for ad, c_ev_ek, c_dep_ek in metrikler:
            satir = {"İstatistik": ad}
            for donem, kisaltma in [
                ("İlk Yarı", "İY"),
                ("İkinci Yarı", "2Y"),
                ("Maç Sonu", "MS"),
            ]:
                ce = f"{donem} {c_ev_ek}"
                cd = f"{donem} {c_dep_ek}"
                if ce in takim_maclari.columns and cd in takim_maclari.columns:
                    degerler = [
                        r[ce] if r["Ev Sahibi Takım"] == secili_takim else r[cd]
                        for _, r in takim_maclari.iterrows()
                    ]
                    ort = pd.to_numeric(pd.Series(degerler), errors="coerce").mean()
                    satir[f"{kisaltma} Ort."] = (
                        round(ort, 2) if pd.notna(ort) else "-"
                    )
                else:
                    satir[f"{kisaltma} Ort."] = "-"
            ozet_satirlar.append(satir)

        st.dataframe(
            pd.DataFrame(ozet_satirlar), use_container_width=True, hide_index=True
        )

        st.divider()
        st.subheader(
            f"📋 {secili_takim} — Maç Bazlı Skor, İY/MS, Korner, Kart & Oran Tablosu"
        )
        st.dataframe(
            pd.DataFrame(satirlar_takim), use_container_width=True, hide_index=True
        )

# ---------------------------------------------------------
# 3. SEKME: LİG RÖNTGENİ & PUAN DURUMU
# ---------------------------------------------------------
with sekme_lig:
    st.subheader(f"🏆 {secili_lig} Genel Market Dağılımı ({len(lig_df)} Maç)")

    toplam_ms_gol = (
        lig_df["Maç Sonu Ev Sahibi Gol"] + lig_df["Maç Sonu Deplasman Gol"]
    )
    toplam_iy_gol = (
        lig_df["İlk Yarı Ev Sahibi Gol"] + lig_df["İlk Yarı Deplasman Gol"]
    )

    ms_res = lig_df.apply(
        lambda r: sonuc_kodu(
            r["Maç Sonu Ev Sahibi Gol"], r["Maç Sonu Deplasman Gol"]
        ),
        axis=1,
    )
    iy_res = lig_df.apply(
        lambda r: sonuc_kodu(
            r["İlk Yarı Ev Sahibi Gol"], r["İlk Yarı Deplasman Gol"]
        ),
        axis=1,
    )

    g1, g2, g3, g4 = st.columns(4)
    g1.metric("MS 1 (Ev)", f"%{(ms_res == '1').mean() * 100:.1f}")
    g2.metric("MS X (Ber.)", f"%{(ms_res == 'X').mean() * 100:.1f}")
    g3.metric("MS 2 (Dep)", f"%{(ms_res == '2').mean() * 100:.1f}")
    g4.metric(
        "KG Var",
        f"%{((lig_df['Maç Sonu Ev Sahibi Gol'] > 0) & (lig_df['Maç Sonu Deplasman Gol'] > 0)).mean() * 100:.1f}",
    )

    st.divider()
    lc1, lc2 = st.columns(2)
    with lc1:
        st.subheader("📊 Alt / Üst Gerçekleşme Oranları")
        lig_au = pd.DataFrame(
            [
                {
                    "Market": "MS 0.5 Üst",
                    "Gerçekleşme %": f"%{(toplam_ms_gol > 0.5).mean() * 100:.1f}",
                },
                {
                    "Market": "MS 1.5 Üst",
                    "Gerçekleşme %": f"%{(toplam_ms_gol > 1.5).mean() * 100:.1f}",
                },
                {
                    "Market": "MS 2.5 Üst",
                    "Gerçekleşme %": f"%{(toplam_ms_gol > 2.5).mean() * 100:.1f}",
                },
                {
                    "Market": "MS 3.5 Üst",
                    "Gerçekleşme %": f"%{(toplam_ms_gol > 3.5).mean() * 100:.1f}",
                },
                {
                    "Market": "MS 4.5 Üst",
                    "Gerçekleşme %": f"%{(toplam_ms_gol > 4.5).mean() * 100:.1f}",
                },
                {
                    "Market": "İY 0.5 Üst",
                    "Gerçekleşme %": f"%{(toplam_iy_gol > 0.5).mean() * 100:.1f}",
                },
                {
                    "Market": "İY 1.5 Üst",
                    "Gerçekleşme %": f"%{(toplam_iy_gol > 1.5).mean() * 100:.1f}",
                },
            ]
        )
        st.dataframe(lig_au, use_container_width=True, hide_index=True)

    with lc2:
        st.subheader("🔄 İY / MS Kombinasyon Dağılımı")
        iyms_seri = iy_res + " / " + ms_res
        iyms_df = (iyms_seri.value_counts(normalize=True) * 100).reset_index()
        iyms_df.columns = ["İY / MS", "Oran (%)"]
        iyms_df["Oran (%)"] = iyms_df["Oran (%)"].apply(lambda x: f"%{x:.1f}")
        st.dataframe(iyms_df, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader(
        f"📋 {secili_lig} Puan Durumu & Takım Market Yüzdeleri (MS / İY / 2Y)"
    )
    lr_ms, lr_iy, lr_2y = st.tabs(
        ["Maç Sonu (MS)", "İlk Yarı (İY)", "2. Yarı (2Y)"]
    )
    with lr_ms:
        ms_konum = st.radio(
            "Maç Sonu Konum Seçimi",
            ["Genel", "İç Saha", "Dış Saha"],
            horizontal=True,
            key="lr_ms_konum",
        )
        st.dataframe(
            puan_durumu_hesapla(lig_df, ms_konum, "Maç Sonu"),
            use_container_width=True,
        )
    with lr_iy:
        iy_konum = st.radio(
            "İlk Yarı Konum Seçimi",
            ["Genel", "İç Saha", "Dış Saha"],
            horizontal=True,
            key="lr_iy_konum",
        )
        st.dataframe(
            puan_durumu_hesapla(lig_df, iy_konum, "İlk Yarı"),
            use_container_width=True,
        )
    with lr_2y:
        y2_konum = st.radio(
            "2. Yarı Konum Seçimi",
            ["Genel", "İç Saha", "Dış Saha"],
            horizontal=True,
            key="lr_2y_konum",
        )
        st.dataframe(
            puan_durumu_hesapla(lig_df, y2_konum, "İkinci Yarı"),
            use_container_width=True,
        )

# ---------------------------------------------------------
# 4. SEKME: HAM VERİLER & BAHİS ORANLARI
# ---------------------------------------------------------
with sekme_veri:
    st.subheader(f"📋 {secili_lig} Tüm Maçlar & Bahis Oranları ({len(lig_df)} Maç)")
    st.dataframe(lig_df, use_container_width=True, hide_index=True)