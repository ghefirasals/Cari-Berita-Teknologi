# Tugas 3 Temu Kembali Informasi - Semantic Search (Kelompok 11)

## Isi
- `Tugas_3_Semantic_Search.ipynb`: embedding, pencarian, pembandingan (TF-IDF, BM25, Hybrid RRF), evaluasi, dan prototipe interaktif (bagian 9)
- `Laporan_Tugas_3_TKI.pdf`: laporan
- `data/`: dataset Tugas 1, cache stemming, query dan ground truth, potongan artikel (embedding dibuat ulang saat notebook dijalankan)
- `hasil/`: tabel evaluasi, grafik, gambar prototipe

## Menjalankan notebook
- Google Colab: buka notebook, Run All, lalu unggah `dataset_crawling_ir.csv` dan `stem_cache.json` dari folder `data/` saat diminta.
- VS Code/Jupyter: buka dari folder ini, lalu Run All.

Run pertama mengunduh model `Xenova/multilingual-e5-small` (sekitar 135 MB) dari Hugging Face, jadi perlu internet. Setelah selesai, pakai kotak pencarian di bagian 9.

## Aplikasi Streamlit
```
pip install -r requirements.txt
streamlit run app.py
```
