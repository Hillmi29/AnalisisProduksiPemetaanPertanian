import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from data_st import load_data, get_trend, get_top5, get_top10, get_all_kecamatan, get_komoditas, get_clustering

st.set_page_config(page_title="Dashboard Pertanian Indramayu", page_icon="🌾", layout="wide")

# --- Icon helper using Material Symbols ---
def icon(name, size=20, color="#4f46e5"):
    return f'<span class="material-symbols-rounded" style="font-size:{size}px;color:{color};vertical-align:middle;margin-right:4px">{name}</span>'

ICO = {
    "overview":"dashboard","trend":"trending_up","kecamatan":"location_city",
    "komoditas":"eco","korelasi":"scatter_plot","clustering":"hub",
    "warehouse":"database","story":"auto_stories","decision":"lightbulb",
    "conclusion":"verified","data":"bar_chart","action":"target",
    "impact":"rocket_launch","search":"search","warning":"warning",
    "key":"key","school":"school","building":"apartment",
    "star":"star","leaf":"spa","link":"link","table":"table_chart",
    "info":"info","arrow":"arrow_upward","check":"check_circle",
    "group":"groups","calendar":"calendar_month","grain":"grass",
    "area":"crop_landscape","sum":"functions","correlation":"timeline",
    "silhouette":"donut_large","dataset":"folder_open","download":"download",
    "source":"open_in_new"
}

st.markdown("""
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@24,400,1,0"/>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap"/>
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"]{font-family:'Inter',sans-serif!important}
.block-container{padding:1.2rem 2.5rem}
/* Metric cards */
div[data-testid="stMetric"]{background:linear-gradient(135deg,#eef2ff 0%,#e0e7ff 100%);border:1px solid rgba(99,102,241,.15);border-radius:14px;padding:14px 16px;transition:transform .2s,box-shadow .2s}
div[data-testid="stMetric"]:hover{transform:translateY(-2px);box-shadow:0 8px 24px rgba(99,102,241,.12)}
div[data-testid="stMetric"] [data-testid="stMetricValue"]{color:#1e1b4b;font-weight:700}
div[data-testid="stMetric"] [data-testid="stMetricLabel"]{color:#4b5563;font-size:13px}
/* Sidebar */
section[data-testid="stSidebar"]{background:linear-gradient(180deg,#0f0e1a 0%,#151525 100%);border-right:1px solid rgba(165,180,252,.08)}
section[data-testid="stSidebar"] .stRadio label{font-size:14px!important;padding:8px 10px;border-radius:8px;transition:background .2s;color:#cbd5e1!important}
section[data-testid="stSidebar"] .stRadio label:hover{background:rgba(165,180,252,.08);color:#e0e7ff!important}
section[data-testid="stSidebar"] .stRadio label[data-checked="true"]{color:#e0e7ff!important;font-weight:600}
section[data-testid="stSidebar"] p,section[data-testid="stSidebar"] span,section[data-testid="stSidebar"] div{color:#cbd5e1!important}
section[data-testid="stSidebar"] h3{color:#e0e7ff!important}
/* Insight & opportunity boxes */
.insight-box{background:linear-gradient(135deg,rgba(99,102,241,.08),rgba(129,140,248,.04));border-left:3px solid #6366f1;padding:18px 20px;border-radius:0 12px 12px 0;margin:12px 0;color:#1e293b}
.opp-box{background:linear-gradient(135deg,rgba(16,185,129,.08),rgba(52,211,153,.04));border-left:3px solid #10b981;padding:18px 20px;border-radius:0 12px 12px 0;margin:12px 0;color:#1e293b}
/* Tags */
.tag{display:inline-flex;align-items:center;gap:4px;padding:3px 10px;border-radius:8px;font-size:12px;font-weight:600;margin-bottom:8px}
.tag-data{background:rgba(99,102,241,.10);color:#4338ca}
.tag-act{background:rgba(245,158,11,.10);color:#b45309}
.tag-imp{background:rgba(16,185,129,.10);color:#047857}
/* Cluster cards */
.cc{text-align:center;padding:18px 14px;border-radius:14px;border:1px solid rgba(99,102,241,.12);transition:transform .2s;color:#1e293b}
.cc:hover{transform:translateY(-2px)}
.cc-0{background:linear-gradient(135deg,rgba(56,189,248,.10),rgba(56,189,248,.04))}
.cc-1{background:linear-gradient(135deg,rgba(251,146,60,.10),rgba(251,146,60,.04))}
.cc-2{background:linear-gradient(135deg,rgba(192,132,252,.10),rgba(192,132,252,.04))}
/* Dataframes */
.stDataFrame{border-radius:12px;overflow:hidden}
/* Section titles */
h1{color:#1e1b4b!important;font-weight:800!important;letter-spacing:-0.5px!important}
h2,h3{color:#312e81!important;font-weight:700!important}
/* Expanders */
.streamlit-expanderHeader{font-size:15px!important;font-weight:600!important;color:#4338ca!important}
/* Dividers */
hr{border-color:rgba(99,102,241,.12)!important}
/* Container borders */
div[data-testid="stVerticalBlock"] > div[data-testid="stExpander"]{border-color:rgba(99,102,241,.12)!important;border-radius:12px!important}
div.stContainer{border-color:rgba(99,102,241,.10)!important}
</style>
""", unsafe_allow_html=True)

df = load_data()
trend = get_trend(df)
top5 = get_top5(df)
top10 = get_top10(df)
all_kec = get_all_kecamatan(df)
komoditas = get_komoditas(df)
dk, sil, rata, inertias, fs = get_clustering(df)
korr = df['Luas Panen'].corr(df['Produksi'])
palet = ["#818cf8","#34d399","#38bdf8","#fb923c","#c084fc","#fbbf24","#f472b6","#a78bfa"]

# --- Plotly theme ---
PLT = dict(template='plotly_white', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
           font=dict(family='Inter', color='#374151'), title_font=dict(color='#1e1b4b', size=16))

st.sidebar.markdown(f"""
<div style="text-align:center;padding:16px 0 8px">
    <span class="material-symbols-rounded" style="font-size:36px;color:#818cf8">agriculture</span>
    <h3 style="color:#e0e7ff;margin:6px 0 2px;font-size:17px">Pertanian BI</h3>
    <p style="color:#64748b;font-size:12px;margin:0">Kelompok 2 — Indramayu</p>
</div>
""", unsafe_allow_html=True)

menu = st.sidebar.radio("Menu Navigasi", [
    "Overview","Trend Produksi","Kecamatan","Komoditas",
    "Korelasi","Clustering","Data Warehouse",
    "Storytelling","Decision Making","Kesimpulan","Dataset"],
    format_func=lambda x: {
        "Overview":f"▸  Overview","Trend Produksi":f"▸  Trend Produksi",
        "Kecamatan":f"▸  Kecamatan","Komoditas":f"▸  Komoditas",
        "Korelasi":f"▸  Korelasi","Clustering":f"▸  Clustering",
        "Data Warehouse":f"▸  Data Warehouse","Storytelling":f"▸  Storytelling",
        "Decision Making":f"▸  Decision Making","Kesimpulan":f"▸  Kesimpulan",
        "Dataset":f"▸  Dataset"
    }[x], label_visibility="collapsed")

# ===================== OVERVIEW =====================
if menu == "Overview":
    st.markdown(f'<h1>{icon(ICO["overview"],28)} Overview Dataset</h1>', unsafe_allow_html=True)
    st.caption("Ringkasan data pertanian Kabupaten Indramayu")
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total Data", f"{len(df):,}")
    c2.metric("Kecamatan", df['Kecamatan'].nunique())
    c3.metric("Jenis Tanaman", df['Jenis Tanaman'].nunique())
    c4.metric("Tahun", f"{int(df['Tahun'].min())}–{int(df['Tahun'].max())}")
    c5,c6,c7,c8 = st.columns(4)
    c5.metric("Total Produksi", f"{df['Produksi'].sum():,.0f}")
    c6.metric("Total Luas Panen", f"{df['Luas Panen'].sum():,.0f}")
    c7.metric("Korelasi Pearson", f"{korr:.3f}")
    c8.metric("Silhouette Score", f"{sil:.3f}")
    st.markdown("---")
    st.markdown(f'### {icon(ICO["group"])} Stakeholder & Kebutuhan Bisnis', unsafe_allow_html=True)
    sk1,sk2 = st.columns(2)
    with sk1:
        with st.container(border=True):
            st.markdown(f'**{icon(ICO["building"],16,"#2563eb")} Stakeholder Utama**', unsafe_allow_html=True)
            st.markdown("- **Dinas Ketahanan Pangan dan Pertanian (DKPP)** Kabupaten Indramayu — otoritas teknis pengelolaan sektor agraria.")
            st.markdown("- **Pemerintah Daerah Kabupaten Indramayu** — pengambil keputusan strategis untuk merumuskan kebijakan pembangunan daerah dan alokasi anggaran sektor pertanian.")
        with st.container(border=True):
            st.markdown(f'**{icon(ICO["data"],16,"#059669")} Key Performance Indicator (KPI)**', unsafe_allow_html=True)
            st.markdown("1. **Total Produksi** — volume hasil panen (Ton/Kuintal) sebagai bukti ketersediaan pangan.")
            st.markdown("2. **Total Luas Panen** — pemanfaatan lahan produktif dalam satuan Hektar.")
            st.markdown("3. **Tingkat Produktivitas** — rasio produksi terhadap luas lahan, mengukur efisiensi pengelolaan.")
    with sk2:
        with st.container(border=True):
            st.markdown(f'**{icon(ICO["search"],16,"#d97706")} Business Questions**', unsafe_allow_html=True)
            st.markdown("**BQ 1:** Wilayah kecamatan mana yang secara konsisten menunjukkan tingkat produktivitas tertinggi dan mana yang memerlukan perhatian khusus akibat rendahnya hasil panen dibandingkan luas lahannya?")
            st.markdown("**BQ 2:** Jenis komoditas sayuran atau buah semusim apa yang memiliki kinerja paling stabil dan memberikan kontribusi terbesar terhadap total produksi daerah selama periode 2018–2025?")
            st.markdown("**BQ 3:** Berdasarkan hasil segmentasi data historis, wilayah kecamatan mana yang harus diprioritaskan oleh pemerintah dalam penyaluran bantuan sarana produksi pertanian dan penguatan program penyuluhan?")
    st.markdown("---")
    col1,col2 = st.columns(2)
    with col1:
        st.subheader("Statistik Deskriptif")
        st.dataframe(df.describe().round(2), use_container_width=True)
    with col2:
        st.subheader("Distribusi Produksi (Aktif > 0)")
        da = df[df['Produksi']>0]
        fig = px.histogram(da, x='Produksi', nbins=50, color_discrete_sequence=['#14b8a6'])
        fig.update_layout(**PLT)
        st.plotly_chart(fig, use_container_width=True)
        st.caption(f"{len(da):,} data aktif — Mean: {da['Produksi'].mean():,.2f} | Median: {da['Produksi'].median():,.2f} | Max: {da['Produksi'].max():,.0f}")
    st.markdown("---")
    st.markdown(f'### {icon(ICO["search"])} Insight Awal (EDA)', unsafe_allow_html=True)
    st.markdown("Melalui proses eksplorasi data, berikut adalah wawasan awal berbasis fakta data yang menjadi landasan kebijakan bisnis:")
    ia1,ia2 = st.columns(2)
    with ia1:
        with st.container(border=True):
            st.markdown(f'**{icon(ICO["kecamatan"],16)} Pemusatan Lumbung Pangan**', unsafe_allow_html=True)
            st.markdown("Ketahanan pangan sektor pertanian semusim sangat bergantung pada beberapa kecamatan utama: **Juntinyuat, Kertasemaya, Bangodua, Patrol, dan Kedokan Bunder**. Jika terjadi gangguan di wilayah tersebut, pasokan komoditas daerah berpotensi terganggu.")
        with st.container(border=True):
            st.markdown(f'**{icon(ICO["correlation"],16)} Kesenjangan Efisiensi**', unsafe_allow_html=True)
            st.markdown("Nilai korelasi antara luas panen dan produksi hanya **0,12** — hubungan positif yang lemah. Luas lahan yang besar tidak selalu menghasilkan produksi yang tinggi.")
    with ia2:
        with st.container(border=True):
            st.markdown(f'**{icon(ICO["calendar"],16)} Pertanian Musiman**', unsafe_allow_html=True)
            st.markdown("Banyaknya data bernilai nol menunjukkan bahwa aktivitas pertanian bersifat **musiman** dan tidak semua komoditas ditanam di setiap kecamatan pada waktu yang sama.")
        with st.container(border=True):
            st.markdown(f'**{icon(ICO["action"],16)} Kebijakan Berbasis Wilayah**', unsafe_allow_html=True)
            st.markdown("Distribusi pupuk, bibit, dan bantuan pertanian sebaiknya **tidak dilakukan merata**, tetapi disesuaikan dengan kondisi wilayah, jenis komoditas, dan pola tanam masing-masing kecamatan.")

# ===================== TREND =====================
elif menu == "Trend Produksi":
    st.markdown(f'<h1>{icon(ICO["trend"],28)} Trend Produksi per Tahun</h1>', unsafe_allow_html=True)
    st.caption("Perkembangan produksi dan luas panen pertanian 2018–2025")
    col1,col2 = st.columns(2)
    with col1:
        fig = px.line(trend, x='Tahun', y='Produksi', markers=True, color_discrete_sequence=['#818cf8'])
        fig.update_layout(**PLT, title='Trend Total Produksi')
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig = px.line(trend, x='Tahun', y='Luas Panen', markers=True, color_discrete_sequence=['#34d399'])
        fig.update_layout(**PLT, title='Trend Total Luas Panen')
        st.plotly_chart(fig, use_container_width=True)
    st.markdown(f'### {icon(ICO["table"])} Data Trend per Tahun', unsafe_allow_html=True)
    st.dataframe(trend, use_container_width=True, hide_index=True)

# ===================== KECAMATAN =====================
elif menu == "Kecamatan":
    st.markdown(f'<h1>{icon(ICO["kecamatan"],28)} Analisis per Kecamatan</h1>', unsafe_allow_html=True)
    fig = px.bar(top5, x='Kecamatan', y='Produksi', color='Kecamatan', color_discrete_sequence=palet, title='Top 5 Kecamatan Lumbung Pertanian (2018-2025)')
    fig.update_layout(**PLT, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    fig2 = px.bar(top10, x='Produksi', y='Kecamatan', orientation='h', color_discrete_sequence=['#818cf8'], title='Top 10 Kecamatan Produksi Tertinggi')
    fig2.update_layout(**PLT, yaxis=dict(autorange='reversed'))
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown("---")
    st.markdown(f'### {icon(ICO["star"],20,"#d97706")} Peringkat Kecamatan — Terbaik & Terburuk', unsafe_allow_html=True)
    rk_best = all_kec.head(5).reset_index(drop=True)
    rk_worst = all_kec.tail(5).sort_values('Produksi').reset_index(drop=True)
    rb1,rb2 = st.columns(2)
    with rb1:
        with st.container(border=True):
            st.markdown(f'**{icon(ICO["arrow"],16,"#059669")} Top 5 Terbaik (Produksi Tertinggi)**', unsafe_allow_html=True)
            for idx, row in rk_best.iterrows():
                color = ["#fbbf24", "#94a3b8", "#b45309", "#4b5563", "#4b5563"][idx]
                medal = icon("emoji_events", 18, color) if idx < 3 else icon("star", 16, color)
                st.markdown(f'{medal} **{row["Kecamatan"]}** — Produksi: **{row["Produksi"]:,.0f}** | Luas Panen: {row["Luas Panen"]:,.0f} Ha', unsafe_allow_html=True)
    with rb2:
        with st.container(border=True):
            st.markdown(f'**{icon(ICO["warning"],16,"#dc2626")} Bottom 5 Terburuk (Produksi Terendah)**', unsafe_allow_html=True)
            for idx, row in rk_worst.iterrows():
                st.markdown(f'{idx+1}. **{row["Kecamatan"]}** — Produksi: **{row["Produksi"]:,.0f}** | Luas Panen: {row["Luas Panen"]:,.0f} Ha')
    st.markdown("---")
    st.markdown(f'### {icon(ICO["clustering"])} Daftar Kecamatan per Cluster', unsafe_allow_html=True)
    st.caption("Kecamatan diurutkan berdasarkan produksi tertinggi dalam setiap cluster")
    cluster_names = {0: "Cluster 0 — Wilayah Unggulan", 1: "Cluster 1 — Produksi Rendah", 2: "Cluster 2 — Luas tapi Belum Optimal"}
    cluster_colors = {0: "#059669", 1: "#d97706", 2: "#7c3aed"}
    cluster_icons = {0: "star", 1: "warning", 2: "crop_landscape"}
    cc1,cc2,cc3 = st.columns(3)
    for col_widget, cl_id in zip([cc1,cc2,cc3], [0,1,2]):
        cl_data = dk[dk['Cluster']==cl_id].sort_values('Produksi', ascending=False)
        with col_widget:
            with st.container(border=True):
                st.markdown(f'**{icon(cluster_icons[cl_id],16,cluster_colors[cl_id])} {cluster_names[cl_id]}**', unsafe_allow_html=True)
                st.caption(f'{len(cl_data)} kecamatan')
                for rank, (_, row) in enumerate(cl_data.iterrows(), 1):
                    prod_fmt = f'{row["Produksi"]:,.0f}'
                    produktivitas = f'{row["Produktivitas"]:.2f}'
                    st.markdown(f'**{rank}.** {row["Kecamatan"]} — {prod_fmt} (π {produktivitas})')
    st.markdown("---")
    st.markdown(f'### {icon(ICO["table"])} Seluruh Kecamatan', unsafe_allow_html=True)
    st.dataframe(all_kec, use_container_width=True, hide_index=True)

# ===================== KOMODITAS =====================
elif menu == "Komoditas":
    st.markdown(f'<h1>{icon(ICO["komoditas"],28)} Analisis Komoditas</h1>', unsafe_allow_html=True)
    tk = komoditas.head(10)
    fig = go.Figure()
    fig.add_trace(go.Bar(y=tk['Jenis Tanaman'], x=tk['Total_Produksi'], name='Total Produksi', orientation='h', marker_color='rgba(129,140,248,.7)'))
    fig.add_trace(go.Bar(y=tk['Jenis Tanaman'], x=tk['Std_Produksi'], name='Std Produksi', orientation='h', marker_color='rgba(251,191,36,.6)'))
    fig.update_layout(**PLT, barmode='group', title='Top 10 Komoditas', yaxis=dict(autorange='reversed'))
    st.plotly_chart(fig, use_container_width=True)
    st.markdown(f'### {icon(ICO["table"])} Seluruh Komoditas', unsafe_allow_html=True)
    st.dataframe(komoditas, use_container_width=True, hide_index=True)

# ===================== KORELASI =====================
elif menu == "Korelasi":
    st.markdown(f'<h1>{icon(ICO["korelasi"],28)} Korelasi Luas Panen & Produksi</h1>', unsafe_allow_html=True)
    st.markdown(f'{icon(ICO["correlation"])} Nilai Korelasi Pearson: **{korr:.3f}**', unsafe_allow_html=True)
    da = df[df['Produksi']>0]
    fig = px.scatter(da, x='Luas Panen', y='Produksi', opacity=0.5, color_discrete_sequence=['#fb923c'], title='Scatter Plot — Luas Panen vs Produksi')
    fig.update_layout(**PLT)
    st.plotly_chart(fig, use_container_width=True)
    st.caption(f"Data aktif (Produksi > 0): {len(da):,} titik data")
    st.markdown("---")
    st.markdown(f'### {icon(ICO["info"])} Interpretasi Keterkaitan', unsafe_allow_html=True)
    st.markdown(f'<div class="insight-box">Nilai korelasi Pearson <b>{korr:.3f}</b> menunjukkan hubungan yang <b>positif tetapi sangat lemah</b>. Artinya, peningkatan luas panen memang cenderung diikuti oleh peningkatan produksi, tetapi hubungannya tidak kuat. Dengan kata lain, <b>luas lahan yang besar tidak selalu menjamin produksi yang tinggi</b>.</div>', unsafe_allow_html=True)
    st.markdown("Faktor lain seperti **kualitas lahan, jenis tanaman, teknik budidaya, cuaca, irigasi, dan pengelolaan pertanian** kemungkinan juga berpengaruh lebih besar terhadap hasil produksi.")

# ===================== CLUSTERING =====================
elif menu == "Clustering":
    st.markdown(f'<h1>{icon(ICO["clustering"],28)} K-Means Clustering</h1>', unsafe_allow_html=True)
    st.caption("Pengelompokan kecamatan berdasarkan Luas Panen, Produksi, dan Produktivitas")
    col1,col2 = st.columns(2)
    with col1:
        fig = px.line(x=list(range(1,10)), y=inertias, markers=True, color_discrete_sequence=['#f472b6'], title='Elbow Method', labels={'x':'Jumlah Cluster (K)','y':'Inertia'})
        fig.update_layout(**PLT)
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig = px.scatter(dk, x='Luas Panen', y='Produksi', color=dk['Cluster'].astype(str), title=f'Hasil Clustering (K=3) — Silhouette: {sil:.3f}', color_discrete_sequence=['#38bdf8','#fb923c','#c084fc'])
        fig.update_traces(marker=dict(size=10))
        fig.update_layout(**PLT)
        st.plotly_chart(fig, use_container_width=True)
    st.markdown(f'### {icon(ICO["table"])} Rata-rata per Cluster', unsafe_allow_html=True)
    st.dataframe(rata.round(2), use_container_width=True, hide_index=True)
    st.markdown(f'### {icon(ICO["group"])} Detail Kecamatan per Cluster', unsafe_allow_html=True)
    st.dataframe(dk.sort_values(['Cluster','Produksi'], ascending=[True,False]).round(2), use_container_width=True, hide_index=True)
    st.markdown("---")
    st.markdown(f'### {icon(ICO["info"])} Interpretasi Cluster', unsafe_allow_html=True)
    ic1,ic2,ic3 = st.columns(3)
    with ic1:
        with st.container(border=True):
            st.markdown('<div class="cc cc-0"><b>Cluster 0 — Wilayah Unggulan</b></div>', unsafe_allow_html=True)
            st.markdown("Rata-rata produksi tertinggi **480.841,14** dengan produktivitas **20,15**. Kecamatan: Bangodua, Gabuswetan, Haurgeulis, Juntinyuat, Kandanghaur, Karangampel, Kertasemaya, Losarang, Sukagumiwang, Widasari.")
            st.markdown("Wilayah ini dapat dijadikan prioritas untuk **mempertahankan produksi, penguatan rantai pasok**, dan pengembangan sebagai sentra produksi pertanian.")
    with ic2:
        with st.container(border=True):
            st.markdown('<div class="cc cc-1"><b>Cluster 1 — Produksi Rendah</b></div>', unsafe_allow_html=True)
            st.markdown("Rata-rata produksi paling rendah **98.858,69** dengan produktivitas **7,44**. Kecamatan: Balongan, Bongas, Cantigi, Cikedung, Jatibarang, Krangkeng, Lelea, Lohbener, Pasekan, Sindang, Sliyeg, Sukra, Tukdana.")
            st.markdown("Perlu perhatian lebih: **peningkatan produktivitas, perbaikan teknik budidaya, penyuluhan**, dan bantuan sarana produksi pertanian.")
    with ic3:
        with st.container(border=True):
            st.markdown('<div class="cc cc-2"><b>Cluster 2 — Luas tapi Belum Optimal</b></div>', unsafe_allow_html=True)
            st.markdown("Rata-rata luas panen paling besar **69.004,13** Ha, tetapi produktivitas hanya **7,55**. Kecamatan: Anjatan, Arahan, Gantar, Indramayu, Kedokan Bunder, Kroya, Patrol, Terisi.")
            st.markdown("Perlu prioritas program peningkatan efisiensi: **penyuluhan, bantuan pupuk, penguatan irigasi**, dan penggunaan teknologi pertanian.")

# ===================== DATA WAREHOUSE =====================
elif menu == "Data Warehouse":
    st.markdown(f'<h1>{icon(ICO["warehouse"],28)} Skema Data Warehouse</h1>', unsafe_allow_html=True)
    st.caption("Star Schema — Tabel Dimensi & Fakta")
    c1,c2,c3 = st.columns(3)
    with c1:
        st.markdown(f'#### {icon(ICO["calendar"],18,"#2563eb")} dim_waktu', unsafe_allow_html=True)
        st.markdown("- **id_waktu** (PK)\n- Tahun")
        st.caption("8 record (2018–2025)")
    with c2:
        st.markdown(f'#### {icon(ICO["kecamatan"],18,"#2563eb")} dim_kecamatan', unsafe_allow_html=True)
        st.markdown("- **id_kecamatan** (PK)\n- Kecamatan")
        st.caption("31 record")
    with c3:
        st.markdown(f'#### {icon(ICO["komoditas"],18,"#2563eb")} dim_tanaman', unsafe_allow_html=True)
        st.markdown("- **id_tanaman** (PK)\n- Jenis Tanaman")
        st.caption("30 record")
    st.markdown("---")
    st.markdown(f'#### {icon(ICO["check"],18,"#059669")} fact_pertanian', unsafe_allow_html=True)
    c1,c2,c3 = st.columns(3)
    with c1:
        st.markdown("**Foreign Keys**\n- id_waktu (FK)\n- id_kecamatan (FK)\n- id_tanaman (FK)")
    with c2:
        st.markdown("**Measures**\n- luas_panen\n- produksi\n- produktivitas")
    with c3:
        st.markdown("**Info**\n- 6,076 record\n- produktivitas = produksi / luas_panen")
    st.markdown("---")
    st.markdown(f'### {icon(ICO["info"])} Konsep Data Warehouse', unsafe_allow_html=True)
    st.markdown("Data Warehouse merupakan sistem penyimpanan data yang digunakan untuk mendukung proses analisis dan pengambilan keputusan. Data yang disimpan bersifat **terintegrasi, terstruktur, dan historis**. Skema yang digunakan adalah **Star Schema** karena memiliki struktur sederhana, mudah dipahami, serta mendukung proses analisis data dengan cepat.")
    st.markdown("---")
    st.markdown(f'### {icon(ICO["trend"])} Proses ETL (Extract, Transform, Load)', unsafe_allow_html=True)
    e1,e2,e3 = st.columns(3)
    with e1:
        with st.container(border=True):
            st.markdown(f'**{icon(ICO["warehouse"],16,"#2563eb")} Extract**', unsafe_allow_html=True)
            st.markdown("Pengambilan data dari dua file CSV: **data luas panen** dan **data produksi** pertanian Kabupaten Indramayu menggunakan `pandas.read_csv()`.")
    with e2:
        with st.container(border=True):
            st.markdown(f'**{icon(ICO["action"],16,"#d97706")} Transform**', unsafe_allow_html=True)
            st.markdown("Cleaning data (spasi berlebih), penanganan missing value, perubahan tipe data ke numerik, penghapusan duplikat, dan **integrasi** dua dataset berdasarkan Kecamatan, Tahun, Jenis Tanaman.")
    with e3:
        with st.container(border=True):
            st.markdown(f'**{icon(ICO["check"],16,"#059669")} Load**', unsafe_allow_html=True)
            st.markdown("Hasil transformasi disimpan ke `dataset_pertanian_indramayu.csv` — **6.076 baris** data bersih dari 31 kecamatan, 8 tahun, 5 kolom utama.")

# ===================== STORYTELLING =====================
elif menu == "Storytelling":
    st.markdown(f'<h1>{icon(ICO["story"],28)} Data Storytelling & Insight</h1>', unsafe_allow_html=True)
    st.caption("BAB 10 — Potret Pertanian Semusim Kabupaten Indramayu 2018–2025")
    st.markdown(f'### {icon(ICO["search"])} Apa yang terjadi?', unsafe_allow_html=True)
    st.markdown("Selama delapan tahun pencatatan dari 2018 hingga 2025, sektor pertanian sayuran dan buah semusim Kabupaten Indramayu menunjukkan pola yang **timpang namun memiliki potensi besar**. Dari **6.076 rekaman data** yang mencakup **31 kecamatan** dan beragam komoditas, ditemukan bahwa nilai median Produksi dan Luas Panen keduanya bernilai nol. Ini bukan berarti tidak ada hasil panen — melainkan menggambarkan kenyataan bahwa tidak semua komoditas ditanam di seluruh kecamatan pada setiap tahun. Pertanian bersifat musiman dan sangat terkonsentrasi.")
    c1,c2,c3 = st.columns(3)
    c1.metric("Lonjakan 2024", "4.83 Juta")
    c2.metric("Penurunan 2025", "4.01 Juta")
    c3.metric("Luas Panen 2025", "263,272 Ha ↑")
    st.markdown("Lonjakan paling mencolok terjadi pada tahun 2024, di mana total produksi melonjak drastis hingga sekitar **4,83 juta**, naik berkali lipat dibandingkan periode 2018–2023 yang hanya berkisar 27.000 hingga 42.000 per tahun. Pada 2025, produksi sedikit menurun ke kisaran 4,01 juta meskipun luas panen justru bertambah menjadi 263.272 hektar.")
    st.markdown("---")
    st.markdown(f'### {icon(ICO["info"],20,"#d97706")} Mengapa terjadi?', unsafe_allow_html=True)
    st.markdown("Ketimpangan produksi antar wilayah dijelaskan secara kuat oleh hasil **K-Means Clustering**. Kecamatan pada Cluster 0 seperti Juntinyuat, Kertasemaya, dan Bangodua mampu mencapai produktivitas rata-rata **20,15** — hampir tiga kali lipat dibanding Cluster 2 yang hanya **7,55** meski memiliki lahan **3,8 kali lebih luas**.")
    st.markdown(f'<div class="insight-box">{icon(ICO["decision"],18,"#4f46e5")} Faktor penentu produktivitas bukan semata-mata ketersediaan lahan, melainkan <b>kualitas pengelolaan</b>: teknik budidaya, akses irigasi, ketersediaan sarana produksi, dan kapasitas petani. Nilai korelasi Pearson yang hanya <b>0,126</b> antara luas panen dan produksi secara matematis mempertegas kesimpulan ini.</div>', unsafe_allow_html=True)
    st.markdown("Di sisi komoditas, **Terung** (total produksi 1.086.159), **Kacang Panjang** (1.038.729), dan **Cabai Rawit** (1.030.479) mendominasi kontribusi produksi. Namun ketiganya memiliki standar deviasi produksi yang tinggi (di atas 230.000).")
    st.markdown("---")
    st.markdown(f'### {icon(ICO["warning"],20,"#dc2626")} Dampaknya apa?', unsafe_allow_html=True)
    st.markdown("Ketergantungan produksi pada segelintir kecamatan menciptakan **risiko konsentrasi pasokan pangan daerah**. Jika kecamatan seperti Juntinyuat atau Kertasemaya mengalami gagal panen akibat bencana atau perubahan iklim, ketahanan pangan daerah secara keseluruhan akan terdampak signifikan.")
    st.markdown(f'<div class="opp-box">{icon(ICO["impact"],18,"#059669")} Terdapat peluang besar yang belum dioptimalkan: kecamatan-kecamatan Cluster 2 seperti <b>Anjatan, Gantar, dan Indramayu</b> memiliki lahan sangat luas tetapi produktivitas rendah — artinya dengan intervensi yang tepat, produksi daerah masih dapat ditingkatkan secara substansial <b>tanpa harus membuka lahan baru</b>.</div>', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown(f'### {icon(ICO["clustering"])} Evaluasi Hasil Clustering', unsafe_allow_html=True)
    c1,c2,c3 = st.columns(3)
    with c1:
        st.metric("Silhouette Score", "0,381")
        st.caption("Kategori **cukup** — model mampu membentuk kelompok tetapi pemisahan belum sepenuhnya jelas.")
    with c2:
        st.metric("KPI Analisis", "3 Indikator")
        st.caption("Total Produksi, Total Luas Panen, dan Produktivitas.")
    with c3:
        st.metric("Keterbatasan", "K-Means")
        st.caption("Sensitif terhadap outlier, hanya data numerik. Faktor tanah, cuaca, irigasi belum dimasukkan.")
    st.markdown("Model K-Means sudah cukup baik untuk memberikan gambaran awal segmentasi wilayah. Namun, kualitas model dapat ditingkatkan dengan mencoba jumlah cluster lain, menambahkan variabel tambahan, atau membandingkan dengan metode clustering lain seperti Hierarchical Clustering.")
    st.markdown("---")
    st.markdown(f'### {icon(ICO["correlation"])} Evaluasi Berdasarkan KPI', unsafe_allow_html=True)
    st.markdown("KPI yang digunakan: **Total Produksi, Total Luas Panen, dan Produktivitas**. Berdasarkan KPI tersebut, wilayah dengan produksi tertinggi adalah **Juntinyuat, Kertasemaya, Bangodua, Patrol, dan Kedokan Bunder**. Dari hasil clustering, **Cluster 0** menjadi kelompok paling unggul. Wilayah **Cluster 2** penting diperhatikan karena luas panen terbesar namun produktivitas belum setinggi Cluster 0.")
    st.markdown("---")
    st.markdown(f'### {icon(ICO["data"])} Jawaban Business Questions', unsafe_allow_html=True)
    with st.expander("**BQ 1** — Wilayah mana yang produktivitas tertinggi dan perlu perhatian khusus?"):
        st.markdown("Wilayah dengan produktivitas tertinggi berada pada **Cluster 0** (rata-rata 20,15): Juntinyuat, Kertasemaya, Bangodua, Gabuswetan, Haurgeulis, Kandanghaur, Karangampel, Losarang, Sukagumiwang, dan Widasari.")
        st.markdown("Perhatian khusus diperlukan untuk **Cluster 2**: Anjatan, Arahan, Gantar, Indramayu, Kedokan Bunder, Kroya, Patrol, dan Terisi — memiliki luas panen 69.004,13 Ha tetapi produktivitas hanya 7,55. Wilayah ini cocok menjadi sasaran **bantuan sarana produksi, penguatan irigasi, dan peningkatan teknologi pertanian**.")
    with st.expander("**BQ 2** — Komoditas apa yang paling stabil dan kontribusi terbesar?"):
        st.markdown("Komoditas dengan total produksi tertinggi: **Terung** (1.086.159), **Kacang Panjang** (1.038.729), dan **Cabai Rawit** (1.030.479). Ketiga komoditas ini mendominasi kontribusi produksi daerah.")
        st.markdown("Namun, ketiganya memiliki **standar deviasi produksi >230.000** yang mengindikasikan ketidakstabilan antar wilayah dan tahun. Komoditas berproduksi tinggi perlu dijaga kestabilannya melalui penjadwalan tanam terkoordinasi dan sistem peringatan dini hama/penyakit.")
    with st.expander("**BQ 3** — Wilayah mana yang harus diprioritaskan untuk bantuan?"):
        st.markdown("Berdasarkan K-Means Clustering, wilayah yang perlu diprioritaskan:")
        st.markdown("- **Cluster 2** (Anjatan, Arahan, Gantar, Indramayu, Kedokan Bunder, Kroya, Patrol, Terisi) — luas panen besar tetapi produktivitas belum optimal. Cocok untuk bantuan sarana produksi dan teknologi.")
        st.markdown("- **Cluster 1** (Balongan, Bongas, Cantigi, Cikedung, Jatibarang, dll.) — rata-rata produksi paling rendah. Membutuhkan **penyuluhan, pelatihan petani**, dan pengembangan komoditas yang sesuai kondisi wilayah.")

# ===================== DECISION MAKING =====================
elif menu == "Decision Making":
    st.markdown(f'<h1>{icon(ICO["decision"],28)} Data-Driven Decision Making</h1>', unsafe_allow_html=True)
    st.caption("BAB 11 — Rekomendasi kebijakan bagi DKPP Kabupaten Indramayu")
    decisions = [
        {"no":"1","title":"Prioritaskan Intervensi Intensifikasi di Cluster 2","data":"Kecamatan **Anjatan, Arahan, Gantar, Indramayu, Kedokan Bunder, Kroya, Patrol, dan Terisi** memiliki rata-rata total luas panen sebesar **69.004,13 hektar** — tertinggi di antara semua cluster — namun rata-rata produktivitasnya hanya **7,55**, jauh di bawah Cluster 0 yang mencapai **20,15**.","action":"Mengalokasikan program intensifikasi pertanian secara prioritas ke Cluster 2, meliputi: perbaikan dan perluasan jaringan irigasi, distribusi pupuk subsidi berbasis kebutuhan lahan aktual, penerapan teknologi pertanian presisi, dan pendampingan teknis rutin dari penyuluh pertanian lapangan.","impact":"Peningkatan produktivitas dari rata-rata 7,55 mendekati nilai Cluster 0 (20,15) akan menghasilkan tambahan produksi yang sangat signifikan dari lahan yang sudah tersedia, tanpa perlu membuka lahan baru."},
        {"no":"2","title":"Perkuat Program Penyuluhan dan Diversifikasi di Cluster 1","data":"Kecamatan **Balongan, Bongas, Cantigi, Cikedung, Jatibarang, Krangkeng, Lelea, Lohbener, Pasekan, Sindang, Sliyeg, Sukra, dan Tukdana** masuk dalam Cluster 1 dengan rata-rata produksi paling rendah (**98.858,69**) dan luas panen terkecil (**10.202,06 hektar**).","action":"Mengembangkan program penyuluhan pertanian intensif yang mencakup pelatihan teknik budidaya modern, fasilitasi akses permodalan bagi petani kecil, dan kajian kesesuaian komoditas berdasarkan karakteristik tanah dan iklim lokal.","impact":"Peningkatan kapasitas petani dan optimalisasi pilihan komoditas akan menaikkan produktivitas wilayah Cluster 1, mengurangi disparitas produksi antar kecamatan."},
        {"no":"3","title":"Pertahankan Keunggulan Cluster 0 sebagai Sentra Produksi","data":"Kecamatan **Bangodua, Gabuswetan, Haurgeulis, Juntinyuat, Kandanghaur, Karangampel, Kertasemaya, Losarang, Sukagumiwang, dan Widasari** telah terbukti menjadi wilayah unggulan dengan produktivitas **20,15** dan kontribusi produksi tertinggi.","action":"Mengintegrasikan kecamatan Cluster 0 ke dalam program pengembangan rantai pasok pertanian daerah, termasuk: pembangunan fasilitas pasca panen (cold storage, gudang), kemudahan akses ke pasar regional dan ekspor, serta penguatan kelembagaan kelompok tani.","impact":"Mempertahankan dan meningkatkan produktivitas wilayah unggulan sekaligus meningkatkan pendapatan petani melalui peningkatan kualitas rantai nilai komoditas."},
        {"no":"4","title":"Fokus Pengembangan pada Komoditas Prioritas","data":"**Terung, Kacang Panjang, dan Cabai Rawit** adalah tiga komoditas dengan total produksi tertinggi. Namun, ketiganya memiliki standar deviasi produksi yang tinggi (>230.000), mengindikasikan ketidakstabilan antar wilayah dan tahun.","action":"Menyusun roadmap komoditas unggulan daerah yang mencakup program stabilisasi produksi melalui penjadwalan tanam terkoordinasi, sistem peringatan dini hama/penyakit, dan skema asuransi pertanian untuk komoditas prioritas.","impact":"Stabilisasi produksi komoditas unggulan akan mengurangi fluktuasi pasokan pasar, menjaga kestabilan harga, dan memberikan kepastian pendapatan bagi petani di seluruh kecamatan."}
    ]
    for d in decisions:
        with st.container(border=True):
            st.markdown(f"### {d['no']}. {d['title']}")
            st.markdown(f'<div class="tag tag-data">{icon(ICO["data"],14,"#4338ca")} Dasar Data</div>', unsafe_allow_html=True)
            st.markdown(d['data'])
            st.markdown(f'<div class="tag tag-act">{icon(ICO["action"],14,"#b45309")} Keputusan</div>', unsafe_allow_html=True)
            st.markdown(d['action'])
            if d['impact']:
                st.markdown(f'<div class="tag tag-imp">{icon(ICO["impact"],14,"#047857")} Dampak</div>', unsafe_allow_html=True)
                st.markdown(d['impact'])

# ===================== KESIMPULAN =====================
elif menu == "Kesimpulan":
    st.markdown(f'<h1>{icon(ICO["conclusion"],28)} Kesimpulan</h1>', unsafe_allow_html=True)
    st.caption("BAB 12 — Ringkasan hasil penelitian Business Intelligence")
    with st.container(border=True):
        st.markdown(f'### {icon(ICO["school"])} Hasil Utama', unsafe_allow_html=True)
        st.markdown("Penelitian ini telah berhasil membangun sistem Business Intelligence secara **end-to-end** untuk menganalisis produktivitas dan pemetaan potensi pertanian sayuran dan buah semusim di Kabupaten Indramayu periode 2018–2025.")
        st.markdown("Dari **6.076 rekaman data** yang diintegrasikan dari dua sumber (data luas panen dan produksi BPS/Open Data Indramayu), sistem berhasil mengidentifikasi pola produksi, melakukan segmentasi wilayah, dan menghasilkan rekomendasi kebijakan berbasis data.")
        st.markdown("**K-Means Clustering** dengan K=3 (Silhouette Score 0,381) berhasil mengidentifikasi tiga profil wilayah yang berbeda secara signifikan dalam hal produktivitas, yang menjadi dasar rekomendasi kebijakan intervensi yang tepat sasaran.")
        c1,c2,c3 = st.columns(3)
        with c1:
            st.markdown('<div class="cc cc-0"><b>Cluster 0</b><br>Wilayah Unggulan<br>Produktivitas 20,15</div>', unsafe_allow_html=True)
        with c2:
            st.markdown('<div class="cc cc-1"><b>Cluster 1</b><br>Produksi Rendah<br>Perlu penyuluhan</div>', unsafe_allow_html=True)
        with c3:
            st.markdown('<div class="cc cc-2"><b>Cluster 2</b><br>Lahan Luas<br>Produktivitas belum optimal</div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown(f'### {icon(ICO["key"])} Insight Utama', unsafe_allow_html=True)
        st.markdown("""
- Kecamatan **Juntinyuat, Kertasemaya, dan Bangodua** menjadi tulang punggung produksi daerah.
- Nilai korelasi Pearson **0,126** membuktikan bahwa luas lahan bukan penentu utama produktivitas.
- Lonjakan produksi signifikan terjadi pada 2024 (**4,83 juta**), namun diikuti penurunan pada 2025 meski luas lahan bertambah — menandakan perlunya evaluasi faktor non-lahan.
- Komoditas **Terung, Kacang Panjang, dan Cabai Rawit** mendominasi produksi namun menunjukkan variabilitas tinggi antar wilayah.
""")
    with st.container(border=True):
        st.markdown(f'### {icon(ICO["building"])} Manfaat bagi Stakeholder', unsafe_allow_html=True)
        st.markdown("Sistem ini memberikan **DKPP Kabupaten Indramayu** alat analitik yang dapat digunakan untuk:")
        st.markdown("""
- Mengalokasikan bantuan pertanian secara **tepat sasaran** berdasarkan profil cluster setiap kecamatan.
- Memantau **tren produksi tahunan** dan mengidentifikasi wilayah yang membutuhkan intervensi prioritas.
- Mendukung terwujudnya **Smart Economy** dan **Smart Governance** dalam kerangka Smart City Kabupaten Indramayu.
""")

# ===================== DATASET =====================
elif menu == "Dataset":
    st.markdown(f'<h1>{icon(ICO["dataset"],28)} Dataset</h1>', unsafe_allow_html=True)
    st.caption("Informasi sumber data dan unduh dataset yang digunakan dalam analisis")
    st.markdown("---")
    st.markdown(f'### {icon(ICO["source"])} Sumber Dataset', unsafe_allow_html=True)
    st.markdown("Dataset yang digunakan dalam proyek Business Intelligence ini bersifat **multi-source**, diperoleh dari portal data terbuka resmi **Badan Pusat Statistik (BPS) Kabupaten Indramayu**.")
    s1,s2 = st.columns(2)
    with s1:
        with st.container(border=True):
            st.markdown(f'**{icon(ICO["area"],16,"#2563eb")} Data Luas Panen**', unsafe_allow_html=True)
            st.markdown("Luas Panen Tanaman Sayuran dan Buah-Buahan Semusim Menurut Kecamatan dan Jenis Tanaman (ha) di Kabupaten Indramayu.")
            st.link_button("Buka Sumber BPS", "https://indramayukab.bps.go.id/id/statistics-table/3/YlhOVmIxcG1abmRxVURoS1dFbFVTamhaUml0aWR6MDkjMw==/luas-panen-tanaman-sayuran-dan-buah-buahan-semusim-menurut-kecamatan-dan-jenis-tanaman-di-kabupaten-indramayu--2019.html", use_container_width=True)
    with s2:
        with st.container(border=True):
            st.markdown(f'**{icon(ICO["data"],16,"#059669")} Data Produksi**', unsafe_allow_html=True)
            st.markdown("Produksi Tanaman Sayuran dan Buah-Buahan Semusim Menurut Kecamatan dan Jenis Tanaman di Kabupaten Indramayu.")
            st.link_button("Buka Sumber BPS", "https://indramayukab.bps.go.id/id/statistics-table/3/ZUhFd1JtZzJWVVpqWTJsV05XTllhVmhRS1hoNFFUMDkjMw==/produksi-tanaman-sayuran-dan-buah-buahan-semusim-menurut-kecamatan-dan-jenis-tanaman---di-kabupaten-indramayu--2019.html", use_container_width=True)
    st.markdown("---")
    st.markdown(f'### {icon(ICO["info"])} Deskripsi Dataset', unsafe_allow_html=True)
    st.markdown("Kedua dataset diintegrasikan menjadi satu tabel komprehensif melalui proses **data merging** menggunakan tiga atribut kunci: Kecamatan, Tahun, dan Jenis Tanaman.")
    d1,d2,d3,d4,d5 = st.columns(5)
    d1.metric("Jumlah Data", f"{len(df):,}")
    d2.metric("Kecamatan", df['Kecamatan'].nunique())
    d3.metric("Jenis Tanaman", df['Jenis Tanaman'].nunique())
    d4.metric("Rentang Tahun", f"{int(df['Tahun'].min())}\u2013{int(df['Tahun'].max())}")
    d5.metric("Jumlah Fitur", "5")
    with st.container(border=True):
        st.markdown("**Struktur Kolom Dataset:**")
        st.markdown("- **Tahun** (Numerik) \u2014 Tahun pencatatan hasil panen")
        st.markdown("- **Kecamatan** (Kategorikal) \u2014 Nama wilayah tingkat kecamatan")
        st.markdown("- **Jenis Tanaman** (Kategorikal) \u2014 Jenis komoditas sayuran atau buah semusim")
        st.markdown("- **Luas Panen** (Numerik) \u2014 Total luas lahan yang dipanen dalam satuan Hektar")
        st.markdown("- **Produksi** (Numerik) \u2014 Total hasil panen dalam satuan Kuintal/Ton")
    st.markdown("---")
    st.markdown(f'### {icon(ICO["table"])} Preview Dataset', unsafe_allow_html=True)
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.markdown("---")
    st.markdown(f'### {icon(ICO["download"])} Unduh Dataset', unsafe_allow_html=True)
    csv_data = df.to_csv(index=False).encode('utf-8')
    df_luas = pd.read_csv(r'd:\business intelegent\tugas besar bi\gabungan_luas_panen_indramayu.csv')
    df_prod = pd.read_csv(r'd:\business intelegent\tugas besar bi\gabungan_produksi_sayuran_indramayu.csv')
    dl1,dl2,dl3 = st.columns(3)
    with dl1:
        st.download_button(
            label="Dataset Gabungan (Hasil ETL)",
            data=csv_data,
            file_name="dataset_pertanian_indramayu.csv",
            mime="text/csv",
            use_container_width=True
        )
    with dl2:
        st.download_button(
            label="Data Luas Panen",
            data=df_luas.to_csv(index=False).encode('utf-8'),
            file_name="gabungan_luas_panen_indramayu.csv",
            mime="text/csv",
            use_container_width=True
        )
    with dl3:
        st.download_button(
            label="Data Produksi",
            data=df_prod.to_csv(index=False).encode('utf-8'),
            file_name="gabungan_produksi_sayuran_indramayu.csv",
            mime="text/csv",
            use_container_width=True
        )
