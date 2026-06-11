import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

def load_data():
    df = pd.read_csv('dataset_pertanian_indramayu.csv')
    return df

def get_trend(df):
    return df.groupby('Tahun')[['Luas Panen','Produksi']].sum().reset_index()

def get_top5(df):
    return df.groupby('Kecamatan')['Produksi'].sum().nlargest(5).reset_index()

def get_top10(df):
    return df.groupby('Kecamatan')['Produksi'].sum().sort_values(ascending=False).head(10).reset_index()

def get_all_kecamatan(df):
    return df.groupby('Kecamatan')[['Luas Panen','Produksi']].sum().sort_values('Produksi', ascending=False).reset_index()

def get_komoditas(df):
    pt = df.groupby('Jenis Tanaman')['Produksi'].sum().reset_index(name='Total_Produksi')
    py = df.groupby(['Jenis Tanaman','Tahun'])['Produksi'].sum().reset_index()
    st = py.groupby('Jenis Tanaman')['Produksi'].std().reset_index(name='Std_Produksi')
    a = pd.merge(pt, st, on='Jenis Tanaman')
    return a.sort_values(by=['Total_Produksi','Std_Produksi'], ascending=[False,True]).reset_index(drop=True)

def get_clustering(df):
    dc = df.copy()
    dc['Produktivitas'] = np.where(dc['Luas Panen']>0, dc['Produksi']/dc['Luas Panen'], 0)
    dk = dc.groupby('Kecamatan').agg({'Luas Panen':'sum','Produksi':'sum','Produktivitas':'mean'}).reset_index()
    fitur = dk[['Luas Panen','Produksi','Produktivitas']]
    scaler = StandardScaler()
    fs = scaler.fit_transform(fitur)
    km = KMeans(n_clusters=3, random_state=42, n_init=10)
    dk['Cluster'] = km.fit_predict(fs)
    sil = silhouette_score(fs, dk['Cluster'])
    def label(row):
        if row['Produksi'] >= dk['Produksi'].quantile(0.66): return 'Produksi Tinggi'
        elif row['Produksi'] >= dk['Produksi'].quantile(0.33): return 'Produksi Sedang'
        else: return 'Produksi Rendah'
    dk['Kategori'] = dk.apply(label, axis=1)
    rata = dk.groupby('Cluster')[['Luas Panen','Produksi','Produktivitas']].mean().reset_index()
    inertias = []
    for k in range(1,10):
        m = KMeans(n_clusters=k, random_state=42, n_init=10)
        m.fit(fs)
        inertias.append(round(m.inertia_,2))
    return dk, sil, rata, inertias, fs
