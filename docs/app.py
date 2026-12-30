
import pandas as pd
import streamlit as st

df = pd.read_csv("yanginlar.csv")

st.title("ABD Yangın Analizi")                         #Web sitesi başlığını büyük başlık olarak yazar.
st.write("Veri: NIFC, Aralık 2025 - Kasım 2026")       #Açıklama yazısı

eyaletler = ["Tümü"] + sorted(df["eyalet"].unique())   #"Tümü" + bütün eyaletler
secim = st.selectbox("Eyalet seç", eyaletler)          #Açılır liste
if secim != "Tümü":                                    #Eyalet seçildiyse
    df = df[df["eyalet"] == secim]                     #Yalnızca onun yangınlarını tutar

st.metric("Yangın sayısı", len(df))                                #Yangınları sayar
st.metric("Yanan alan (hektar)", round(df["alan_hektar"].sum()))   #Alanları toplar

st.subheader("Aylara Göre Yangın Sayısı")
st.bar_chart(df.groupby("ay")["id"].count())           #Çubuk grafik çizdirir.

st.subheader("Nedenlere Göre Yanan Alan (hektar)")
st.bar_chart(df.groupby("neden")["alan_hektar"].sum()) #Çubuk grafik çizdirir.

st.subheader("Yangın Haritası")
st.map(df, latitude="enlem", longitude="boylam")       #Harita grafiği çizdirir

st.subheader("En Büyük 10 Yangın")
st.dataframe(df.nlargest(10, "alan_hektar"))           #Tablo grafiği çizdirir
