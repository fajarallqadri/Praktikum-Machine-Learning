# Praktikum-Machine-Learning
**Nama :** Fajar Al Qadri

**NPM :** 202343500184

---

## Bab 14 - Mini Project End-to-End
### Klasifikasi Bunga Iris dengan K-Nearest Neighbors (KNN)

Web sederhana berbasis Python (Flask) untuk mengklasifikasikan jenis bunga Iris berdasarkan ukuran sepal dan petal.

## Dataset
- **Nama:** Iris Dataset
- **File:** `data/iris.csv`
- **Jumlah data:** 150 (50 per kelas)
- **Fitur:** `sepal_length`, `sepal_width`, `petal_length`, `petal_width` (cm)
- **Kelas:** setosa, versicolor, virginica

## Metode
- **Algoritma:** K-Nearest Neighbors (K = 5)
- **Pembagian data:** 80% data latih (120), 20% data uji (30)
- **Evaluasi:** akurasi dan confusion matrix

## Fitur Web
1. Menampilkan dataset dan pembagian data latih/uji
2. Menampilkan akurasi dan confusion matrix
3. Form prediksi jenis bunga dari 4 ukuran input

## Teknologi
- Python
- Flask
- scikit-learn
- pandas

## Struktur Folder
```
.
├── app.py                # backend Flask + model ML
├── data/
│   └── iris.csv          # dataset
├── templates/
│   └── index.html        # tampilan web
├── requirements.txt
└── README.md
```

## Cara Menjalankan
```bash
pip install -r requirements.txt
python app.py
```
Buka di browser: http://127.0.0.1:5000

## Contoh Prediksi
| sepal_length | sepal_width | petal_length | petal_width | Hasil |
|---|---|---|---|---|
| 5.1 | 3.5 | 1.4 | 0.2 | setosa |
| 6.0 | 2.9 | 4.5 | 1.5 | versicolor |
| 6.5 | 3.0 | 5.8 | 2.2 | virginica |
