from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from bs4 import BeautifulSoup
import time
import joblib
import numpy as np
from concurrent.futures import ThreadPoolExecutor

app = Flask(__name__)
CORS(app)

# --- LOAD MACHINE LEARNING MODELS ---
try:
    kmeans = joblib.load('seo_model.pkl')
    scaler = joblib.load('scaler.pkl')
    print("AI Model & Scaler loaded successfully!")
except:
    print("Warning: Model files not found. Run train_model.py first.")

def extract_features(url):
    try:
        start_time = time.time()
        response = requests.get(url, timeout=5, headers={'User-Agent': 'Mozilla/5.0'})
        load_time = round(time.time() - start_time, 2)
        
        soup = BeautifulSoup(response.text, 'html.parser')
        text = soup.get_text()
        word_count = len(text.split())
        
        # ML Inference
        raw_features = np.array([[word_count, load_time]])
        scaled_features = scaler.transform(raw_features)
        cluster = int(kmeans.predict(scaled_features)[0])
        
        # Scoring Logic
        score = int(80 + (cluster * 10) - (load_time * 2))
        score = max(min(score, 99), 30)

        return {
            'url': url,
            'success': True,
            'word_count': word_count,
            'load_time': load_time,
            'cluster': f"Cluster {cluster}",
            'score': score,
            'h1': len(soup.find_all('h1')),
            'is_ssl': 1 if url.startswith('https') else 0
        }
    except Exception as e:
        return {'url': url, 'success': False, 'error': str(e)}

@app.route('/api/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    urls = data.get('urls', [])
    
    with ThreadPoolExecutor() as executor:
        results = list(executor.map(extract_features, urls))
    
    # JIKA SINGLE AUDIT: Tambahkan data narasi deskripsi AI
    if len(results) == 1 and results[0]['success']:
        res = results[0]
        if res['score'] >= 80:
            res['why'] = "Situs Anda memiliki performa teknis yang luar biasa dengan struktur konten yang padat dan relevan."
            res['how'] = "Pertahankan kecepatan ini. Fokus berikutnya adalah memperkuat backlink internal ke halaman ini."
        elif res['score'] >= 50:
            res['why'] = "Skor ini dipengaruhi oleh waktu muat yang moderat dan struktur heading yang kurang optimal."
            res['how'] = "Coba kompres gambar di atas 500KB dan pastikan hanya ada satu tag H1 di halaman Anda."
        else:
            res['why'] = "Website terdeteksi lambat dan memiliki konten yang terlalu tipis untuk dianggap otoritatif oleh AI."
            res['how'] = "Segera tambahkan setidaknya 500 kata konten berkualitas dan aktifkan kompresi GZIP pada server."
        results[0] = res

    return jsonify({'success': True, 'data': results})

if __name__ == '__main__':
    app.run(debug=True, port=5000)