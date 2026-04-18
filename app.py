import streamlit as st
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Modeli ve Sözlüğü Yükle
p = joblib.load('model_user_profiling.pkl')

# GÜNCEL SÖZLÜK (0'dan 5'e kadar)
cluster_names = {
    0: "Ortalama Kitlesi (Standard Users) ⚖️",
    1: "Reklamın Yıldızları (Efficient Clickers) 🎯",
    2: "Bağımlı Gezginler A (High-Engagers) 📱",
    3: "Bağımlı Gezginler B (Heavy Browsers) 📱",
    4: "Hayaletler (Inactive Users) 👻",
    5: "Yeni Keşfedilen Grup ✨" 
}

st.title("👤 Kullanıcı Analiz ve Segmentasyon")

# 2. Girişler
age = st.selectbox("Yaş Grubu", ["18-24", "25-34", "35-44", "45-54", "55-64", "65+"])
income = st.selectbox("Gelir Grubu", ["0-20k", "20k-40k", "40k-60k", "60k-80k", "80k-100k", "100k+"])
online_hrs = st.slider("Günlük Online Saat", 0, 24, 5)

if st.button("SEGMENTİ ANALİZ ET"):
    # 3. Veri Hazırlama (Eksik sütunları ortalamayla doldurma)
    input_dict = {col: p['scaler'].mean_[i] for i, col in enumerate(p['scaler'].feature_names_in_)}
    input_dict['Age'] = {"18-24":0, "25-34":1, "35-44":2, "45-54":3, "55-64":4, "65+":5}[age]
    input_dict['Income Level'] = {"0-20k":0, "20k-40k":1, "40k-60k":2, "60k-80k":3, "80k-100k":4, "100k+":5}[income]
    input_dict['Time Spent Online (hrs/weekday)'] = online_hrs
    
    # 4. Tahmin
    df_in = pd.DataFrame([input_dict])[p['scaler'].feature_names_in_]
    scaled = p['scaler'].transform(df_in)
    pca_data = p['pca_model'].transform(scaled)
    cluster = p['kmeans_model'].predict(pca_data)[0]
    
    # 5. Sonuç ve İsimlendirme
    segment_ismi = cluster_names.get(cluster, f"Bilinmeyen Küme ({cluster})")
    
    st.divider()
    st.success(f"Bu kullanıcı grubu: **{segment_ismi}**")