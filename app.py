import streamlit as st
import pandas as pd

url = "https://raw.githubusercontent.com/USER/REPO/main/clustered_health_data.csv"
df = pd.read_csv(url)

# tampilkan kolom untuk cek
st.write("Kolom dataset:", df.columns.tolist())

# cari nama kolom cluster
cluster_col = None
for col in df.columns:
    if "cluster" in col.lower():
        cluster_col = col
        break

if cluster_col is None:
    st.error("❌ Tidak ditemukan kolom cluster di dataset!")
    st.stop()

cluster = st.selectbox("Pilih Cluster:", sorted(df[cluster_col].unique()))
filtered = df[df[cluster_col] == cluster]

st.write("Data Cluster:", filtered)
