import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import MinMaxScaler
import joblib

# 1. Membuat Dataset Simulasi (500 Website)
np.random.seed(42)
data_size = 500

# Fitur: Word Count (0 - 2000) dan Load Time (0.5 - 10 detik)
word_counts = np.random.randint(100, 2000, size=data_size)
load_times = np.random.uniform(0.5, 10, size=data_size)

df = pd.DataFrame({
    'word_count': word_counts,
    'load_time': load_times
})

# 2. Normalisasi Data (Scaling)
scaler = MinMaxScaler()
df_scaled = scaler.fit_transform(df)

# 3. Melatih Model K-Means (K=3) dengan parameter n_clusters yang benar
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
kmeans.fit(df_scaled)

# 4. Simpan Model dan Scaler
joblib.dump(kmeans, 'seo_model.pkl')
joblib.dump(scaler, 'scaler.pkl')

print("Fase 1 Berhasil: Model seo_model.pkl dan scaler.pkl telah dibuat!")