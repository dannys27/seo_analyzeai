# SEO_ANALYZEAI Studio 🚀

**SEO_ANALYZEAI Studio** adalah platform berbasis web cerdas yang mengintegrasikan teknik **Machine Learning** untuk melakukan audit SEO (_Search Engine Optimization_) secara mendalam. Aplikasi ini dirancang untuk membantu pemilik website memahami performa teknis mereka sekaligus memata-matai kekuatan kompetitor secara _real-time_.

---

## ✨ Fitur Utama

### 1. 📊 Single Audit Mode (The Why & How)

- **AI Vitals Radar:** Visualisasi metrik kesehatan website menggunakan grafik radar interaktif (Chart.js).
- **Deep Diagnostic ("Why"):** Penjelasan cerdas berbasis data mengenai alasan mengapa sebuah website mendapatkan skor tertentu.
- **Actionable Roadmap ("How"):** Panduan langkah demi langkah yang diprioritaskan untuk memperbaiki struktur dan performa website.

### 2. ⚡ Competitor Battle Mode (Head-to-Head)

- **Parallel Fetching Engine:** Melakukan _scraping_ data dari dua domain berbeda secara bersamaan menggunakan arsitektur _asynchronous_ (`ThreadPoolExecutor`).
- **Side-by-Side Analytics:** Membandingkan kecepatan muat (_load time_), jumlah kata (_word count_), struktur heading, hingga status keamanan (SSL) secara langsung.

### 3. 🧠 Machine Learning Core

- **K-Means Clustering:** Mengelompokkan performa website ke dalam klaster industri tertentu berdasarkan korelasi antara _load time_ dan _word count_ menggunakan model yang dilatih lewat `scikit-learn`.

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask, Requests, BeautifulSoup4
- **Machine Learning:** Scikit-Learn, Joblib, NumPy, Pandas
- **Frontend:** HTML5, CSS3 (Modern Dark Cyber Theme), JavaScript (ES6), Chart.js
- **Version Control:** Git & GitHub

---

## 📂 Struktur Proyek

```text
seo_analyzeai/
│
├── backend/
│   ├── app.py               # Server Flask & API Endpoint
│   ├── train_model.py       # Skrip Pelatihan Otak AI (K-Means)
│   ├── seo_model.pkl        # File Model K-Means Terlatih
│   └── scaler.pkl           # File Normalisasi Data (MinMaxScaler)
│
├── frontend/
│   └── index.html           # UI Dashboard All-in-One (Single & Compare)
│
└── .gitignore               # Pembatas file agar tidak mengotori GitHub
```
