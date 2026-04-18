# 👥 Kullanıcı Profillendirme ve Segmentasyonu (PCA & K-Means)

Bu proje, karmaşık kullanıcı davranış verilerini analiz ederek, benzer özelliklere sahip kullanıcıları otomatik olarak gruplandıran ve her gruba özel stratejiler geliştirilmesine olanak sağlayan bir **Denetimsiz Öğrenme (Unsupervised Learning)** çalışmasıdır.

## 🎯 Projenin Amacı
Pazarlama stratejilerini kişiselleştirmek için kullanıcı tabanını; harcama alışkanlıkları, online kalma süreleri ve demografik verilerine göre anlamlı segmentlere (Örn: "Reklam Yıldızları", "Hayalet Kullanıcılar") ayırmaktır.

## 🧠 Teknik Mimari
Projede yüksek boyutlu veriyi anlamlandırmak için iki aşamalı bir makine öğrenmesi hattı kurulmuştur:

1. **Boyut İndirgeme (PCA):** Verideki gürültüyü azaltmak ve en önemli varyansı yakalamak için 5 temel bileşen (Principal Components) belirlenmiştir.
2. **Kümeleme (K-Means):** PCA çıktısı olan veriler, K-Means algoritması ile 6 farklı kullanıcı segmentine ayrılmıştır.
3. **Pipeline Yönetimi:** Modelin tutarlı çalışması için `StandardScaler`, `PCA` ve `KMeans` nesneleri tek bir `.pkl` dosyasında paketlenmiştir.



## 🛠️ Kullanılan Teknolojiler
- **Python:** Veri madenciliği.
- **Scikit-Learn:** PCA ve K-Means modelleme.
- **Joblib:** Çoklu model nesnelerinin paketlenmesi.
- **Streamlit:** Kullanıcı verilerine göre anlık segment analizi yapan web dashboard.

## 🚀 Kurulum ve Kullanım

1. **Kütüphaneleri Yükleyin:**
   ```bash
   pip install -r requirements.txt

2. **Uygulamayı başlatın**

streamlit run app.py

## 📊 Segment Tanımları
Uygulama, analiz sonucunda kullanıcıyı şu 6 gruptan birine atar:

Reklamın Yıldızları (Efficient Clickers): Reklamlara ilgi gösteren yüksek potansiyelli grup.

Bağımlı Gezginler (Heavy Browsers): Online süresi çok yüksek, platformda aktif kullanıcılar.

Hayaletler (Inactive Users): Etkileşimi en düşük, kaybedilmek üzere olan grup.

Ortalama Kitle (Standard Users): Dengeli davranış sergileyen genel kullanıcılar.

Bu çalışma, veriye dayalı kullanıcı segmentasyonunun pazarlama verimliliğini nasıl artırabileceğini gösteren bir uçtan uca veri bilimi projesidir.