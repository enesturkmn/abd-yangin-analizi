
import pandas as pd
import matplotlib.pyplot as plt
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

#1. grafik: aylara göre yangın sayısı
aylik_sayi = df.groupby("ay")["id"].count()
fig, ax = plt.subplots()                               #Boş grafik açar
ax.bar(aylik_sayi.index, aylik_sayi.values)            #Çubukları çizer
ax.set_title("Aylara Göre Yangın Sayısı")
ax.set_xlabel("Ay")
ax.set_ylabel("Yangın sayısı")
ax.tick_params(axis="x", rotation=90)                  #Ay adlarını dik yazar
st.pyplot(fig)                                         #Grafiği sayfada gösterir

#2. grafik: nedenlere göre yanan alan
neden_alan = df.groupby("neden")["alan_hektar"].sum()
fig, ax = plt.subplots()
ax.bar(neden_alan.index, neden_alan.values)
ax.set_title("Nedenlere Göre Yanan Alan")
ax.set_xlabel("Çıkış nedeni")
ax.set_ylabel("Yanan alan (hektar)")
ax.ticklabel_format(axis="y", style="plain")           #Büyük sayıları açık yazar
st.pyplot(fig)

#3. grafik: yangın haritası
buyuk = df[df["alan_hektar"] >= 4000]                  #4000 hektar ve üzeri yangınlar
fig, ax = plt.subplots()
ax.scatter(df["boylam"], df["enlem"], s=8, color="green", label="Tüm yangınlar")
ax.scatter(buyuk["boylam"], buyuk["enlem"], s=8, color="red", label="4.000 hektar ve üzeri")
ax.set_title("ABD Yangın Haritası")
ax.set_xlabel("Boylam")
ax.set_ylabel("Enlem")
ax.legend()
st.pyplot(fig)

plt.close("all")                                       #Grafikleri bellekten siler

st.subheader("En Büyük 10 Yangın")
st.dataframe(df.nlargest(10, "alan_hektar"))           #Tabloyu gösterir
