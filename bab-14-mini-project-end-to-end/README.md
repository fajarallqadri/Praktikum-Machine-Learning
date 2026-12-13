# Klasifikasi Bunga Iris (Flask + KNN)

Web sederhana untuk mata kuliah Machine Learning. Menampilkan dataset, evaluasi model, dan form prediksi.

- **Dataset**: Iris (150 data, 4 fitur, 3 kelas) - `data/iris.csv`
- **Algoritma**: K-Nearest Neighbors (K=5)
- **Split data**: 80% latih, 20% uji

## Menjalankan
```bash
pip install -r requirements.txt
python app.py
```
Buka http://127.0.0.1:5000

## Struktur
```
app.py              # backend + model ML
data/iris.csv       # dataset
templates/index.html
requirements.txt
```
